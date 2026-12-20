package de.cndrbrbr.cavecompass.servertest;

import com.mojang.authlib.GameProfile;
import io.netty.channel.ChannelFutureListener;
import io.netty.channel.embedded.EmbeddedChannel;
import net.minecraft.network.Connection;
import net.minecraft.network.PacketListener;
import net.minecraft.network.ProtocolInfo;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.PacketFlow;
import net.minecraft.network.protocol.game.ClientboundSystemChatPacket;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ClientInformation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.server.network.CommonListenerCookie;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.craftbukkit.CraftServer;
import org.bukkit.craftbukkit.CraftWorld;
import org.bukkit.entity.Player;

import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/**
 * A player without a Minecraft client. It is a real {@link ServerPlayer}
 * that goes through the server's normal join code, so plugins see it in
 * {@link Bukkit#getOnlinePlayers()} with a real inventory. Only the network
 * connection is replaced: outgoing packets are recorded, not sent.
 *
 * Uses server internals, so it has to be compiled against the exact server
 * version it runs on.
 */
final class SimulatedPlayer {

    private final ServerPlayer handle;
    private final RecordingConnection connection;

    private SimulatedPlayer(ServerPlayer handle, RecordingConnection connection) {
        this.handle = handle;
        this.connection = connection;
    }

    static SimulatedPlayer join(String name, Location location) {
        MinecraftServer server = ((CraftServer) Bukkit.getServer()).getServer();
        UUID id = UUID.nameUUIDFromBytes(("OfflinePlayer:" + name).getBytes(StandardCharsets.UTF_8));
        GameProfile profile = new GameProfile(id, name);

        ServerPlayer handle = new ServerPlayer(
                server, ((CraftWorld) location.getWorld()).getHandle(), profile, ClientInformation.createDefault());
        RecordingConnection connection = new RecordingConnection();
        server.getPlayerList().placeNewPlayer(
                connection, handle, CommonListenerCookie.createInitial(profile, false));

        SimulatedPlayer player = new SimulatedPlayer(handle, connection);
        player.bukkit().teleport(location);
        return player;
    }

    Player bukkit() {
        return handle.getBukkitEntity();
    }

    /** Runs a command as this player and returns the chat lines it caused. */
    List<String> command(String commandLine) {
        connection.chat.clear();
        bukkit().performCommand(commandLine);
        return List.copyOf(connection.chat);
    }

    void leave() {
        ((CraftServer) Bukkit.getServer()).getServer().getPlayerList().remove(handle);
        connection.channel.close();
    }

    private static final class RecordingConnection extends Connection {

        private final List<String> chat = new ArrayList<>();

        RecordingConnection() {
            super(PacketFlow.SERVERBOUND);
            channel = new EmbeddedChannel();
            address = new InetSocketAddress(InetAddress.getLoopbackAddress(), 0);
        }

        @Override
        public <T extends PacketListener> void setupInboundProtocol(ProtocolInfo<T> protocol, T listener) {
            // There is no client, so nothing ever arrives.
        }

        @Override
        public void setupOutboundProtocol(ProtocolInfo<?> protocol) {
            // Packets are recorded before encoding.
        }

        @Override
        public void send(Packet<?> packet) {
            record(packet);
        }

        @Override
        public void send(Packet<?> packet, ChannelFutureListener listener) {
            record(packet);
        }

        @Override
        public void send(Packet<?> packet, ChannelFutureListener listener, boolean flush) {
            record(packet);
        }

        private void record(Packet<?> packet) {
            if (packet instanceof ClientboundSystemChatPacket message && !message.overlay()) {
                chat.add(message.content().getString());
            }
        }
    }
}
