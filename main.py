import discord
from discord.ext import commands
import os
import random

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Naka-online na si {bot.user}!")
    await bot.change_presence(activity=discord.Game(name="!help | Kayelizvavies"))

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="welcome")
    if channel:
        await channel.send(f"Welcome sa bahay ni Kayeliz, {member.mention}! 💖")

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}! Kamusta ka? 💖")

@bot.command()
async def hug(ctx, member: discord.Member = None):
    if member is None:
        await ctx.send("Sino huhug-in ko? Mention mo siya! Ex: `!hug @name`")
    else:
        await ctx.send(f"{ctx.author.mention} niyakap si {member.mention} ng mahigpit! 🤗💖")

@bot.command()
async def ship(ctx, member1: discord.Member = None, member2: discord.Member = None):
    if member1 is None or member2 is None:
        await ctx.send("Gamitin mo ganito: `!ship @person1 @person2`")
    else:
        percent = random.randint(1, 100)
        await ctx.send(f"💘 {member1.mention} + {member2.mention} = **{percent}%** match! {'PERFECT MATCH! 💖' if percent > 80 else 'May pag-asa pa! 🥺'}")

bot.run(os.getenv("DISCORD_TOKEN"))
