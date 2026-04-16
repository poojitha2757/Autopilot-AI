from langchain_openai import ChatOpenAI
import json
import os

class AIAgent:

    def __init__(self):
        self.llm = ChatOpenAI(
            temperature=0,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

    def get_plan(self, command):

        prompt = f"""
        You are an AI workflow planner.

        Available tools:
        - analyze_csv
        - summarize
        - send_email
        - schedule_task

        Convert the user request into ordered steps.

        Input: {command}

        Output ONLY in JSON format like:
        {{
          "tasks": ["task1", "task2"]
        }}
        """

        response = self.llm.invoke(prompt)

        try:
            content = response.content
            parsed = json.loads(content)
            return parsed["tasks"]
        except:
            return ["summarize"]