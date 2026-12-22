from openai import AsyncOpenAI
from core.history import History, getPrompt
from utils.pathUtils import get_path
import asyncio

class Llama:
    def __init__(self,name, port, history=True, debug=False):
        self.name = name
        self.port = port

        # historico de msg ta aquiC
        self.prompt = getPrompt(get_path("src", "core", "amadeus_protocol.md"))
        self.history = History(6, self.prompt, debug)
        
        self.client = AsyncOpenAI(
            base_url=f"http://127.0.0.1:{self.port}/v1",
            api_key="no-key-required",
        )
    
    # funcao que gera msg
    async def generate(self, msg: str):
        self.history.add_msg("user", msg)
        
        stream = await self.client.chat.completions.create(
            model="local-model",
            messages=self.history.history,
            stream=True,
        )

        print(f"{self.name}: ", end="")
        parts = []
        
        async for chunk in stream:
            content = chunk.choices[0].delta.content
            if content:
                parts.append(content)
                print(content, end="", flush=True)
        
        text_complete = "".join(parts)
        self.history.add_msg("assistant", text_complete)
        
        print()

    async def generate_complete(self, msg: str):
            self.history.add_msg("user", msg)

            response = await self.client.chat.completions.create(
                model="local-model",
                messages=self.history.history,
                stream=False,
                max_tokens=2000,
            )

            text_complete = response.choices[0].message.content
            self.history.add_msg("assistant", text_complete)
            return text_complete
        
