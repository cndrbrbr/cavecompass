"""Non-deploying checks against the independently checked-out, pinned policy.
Run with DEV_STANDARDS_POLICY=/path/to/pinned-policy python3 -m unittest
discover -s tests -p test_dev_standards_policy.py -v
"""
import hashlib
import importlib.util
import re
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]
POLICY = Path(os.environ["DEV_STANDARDS_POLICY"]).resolve()
PROFILE = json.loads((ROOT / "profiles/dev-standards.json").read_text())
PIN = "b7f800cdd48fc32e1c7799bf7eb04c23cc0d77a4"
sys.path.insert(0, str(POLICY / "scripts"))
from polyglot import require_results

spec = importlib.util.spec_from_file_location("merge_evidence", POLICY / "scripts/merge-evidence.py")
merge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(merge)


class PolicyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for key, path in PROFILE["paths"].items():
            f = self.root / path
            f.parent.mkdir(parents=True, exist_ok=True)
            content = "synthetic fixture"
            if key == "architecture":
                content = "\n".join(f"## {n}. Chapter" for n in range(1, 13))
            if key == "adr":
                content = "Accepted Kontext Entscheidung Alternativen Begründung Konsequenzen"
            f.write_text(content, encoding="utf-8")
        (self.root / "profiles").mkdir()
        (self.root / "profiles/dev-standards.json").write_text(json.dumps(PROFILE))

    def checker(self):
        return subprocess.run([sys.executable, str(POLICY / "scripts/check-standards.py"),
                               "--root", str(self.root), "--profile", "profiles/dev-standards.json"],
                              capture_output=True, text=True)

    def test_valid_documentation(self):
        result = self.checker()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertTrue(json.loads(result.stdout)["passed"])

    def test_missing_document_fails(self):
        (self.root / PROFILE["paths"]["user"]).unlink()
        result = self.checker()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("user: missing", result.stdout)

    def test_needs_exact_success_only(self):
        ids = {"maven_mc12111", "maven_mc263", "maven_mc264", "maven_mc2641"}
        good = dict.fromkeys(ids, "success")
        require_results(ids, good, "success")
        for bad in ({}, {"maven_mc12111": "success"}, dict(good, extra="success"),
                    dict(good, maven_mc12111="failure"), dict(good, maven_mc263="skipped"),
                    dict(good, maven_mc264="cancelled"), dict(good, maven_mc264="pending")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                require_results(ids, bad, "success")
        for state in ("failure", "skipped", "missing"):
            with self.subTest(state=state), self.assertRaises(ValueError):
                require_results(ids, good, state)

    def test_maven_report_parser_positive_and_negative(self):
        # Exercise the actual pinned adapter's report-validation Python block,
        # without running Maven or launching a server.
        workflow = (POLICY / ".github/workflows/java-maven-ci.yml").read_text()
        block = workflow.split("          import pathlib, xml.etree.ElementTree as ET\n", 1)
        self.assertEqual(len(block), 2)
        code = "import pathlib, xml.etree.ElementTree as ET\n" + textwrap.dedent(block[1].split("          PY\n", 1)[0])
        f = self.root / "target/surefire-reports/TEST-example.xml"
        f.parent.mkdir(parents=True)
        for xml, ok in [(None, False), ('<testsuite tests="0"/>', False),
                        ('<testsuite tests="1" skipped="1"/>', False),
                        ('<testsuite tests="1" failures="1"/>', False),
                        ('<testsuite tests="1" errors="1"/>', False),
                        ('<testsuite tests="1" skipped="0" failures="0" errors="0"/>', True)]:
            if xml is not None:
                f.write_text(xml)
            result = subprocess.run([sys.executable, "-c", code], cwd=self.root, capture_output=True)
            self.assertEqual(result.returncode == 0, ok, result.stderr)
            if not ok:
                self.assertIn(b"Missing or skipped mandatory tests", result.stderr)

    def test_merge_model_is_fail_closed(self):
        head = "a" * 40
        good = dict.fromkeys(merge.FLAGS, True)
        good.update(state="open", draft=False, protection_active=True, head_sha=head, expected_head_sha=head,
                    review_sha=head, reviewer="human-reviewer", author="author",
                    last_pusher="human-reviewer", review_state="APPROVED",
                    required_checks=["quality"], check_results={"quality": "success"})
        self.assertTrue(merge.eligible(good))
        for bad in (dict(reviewer="author"), dict(human_verified=False),
                    dict(reviewer_authorized=False), dict(review_sha="b"*40),
                    dict(no_bypass=False), dict(rules_verified=False),
                    dict(threads_resolved=False), dict(review_state="COMMENTED"),
                    dict(check_results={"quality": "skipped"})):
            with self.subTest(bad=bad):
                self.assertFalse(merge.eligible(dict(good, **bad)))

    def test_registered_minecraft_exception(self):
        # Synthetic independent context; never construct live evidence from a PR.
        repo = "cndrbrbr/cavecompass"
        head = "a" * 40
        check = "github-actions:quality / quality-gate-v2"
        extra = "github-actions:build / build"
        good = dict.fromkeys(merge.FLAGS, True)
        good.update(repository=repo, state="open", draft=False, protection_active=False,
                    head_sha=head, expected_head_sha=head, review_sha=head,
                    reviewer="human-reviewer", author="author", last_pusher="human-reviewer",
                    review_state="APPROVED", required_checks=[check, extra],
                    check_results={check: "success", extra: "success"})
        context = dict(repository=repo, policy_accepted=True, policy_checks=[check],
                       rule_checks=[extra], existing_rules_satisfied=True)
        self.assertIn(repo, merge.MINECRAFT_EXCEPTIONS)
        self.assertTrue(merge.eligible(good, trusted_exception=context))
        self.assertFalse(merge.eligible(good))
        self.assertFalse(merge.eligible(dict(good, trusted_exception=context)))
        self.assertTrue(merge.eligible(dict(good, protection_active=True)))
        for flag in merge.FLAGS:
            for value in (False, None):
                with self.subTest(flag=flag, value=value):
                    self.assertFalse(merge.eligible(dict(good, **{flag: value}), trusted_exception=context))
            missing = dict(good)
            missing.pop(flag)
            self.assertFalse(merge.eligible(missing, trusted_exception=context))
        for bad in (dict(protection_active=None), dict(draft=True), dict(state="closed"),
                    dict(reviewer="AUTHOR"), dict(review_state="COMMENTED"),
                    dict(review_sha="b"*40), dict(expected_head_sha="b"*40),
                    dict(required_checks=[]), dict(required_checks=[check]),
                    dict(required_checks=[check, extra, "forged"]), dict(required_checks=[check, check]),
                    dict(required_checks=[check, extra], check_results={check: "success", extra: "failure"}),
                    dict(check_results={check: "success"})):
            with self.subTest(bad=bad):
                self.assertFalse(merge.eligible(dict(good, **bad), trusted_exception=context))
        for bad in (dict(policy_accepted=False), dict(existing_rules_satisfied=False),
                    dict(policy_checks=[check, check]), dict(policy_checks=[check + " "]),
                    dict(policy_checks=[]), dict(rule_checks=None),
                    dict(rule_checks=[extra, "github-actions:extra / check"])):
            with self.subTest(context=bad):
                self.assertFalse(merge.eligible(good, trusted_exception=dict(context, **bad)))
        for status in ("failure", "skipped", "pending", "cancelled", "neutral", None):
            with self.subTest(status=status):
                self.assertFalse(merge.eligible(dict(good, check_results={check: status, extra: "success"}),
                                                trusted_exception=context))
        for wrong in ("other/cavecompass", repo+" ", "cndrbrbr/CaveCompass", "cndrbrbr/CommandPulse"):
            with self.subTest(repo=wrong):
                self.assertFalse(merge.eligible(dict(good, repository=wrong),
                                                trusted_exception=dict(context, repository=wrong)))

    def test_accepted_register_and_local_governance_consistent(self):
        import re
        register_doc = (POLICY / "doxs/architecture/adr/README.md").read_text()
        register = register_doc.split("### ADR-009 – Ausnahmeregister", 1)[1]
        entries = re.findall(r"^- `([^\n`]+)`$", register, re.M)
        self.assertEqual(len(entries), 23)
        self.assertEqual(len(entries), len(set(entries)))
        self.assertEqual(set(entries), merge.MINECRAFT_EXCEPTIONS)
        self.assertIn("cndrbrbr/cavecompass", entries)
        for path in ("AGENTS.md", "architektur/adr/0001-adr-009-minecraft-ausnahme.md",
                     "architektur/README.md", "ADMIN_GUIDE.md"):
            with self.subTest(path=path):
                content = (ROOT / path).read_text()
                self.assertIn(PIN, content)
                self.assertIn("ADR-009", content)
        self.assertIn("Gate 2", (ROOT / ".github/pull_request_template.md").read_text())

    def test_caller_pins_and_scope(self):
        caller = (ROOT / ".github/workflows/dev-standards.yml").read_text()
        ids = {"maven_mc12111": "", "maven_mc263": "mc-26.3", "maven_mc264": "mc-26.4",
               "maven_mc2641": "mc-26.4.1"}
        self.assertEqual(re.findall(r"uses: cndrbrbr/dev-standards/[^@\n]+@([a-f0-9]+)", caller),
                         [PIN] * 6)
        self.assertEqual(re.findall(r"policy-sha: ([a-f0-9]+)", caller), [PIN] * 2)
        self.assertEqual(re.findall(r"^  ([a-z0-9_]+):$", caller.split("jobs:\n", 1)[1], re.M),
                         [*ids, "policy_tests", "documentation", "quality"])
        for ident, profile in ids.items():
            # Split at the next job, not at indented step/with fields.
            block = re.split(r"^  [a-z0-9_]+:$", caller.split(f"  {ident}:\n", 1)[1], 1, flags=re.M)[0]
            self.assertIn(f"uses: cndrbrbr/dev-standards/.github/workflows/java-maven-ci.yml@{PIN}", block)
            self.assertIn("java-version: '25'", block)
            self.assertIn("project-directory: '.'", block)
            self.assertIn(f"maven-profile: '{profile}'", block)
            self.assertIn(f"component-id: {ident}", block)
        self.assertIn("needs: [maven_mc12111, maven_mc263, maven_mc264, maven_mc2641, documentation]", caller)
        self.assertIn("needs-json: ${{ toJSON(needs) }}", caller)
        self.assertIn("if: always()", caller)
        self.assertIn("documentation:\n    needs: policy_tests", caller)
        self.assertIn(f"ref: {PIN}", caller)
        self.assertIn("python3 -m unittest discover -s tests -p test_dev_standards_policy.py -v", caller)
        self.assertEqual(caller.count("persist-credentials: false"), 2)
        self.assertIn("on:\n  pull_request:\npermissions:\n  contents: read", caller)
        for forbidden in ("pull_request_target", "secrets:", "contents: write", "workflow_dispatch",
                          "deploy-pages", "action-gh-release", "continue-on-error", "needs-json: '{"):
            self.assertNotIn(forbidden, caller)
        self.assertEqual(PROFILE["exceptions"], [])
        self.assertEqual(PROFILE["version"], 2)
        self.assertEqual({(c["id"], c["directory"], c["runtime"], c["stack"], c["runner"], c["test_mode"])
                          for c in PROFILE["components"]},
                         {(i, ".", "25", "java-maven", "ubuntu-latest", "surefire") for i in ids})
        for relative in PROFILE["paths"].values():
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_build_workflow_matches_reviewed_version(self):
        data = (ROOT / ".github/workflows/build.yml").read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        self.assertEqual(blob, "c8ee87fe53fe9e6b45c06683f795a5f3b3418f55")
