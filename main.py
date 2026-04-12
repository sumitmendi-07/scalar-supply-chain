
from fastapi import FastAPI
from env.main_env import SupplyChainEnv

app = FastAPI()
env = SupplyChainEnv()

@app.post("/reset")
async def reset():
    obs = env.reset()
    return {"observation": obs}

@app.post("/step")
async def step(action: dict):
    # Using .get() to avoid KeyErrors
    res = env.step(action.get("action"))
    return {"observation": res[0], "reward": res[1], "done": res[2], "info": res[3]}

def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()
