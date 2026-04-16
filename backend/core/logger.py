import datetime

class ExecutionLogger:
    def __init__(self):
        self.logs = []

    def log(self, step, message, status="SUCCESS"):
        self.logs.append({
            "step": step,
            "message": message,
            "status": status,
            "timestamp": datetime.datetime.utcnow().isoformat()
        })

    def get_logs(self):
        return self.logs