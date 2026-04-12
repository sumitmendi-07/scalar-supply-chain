import uvicorn
from fastapi import FastAPI
from env.main_env import SupplyChainEnv

app = FastAPI()
env = SupplyChainEnv()

@app.get("/")
async def root():
    return {"status": "running"}

@app.post("/reset")
async def reset():
    obs = env.reset()
    return {"observation": obs}

@app.post("/step")
async def step(action: dict):
    res = env.step(action.get("action"))
    return {"observation": res[0], "reward": res[1], "done": res[2], "info": res[3]}

def main():
    """This is the function the Scaler validator is looking for."""
    uvicorn.run(app, host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()
