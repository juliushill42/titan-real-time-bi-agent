from fastapi import FastAPI
from agent import Agent26
app = FastAPI(title="Real-Time-BI-Agent")
agent = Agent26()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
