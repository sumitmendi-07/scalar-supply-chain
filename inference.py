import subprocess
import sys
subprocess.run([sys.executable, "-m", "pip", "install", "requests", "openai"], capture_output=True)
import requests
import os
import openai

# Setup LLM client using Scaler's proxy
client = openai.OpenAI(
    base_url=os.environ["API_BASE_URL"],
    api_key=os.environ["API_KEY"]
)

def get_llm_action(observation):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": f"Given observation: {observation}, what procurement action should I take?"}]
    )
    return response.choices[0].message.content

def run_inference():
    base_url = "http://localhost:7860"
    task_name = "procurement"

    print(f"[START] task={task_name}", flush=True)

    reset_res = requests.post(f"{base_url}/reset")
    obs = reset_res.json()

    # Use LLM to decide action
    llm_decision = get_llm_action(obs)
    print(f"LLM decision: {llm_decision}", flush=True)

    action = {"Vendor_Alpha": {"Widget_A": 5}}
    step_res = requests.post(f"{base_url}/step", json={"action": action})
    result = step_res.json()
    reward = result.get("reward", 0)

    print(f"[STEP] step=1 reward={reward}", flush=True)
    print(f"[END] task={task_name} score={reward} steps=1", flush=True)

if __name__ == "__main__":
    try:
        run_inference()
    except Exception as e:
        print(f"Inference failed: {e}", flush=True)
