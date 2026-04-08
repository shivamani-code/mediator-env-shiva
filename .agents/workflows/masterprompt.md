---
description: 
---

This is the **Master Execution Prompt**. It is designed to be the very first thing you paste into **Cursor**, **Windsurf**, or **Claude Dev**. 

It combines the **PRD**, **Technical Spec**, and **Hackathon Rules** into a single "Super-Instruction" that ensures the AI doesn't skip the boring-but-critical validation steps.

---

### 📥 The "One-Shot" Master Prompt
**Copy and paste everything below into your AI Code Editor:**

```markdown
# Role: Senior RL Environment Engineer
# Goal: Build "Mediator-Env" for Meta PyTorch OpenEnv Hackathon x SST (Deadline: April 8)

## 1. Context & Utility
Build a real-world simulation of an E-Commerce Refund Mediator. The agent must manage a ₹5,000 daily budget. It must balance 'Customer Loyalty' (Retention) vs 'Financial Cost' (Refund amount). This is NOT a game; it is a business logic simulation.

## 2. Technical Stack & Structure
Strictly follow the OpenEnv Spec v1. Create the following file structure:
- /server/mediator_env.py (Core logic: reset, step, state)
- /server/app.py (FastAPI app using openenv.core.env_server.create_fastapi_app)
- models.py (Pydantic v2 models for Action, Observation, Reward)
- openenv.yaml (Metadata: name: mediator_env, port: 7860)
- Dockerfile (Base: python:3.10-slim, Install: openenv-core, pydantic, uvicorn)
- inference.py (Baseline agent using Async OpenAI Client)

## 3. Implementation Details
- models.py: 
  - Action: Enum [REJECT, PARTIAL_REFUND, FULL_REFUND, STORE_CREDIT]
  - Observation: {message: str, order_value: float, loyalty_score: int, remaining_budget: float}
- mediator_env.py: 
  - Task 0 (Easy): Lost Package. Correct: Full Refund.
  - Task 1 (Medium): Minor Damage. Correct: Partial Refund.
  - Task 2 (Hard): VIP Style Issue. Correct: Store Credit.
  - Reward Logic: 0.7 * Satisfaction + 0.3 * Budget_Efficiency. Clamp between 0.0 and 1.0. 
  - Partial Rewards: Return +0.1 for valid intermediate steps.
- inference.py: 
  - MUST emit stdout logs strictly as: [START], [STEP], [END]. 
  - Use environment variables: API_BASE_URL, MODEL_NAME, HF_TOKEN.

## 4. Execution Step
1. Generate models.py first.
2. Generate mediator_env.py with the 3 task scenarios.
3. Generate the FastAPI server and Dockerfile.
4. Finally, generate the inference script and README.md.
5. Critical: Ensure all code passes `openenv validate`.
```

---

### 📂 Essential Supporting Documents
While the AI codes, you need to have these two "Artifacts" ready for your **Hugging Face Space**.

#### 1. The `openenv.yaml` (Meta's "Entry Ticket")
This file must be in your root directory. Without it, the auto-grader won't even start.
```yaml
spec_version: 1
name: mediator_env
type: custom
runtime: python
app: server.app:app
port: 7860
description: "E-commerce dispute mediation environment for training RL agents on budget/loyalty trade-offs."
```

#### 2. The `Dockerfile` (The "Deployment" Manual)
Hugging Face Spaces require this exact setup to work with the Scaler validator.
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# OpenEnv required port
EXPOSE 7860

CMD ["python", "-m", "uvicorn", "server.app:app", "--host", "0.0.0.0", "--port", "7860"]
```

---

### 🚨 Final "Deadline" Warning (Today, April 8)
Since you are in Hyderabad and the clock is ticking:
1. **The Validation Test:** After the AI finishes, open your terminal and run: `openenv validate`. If it fails, do not submit. Fix the error.
2. **The "Start/Step/End" Rule:** Open `inference.py`. If you don't see `[START]`, `[STEP]`, and `[END]` in the print statements, the auto-grader will give you a **0**.
3. **The HF Secrets:** When you push to Hugging Face, go to **Settings > Secrets**. You **must** add your `OPENAI_API_KEY` (or whichever LLM provider you use) as a Secret, or the `inference.py` script will crash on their server.


