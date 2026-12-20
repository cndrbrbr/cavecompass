<p align="center">
  <img src="logo.svg" width="128" height="128" alt="CaveCompass logo">
</p>

<h1 align="center">cavecompass</h1>

A Spigot plugin that gives you a compass which always points toward the
nearest big, open cave — even underground, even if you can't see it.

It works by scanning outward from the player for natural `CAVE_AIR` blocks
(the block type Minecraft's cave generation actually uses, distinct from
regular open-air), filtering out thin crevices and single-block pockets in
favour of genuinely open caverns, and then pointing the compass at that
coordinate using the same "lodestone tracker" mechanism vanilla lodestone
compasses use. That targeting is purely coordinate-based — no line of sight
involved — so it points correctly at a cave through solid rock.

A compass needle can only ever show a horizontal direction, though — it
can't indicate "up" or "down". So the item's tooltip also shows a live
vertical hint (e.g. "▼ 14 blocks down"), giving full 3D guidance together
with the needle.

Instead of caves, a compass can also be set to look for any block type —
for example a group of bee nests — with its own search radius.

## Screenshots

| The compass in hand | Tooltip with vertical hint |
|---|---|
| ![Cave Compass held in the hand](compass1.png) | ![Cave Compass tooltip showing "30 blocks down"](compass2.png) |

## Usage

```
/cavecompass
```

Gives you a Cave Compass. It updates automatically — needle and vertical
hint both — while you carry it anywhere in your inventory, including the
offhand; no need to re-request it.

```
/cavecompass [cave|<block>] [radius] [count]
```

| Example | Searches for |
|---|---|
| `/cavecompass` | the nearest open cave, default radius (`search-radius`) |
| `/cavecompass cave 96` | the nearest open cave within 96 blocks |
| `/cavecompass bee_nest 64` | a group of at least `default-cluster-size` (3) bee nests within 64 blocks |
| `/cavecompass bee_nest 100 2` | a group of at least 2 bee nests within 100 blocks |
| `/cavecompass diamond_ore 32 1` | the nearest single diamond ore within 32 blocks |

`<block>` is any Minecraft block id (tab completion lists them). A
"group" means at least `count` blocks of that type inside the cube of
half-width `cluster-check-radius` around the target. If you hold a compass
from this plugin in your main hand, the command reconfigures that compass;
otherwise you get a new one. Each compass remembers its own settings, so you
can carry a cave compass and a bee-nest compass at the same time. When
nothing is found within the radius the tooltip says so.

## Configuration (`config.yml`)

| Key | Default | Meaning |
|---|---|---|
| `update-interval-ticks` | `40` | How often (in ticks; 20 = 1s) to recompute the nearest cave and re-point compasses. |
| `search-radius` | `48` | Default search radius, in blocks per axis, around each player (overridable per compass via the command). |
| `max-search-radius` | `128` | Largest radius players may choose with the command. |
| `only-loaded-chunks` | `true` | Skip chunks that aren't already loaded, instead of forcing them to load. |
| `min-open-blocks` | `20` | How "big"/airy a cave needs to be to count — a candidate needs at least this many open blocks around it (see below). Lower this if the compass struggles to find anything within `search-radius`. |
| `openness-check-radius` | `2` | Half-width of the cube checked around each candidate when judging its openness above (2 = 5x5x5, 124 neighbours checked). |
| `cluster-check-radius` | `8` | Block search: half-width of the cube in which `count` matching blocks must lie to form a group. |
| `default-cluster-size` | `3` | Block search: `count` used when the command doesn't give one. |

## Building

Use JDK 25 for builds; the plugin bytecode target remains Java 21.

```bash
mvn clean package                 # Minecraft/Spigot 1.21.11 (default)
mvn clean package -P mc-26.3        # Minecraft/Spigot 26.3
mvn clean package -P mc-26.4        # Minecraft/Spigot 26.4
mvn clean package -P mc-26.4.1      # Minecraft/Spigot 26.4.1
```

The four variants differ in their Spigot API dependency and, except for 26.4 and
26.4.1 (both `26.4`), in their plugin API version.
Each produces a version-classified jar in `target/`. The existing CI builds
all four on ordinary branch pushes and pull requests. A tag
`v<version>-mc<minecraft>` (e.g. `v0.10.1-mc26.4`) builds and publishes the
matching version only.

## Tests

```
mvn test
```

The cave-finding geometry, the openness filter, the block-cluster filter,
command argument parsing and the vertical-hint formatting are all covered by plain unit tests with no Bukkit server
needed (`BlockLookup` abstracts the world away for this purpose).

### Server test with a simulated player

[`integration-test/`](integration-test) starts a throwaway Spigot server, lets a
[simulated player](integration-test/src/de/cndrbrbr/cavecompass/servertest/SimulatedPlayer.java)
join without a Minecraft client, and checks the command, the needle target and
the height hint against caves and bee nests it builds itself:

```sh
java -jar BuildTools.jar --rev 26.4.1 --compile SPIGOT
EULA=true integration-test/run.sh spigot-26.4.1.jar target/CaveCompass-0.10.1-mc26.4.1.jar
```

It needs Java 25 and uses server internals, so it targets Minecraft 26.4.1 and may
need changes for other versions. `EULA=true` means you accept the
[Minecraft EULA](https://aka.ms/MinecraftEULA). It is run by hand, not by CI.

## Documentation

- [Player guide](USER_GUIDE.md)
- [Administration guide](ADMIN_GUIDE.md)
- [Architecture (arc42)](architektur/README.md)
- [Local ADR-009 adoption (Accepted)](architektur/adr/0001-adr-009-minecraft-ausnahme.md)
- [Development policy](AGENTS.md)
