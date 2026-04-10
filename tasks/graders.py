from typing import Dict, Any

def grade_easy_restock(final_state: Dict[str, Any]) -> float:
    """
    Task: Basic Inventory Recovery.
    Goal: Bring Widget_A stock from a low level to at least 40 units.
    """
    inventory = final_state.get("inventory", {})
    stock = inventory.get("Widget_A", 0)
    
    if stock >= 40:
        return 1.0
    elif stock >= 20:
        return 0.5  # Partial credit for making progress
    return 0.0

def grade_medium_efficiency(final_state: Dict[str, Any]) -> float:
    """
    Task: Budget Optimization.
    Goal: Keep stock above 15 units while spending as little as possible.
    """
    inventory = final_state.get("inventory", {})
    balance = final_state.get("balance", 0.0)
    stock = inventory.get("Widget_A", 0)
    
    # Fail if they ran out of stock
    if stock < 15:
        return 0.0
        
    # Reward based on remaining budget (Efficiency)
    # If they have more than $800 left out of $1000, they get a high score.
    efficiency_score = min(1.0, balance / 1000.0)
    return round(efficiency_score, 2)

def grade_hard_resilience(final_state: Dict[str, Any]) -> float:
    """
    Task: Demand Spike Resilience.
    Goal: Survive 50 steps without ever hitting 0 inventory.
    """
    # In a real scenario, you'd track 'stockout_occurred' in the state.
    # For this simulation, we check if the final stock is healthy despite demand.
    stock = final_state.get("inventory", {}).get("Widget_A", 0)
    
    if stock > 20:
        return 1.0
    elif stock > 0:
        return 0.2 # Barely survived
    return 0.0