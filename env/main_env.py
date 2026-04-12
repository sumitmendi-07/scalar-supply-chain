import random
from .models import Observation, Action


class SupplyChainEnv:
    def __init__(self):
        # Initial settings
        self.max_steps = 50
        self.starting_balance = 1000.0
        self.reset()

    def reset(self):
        """Resets the environment to the initial state (OpenEnv Requirement)."""
        self.current_step = 0
        self.balance = self.starting_balance
        self.inventory = {"Widget_A": 20}
        self.pending_shipments = []
        self.last_status = "Environment Reset"

        return self._get_observation()

    def step(self, action: Action):
        """Processes one 'day' of simulation (OpenEnv Requirement)."""
        self.current_step += 1
        reward = 0.5
        self.last_status = "Waiting..."

        # 1. Handle the Agent's Action
        if action.command == "ORDER":
            cost = self._get_current_price() * action.quantity
            if self.balance >= cost:
                self.balance -= cost
                # Lead time is 3 steps (simulating real-world delay)
                arrival_time = self.current_step + 3
                self.pending_shipments.append({
                    "item": action.item_id,
                    "qty": action.quantity,
                    "arrival": arrival_time
                })
                self.last_status = f"Ordered {action.quantity} units."
            else:
                self.last_status = "Order Failed: Insufficient Funds."
                reward -= 0.4  # instead of -= 1.0

        # 2. Process Incoming Shipments
        arrived_qty = 0
        for ship in self.pending_shipments[:]:
            if ship["arrival"] <= self.current_step:
                self.inventory[ship["item"]] += ship["qty"]
                arrived_qty += ship["qty"]
                self.pending_shipments.remove(ship)

        if arrived_qty > 0:
            self.last_status += f" {arrived_qty} units arrived!"

        # 3. Simulate Daily Demand (Data Science Logic)
        # Using a simple distribution: usually 2-4 units are sold per day
        demand = random.randint(2, 4)
        self.inventory["Widget_A"] = max(
            0, self.inventory["Widget_A"] - demand)

        # 4. Calculate Rewards (Meaningful Reward Requirement)
        if self.inventory["Widget_A"] == 0:
            reward -= 0.4  # penalty, but stays above 0.01
        elif 10 <= self.inventory["Widget_A"] <= 30:
            reward += 0.4  # bonus, but stays below
        # 5. Check if Done
        done = self.current_step >= self.max_steps
        reward = max(0.01, min(0.99, reward))
        return self._get_observation(), reward, done, {}

    def _get_observation(self):
        """Helper to package the current state into the Pydantic model."""
        return Observation(
            step=self.current_step,
            inventory=self.inventory,
            balance=round(self.balance, 2),
            market_prices={"Vendor_Alpha": {
                "Widget_A": self._get_current_price()}},
            pending_shipments=self.pending_shipments
        )

    def _get_current_price(self):
        """Simulates market price fluctuation."""
        return 15.0  # Keep it simple for now, can be randomized later

       
              
          
       
