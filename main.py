import uvicorn
from fastapi import FastAPI
from env.main_env import SupplyChainEnv

app = FastAPI()
env = SupplyChainEnv()

# ... (your @app.post routes for reset and step) ...

def main():
    uvicorn.run(app, host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()
