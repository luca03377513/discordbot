import discord
from discord.ext import commands
from discord.ui import Button, View
import asyncio

TOKEN = "MTQ4ODE5NjM3OTc5NTkxODkyOA.G0FBTx.5ZQv7t5YIRaibA6xYC_XQ-Yf14wX0Ru4qMW1zE"

# Enable all intents including message content
intents = discord.Intents.all()
bot = commands.Bot(command_prefix=".", intents=intents)

RAID_MESSAGE = """
--------------------------------
           SourceHub 
--------------------------------

--------  raid bot ﹒roblox beaming ﹒selling  ------------

-----   🤡 join to RAID any server! Without Admin perms, free to use    --------

✅ RAID ANY SERVER WITHOUT ADMIN 
✅ TOKEN LOGGING BEST METHODS !
✅ Available on all devices!

https://discord.gg/swbK8SUc

@everyone @here
"""

# External App Invite Link (User Install)
EXTERNAL_APP_INVITE = "https://discord.com/oauth2/authorize?client_id=1488196379795918928"
class ExternalAppButton(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(Button(
            label="Add SourceHub as External App", 
            style=discord.ButtonStyle.danger, 
            url=EXTERNAL_APP_INVITE
        ))

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ {bot.user} is online and ready to raid.")
    print(f"💀 Bot ID: {bot.user.id}")
    print("💀 /raid - Spams raid message 5 times")
    print("💀 /say - Send custom message (blocks invites)")
    print("💀 /help - Show commands")
    print("💀 .voidrift - Get external app invite in DMs")


async def start_hidden(interaction: discord.Interaction):
    await interaction.response.send_message("💀 Raid deployed.", ephemeral=True)


# ────────────────────────────────────────────────
# /raid → Sends SourceHub message 5 times
# ────────────────────────────────────────────────
@bot.tree.command(name="raid", description="💀 DEPLOY SourceHub RAID MESSAGE (5x spam)")
async def raid(interaction: discord.Interaction):
    await start_hidden(interaction)
    
    for i in range(5):
        await interaction.followup.send(RAID_MESSAGE)
        await asyncio.sleep(0.5)


# ────────────────────────────────────────────────
# /say → BLOCK invite links
# ────────────────────────────────────────────────
@bot.tree.command(name="say", description="Send a custom message (invite links are blocked)")
async def say(interaction: discord.Interaction, message: str):
    await start_hidden(interaction)

    if not message.strip():
        await interaction.followup.send("Message cannot be empty.")
        return

    # Block invite links
    if "discord.gg/" in message.lower() or "discord.com/invite" in message.lower():
        await interaction.followup.send("❌ Invite links are not allowed in this command.")
        return

    # Safety for mentions
    message = message.replace("@everyone", "@ everyone")
    message = message.replace("@here", "@ here")

    await interaction.followup.send(message)


# ────────────────────────────────────────────────
# /help → Show commands and how to get bot
# ────────────────────────────────────────────────
@bot.tree.command(name="help", description="💀 Show commands and how to add the bot")
async def help_cmd(interaction: discord.Interaction):
    embed = discord.Embed(
        title="💀 **SourceHub - EXTERNAL RAID APP** 💀",
        description="**Raid ANY server without adding a bot!**",
        color=0xff0000
    )
    embed.add_field(
        name=" COMMANDS ",
        value="• `/raid` - Spam SoureHub message 5x\n• `/say [message]` - Send custom message (blocks invites)\n• `/help` - Show this menu\n• `.SourceHub` - Get external app invite in DMs",
        inline=False
    )
    embed.add_field(
        name="📝 HOW TO GET EXTERNAL APP:",
        value="**Type `.SourceHub` in any channel** — I'll DM you the invite link!\n\n**Once added, `/raid` and `/say` work in EVERY server you're in!**",
        inline=False
    )
    embed.set_footer(text="SourceHub - Created by lucazzz0967 | External App Mode")
    
    await interaction.response.send_message(embed=embed, ephemeral=False)


# ────────────────────────────────────────────────
# .SourceHub → DM the external app invite
# ────────────────────────────────────────────────
@bot.command(name="SourceHub")
async def voidrift(ctx):
    """DM the external app invite link"""
    
    # Delete the command message
    try:
        await ctx.message.delete()
        print(f"Deleted command message from {ctx.author}")
    except Exception as e:
        print(f"Failed to delete message: {e}")
    
    embed = discord.Embed(
        title=" **SourceHub - EXTERNAL RAID APP** ",
        description="**Add me as an External App and raid ANY server!**",
        color=0xff0000
    )
    embed.add_field(
        name="📝 HOW TO ADD:",
        value="1. Click the button below\n2. Discord will ask you to pick a server — **pick ANY server** (it's just for installation)\n3. After adding, `/raid` and `/say` work in **EVERY** server you're in!\n4. No bot needed in each server 🔥",
        inline=False
    )
    embed.add_field(
        name=" FEATURES:",
        value="• RAID ANY SERVER WITHOUT ADMIN PERMS\n• Stealth mode - ephemeral responses\n• Invite link blocking\n• 5x spam waves\n• Works everywhere once added",
        inline=False
    )
    embed.set_footer(text="SourceHub - Created by lucazzz0967 | External App Mode")
    
    # Try to send DM
    try:
        view = ExternalAppButton()
        await ctx.author.send(embed=embed, view=view)
        print(f"✅ DM sent to {ctx.author}")
        
        # Send confirmation in channel
        await ctx.send("💀 **Please check your dms to install the bot** The external app invite has been sent to your dms to install the bot.", delete_after=5)
        
    except discord.Forbidden:
        print(f"❌ Cannot DM {ctx.author} — DMs disabled")
        await ctx.send("❌ **The bot is unable to dm you.** Please enable your dms in privacy settings and try again.", delete_after=10)
        
    except Exception as e:
        print(f"❌ DM error: {e}")
        await ctx.send(f"❌ Something went wrong. Error: {e}", delete_after=10)


bot.run(TOKEN)
