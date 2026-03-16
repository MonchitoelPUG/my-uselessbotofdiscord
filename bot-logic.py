import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True  # Necesario para detectar nuevos miembros

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.event
async def on_member_join(member):
    # Envía un mensaje privado al nuevo miembro
    await member.send(f'¡Bienvenido al servidor, {member.name}!')

bot.run("EL TOKEN SECRETO VA AQUÍ")
