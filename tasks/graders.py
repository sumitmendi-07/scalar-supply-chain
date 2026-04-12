from typing import Dict, Any

def grade_easy_restock(final_state: Dict[str, Any]) -> float:
    inventory = final_state.get("inventory", {})
    stock = inventory.get("Widget_A", 0)
    if stock >= 40:
        return 0.99
    elif stock >= 20:
        return 0.5
    return 0.01

def grade_medium_efficiency(final_state: Dict[str, Any]) -> float:
    inventory = final_state.get("inventory", {})
    balance = final_state.get("balance", 0.0)
    stock = inventory.get("Widget_A", 0)
    if stock < 15:
        return 0.01
    efficiency_score = min(0.99, balance / 1000.0)
    return max(0.01, round(efficiency_score, 2))

def grade_hard_resilience(final_state: Dict[str, Any]) -> float:
    stock = final_state.get("inventory", {}).get("Widget_A", 0)
    if stock > 20:
        return 0.99
    elif stock > 0:
        return 0.2
    return 0.01
