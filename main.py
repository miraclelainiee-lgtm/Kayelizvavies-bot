import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} 💖")

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.channels, name="welcome")
    if channel:
        embed = discord.Embed(
            title="Uy, Pasok na! 💖",
            description=f"Welcome to **KAYELIZ'S** community, {member.mention}! 💖✨\nSuper happy kami na nandito ka na! Pero bago ka makapag-explore, kailangan mo muna mag-verify!\n\n**📌 1. MAG-VERIFY KA MUNA!**\nPunta ka sa **#verify** at pindutin mo yung verify button doon. Super dali lang nun, isang pindot lang! Para siguraduhin na totoong tao ka at safe yung server natin.\n\n**📌 2. NO ACCESS PAG HINDI VERIFIED!**\nHangga't hindi ka pa verified, hindi mo pa makikita yung ibang channels at hindi ka pa makakapag-chat. Naka-lock muna lahat sayo! Once na nag-verify ka na, automatic na mag-o-open lahat!\n\n**📌 3. BASAHIN MO YUNG RULES!**\nBasahin mo muna yung **#rules** ha. Bawal ang toxic, bawal ang bastos, bawal ang away, bawal ang spam. Dito sa **KAYELIZ'S**, respect lang tayo palagi!\n\nKapag verified ka na, welcome ka na talaga sa family! Enjoy ka dito, bestie! 💖 Christmas na bes ano regalo nyo sakin",
            color=0xFF69B4
        )
        embed.set_image(url="attachment://received_1676142414156679.jpeg")
        embed.set_footer(text="Welcome ulit sa KAYELIZ'S! 💖")
        file = discord.File("received_1676142414156679.jpeg", filename="received_1676142414156679.jpeg")
        await channel.send(embed=embed, file=file)

bot.run(os.getenv("DISCORD_TOKEN"))
