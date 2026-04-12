import subprocess
import sys
subprocess.run([sys.executable, "-m", "pip", "install", "requests"], capture_output=True)
import requests

# This script tests if the environment can take a simple action
def run_inference():
    base_url = "http://localhost:7860"

    # 1. Reset the environment
    print("Resetting environment...")
    reset_res = requests.post(f"{base_url}/reset")
    print(f"Initial Observation: {reset_res.json()}")

    # 2. Take a dummy action (e.g., ordering 5 units from Vendor_Alpha)
    action = {"Vendor_Alpha": {"Widget_A": 5}}
    print(f"Taking action: {action}")
    step_res = requests.post(f"{base_url}/step", json={"action": action})
    print(f"Step Result: {step_res.json()}")

if __name__ == "__main__":
    try:
        run_inference()
    except Exception as e:
        print(f"Inference failed: {e}")
