from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List

from env import OpenEnv, Action
from tasks import easy as easy_task, medium as medium_task, hard as hard_task
from graders import easy_grader, medium_grader, hard_grader
from baseline import run_agent

app = FastAPI(
    title="Smart Email + Task Assistant OpenEnv API",
    description="Endpoints to interact with the environment, run tasks, and evaluate AI agents.",
    version="1.0.0"
)

TASKS = {
    "easy": easy_task.get_task,
    "medium": medium_task.get_task,
    "hard": hard_task.get_task
}

GRADERS = {
    "easy": easy_grader.grade,
    "medium": medium_grader.grade,
    "hard": hard_grader.grade
}

@app.get("/")
def home():
    return {"message": "Welcome to the Smart Email OpenEnv API", "docs": "/docs"}

@app.get("/tasks")
def list_tasks() -> Dict[str, list]:
    """Returns all available task names."""
    return {"available_tasks": list(TASKS.keys())}

class GradeRequest(BaseModel):
    task_name: str
    actions: List[Action]

@app.post("/grader")
def grade_task(req: GradeRequest) -> Dict[str, Any]:
    """
    Submits a sequence of actions for a task and returns the grader's reward.
    """
    if req.task_name not in TASKS:
        raise HTTPException(status_code=404, detail="Task not found")
        
    initial_obs = TASKS[req.task_name]()
    env = OpenEnv()
    env.reset(initial_obs)
    
    # Replay actions
    for action in req.actions:
        env.step(action)
        
    final_obs = env.state()
    reward = GRADERS[req.task_name](initial_obs, final_obs, env.history)
    
    return {"score": reward.score, "feedback": reward.feedback}

@app.post("/baseline")
def run_baseline_evaluate(task_name: str) -> Dict[str, Any]:
    """
    Runs the built-in AI baseline agent on a selected task and returns the grade.
    WOW Feature: Automatically spins up a GPT-4 agent that resolves multi-step conflicts!
    """
    if task_name not in TASKS:
        raise HTTPException(status_code=404, detail="Task not found")
        
    initial_obs = TASKS[task_name]()
    env = OpenEnv()
    env.reset(initial_obs)
    
    # Run the AI baseline
    run_agent(env)
    
    final_obs = env.state()
    reward = GRADERS[task_name](initial_obs, final_obs, env.history)
    
    return {
        "final_state": final_obs.model_dump(),
        "history": [a.model_dump() for a in env.history],
        "reward": reward.model_dump()
    }
