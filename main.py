import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from env.main_env import SupplyChainEnv

app = FastAPI()
env = SupplyChainEnv()

# --- THIS IS YOUR NEW HOMEPAGE ---
@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head>
            <title>Procurement AI Environment</title>
            <style>
                body { font-family: sans-serif; text-align: center; padding-top: 50px; background-color: #f0f2f5; }
                .card { background: white; padding: 40px; border-radius: 10px; display: inline-block; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
                h1 { color: #2d3436; }
                p { color: #636e72; }
                .status { color: #00b894; font-weight: bold; }
            </style>
        </head>
        <body>
            <div class="card">
                <h1>📦 Procurement AI System</h1>
                <p>Status: <span class="status">LIVE & RUNNING</span></p>
                <hr>
                <p>OpenEnv API is active on port 7860.</p>
                <small>Built for Meta PyTorch OpenEnv Hackathon</small>
            </div>
        </body>
    </html>
    """

@app.post("/reset")
async def reset():
    obs = env.reset()
    return {"observation": obs}

@app.post("/step")
async def step(action: dict):
    # Action handling logic
    res = env.step(action.get("action"))
    return {"observation": res[0], "reward": res[1], "done": res[2], "info": res[3]}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)
