import sqlite3
import os
import datetime

class EpisodicMem:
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
        self.cursor.execute("SELECT COUNT(*) FROM History")
        size = self.cursor.fetchone()[0]
        return size
    
    def memAdd(self, name, msg):
        if self.cursor is not None:
            self.cursor.execute(
                "INSERT INTO history (name,msg, data) VALUES (?, ?, ?)",
                (name, msg, datetime.datetime.now().isoformat())
            )

            self.connection.commit()
            
            if self.debug:
                print(self.cursor.fetchone())
                print(f"Adicionado com sucesso: {name} {msg} {datetime.datetime.now().isoformat()}")
            
    def memRecover(self, qtd):
        print(self.getMemSize())
        if self.getMemSize() >= qtd:
            self.cursor.execute("""
                SELECT name, msg, data FROM (SELECT * FROM history
                ORDER BY msg_id DESC
                LIMIT ?
                )
                ORDER BY msg_id ASC
            """, (qtd,))

            return self.cursor.fetchall()
        else:
            print("Erro. Não há a quantidade de elementos especificada.")
        
mem=EpisodicMem(debug=True)
mem.connect()
mem.memAdd("Kurisu", "Olá eu gosto de doctor Pepper")
print(memRecover(1))
