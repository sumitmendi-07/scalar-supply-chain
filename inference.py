import subprocess
import sys
subprocess.run([sys.executable, "-m", "pip", "install", "requests"], capture_output=True)
import requests

def run_inference():
    base_url = "http://localhost:7860"

    task_name = "procurement"

    print(f"[START] task={task_name}", flush=True)

    # Reset
    reset_res = requests.post(f"{base_url}/reset")
    obs = reset_res.json()

    # Take a step
    action = {"Vendor_Alpha": {"Widget_A": 5}}
    step_res = requests.post(f"{base_url}/step", json={"action": action})
    result = step_res.json()

    reward = result.get("reward", 0)
    done = result.get("done", False)

    print(f"[STEP] step=1 reward={reward}", flush=True)
    print(f"[END] task={task_name} score={reward} steps=1", flush=True)

if __name__ == "__main__":
    try:
        run_inference()
    except Exception as e:
        print(f"Inference failed: {e}", flush=True)

