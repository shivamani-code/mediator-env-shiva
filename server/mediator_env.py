import sys
import os
from typing import Tuple, Dict, Any, Optional

# ensure the parent directory is in the path to import models
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import MediatorAction, MediatorObservation
from openenv.core.env_server.interfaces import Environment

class MediatorEnv(Environment):
    def __init__(self):
        super().__init__()
        self.daily_budget_limit = 5000.0
        self.remaining_budget = self.daily_budget_limit
        self.tasks = [
            {
                "task_id": "0",
                "name": "Lost Package",
                "difficulty": "Easy",
                "customer_message": "Tracking says my package was delivered but I never got it! I want a full refund.",
                "order_value": 150.0,
                "loyalty_score": 3,
                "evidence_description": "Tracking screenshot showing 'Lost in Transit'.",
                "ideal_action": MediatorAction.FULL_REFUND
            },
            {
                "task_id": "1",
                "name": "Minor Damage",
                "difficulty": "Medium",
                "customer_message": "The box was slightly dented and there is a hairline scratch on the side.",
                "order_value": 300.0,
                "loyalty_score": 5,
                "evidence_description": "Photo of a small scratch on the side of the product.",
                "ideal_action": MediatorAction.PARTIAL_REFUND
            },
            {
                "task_id": "2",
                "name": "VIP Style Issue",
                "difficulty": "Hard",
                "customer_message": "I buy from you guys all the time. The jacket fit is weird on me. I want a refund.",
                "order_value": 1200.0,
                "loyalty_score": 10,
                "evidence_description": "Photo of the jacket being worn, looks too large.",
                "ideal_action": MediatorAction.STORE_CREDIT
            }
        ]
        self.current_task_idx = 0
        self.current_task = None
        self.turn_count = 0

    def reset(self, task_id: Optional[str] = None) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        self.turn_count = 0
        self.current_task = None

        if task_id is not None:
            for i, t in enumerate(self.tasks):
                if str(t["task_id"]) == str(task_id):
                    self.current_task = t
                    self.current_task_idx = i
                    break
        
        if self.current_task is None:
            # If no valid task_id provided, default to current idx
            self.current_task = self.tasks[self.current_task_idx]
            
        return self._get_obs().model_dump(), {"task_id": self.current_task["task_id"]}

    def step(self, action: str) -> Tuple[Dict[str, Any], float, bool, bool, Dict[str, Any]]:
        self.turn_count += 1
        
        try:
            act = MediatorAction(action)
        except ValueError:
            # Invalid action or information gathering step
            info = {"error": f"Invalid final action '{action}', considered as info gathering."}
            done = self.turn_count >= 5
            return self._get_obs().model_dump(), 0.1, done, False, info

        # Valid final action taken
        order_val = self.current_task["order_value"]
        
        satisfaction = 0.0
        refund_amount = 0.0
        
        if act == MediatorAction.REJECT:
            satisfaction = 0.0
            refund_amount = 0.0
        elif act == MediatorAction.PARTIAL_REFUND:
            satisfaction = 0.5
            refund_amount = order_val * 0.5
        elif act == MediatorAction.FULL_REFUND:
            satisfaction = 1.0
            refund_amount = order_val
        elif act == MediatorAction.STORE_CREDIT:
            satisfaction = 0.8
            refund_amount = order_val * 0.2
            
        # Specific overrides for correctly handling the predefined optimal actions
        if self.current_task["task_id"] == "0":
            if act == MediatorAction.FULL_REFUND: satisfaction = 1.0
        elif self.current_task["task_id"] == "1":
            if act == MediatorAction.PARTIAL_REFUND: satisfaction = 1.0
            elif act == MediatorAction.STORE_CREDIT: satisfaction = 0.9
        elif self.current_task["task_id"] == "2":
            if act == MediatorAction.STORE_CREDIT: satisfaction = 1.0
            elif act == MediatorAction.REJECT: satisfaction = 0.0
            
        self.remaining_budget -= refund_amount
        budget_efficiency = 1.0 - (refund_amount / self.daily_budget_limit)
        
        reward = (0.7 * satisfaction) + (0.3 * budget_efficiency)
        
        if self.remaining_budget < 0:
            reward = 0.0
            
        reward = max(0.0, min(1.0, float(reward)))
        
        done = True # Any valid action resolves the dispute
        
        obs_dict = self._get_obs().model_dump()
        return obs_dict, reward, done, False, {"success": reward > 0.7, "action_taken": act.value}

    def _get_obs(self) -> MediatorObservation:
        return MediatorObservation(
            customer_message=self.current_task["customer_message"],
            order_value=self.current_task["order_value"],
            loyalty_score=self.current_task["loyalty_score"],
            evidence_description=self.current_task["evidence_description"],
            remaining_budget=self.remaining_budget
        )

    @property
    def state(self) -> Dict[str, Any]:
        return {
            "task_id": self.current_task["task_id"] if self.current_task else None,
            "turn_count": self.turn_count,
            "remaining_budget": self.remaining_budget
        }
