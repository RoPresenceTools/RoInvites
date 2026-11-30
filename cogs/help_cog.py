import discord
from discord import app_commands
from discord.ext import commands

help_message = """
**Welcome to RoInvites!**
I send invites to other server members when you join a game on Roblox, and track your playtime across Roblox games.
To add yourself to the bot, run `/user config` > Add Account, type your username, and verify if needed.
To add yourself to the current server, run `/server link`.
To remove yourself from the current server, run `/server unlink`.
To update your user info if you change your username/display name, run `/user config` > Refresh User Info.

**For server admins:**
Make sure your server members are aware of the [Privacy Policy](See https://github.com/RoPresenceTools/RoInvites/blob/main/PRIVACY.md).
Run `/server config` > Invite Channel to set the channel where invites are sent.
Run `/server config` > Announcement Channel to set the channel where announcements are sent.
To remove a Custom Title, run `/custom_title remove`.
To add or remove a blacklisted place ID, run `/blacklist [add | remove]`.
To save/delete snapshots, run `/snapshot [save | remove]`.

See https://github.com/RoPresenceTools/RoInvites/blob/main/GUIDE.md for a complete guide for using the bot.
"""

class HelpCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="help", description="Gives some basic info on how to use the bot")
    async def help(
        self,
        interaction: discord.Interaction
    ):
        embed = discord.Embed(
            title="Help",
            description=help_message,
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)

async def setup(bot: commands.Bot):
    await bot.add_cog(HelpCog(bot))
