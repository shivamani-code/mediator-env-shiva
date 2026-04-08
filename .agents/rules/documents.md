---
trigger: manual
---

### 1. System Architecture Spec (`architecture.py` or `.cursorrules`)
This defines how the code connects. Meta's `openenv-core` uses a very specific "3-component pattern."

* **Component 1 (Types):** Pydantic models in `models.py`. In Pydantic v2, use `.model_dump()` instead of `.dict()`.
* **Component 2 (Logic):** The `Environment` class in `mediator_env.py`. It **must** inherit from `openenv.core.base.Environment`.
* **Component 3 (Server):** The FastAPI app in `app.py`. It **must** use `create_fastapi_app(env_class=MediatorEnv)`.

---

### 2. The Logging Protocol (`logs_spec.md`)
If your `inference.py` output doesn't match the regex of the Scaler auto-grader, you get a **0** even if your code is perfect.

> **Instruction for AI:** "Every log entry must be a single line on `stdout`. Use these exact formats:"
> * **Start:** `[START] task={task_id} env={env_name} model={model_name}`
> * **Step:** `[STEP] step={n} action={action_val} reward={float} done={bool} error={null/msg}`
> * **End:** `[END] success={bool} steps={n} score={float} rewards=[r1, r2, r3]`

---

### 3. The Docker & Deployment Spec (`deploy.md`)
Hugging Face Spaces for OpenEnv has specific hardware and networking constraints.

* **Port:** Always **7860**.
* **Base Image:** `python:3.10-slim` is best for the 2vCPU / 8GB RAM limit.
* **Dependencies:** You must include `openenv-core`, `pydantic`, `fastapi`, and `uvicorn`.
* **Health Check:** The Space must respond to a `GET /` request with a `200 OK`.