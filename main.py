import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Naka-online na si {bot.user}!")
    await bot.change_presence(activity=discord.Game(name="sa bahay ni pretty 💖"))

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="general")
    if channel:
        await channel.send(f"Welcome sa bahay ni pretty, {member.mention}! Mag enjoy kayo sa kagandahan ng aking bahay! 💖✨")

bot.run(os.environ['TOKEN'])
