from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sys
import os

# Add project root to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from llm.interpreter import LLMInterpreter
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Robot LLM API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

interpreter = LLMInterpreter()

# Global state to hold the current command for the robot
current_robot_command = {"action": "stop", "target": None}

class CommandRequest(BaseModel):
    prompt: str

@app.get("/")
def read_root():
    return {"status": "Robot API Server is running"}

@app.post("/command")
async def receive_command(request: CommandRequest):
    global current_robot_command
    print(f"Received prompt: {request.prompt}")
    
    # Parse prompt using LLM
    command = interpreter.parse_command(request.prompt)
    
    # Update current command for the robot to fetch
    current_robot_command = command
    
    return {
        "status": "Command received",
        "interpreted_command": command
    }

@app.get("/robot/next_command")
async def get_robot_command():
    """Endpoint for the robot to poll for new instructions"""
    return current_robot_command

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
