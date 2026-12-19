import aiomcrcon

from farenus_api import config


class Rcon:
    def __init__(self, host, port, password):
        self.host = host
        self.port = port
        self.password = password

    async def whitelist_add(self, player):
        client = aiomcrcon.Client(self.host, self.port, self.password)
        await client.connect()
        await client.send_cmd(f"whitelist add {player}")
        await client.close()
        return {"player": player}

    async def whitelist_remove(self, player):
        client = aiomcrcon.Client(self.host, self.port, self.password)
        await client.connect()
        await client.send_cmd(f"whitelist remove {player}")
        await client.close()
        return {"player": player}


rcon = Rcon(
    config.MINECRAFT_RCON_HOST,
    int(config.MINECRAFT_RCON_PORT),
    config.MINECRAFT_RCON_PASSWORD,
)
