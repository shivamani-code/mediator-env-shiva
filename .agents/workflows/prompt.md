---
description: 
---

Role: Expert Reinforcement Learning Engineer & Python Developer.
Context: Building "Mediator-Env" for the Meta PyTorch OpenEnv Hackathon x SST.
Goal: Create a complete, compliant OpenEnv environment that simulates an E-Commerce Refund Dispute Mediator.

Strict Requirements (Official Hackathon Spec):
1. Real-World Utility: Simulate a mediator managing a ₹5,000 daily refund budget. Balance Customer Retention vs. Financial Cost.
2. Structure: Create a root folder with: openenv.yaml, models.py, inference.py, Dockerfile, and a /server folder containing mediator_env.py and app.py.
3. models.py: Use Pydantic v2. Define:
   - MediatorAction (Enum: REJECT, PARTIAL_REFUND, FULL_REFUND, STORE_CREDIT).
   - MediatorObservation (Text: customer_message, Float: remaining_budget, Enum: loyalty_level).
   - MediatorReward (Float: 0.0-1.0).
4. mediator_env.py: Implement the Environment class with:
   - reset(): Load 1 of 3 scenarios: (Easy: Lost Package, Medium: Damaged/Ambiguous, Hard: VIP Style Dispute).
   - step(action): Calculate reward based on: (0.7 * Retention + 0.3 * Budget_Efficiency). Provide partial progress rewards (+0.1 for valid steps).
5. app.py: Use `openenv.core.env_server.create_fastapi_app`. Set port to 7860.
6. openenv.yaml: spec_version: 1, name: mediator_env, port: 7860.
7. Dockerfile: Use python:3.10-slim. Install `openenv-core` and `pydantic`. CMD to run server/app.py.
8. inference.py: Use Async OpenAI client. MUST print logs strictly in [START], [STEP], and [END] format to stdout.

Instructions for AI: 
- Start by generating the models.py and mediator_env.py logic. 
- Ensure the 'Hard' task is genuinely difficult for an LLM to solve (requires trade-offs).
- After generating, double-check that all reward values are clamped between 0.0 and 1.0.