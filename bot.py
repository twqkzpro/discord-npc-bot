
import discord
from discord.ext import commands
from dotenv import load_dotenv
import random
import os

load_dotenv()

GREEN = 0x22C55E

class NPC(commands.Bot):
    async def setup_hook(self):
        await self.tree.sync()

bot = NPC(
    command_prefix="!",
    intents=discord.Intents.default(),
    help_command=None
)

async def respond(interaction, title, description):
    embed = discord.Embed(
        title=title,
        description=description,
        color=GREEN
    )
    embed.set_footer(text="NPC | Player Interaction")
    await interaction.response.send_message(
        embed=embed,
        ephemeral=True
    )

@bot.event
async def on_ready():
    await bot.change_presence(
        activity=discord.Game(
            name="Waiting for player interaction | /help"
        )
    )
    print(f"Logged in as {bot.user}")
    print("NPC is online!")

@bot.tree.command(name="dialogue", description="Talk to an NPC")
async def dialogue(interaction: discord.Interaction):
    lines = [
        "Greetings, traveler!",
        "I have been standing here since 2007.",
        "The kingdom needs you. My lunch break starts now.",
        "You look familiar. Have you completed the tutorial?",
        "I only have five dialogue options.",
        "Come back when your Wi-Fi improves.",
        "The prophecy mentioned someone with better equipment.",
        "Please stop skipping my dialogue."
    ]
    await respond(
        interaction, "NPC Dialogue", random.choice(lines)
    )

@bot.tree.command(name="quest", description="Receive a random quest")
async def quest(interaction: discord.Interaction):
    quests = [
        "Find the missing Wi-Fi router.",
        "Deliver a potato to the king.",
        "Teach a chicken how to code.",
        "Recover the legendary TV remote.",
        "Collect seven enchanted socks.",
        "Convince a duck to pay its taxes.",
        "Find the developer who forgot my dialogue."
    ]

    reward = random.randint(50, 1000)

    await respond(
        interaction,
        "Quest Unlocked!",
        f"{random.choice(quests)}\n\n"
        f"**Reward:** {reward} fictional XP"
    )

@bot.tree.command(name="trade", description="Meet a suspicious merchant")
async def trade(interaction: discord.Interaction):
    items = [
        "Legendary Spoon",
        "Invisible Hat",
        "Expired Potion",
        "Enchanted Potato",
        "Wireless Rock",
        "Premium Dirt",
        "Gaming Sock"
    ]

    price = random.randint(10, 999)

    await respond(
        interaction,
        "Merchant Encounter",
        f"Greetings, traveler!\n\n"
        f"**Item:** {random.choice(items)}\n"
        f"**Price:** {price} fictional gold\n\n"
        "No refunds."
    )

@bot.tree.command(name="encounter", description="Generate a random encounter")
async def encounter(interaction: discord.Interaction):
    encounters = [
        "A duck challenges you to a staring contest.",
        "A wizard asks for your Wi-Fi password. You refuse.",
        "A merchant tries to sell you an empty box.",
        "A confused knight asks for directions.",
        "A chicken blocks the road.",
        "A mysterious frog offers you a side quest.",
        "You discover a village entirely populated by cats."
    ]

    await respond(
        interaction,
        "Random Encounter",
        random.choice(encounters)
    )

@bot.tree.command(name="npc", description="Generate a fictional NPC")
async def npc(interaction: discord.Interaction):
    names = [
        "Greg", "Bob", "Sir Potato",
        "Gerald", "Barry", "Dave", "Lord Pickle"
    ]

    jobs = [
        "Merchant", "Wizard", "Farmer",
        "Village Guard", "Professional Yapper",
        "Unemployed Adventurer"
    ]

    traits = [
        "Always confused",
        "Talks about potatoes",
        "Forgot the main quest",
        "Extremely dramatic",
        "Constantly buffering",
        "Only speaks in riddles"
    ]

    await respond(
        interaction,
        "NPC Generated",
        f"**Name:** {random.choice(names)}\n"
        f"**Occupation:** {random.choice(jobs)}\n"
        f"**Personality:** {random.choice(traits)}"
    )

@bot.tree.command(name="glitch", description="Simulate an NPC dialogue glitch")
async def glitch(interaction: discord.Interaction):
    glitches = [
        "Greetings... greetings... greetings...",
        "Quest not found. Potato found.",
        "Loading personality... 99%...",
        "ERROR: Dialogue.exe forgot its lines.",
        "Walking animation unavailable.",
        "NPC has encountered an unexpected sandwich.",
        "Hello traveler. Hello traveler. Hello traveler."
    ]

    await respond(
        interaction,
        "NPC Glitch",
        random.choice(glitches)
    )

@bot.tree.command(name="respawn", description="Generate a fictional respawn message")
async def respawn(interaction: discord.Interaction):
    messages = [
        "Welcome back. Your inventory is full of bread.",
        "Respawn successful. Tutorial restarted.",
        "You spawned inside the village bakery.",
        "Checkpoint loaded. Your hat is missing.",
        "Welcome back, player. Please update your game.",
        "You have respawned with one suspicious potato."
    ]

    await respond(
        interaction,
        "Player Respawned",
        random.choice(messages)
    )

@bot.tree.command(name="loot", description="Generate fictional loot")
async def loot(interaction: discord.Interaction):
    items = [
        "Wooden Spoon",
        "Golden Potato",
        "Enchanted Keyboard",
        "Mystery Box",
        "Diamond Sock",
        "Legendary Bread",
        "Ancient Gaming Mouse"
    ]

    rarity = random.choice([
        "Common", "Uncommon", "Rare",
        "Epic", "Legendary", "Mythic"
    ])

    await respond(
        interaction,
        "Loot Discovered",
        f"**Item:** {random.choice(items)}\n"
        f"**Rarity:** {rarity}"
    )

@bot.tree.command(name="lore", description="Generate ridiculous character lore")
async def lore(interaction: discord.Interaction):
    stories = [
        "Once a legendary wizard, now a full-time potato merchant.",
        "Born in the Kingdom of Lag, destined to fix the router.",
        "Spent 300 years searching for the legendary sandwich.",
        "Accidentally became king after winning a coin flip.",
        "A mysterious traveler who never finished the tutorial.",
        "Former village guard, now a professional duck trainer."
    ]

    await respond(
        interaction,
        "Character Lore",
        random.choice(stories)
    )

@bot.tree.command(name="level", description="Generate a fictional player level")
async def level(interaction: discord.Interaction):
    number = random.randint(1, 100)

    if number >= 90:
        rank = "Legendary NPC"
    elif number >= 60:
        rank = "Experienced Adventurer"
    elif number >= 30:
        rank = "Village Merchant"
    else:
        rank = "Tutorial Character"

    await respond(
        interaction,
        "Player Statistics",
        f"**Level:** {number}\n"
        f"**Rank:** {rank}\n\n"
        "Random fictional rating."
    )

@bot.tree.command(name="ping", description="Check NPC latency")
async def ping(interaction: discord.Interaction):
    await respond(
        interaction,
        "Connection Status",
        f"**Latency:** {round(bot.latency * 1000)} ms"
    )

@bot.tree.command(name="help", description="View NPC commands")
async def help_command(interaction: discord.Interaction):
    await respond(
        interaction,
        "NPC Command Center",
        "**Interactions**\n"
        "`/dialogue` - Talk to an NPC\n"
        "`/npc` - Generate a character\n"
        "`/glitch` - Funny dialogue glitches\n"
        "`/lore` - Character backstory\n\n"
        "**Adventure**\n"
        "`/quest` - Random quest\n"
        "`/trade` - Merchant offer\n"
        "`/encounter` - Random encounter\n"
        "`/loot` - Fictional item\n"
        "`/respawn` - Respawn message\n"
        "`/level` - Random player level\n\n"
        "**System**\n"
        "`/ping` - Latency\n"
        "`/help` - Command menu"
    )

token = os.getenv("DISCORD_TOKEN")

if not token:
    print("ERROR: Missing DISCORD_TOKEN")
else:
    bot.run(token)
