package de.cndrbrbr.cavecompass.servertest;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.World;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.CompassMeta;
import org.bukkit.plugin.Plugin;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.ArrayDeque;
import java.util.List;
import java.util.Objects;
import java.util.Queue;
import java.util.logging.Level;

/**
 * Exercises CaveCompass on a running server with a {@link SimulatedPlayer},
 * logs one PASS/FAIL line per check, then shuts the server down.
 *
 * Expects a flat world: it contains no natural cave air, so the two caves
 * built here are the only ones and every expected target is known exactly.
 */
public final class ServerTestPlugin extends JavaPlugin {

    /** CaveCompass updates every 40 ticks by default; wait for at least one update. */
    private static final long UPDATE_WAIT_TICKS = 60L;

    private static final int PLAYER_Y = 100;

    private final Queue<Step> steps = new ArrayDeque<>();
    private World world;
    private SimulatedPlayer player;
    private int passed;
    private int failed;

    private record Step(String name, Runnable action) {
    }

    @Override
    public void onEnable() {
        steps.add(new Step("setup", this::setup));
        steps.add(new Step("cave compass", this::checkCaveCompass));
        steps.add(new Step("block compass", this::checkBlockCompass));
        steps.add(new Step("nothing found", this::checkNothingFound));
        steps.add(new Step("moved player", this::checkMovedPlayer));
        Bukkit.getScheduler().runTaskLater(this, this::runNextStep, 20L);
    }

    private void runNextStep() {
        Step step = steps.poll();
        if (step == null) {
            finish();
            return;
        }
        try {
            step.action().run();
        } catch (Throwable t) {
            failed++;
            getLogger().log(Level.SEVERE, "FAIL " + step.name() + ": exception", t);
            finish();
            return;
        }
        Bukkit.getScheduler().runTaskLater(this, this::runNextStep, UPDATE_WAIT_TICKS);
    }

    private void setup() {
        Plugin plugin = Bukkit.getPluginManager().getPlugin("CaveCompass");
        check("CaveCompass is enabled", true, plugin != null && plugin.isEnabled());
        getLogger().info("Testing CaveCompass " + (plugin == null ? "?" : plugin.getDescription().getVersion())
                + " on " + Bukkit.getVersion());

        world = Bukkit.getWorlds().getFirst();
        for (int x = -4; x <= 4; x++) {
            for (int z = -4; z <= 4; z++) {
                world.addPluginChunkTicket(x, z, this);
            }
        }

        fill(-40, 84, -8, 30, 99, 8, Material.STONE);
        fill(17, 87, -3, 23, 93, 3, Material.CAVE_AIR);   // east cave, nearest to the start
        fill(-33, 87, -3, -27, 93, 3, Material.CAVE_AIR); // west cave

        // A single nest is closer than the group, but must not count as a group of 3.
        world.getBlockAt(0, 100, -12).setType(Material.BEE_NEST, false);
        world.getBlockAt(0, 114, 0).setType(Material.BEE_NEST, false);
        world.getBlockAt(1, 114, 0).setType(Material.BEE_NEST, false);
        world.getBlockAt(0, 114, 1).setType(Material.BEE_NEST, false);

        player = SimulatedPlayer.join("CompassTester", at(0));
        check("simulated player is online", true, Bukkit.getOnlinePlayers().contains(player.bukkit()));

        player.bukkit().getInventory().setHeldItemSlot(0);
        check("/cavecompass answers", List.of("You received a compass searching for caves (radius 48)."),
                player.command("cavecompass"));
        check("compass was handed out", Material.COMPASS, typeIn(0));
    }

    private void checkCaveCompass() {
        checkCompass("cave compass", 0, 17, 93, 0, "▼ 7 blocks down");

        player.bukkit().getInventory().setHeldItemSlot(5);
        player.command("cavecompass bee_nest 20 3");
        check("second compass was handed out", Material.COMPASS, typeIn(1));
    }

    private void checkBlockCompass() {
        checkCompass("block compass", 1, 0, 114, 0, "▲ 14 blocks up");
        checkCompass("cave compass next to a block compass", 0, 17, 93, 0, "▼ 7 blocks down");

        checkRejected("cavecompass not_a_block", "Unknown block: not_a_block");
        checkRejected("cavecompass cave 999", "Radius too large (max 128).");
        checkRejected("cavecompass cave -1", "Invalid radius: -1 (must be a positive number)");

        player.bukkit().getInventory().setHeldItemSlot(1);
        player.command("cavecompass cave 5");
    }

    private void checkNothingFound() {
        checkCompass("compass without a match keeps its direction", 1, 0, 114, 0, "Nothing found within 5 blocks");
        check("reconfiguring creates no extra compass", null, typeIn(2));

        player.bukkit().teleport(at(-20));
    }

    private void checkMovedPlayer() {
        checkCompass("cave compass after moving", 0, -27, 93, 0, "▼ 7 blocks down");
        player.leave();
        check("simulated player left", true, Bukkit.getOnlinePlayers().isEmpty());
    }

    private void finish() {
        getLogger().info("RESULT passed=" + passed + " failed=" + failed);
        Bukkit.shutdown();
    }

    private void checkCompass(String name, int slot, int x, int y, int z, String status) {
        ItemStack item = player.bukkit().getInventory().getItem(slot);
        if (item == null || !(item.getItemMeta() instanceof CompassMeta meta)) {
            check(name + ": is a compass", true, false);
            return;
        }
        Location target = meta.getLodestone();
        check(name + ": target", x + "," + y + "," + z, target == null ? null
                : target.getBlockX() + "," + target.getBlockY() + "," + target.getBlockZ());
        check(name + ": works without a lodestone block", false, meta.isLodestoneTracked());
        List<String> lore = meta.getLore();
        check(name + ": status line", status,
                lore == null ? null : ChatColor.stripColor(lore.getLast()));
    }

    private void checkRejected(String command, String message) {
        List<String> chat = player.command(command);
        check("/" + command + " is rejected", message, chat.isEmpty() ? null : chat.getFirst());
        check("/" + command + " hands out nothing", null, typeIn(2));
    }

    private void check(String name, Object expected, Object actual) {
        if (Objects.equals(expected, actual)) {
            passed++;
            getLogger().info("PASS " + name);
        } else {
            failed++;
            getLogger().severe("FAIL " + name + ": expected <" + expected + "> but was <" + actual + ">");
        }
    }

    private Material typeIn(int slot) {
        ItemStack item = player.bukkit().getInventory().getItem(slot);
        return item == null ? null : item.getType();
    }

    private Location at(int x) {
        return new Location(world, x + 0.5, PLAYER_Y, 0.5);
    }

    private void fill(int x1, int y1, int z1, int x2, int y2, int z2, Material material) {
        for (int x = x1; x <= x2; x++) {
            for (int y = y1; y <= y2; y++) {
                for (int z = z1; z <= z2; z++) {
                    world.getBlockAt(x, y, z).setType(material, false);
                }
            }
        }
    }
}
