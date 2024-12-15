from fastapi import FastAPI, Request
import random

app = FastAPI()

@app.post("/run-agent")
async def run_agent(request: Request):
    data = await request.json()
    prompt = data.get("prompt", "")
    response = {
        "output": f"Simulated response to: '{prompt}'",
        "steps_taken": random.randint(1, 5)
    }
    return response