#!/usr/bin/env bash
# Starts a throwaway Spigot server with CaveCompass and the test plugin and
# reports the result. Needs a JDK that fits the server (Java 25 for 26.x).
#
#   EULA=true integration-test/run.sh <spigot.jar> <CaveCompass.jar>
#
# EULA=true means you accept https://aka.ms/MinecraftEULA.
set -euo pipefail

[ $# -eq 2 ] || { sed -n '2,7p' "$0" >&2; exit 2; }
[ "${EULA:-}" = true ] || { echo "Set EULA=true to accept https://aka.ms/MinecraftEULA" >&2; exit 2; }
server_jar=$(realpath "$1")
plugin_jar=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

# The Spigot jar is a bundler: the real server and its libraries are inside.
mkdir -p "$work"/{bundle,classes,server/plugins}
(cd "$work/bundle" && jar xf "$server_jar" META-INF/versions META-INF/libraries)
classpath=$(find "$work/bundle" -name '*.jar' -printf '%p:')
find "$here/src" -name '*.java' -print0 |
    xargs -0 javac -nowarn -proc:none -cp "$classpath" -d "$work/classes"
cp "$here/src/plugin.yml" "$work/classes/"
jar cf "$work/server/plugins/CaveCompassServerTest.jar" -C "$work/classes" .
cp "$plugin_jar" "$work/server/plugins/CaveCompass.jar"

cd "$work/server"
echo "eula=true" > eula.txt
cat > server.properties <<'P'
online-mode=false
server-ip=127.0.0.1
level-type=minecraft\:flat
generate-structures=false
spawn-protection=0
view-distance=4
simulation-distance=4
P

log="$work/server.log"
status=0
timeout --kill-after=15 "${TEST_TIMEOUT:-300}" \
    java -Xmx"${TEST_MEMORY:-2G}" -jar "$server_jar" nogui < /dev/null > "$log" 2>&1 || status=$?
[ -z "${TEST_LOG:-}" ] || cp "$log" "$TEST_LOG"

grep -E 'CaveCompass' "$log" || true
fail() { echo "FAILED: $1" >&2; tail -n 60 "$log" >&2; exit 1; }
[ "$status" -eq 0 ] || fail "server exited with status $status"
grep -qE 'RESULT passed=[1-9][0-9]* failed=0$' "$log" || fail "checks failed or did not finish"
! grep -qE 'cndrbrbr\.cavecompass\.[A-Za-z]+|Error occurred while (en|dis)abling' "$log" || fail "CaveCompass error in the server log"
echo "OK"
