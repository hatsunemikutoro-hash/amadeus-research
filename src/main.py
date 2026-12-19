from server.server import ServerManager, wait_server
from server.generator import Model

import sys
import asyncio

llama_path = "/home/okabe/Documentos/projects/llama.cpp/build/bin/llama-server"
model_path = "/mnt/d-mail/modelos/Huihui-Qwen3.5-9B-abliterated.Q4_K_M.gguf"

server = ServerManager(llama_path, model_path, debug=False)
server.start()
model = Model("Kurisu", 8080, debug=False)



async def main():
    while True:
        if wait_server():
            print("Press CTRL-D for enter: ")
            
            try:
                msg_input = sys.stdin.read()
            except KeyboardInterrupt:
                print("Bye bye from amadeus system!")
                break

            if not msg_input.strip():
                continue

            print()
            await model.generate(msg_input)

asyncio.run(main())
