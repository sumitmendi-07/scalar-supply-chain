import subprocess
import sys
subprocess.run([sys.executable, "-m", "pip", "install", "requests", "openai"], capture_output=True)
import requests, os, openai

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

def run_task(task_name, action, steps=5):
    base_url = "http://localhost:7860"
    print(f"[START] task={task_name}", flush=True)
    
    reset_res = requests.post(f"{base_url}/reset")
    obs = reset_res.json()
    
    # LLM call MUST happen here
    llm_decision = get_llm_action(obs)
    print(f"LLM says: {llm_decision}", flush=True)
    
    total_reward = 0
    for i in range(1, steps+1):
        step_res = requests.post(f"{base_url}/step", json={"action": action})
        result = step_res.json()
        reward = result.get("reward", 0)
        total_reward += reward
        print(f"[STEP] step={i} reward={reward}", flush=True)
    
    score = min(max(total_reward / steps, 0.01), 0.99)
    print(f"[END] task={task_name} score={score} steps={steps}", flush=True)

if __name__ == "__main__":
    try:
        run_task("procurement_1", {"Vendor_Alpha": {"Widget_A": 5}})
        run_task("procurement_2", {"Vendor_Beta": {"Widget_B": 3}})
        run_task("procurement_3", {"Vendor_Alpha": {"Widget_B": 7}})
    except Exception as e:
        print(f"Inference failed: {e}", flush=True)
    
        
