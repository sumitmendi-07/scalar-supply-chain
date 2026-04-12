from typing import Dict, Any

def grade_easy_restock(final_state: Dict[str, Any]) -> float:
    inventory = final_state.get("inventory", {})
    stock = inventory.get("Widget_A", 0)
    if stock >= 40:
        return 0.95
    elif stock >= 20:
        return 0.5
    elif stock >= 10:
        return 0.3
    return 0.05

def grade_medium_efficiency(final_state: Dict[str, Any]) -> float:
    inventory = final_state.get("inventory", {})
    balance = final_state.get("balance", 0.0)
    stock = inventory.get("Widget_A", 0)
    if stock < 15:
        return 0.05
    efficiency_score = balance / 1000.0
    return max(0.05, min(0.95, round(efficiency_score, 2)))

def grade_hard_resilience(final_state: Dict[str, Any]) -> float:
    stock = final_state.get("inventory", {}).get("Widget_A", 0)
    if stock > 20:
        return 0.95
    elif stock > 10:
        return 0.5
    elif stock > 0:
        return 0.2
    return 0.05

def grade_balance_management(final_state: Dict[str, Any]) -> float:
    balance = final_state.get("balance", 0.0)
    if balance > 800:
        return 0.95
    elif balance > 500:
        return 0.6
    elif balance > 200:
        return 0.3
    return 0.05

def grade_supply_consistency(final_state: Dict[str, Any]) -> float:
    inventory = final_state.get("inventory", {})
    stock = inventory.get("Widget_A", 0)
    pending = final_state.get("pending_shipments", [])
    total = stock + len(pending) * 5
    if total > 50:
        return 0.95
    elif total > 25:
        return 0.55
    elif total > 10:
        return 0.25
    return 0.05

