import sys
import os

# ensure the parent directory is in the path to import models
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from openenv.core.env_server import create_fastapi_app
from server.mediator_env import MediatorEnv
from models import MediatorAction, MediatorObservation, MediatorReward
import uvicorn

# Create FastAPI app from the environment class
app = create_fastapi_app(
    env=MediatorEnv,
    action_cls=MediatorAction,
    observation_cls=MediatorObservation,
    reward_cls=MediatorReward
)

def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)

if __name__ == '__main__':
    main()
