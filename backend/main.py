from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from auth import router as auth_router
import shutil
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# -------------------------------
# CREATE APP FIRST (IMPORTANT)
# -------------------------------
app = FastAPI(title="AutoPilot AI Agent")
app.include_router(auth_router)

# -------------------------------
# CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# IMPORT AFTER APP (SAFE)
# -------------------------------
from agent.intent_parser import IntentParser
from agent.planner import TaskPlanner
from agent.executor import WorkflowExecutor
from agent.memory import MemoryStore
from agent.ai_agent import AIAgent

from tools.csv_tool import CSVAnalyzerTool
from tools.summarizer_tool import SummarizerTool
from tools.email_tool import EmailTool
from tools.scheduler_tool import SchedulerTool

# -------------------------------
# INITIALIZE COMPONENTS
# -------------------------------
intent_parser = IntentParser()
planner = TaskPlanner()
memory = MemoryStore()
ai_agent = AIAgent()

tools_registry = {
    "analyze_csv": CSVAnalyzerTool(),
    "summarize": SummarizerTool(),
    "send_email": EmailTool(),
    "schedule_task": SchedulerTool()
}

executor = WorkflowExecutor(tools_registry)

# -------------------------------
# MAIN API
# -------------------------------
@app.post("/run-agent")
async def run_agent(
    command: str = Form(...),
    file: UploadFile = File(None)
):

    os.makedirs("data", exist_ok=True)

    file_path = "data/temp.csv"

    if file:
        file_path = f"data/{file.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

    input_data = {
        "file_path": file_path,
        "command": command
    }

    try:
        plan = ai_agent.get_plan(command)
    except:
        tasks = intent_parser.parse(command)
        plan = planner.create_plan(tasks)

    result, logs = executor.execute(plan, input_data)

    memory.add(command, result)

    return {
        "tasks": plan,
        "plan": plan,
        "result": result,
        "logs": logs
    }