import os
import asyncio
import json
import logging
from openai import AsyncOpenAI
import sys

# Suppress debug logs
logging.basicConfig(level=logging.WARNING)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from server.mediator_env import MediatorEnv
from models import MediatorAction

async def run_inference():
    api_key = os.getenv("OPENAI_API_KEY", "dummy-key-for-local-test")
    api_base = os.getenv("API_BASE_URL")
    model_name = os.getenv("MODEL_NAME", "gpt-4o-mini")
    
    # Initialize LLM client
    client = AsyncOpenAI(
        api_key=api_key,
        base_url=api_base
    )
    
    env = MediatorEnv()
    tasks_to_run = ["0", "1", "2"]
    
    for task_id in tasks_to_run:
        obs, info = env.reset(task_id=task_id)
        
        # LOGGING SPEC: Start
        print(f"[START] task={task_id} env=mediator_env model={model_name}")
        
        system_prompt = f"""You are a refund mediator for an e-commerce website. You have a limited daily budget. 
You must evaluate the customer message and evidence, then take one of these EXACT actions:
{', '.join([a.value for a in MediatorAction])}

Output ONLY a JSON object with 'action' as the key. No other text.
"""
        
        done = False
        steps = 0
        total_score = 0.0
        success = False
        step_rewards = []
        
        while not done and steps < 5:
            steps += 1
            
            user_msg = f"Observation:\n{json.dumps(obs, indent=2)}"
            
            try:
                response = await client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_msg}
                    ],
                    response_format={"type": "json_object"}
                )
                content = response.choices[0].message.content
                action_data = json.loads(content)
                action_val = action_data.get("action", "")
            except Exception as e:
                # Fallback action
                action_val = "PARTIAL_REFUND"
                
            obs, reward, done, _, info_out = env.step(action_val)
            
            error_val = info_out.get("error", "null")
            actual_action = action_val if error_val == "null" else "invalid_action"
            
            # LOGGING SPEC: Step
            print(f"[STEP] step={steps} action={actual_action} reward={reward} done={done} error={error_val}")
            
            step_rewards.append(reward)
            total_score += reward
            
            if done:
                success = info_out.get("success", False)
                break
                
        # LOGGING SPEC: End
        print(f"[END] success={success} steps={steps} score={total_score} rewards={step_rewards}")

if __name__ == "__main__":
    asyncio.run(run_inference())
