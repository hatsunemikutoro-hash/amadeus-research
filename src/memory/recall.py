import sqlite3
import os
from datetime import datetime, timezone

class ConversationMemory:
    def __init__(self, debug=False):
        self.debug = debug
        self.connection = None
        self.cursor = None
        

    def connect(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        DB_PATH = os.path.join(BASE_DIR, "last_messages.db")
        
        try:
            self.connection = sqlite3.connect(DB_PATH)
            if self.debug:
                print("Episodic memory connected succesfully!")
                print("Working directory:", os.getcwd())
                print("Database path:", os.path.abspath("last_messages.db"))

            self.cursor = self.connection.cursor()

            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS history (
                    msg_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    msg TEXT NOT NULL,
                    data TEXT NOT NULL
                )
            """)

            if self.debug:
                print(self.cursor.execute(
                    "SELECT name FROM sqlite_master WHERE type='table'"
                ).fetchall())
                print("Table is ready!")
            
        except sqlite3.Error as error:
            print("Episodic memory error:", error)

    def closeCon(self):
        try:
            self.cursor.close()
            self.connection.close()
            
            if self.debug:
                print("Conexoes fechadas com sucesso")
        except Exception as e:
            print(f"Um erro ocorreu {e}")

    def getMemSize(self):
        self.cursor.execute("SELECT msg_id FROM History")
        size = self.cursor.fetchall()
        return len(size)
    
    def memAdd(self, name: str, msg: str):
        if self.cursor is not None:
            self.cursor.execute(
                "INSERT INTO history (name,msg, data) VALUES (?, ?, ?)",
                (name, msg, datetime.now().astimezone().strftime("%d/%m/%Y %H:%M:%S"))
            )

            self.connection.commit()
            
            if self.debug:
                print(f"Adicionado com sucesso: {name} {msg} {datetime.now().astimezone().strftime("%d/%m/%Y %H:%M:%S")}")

    # devolve uma lista [0] = nome [1] = msg [2] = data        
    def memRecover(self, qtd: int):
        if self.getMemSize() >= qtd:
            if self.debug:
                print("Na memoria há a qtd, puxando ela agora")
            self.cursor.execute("""
                SELECT name, msg, data FROM (SELECT * FROM history
                ORDER BY msg_id DESC
                LIMIT ?
                )
                ORDER BY msg_id ASC
            """, (qtd,))

            return self.cursor.fetchall()
        elif self.getMemSize() > 1:
            tamanho = self.getMemSize()

            if tamanho % 2 != 0:
                tamanho -= 1
            
            if self.debug:
                print(f"Não foi possivel pegar o valor desejado pegando o valor que tem {tamanho}")
                
            self.cursor.execute("""
                            SELECT name, msg, data FROM (SELECT * FROM history
                            ORDER BY msg_id DESC
                            LIMIT ?
                            )
                            ORDER BY msg_id ASC
                        """, (tamanho,))
            
            return self.cursor.fetchall()
        else:
            print("Não há elementos na memoria.")
        
# mem=EpisodicMem(debug=True)
# mem.connect()
# mem.memAdd("user", "Como foi seu dia hoje?")
# mem.memAdd("assistant", "Relativamente tranquilo. Embora eu esteja cercada de código duvidoso.")
# mem.memAdd("user", "Estou trabalhando no sistema de memória.")
# mem.memAdd("assistant", "Interessante. Espero que você esteja testando cada componente isoladamente.")
# mem.memAdd("user", "Estou tentando recuperar várias mensagens do SQLite.")
