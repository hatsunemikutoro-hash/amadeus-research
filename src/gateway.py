from server.server import ServerManager, wait_server
from server.generator import Model

import os
from dotenv import load_dotenv
from pathlib import Path

import sys
import asyncio

import discord

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

TOKEN = os.getenv("DISCORD_TOKEN")
llama_path = "/home/okabe/Documentos/projects/llama.cpp/build/bin/llama-server"
model_path = "/mnt/d-mail/modelos/Huihui-Qwen3.5-9B-abliterated.Q4_K_M.gguf"

server = ServerManager(llama_path, model_path, debug=True)
server.start()
model = Model("Kurisu", 8080, debug=False)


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
    
