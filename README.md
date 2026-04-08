# Mediator-Env

Real-world simulation of an E-Commerce Refund Mediator for the Meta PyTorch OpenEnv Hackathon x SST.

## Architecture

This environment requires a model to balance financial cost with customer loyalty (CSAT). 

- **State Space**: Includes `customer_message`, `order_value`, `loyalty_score`, `evidence_description`, `remaining_budget`.
- **Action Space**: `REJECT`, `PARTIAL_REFUND`, `FULL_REFUND`, `STORE_CREDIT`.
- **Budget constraints**: The agent has a `5000` limit to use across sequential tasks, which is constrained via dynamic penalization.
- **Reward calculation**: $Reward = (0.7 \times Satisfaction) + (0.3 \times Budget Efficiency)$. Clamped `[0.0, 1.0]`.

## Running the inference script

You can execute the built-in LLM agent to test the environment and see logs formatted strictly for the Scaler auto-grader.

```bash
export OPENAI_API_KEY=your_key
python inference.py
```

## Running the standard API Server

FastAPI implementation for standard `OpenEnv` usage:
```bash
uvicorn server.app:app --host 0.0.0.0 --port 7860
```

To validate code against specifications:
```bash
openenv validate
```
