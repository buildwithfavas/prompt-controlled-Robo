# Prompt-Controlled Robot Simulator

This project implements a simulated robot that understands natural language commands using an LLM, detects objects with computer vision, and navigates in a Webots environment.

## Project Structure

- `api/`: FastAPI server.
- `llm/`: LLM prompt interpretation.
- `vision/`: OpenCV object detection.
- `robot_simulation/`: Webots controller and movement logic.
- `ui/`: Simple web interface.

## Setup

1. Install Webots from [cyberbotics.com](https://cyberbotics.com).
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your API keys in `.env`.
4. Run the API server:
   ```bash
   uvicorn api.server:app --reload
   ```
5. Open the Webots world and start simulation.
