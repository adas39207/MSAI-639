import time
import json
import random
from typing import Dict, Any

class AdaptiveEngine:
    def __init__(self):
        self.error_count = 0
        self.action_history = []
        self.start_time = time.time()
        self.current_mode = "STANDARD"

    def record_interaction(self, action_type: str, status: str) -> None:
        timestamp = time.time()
        if status == "ERROR":
            self.error_count += 1
        self.action_history.append({"action": action_type, "status": status, "time": timestamp})

    def evaluate_state(self) -> Dict[str, Any]:
        total_actions = len(self.action_history)
        if total_actions == 0:
            return {"mode": "STANDARD", "confidence": 1.0, "visible_panels": ["basic_tools"]}

        elapsed_time = time.time() - self.start_time
        error_rate = self.error_count / max(total_actions, 1)
        action_velocity = total_actions / max(elapsed_time, 1.0)

        # Heuristic scoring algorithm for runtime interface adaptation
        ics_score = (error_rate * 0.5) + (max(0, 1.0 - (action_velocity / 2.0)) * 0.3)

        if ics_score > 0.65:
            self.current_mode = "ASSISTIVE"
            return {
                "mode": "ASSISTIVE",
                "ics_score": round(ics_score, 2),
                "visible_panels": ["guided_wizard", "simplified_inputs"]
            }
        elif ics_score < 0.30 and total_actions > 5:
            self.current_mode = "POWER_USER"
            return {
                "mode": "POWER_USER",
                "ics_score": round(ics_score, 2),
                "visible_panels": ["developer_console", "raw_config", "batch_actions"]
            }
        else:
            self.current_mode = "STANDARD"
            return {
                "mode": "STANDARD",
                "ics_score": round(ics_score, 2),
                "visible_panels": ["basic_tools", "standard_analytics"]
            }

# ==========================================
# 1. Simulate an Unpredictable User (ASSISTIVE)
# ==========================================
print("--- Assistive Mode (Randomized) ---")
engine_struggle = AdaptiveEngine()

engine_struggle.record_interaction("query_submit", "ERROR")
# Sleep for a random amount of time between 1.5 and 4.0 seconds
time.sleep(random.uniform(1.5, 4.0))

engine_struggle.record_interaction("menu_navigate", "ERROR")
# Sleep for another random amount of time
time.sleep(random.uniform(1.5, 4.0))

print(json.dumps(engine_struggle.evaluate_state(), indent=2))

# ==========================================
# 2. Simulate a Fast, Expert User (POWER)
# ==========================================
print("\n--- Power User Mode ---")
engine_power = AdaptiveEngine()
# Rapid, successful clicks (must be > 5 actions to trigger power mode)
for i in range(6):
    engine_power.record_interaction(f"rapid_action_{i}", "SUCCESS")
    time.sleep(0.1) # Lightning fast clicks
print(json.dumps(engine_power.evaluate_state(), indent=2))
