import re

class IntentParser:

    def parse(self, command: str):
        command = command.lower()

        tasks = []

        if re.search(r"csv|analyze|data", command):
            tasks.append("analyze_csv")

        if "summarize" in command or "summary" in command:
            tasks.append("summarize")

        if "email" in command or "send" in command:
            tasks.append("send_email")

        if "schedule" in command or "tomorrow" in command:
            tasks.append("schedule_task")

        return tasks