"""Local stateless practice API. Persistent graded submissions belong to spec 008."""
from typing import Literal
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,ConfigDict,Field
from packages.learning_engine.binary import contrast,Choice
from packages.learning_engine.lesson import LessonInputs, LessonSpec

app=FastAPI(title="WGI.AI • Local lesson",version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000","http://127.0.0.1:3000"],
                   allow_methods=["GET","POST"],allow_headers=["Content-Type"])

class Lesson(BaseModel):
    model_config=ConfigDict(strict=True,extra="forbid")
    values:list[int]=Field(min_length=1,max_length=31)
    target:int
    index:int=Field(ge=0,le=30,default=0)

class Answer(Lesson):
    choice:Choice
    mode:Literal["contrast","replay"]="contrast"

class Checkpoint(BaseModel):
    revision_id: str
    step_id: str
    objective: str
    inputs: LessonInputs
    index: int
    lo: int
    hi: int
    mid: int

def resolve(data: Lesson) -> LessonSpec:
    try:lesson=LessonSpec.from_practice(data.values,data.target)
    except ValueError as exc:raise HTTPException(422,str(exc)) from exc
    if data.index>=len(lesson.steps):raise HTTPException(422,"That step is outside this lesson.")
    return lesson

@app.get("/health")
def health():return {"ok":True,"mode":"local-practice"}

@app.post("/v1/step")
def step(data:Lesson):
    return resolve(data).steps[data.index].public()

@app.post("/v1/checkpoint")
def checkpoint(data: Lesson) -> Checkpoint:
    lesson = resolve(data)
    current = lesson.steps[data.index]
    return Checkpoint(revision_id=lesson.revision_id, step_id=current.step_id,
                      objective=lesson.objective, inputs=lesson.inputs, **current.public())

@app.post("/v1/predict")
def predict(data:Answer):
    events=resolve(data).steps
    s=events[data.index]
    return {"correct":data.choice==s.expected,"expected":s.expected,
            "contrast":contrast(data.values,data.target,data.index,data.choice) if data.mode=="contrast" else None,
            "finished":data.index+1==len(events),
            "absent":data.index+1==len(events) and s.expected!="found"}
