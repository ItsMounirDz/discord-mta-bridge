import discord
import aiohttp
import socket
import os
import json
from discord.ext import tasks
from dotenv import load_dotenv

load_dotenv()

# Initialize the Discord client with intents
intents = discord.Intents.default()
intents.messages = True
client = discord.Client(intents=intents)

# Replace with your credentials and server information
SERVER_IP = os.environ["MTA_SERVER_IP"]
SERVER_PORT = int(os.environ["MTA_SERVER_PORT"]) if os.environ.get("MTA_SERVER_PORT") else 22003  # Default MTA game port if not set
HTTP_PORT = int(os.environ.get("MTA_HTTP_PORT") or 22005)  # Default MTA HTTP port if not set
MTA_USERNAME = os.environ["MTA_HTTP_USER"]
MTA_PASSWORD = os.environ["MTA_HTTP_PASS"]
DISCORD_TOKEN = os.environ["DISCORD_TOKEN_STATUS"]
try:
    CHANNEL_ID = int(os.environ["STATUS_CHANNEL_ID"])
    MESSAGE_ID = int(os.environ["STATUS_MESSAGE_ID"])
except (KeyError, ValueError) as e:
    raise SystemExit(f"STATUS_CHANNEL_ID and STATUS_MESSAGE_ID must be set to integers: {e}")

RESOURCES = {
    "status": {
        "resource": os.environ.get("MTA_RESOURCE_NAME") or "discordbot",
        "function": os.environ.get("MTA_EXPORTED_FUNCTION_NAME") or "getPlayersNumber",
    }
}






async def get_players_number():
    """Fetch the number of players from the server."""
    url = f"http://{SERVER_IP}:{HTTP_PORT}/{RESOURCES['status']['resource']}/call/{RESOURCES['status']['function']}"
    auth = aiohttp.BasicAuth(MTA_USERNAME, MTA_PASSWORD)

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, auth=auth) as response:
                if response.status == 200:
                    try:
                        content_type = response.headers.get('Content-Type')
                        # print(f"Content-Type: {content_type}")  # Log Content-Type
                        data = await response.text()  # Get response as text
                        # print(f"Received raw data: {data}")
                        # Manually parse JSON from text
                        parsed_data = json.loads(data)
                        if isinstance(parsed_data, list) and len(parsed_data) > 0 and isinstance(parsed_data[0], list) and len(parsed_data[0]) == 2:
                            current_players, max_players = parsed_data[0][0], parsed_data[0][1]
                            return current_players, max_players
                        else:
                            print(f"Unexpected data format: {parsed_data}")
                            return 0, 0
                    except json.JSONDecodeError:
                        print("Failed to decode JSON")
                        return 0, 0
                else:
                    print(f"Failed to fetch player data: {response.status}")
                    return 0, 0
    except aiohttp.ClientError as e:
        print(f"HTTP request failed: {e}")
        return 0, 0


async def check_server():
    """Check if the server is online."""
    try:
        s = socket.create_connection((SERVER_IP, SERVER_PORT), timeout=5)
        s.close()
        return True
    except OSError:
        return False

@tasks.loop(seconds=20)  # Adjust the interval as needed
async def check_server_status():
    """Check the server status and update the Discord message."""
    server_url = f"mtasa://{SERVER_IP}:{SERVER_PORT}"
    channel = client.get_channel(CHANNEL_ID)
    if channel is None:
        print(f"Status channel {CHANNEL_ID} not found")
        return
    try:
        mm = await channel.fetch_message(MESSAGE_ID)
    except discord.HTTPException as e:
        print(f"Failed to fetch status message: {e}")
        return
    
    server_online = await check_server()
    
    if server_online:
        current_players, max_players = await get_players_number()
        embed = discord.Embed(
            title="Server Status: 🟢 Online",
            description=f"Server IP: `{server_url}`",
            color=discord.Color.green()
        )
        embed.add_field(name="Players Online:", value=f"{current_players}/{max_players} Players", inline=False)
    else:
        embed = discord.Embed(
            title="Server Status: 🔴 Offline",
            description=f"Server IP: `{server_url}`",
            color=discord.Color.red()
        )
        embed.add_field(name="Players Online:", value="0 Players", inline=False)
    
    # Edit the message to include only the embed
    try:
        await mm.edit(content="", embed=embed)
    except discord.HTTPException as e:
        print(f"Failed to update status message: {e}")

@client.event
async def on_ready():
    """Start the status check loop when the bot is ready."""
    print(f'Logged in as {client.user}')
    if not check_server_status.is_running():
        check_server_status.start()


print("Discord Connecting ...")
client.run(DISCORD_TOKEN)