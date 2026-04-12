import uvicorn
from fastapi import FastAPI
from env.main_env import SupplyChainEnv

app = FastAPI()
env = SupplyChainEnv()

# ... (your existing @app.post routes for /reset and /step) ...

def main():
    """This is the entry point the Scaler validator is looking for."""
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860, reload=False)

if __name__ == "__main__":
    main()
