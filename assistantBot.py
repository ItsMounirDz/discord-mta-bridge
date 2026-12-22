
import discord
from discord.ext import commands
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

SERVER_IP = os.environ["MTA_SERVER_IP"]
SERVER_PORT = int(os.environ["MTA_SERVER_PORT"]) if os.environ.get("MTA_SERVER_PORT") else 22003  # Default MTA game port if not set
HTTP_PORT = int(os.environ.get("MTA_HTTP_PORT") or 22005)  # Default MTA HTTP port if not set
MTA_USERNAME = os.environ["MTA_HTTP_USER"]
MTA_PASSWORD = os.environ["MTA_HTTP_PASS"]
DISCORD_TOKEN = os.environ["DISCORD_TOKEN_COMMANDS"]
ENABLE_RUNCODE = os.getenv("ENABLE_RUNCODE", "false").lower() == "true"


intents = discord.Intents.default()
intents.messages = True

print("Connected")
bot = commands.Bot(command_prefix='!')

@bot.command(brief="Give an user specif rank .. !giverank for syntax")
async def giverank(ctx, username, *,rank):
    if "Acl" in [role.name for role in ctx.author.roles]:
        # Your logic for the !giverank command
        resource_name = "awt-discordbot"
        exported_function_name = "giveUserRank"

        url = f"http://{SERVER_IP}:{SERVER_PORT}/{RESOURCE_NAME}/call/{EXPORTED_FUNCTION_NAME}"

        data = json.dumps([username, rank])
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")

@bot.command(brief="Remove an user specif rank .. !removerank for syntax")
async def removerank(ctx, username, *,rank ):

    if "Acl" in [role.name for role in ctx.author.roles]:
        # Your logic for the !removerank command
        resource_name = "awt-discordbot"
        exported_function_name = "removeUserRank"

        url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"
        data = json.dumps([username, rank])
        
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")
            

@bot.command(brief="For Developers Only .. Runs an LUA Code to the server")
async def runcode(ctx, *, code):
    if not ENABLE_RUNCODE:
        await ctx.send("The !runcode command is disabled.")
        return
    if "Runcode" in [role.name for role in ctx.author.roles]:
        # Your logic for the !runcode command
        resource_name = "runcode"
        exported_function_name = "httpRun"

        url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"

        data = json.dumps([code])
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")

@bot.command(brief="View MTA:SA Server Rules")
async def mtarules(ctx):
    # Your logic for the !mtarules command
    resource_name = "awt-main"
    exported_function_name = "getFromXML"

    url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"

    data = json.dumps(["rules"])
    auth = requests.auth.HTTPBasicAuth(your_username, your_password)

    response = requests.post(url, data=data, auth=auth)

    if response.status_code == 200:
        response_content = response.content.decode('utf-8')
        result = json.loads(response_content)

        flattened_result = [item for sublist in result for item in sublist]
        formatted_result = "\n".join(flattened_result)

        await ctx.send(f"MTA:SA Rules:\n{formatted_result}")
    else:
        await ctx.send("Request failed.")

@bot.command(brief="View Administrators Rules")
async def adminrules(ctx):
    # Your logic for the !mtarules command
    resource_name = "awt-main"
    exported_function_name = "getFromXML"

    url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"

    data = json.dumps(["admin"])
    auth = requests.auth.HTTPBasicAuth(your_username, your_password)

    response = requests.post(url, data=data, auth=auth)

    if response.status_code == 200:
        response_content = response.content.decode('utf-8')
        result = json.loads(response_content)

        flattened_result = [item for sublist in result for item in sublist]
        formatted_result = "\n".join(flattened_result)

        await ctx.send(f"Admin Rules:\n{formatted_result}")
    else:
        await ctx.send("Request failed.")
  
@bot.command()
async def mtainfo(ctx):
    # Your logic for the !mtarules command
    resource_name = "awt-main"
    exported_function_name = "getFromXML"

    url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"

    data = json.dumps(["info"])
    auth = requests.auth.HTTPBasicAuth(your_username, your_password)

    response = requests.post(url, data=data, auth=auth)

    if response.status_code == 200:
        response_content = response.content.decode('utf-8')
        result = json.loads(response_content)

        flattened_result = [item for sublist in result for item in sublist]
        formatted_result = "\n".join(flattened_result)

        await ctx.send(f"MTA:SA Info :\n{formatted_result}")
    else:
        await ctx.send("Request failed.")


@bot.command()
async def addmtarule(ctx, *,rule):

    if "Edit Rules" in [role.name for role in ctx.author.roles]:
        # Your logic for the !removerank command
        resource_name = "awt-main"
        exported_function_name = "UpdateXML"

        url = f"http://{SERVER_IP}:{HTTP_PORT}/{RESOURCE_NAME}/call/{EXPORTED_FUNCTION_NAME}"
        data = json.dumps(["rules","",rule])
        
        auth = requests.auth.HTTPBasicAuth(MTA_USERNAME, MTA_PASSWORD)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")

@bot.command()
async def removemtarule(ctx, *,rule):

    if "Edit Rules" in [role.name for role in ctx.author.roles]:
        # Your logic for the !removerank command
        resource_name = "awt-main"
        exported_function_name = "UpdateXML"

        url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"
        data = json.dumps(["rules",rule,""])
        
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")


@bot.command()
async def addadminrule(ctx, *,rule):

    if "Edit Rules" in [role.name for role in ctx.author.roles]:
        # Your logic for the !removerank command
        resource_name = "awt-main"
        exported_function_name = "UpdateXML"

        url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"
        data = json.dumps(["admin","",rule])
        
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")

@bot.command()
async def removeadminrule(ctx, *,rule):

    if "Edit Rules" in [role.name for role in ctx.author.roles]:
        # Your logic for the !removerank command
        resource_name = "awt-main"
        exported_function_name = "UpdateXML"

        url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"
        data = json.dumps(["admin",rule,""])
        
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")

@bot.command()
async def addinfo(ctx, *,info):

    if "Edit Rules" in [role.name for role in ctx.author.roles]:
        # Your logic for the !removerank command
        resource_name = "awt-main"
        exported_function_name = "UpdateXML"

        url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"
        data = json.dumps(["info","",info])
        
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")

@bot.command()
async def removeinfo(ctx, *,info):

    if "Edit Rules" in [role.name for role in ctx.author.roles]:
        # Your logic for the !removerank command
        resource_name = "awt-main"
        exported_function_name = "UpdateXML"

        url = f"http://{server_ip}:{server_port}/{resource_name}/call/{exported_function_name}"
        data = json.dumps(["info",info,""])
        
        auth = requests.auth.HTTPBasicAuth(your_username, your_password)

        response = requests.post(url, data=data, auth=auth)

        if response.status_code == 200:
            result = response.json()
            await ctx.send(f"Function result: {result}")
        else:
            await ctx.send("Request failed.")


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        usage = f"Usage: {ctx.prefix}{ctx.command.name} {ctx.command.signature}"
        await ctx.send(f"Missing required arguments.\n{usage}")
    else:
        raise error
        
 
@bot.event
async def on_message(message):
    await bot.process_commands(message)


print("Discord Connecting ...")
bot.run(DISCORD_TOKEN)