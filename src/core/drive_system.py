import threading
import time

class DriveSystem:
    def __init__(self, debug=False):
        self.debug = debug
        self.running = False
        self.thread = None

        self.needs = {
            "social": {
                "value": 0,
                "weight": 0.4
            },
            "curiosity": {
                "value": 0,
                "weight": 0.3
            },
            "stimulation": {
                "value": 0,
                "weight": 0.5
            },
            "rest": {
                "value": 0,
                "weight": 0.2
            },
            "autonomy": {
                "value": 0,
                "weight": 0.2
            }
        }

    def updateNeed(self, name: str, val: float):
        if name in self.needs:
            self.needs[name]["value"] = min(
                1.0,
                self.needs[name]["value"] + val
            )

    def getNeed(self, name: str):
        if name in self.needs:
            return self.needs[name]

    def getWeightNeed(self, name: str):
        if name in self.needs:
            need = self.needs[name]
            return need["value"] * need["weight"]
    
    def getStatus(self):
        return self.needs
    
    def start(self):
        self.running = True
        self.thread = threading.Thread(
            target=self._run,
            daemon=True
        )
        self.thread.start()

    def _run(self):
        while self.running:
            try:
                if self.debug:
                    print("debug: ", self.needs)
                    print()
                
                self.updateNeed("social", 0.02)
                self.updateNeed("curiosity", 0.015)
                self.updateNeed("stimulation", 0.03)
                self.updateNeed("rest", 0.04)
                self.updateNeed("autonomy", 0.01)
                time.sleep(30)
            except Exception as e:
                import traceback
                traceback.print_exc()

    def stop(self):
        self.running = False

        if self.thread and self.thread.is_alive():
            self.thread.join()
    
drive = DriveSystem(debug=True)

try:
    drive.start()
    print(drive.getStatus())
except KeyboardInterrupt:
    drive.stop()
