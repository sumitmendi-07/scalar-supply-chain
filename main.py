import openenv
from env.main_env import SupplyChainEnv

# This registers your environment so the hackathon tools can find it
def make_env():
    return SupplyChainEnv()

if __name__ == "__main__":
    # This allows you to run a quick manual test
    env = make_env()
    obs = env.reset()
    print(f"Initial Observation: {obs}")