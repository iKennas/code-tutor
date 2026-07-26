from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .hints import next_hint
from .problems import get_problem, list_problems
from .progress import ProgressStore

app = FastAPI(title="code-tutor")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)
store = ProgressStore()


class HintRequest(BaseModel):
    user_id: str = Field(default="default")
    level: int = Field(default=0, ge=0)


class ProgressAction(BaseModel):
    user_id: str = Field(default="default")
    problem_id: str


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/problems")
def problems():
    return {"problems": list_problems()}


@app.get("/problems/{problem_id}")
def problem_detail(problem_id: str):
    p = get_problem(problem_id)
    if not p:
        raise HTTPException(404, "problem not found")
    return p


@app.post("/hints/{problem_id}")
def hint(problem_id: str, body: HintRequest):
    if not get_problem(problem_id):
        raise HTTPException(404, "problem not found")
    store.record_hint(body.user_id, problem_id)
    return next_hint(problem_id, body.level)


@app.get("/progress/{user_id}")
def progress(user_id: str):
    return store.get(user_id)


@app.post("/progress/attempt")
def attempt(body: ProgressAction):
    if not get_problem(body.problem_id):
        raise HTTPException(404, "problem not found")
    return store.record_attempt(body.user_id, body.problem_id)


@app.post("/progress/solve")
def solve(body: ProgressAction):
    if not get_problem(body.problem_id):
        raise HTTPException(404, "problem not found")
    return store.mark_solved(body.user_id, body.problem_id)
