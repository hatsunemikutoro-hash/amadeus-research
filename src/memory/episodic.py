import sqlite3

class EpisodicMem:
    def __init__(self, debug=False):
        self.debug = debug
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = sqlite3.connect("last_messages.db")
            if debug:
                print("Episodic memory connected succesfully!")

            self.cursor = self.connection.cursor()

            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS history (
                    msg_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    msg TEXT NOT NULL,
                    data TEXT NOT NULL
                )
            """)

            self.cursor.fetchone()
            
        except sqlite3.Error as error:
            print("Episodic memory error:", error)
