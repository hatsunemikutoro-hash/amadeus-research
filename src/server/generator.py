from openai import AsyncOpenAI

from core.history import History, getPrompt
from memory.recall import ConversationMemory

from utils.pathUtils import get_path
import asyncio

class Llama:
    def __init__(self,name, port, history=True, debug=False):
        self.name = name
        self.port = port

        # memoria episodica
        self.chatMemory = ConversationMemory(debug=True)
        self.chatMemory.connect()
        
        self.retrieved_memories = self.chatMemory.memRecover(4)
        self.serialized_memories = self.serialize_memory(self.retrieved_memories)
        
        # historico de msg ta aqui
        self.prompt = getPrompt(get_path("src", "core", "amadeus_protocol.md"))
        self.history = History(6, self.prompt, debug=False)
        self.history.history.extend(self.serialized_memories)
        
        self.client = AsyncOpenAI(
            base_url=f"http://127.0.0.1:{self.port}/v1",
            api_key="no-key-required",
        )

    def serialize_memory(self, data: list) -> list:
        serialized_mem = []
        try:
            for m in data:
                if data[0] == "assistant":
                    serialized_mem.append({"role": "assistant", "content": m[1]})
                else:
                    serialized_mem.append({"role": "user", "content": m[1]})
            return serialized_mem
        except TypeError:
            print("Não há memoria para ser recuperada")
            return serialized_mem
        
    # funcao que gera msg
    async def generate(self, msg: str):
        self.history.add_msg("user", msg)
        self.chatMemory.memAdd("user", msg)
        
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
        self.chatMemory.memAdd("assistant", text_complete)
        
        print()

    async def generate_complete(self, msg: str):
            self.history.add_msg("user", msg)
            self.chatMemory.memAdd("user", msg)

            response = await self.client.chat.completions.create(
                model="local-model",
                messages=self.history.history,
                stream=False,
                max_tokens=2000,
            )

            text_complete = response.choices[0].message.content
            self.history.add_msg("assistant", text_complete)
            self.chatMemory.memAdd("assistant", text_complete)
            return text_complete
        
