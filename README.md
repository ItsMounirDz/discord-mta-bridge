# discord-mta-bridge

Discord bots that connect to and monitor an MTA:SA (Multi Theft Auto: San Andreas) server.

**Context:** Built for Arab West Community, an MTA:SA server I owned and developed from scratch (2023). Server-side Lua resources and the Discord integration are both included. The server is no longer live.****

Screenshots from the live period are unavailable; the server is decommissioned

## Contents

- `bot.py` — status bot that periodically edits a Discord message with server online/offline state and player count.
- `assistantBot.py` — commands bot for managing ACL ranks, rules/info entries, and optionally running Lua code.
- `mta-resource/discordbot/` — MTA:SA resource exposing HTTP-callable functions (`getPlayersNumber`, `getFromXML`, `UpdateXML`, `giveUserRank`, `removeUserRank`).
- `.env.example` — example configuration.

## Requirements

- Python 3.9+
- An MTA:SA server with the HTTP interface enabled
- Two Discord bot applications (one for the status bot, one for the commands bot)

## Setup

### 1. Python environment

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in the values. Both scripts load `.env` automatically via `python-dotenv`.

### 2. MTA:SA server

1. In `mtaserver.conf`, enable the HTTP server and note both ports:

   ```xml
   <serverport>22003</serverport>
   <httpserver>1</httpserver>
   <httpport>22005</httpport>
   ```

   `MTA_SERVER_PORT` is the game port used for the `mtasa://` link and TCP online check. `MTA_HTTP_PORT` is the HTTP port used for exported-function calls. They are separate ports unless you explicitly set them to the same value.

2. Copy `mta-resource/discordbot` into your server's `resources` directory and start it:

   ```text
   start discordbot
   ```

   The resource creates `rules.xml`, `info.xml`, and `adminrules.xml` next to `server.lua` at runtime (these are ignored by git).

3. Create a dedicated MTA account for the bots and grant it access to the resource's HTTP interface through the ACL (the resource's `.http` right, e.g. `resource.discordbot.http`), plus any rights needed by the externally called resources for the commands bot. Use a non-admin account with only the required access whenever possible.

4. Put those credentials in `MTA_HTTP_USER` / `MTA_HTTP_PASS`. The HTTP interface uses Basic authentication; keep the HTTP port on localhost or a private network and do not expose it publicly without TLS.

### 3. Discord bots

Create two separate bot applications in the Discord Developer Portal and use a different token for each:

- `DISCORD_TOKEN_STATUS` for `bot.py`
- `DISCORD_TOKEN_COMMANDS` for `assistantBot.py`

For the status bot:

- Invite it to your server with permission to view the status channel, read message history, and send/edit messages.
- Send a message as the status bot in the status channel, then copy the channel ID and message ID (enable Developer Mode in Discord to copy IDs).
- Set `STATUS_CHANNEL_ID`, `STATUS_MESSAGE_ID`, and `MTA_EXPORTED_FUNCTION_NAME=getPlayersNumber`. `MTA_RESOURCE_NAME` defaults to `discordbot` and is shared by both bots.

For the commands bot:

- Enable **Message Content Intent** in the bot settings in the Discord Developer Portal.
- The bot checks the author's role **names** configured via environment variables:
  - `ACL_ROLE_NAME` (default `Acl`) — `!giverank`, `!removerank`
  - `EDIT_RULES_ROLE_NAME` (default `Edit Rules`) — `!addmtarule`, `!removemtarule`, `!addadminrule`, `!removeadminrule`, `!addinfo`, `!removeinfo`
  - `RUNCODE_ROLE_NAME` (default `Runcode`) — `!runcode` (only when `ENABLE_RUNCODE=true`)
- The commands bot uses `MTA_RESOURCE_NAME` (default `discordbot`, the bundled resource) for rank and rules/info calls, and `MTA_RUNCODE_RESOURCE` (default `runcode`, external resource) for `!runcode`.

### 4. Run

Run each bot in its own process:

```bash
python bot.py
python assistantBot.py
```

## Environment variables

| Variable | Used by | Description |
| --- | --- | --- |
| `MTA_SERVER_IP` | both | MTA server IP/hostname |
| `MTA_SERVER_PORT` | both | MTA game port (default `22003`) |
| `MTA_HTTP_PORT` | both | MTA HTTP interface port (default `22005`) |
| `MTA_HTTP_USER` | both | MTA HTTP Basic Auth account |
| `MTA_HTTP_PASS` | both | MTA HTTP Basic Auth password |
| `MTA_RESOURCE_NAME` | both | Resource name for exported-function calls (default `discordbot`) |
| `MTA_EXPORTED_FUNCTION_NAME` | `bot.py` | Exported function for player counts (default `getPlayersNumber`) |
| `MTA_RUNCODE_RESOURCE` | `assistantBot.py` | External resource used by `!runcode` (default `runcode`) |
| `DISCORD_TOKEN_STATUS` | `bot.py` | Discord token for the status bot |
| `STATUS_CHANNEL_ID` | `bot.py` | Channel containing the status message |
| `STATUS_MESSAGE_ID` | `bot.py` | Message edited by the status bot |
| `DISCORD_TOKEN_COMMANDS` | `assistantBot.py` | Discord token for the commands bot |
| `ACL_ROLE_NAME` | `assistantBot.py` | Role name allowed to use rank commands (default `Acl`) |
| `EDIT_RULES_ROLE_NAME` | `assistantBot.py` | Role name allowed to edit rules/info (default `Edit Rules`) |
| `RUNCODE_ROLE_NAME` | `assistantBot.py` | Role name allowed to use `!runcode` (default `Runcode`) |
| `ENABLE_RUNCODE` | `assistantBot.py` | Set to `true` to enable `!runcode` (default `false`) |

## Commands

| Command | Required role | Description |
| --- | --- | --- |
| `!giverank <username> <rank>` | `ACL_ROLE_NAME` | Add a user to an ACL group |
| `!removerank <username> <rank>` | `ACL_ROLE_NAME` | Remove a user from an ACL group |
| `!runcode <lua>` | `RUNCODE_ROLE_NAME` | Run Lua on the server (disabled unless `ENABLE_RUNCODE=true`) |
| `!mtarules` | — | Show server rules |
| `!adminrules` | — | Show admin rules |
| `!mtainfo` | — | Show server info |
| `!addmtarule <rule>` / `!removemtarule <rule>` | `EDIT_RULES_ROLE_NAME` | Add/remove a server rule |
| `!addadminrule <rule>` / `!removeadminrule <rule>` | `EDIT_RULES_ROLE_NAME` | Add/remove an admin rule |
| `!addinfo <info>` / `!removeinfo <info>` | `EDIT_RULES_ROLE_NAME` | Add/remove a server info entry |



## Scope / limitations: Written for one server's resources; adapting it means changing the resource/export names in .env. The bundled discordbot resource is included for reference and expects the MTA HTTP interface. Not a general-purpose framework. Multi-server support and a proper permission system (beyond Discord role names) are out of scope.


## Security notes

- `!runcode` executes arbitrary Lua on the server. It is disabled by default; only enable it when you trust everyone with the `Runcode` role.
- Role-name permission checks are case-sensitive. Update `ACL_ROLE_NAME`, `EDIT_RULES_ROLE_NAME`, or `RUNCODE_ROLE_NAME` in `.env` if your Discord role names differ from the defaults.
- The MTA HTTP interface uses plain HTTP with Basic Auth. Restrict access to the port and prefer a private network or TLS reverse proxy if traffic crosses untrusted networks.
- Never commit `.env`; it is ignored by `.gitignore`.


