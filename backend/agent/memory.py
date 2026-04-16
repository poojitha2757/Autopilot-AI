class MemoryStore:

    def __init__(self):
        self.history = []

    def add(self, command, result):
        self.history.append({
            "command": command,
            "result": result
        })

    def get_all(self):
        return self.history