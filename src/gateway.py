from server.server import ServerManager, wait_server
from server.generator import Llama
from utils.pathUtils import get_path

import os
from dotenv import load_dotenv
from pathlib import Path

import sys
import asyncio

import discord

load_dotenv(get_path(".env"))

TOKEN = os.getenv("DISCORD_TOKEN")
llama_path = os.getenv("LLAMA_PATH")
model_path = os.getenv("MODEL_PATH")

server = ServerManager(llama_path, model_path, debug=True)
server.start()
model = Llama("Kurisu", 8080, debug=False)


intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    await message.channel.send(await model.generate_complete(message.content))

ok = wait_server()
print("status:", ok)

if ok:
    print("AMADEUS READY!!")
    client.run(TOKEN)
    
