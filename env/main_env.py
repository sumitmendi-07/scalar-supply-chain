import random

class SupplyChainEnv:
    def __init__(self):
        self.max_steps = 50
        self.starting_balance = 1000.0
        self.reset()

    def reset(self):
        self.current_step = 0
        self.balance = self.starting_balance
        self.inventory = {"Widget_A": 20}
        self.pending_shipments = []
        self.last_status = "Environment Reset"
        return self._get_observation()

    def step(self, action: dict):
        self.current_step += 1
        reward = 0.5
        self.last_status = "Waiting..."

        # Handle orders from dict directly
        for vendor, items in action.items():
            for item, quantity in items.items():
                cost = self._get_current_price() * quantity
                if self.balance >= cost:
                    self.balance -= cost
                    arrival_time = self.current_step + 3
                    self.pending_shipments.append({
                        "item": item,
                        "qty": quantity,
                        "arrival": arrival_time
                    })
                    self.last_status = f"Ordered {quantity} units."
                else:
                    self.last_status = "Order Failed: Insufficient Funds."
                    reward = max(0.01, reward - 0.4)

        # Process Incoming Shipments
        for ship in self.pending_shipments[:]:
            if ship["arrival"] <= self.current_step:
                self.inventory[ship["item"]] = self.inventory.get(ship["item"], 0) + ship["qty"]
                self.pending_shipments.remove(ship)

        # Simulate Daily Demand
        demand = random.randint(2, 4)
        self.inventory["Widget_A"] = max(0, self.inventory["Widget_A"] - demand)

        # Calculate Rewards
        if self.inventory["Widget_A"] == 0:
            reward = max(0.01, reward - 0.4)
        elif 10 <= self.inventory["Widget_A"] <= 30:
            reward = min(0.99, reward + 0.4)

        # Clamp strictly between 0.01 and 0.99
        reward = max(0.01, min(0.99, reward))

        done = self.current_step >= self.max_steps

        return self._get_observation(), reward, done, {}

    def _get_observation(self):
        return {
            "step": self.current_step,
            "inventory": self.inventory,
            "balance": round(self.balance, 2),
            "market_prices": {"Vendor_Alpha": {"Widget_A": self._get_current_price()}},
            "pending_shipments": self.pending_shipments
        }

    def _get_current_price(self):
        return 15.0
       
             



  

       
              
          
       
