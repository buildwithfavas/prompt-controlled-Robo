import sys
import os
import json
import requests
import cv2

# --- Webots Path Setup (Required for <extern> controllers) ---
def setup_webots_path():
    webots_home = os.getenv('WEBOTS_HOME', r'C:\Program Files\Webots')
    python_path = os.path.join(webots_home, 'lib', 'controller', 'python')
    if os.path.exists(python_path):
        sys.path.append(python_path)
    else:
        print(f"Warning: Webots library not found at {python_path}")
        print("Please ensure WEBOTS_HOME is set correctly.")

setup_webots_path()

try:
    from controller import Robot
except ImportError:
    print("Error: Could not import 'Robot' from Webots. Is Webots installed?")
    sys.exit(1)
# -----------------------------------------------------------

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from robot_simulation.movement import MovementController
from robot_simulation.sensors import CameraSensor
from vision.detect_objects import ObjectDetector

class RobotController:
    def __init__(self):
        self.robot = Robot()
        self.timestep = int(self.robot.getBasicTimeStep())
        
        # Initialize Devices (Matching Pioneer 3-DX defaults)
        self.left_motor = self.robot.getDevice('left wheel')
        self.right_motor = self.robot.getDevice('right wheel')
        self.camera = self.robot.getDevice('camera')
        
        self.movement = MovementController(self.left_motor, self.right_motor)
        self.sensor = CameraSensor(self.camera, self.timestep)
        self.detector = ObjectDetector()
        
        self.api_url = "http://localhost:8000/robot/next_command"
        self.current_command = {"action": "stop", "target": None}
        self.command_poll_counter = 0

    def fetch_command(self):
        try:
            response = requests.get(self.api_url, timeout=0.1)
            if response.status_code == 200:
                self.current_command = response.json()
        except Exception:
            # Silent fail if API is not reachable
            pass

    def run(self):
        print("Robot controller started. Waiting for commands...")
        
        while self.robot.step(self.timestep) != -1:
            # Poll API frequently
            if self.command_poll_counter % 20 == 0:
                old_cmd = self.current_command
                self.fetch_command()
                if self.current_command != old_cmd:
                    print(f"New Command Received: {self.current_command}")
            self.command_poll_counter += 1

            action = self.current_command.get("action")
            target = self.current_command.get("target")

            if action == "navigate" and target:
                frame = self.sensor.get_image()
                if frame is not None:
                    cx, cy, area = self.detector.detect(frame, target)
                    
                    if cx is not None:
                        reached = self.movement.navigate_to_target(cx, self.sensor.width, area)
                        if reached:
                            print(f"DEBUG: Reached {target}!")
                            self.current_command = {"action": "stop", "target": None}
                    else:
                        # Target not found, search (rotate slowly)
                        if self.command_poll_counter % 100 == 0:
                            print(f"DEBUG: Searching for {target}...")
                        self.movement.turn_right(0.2)
            else:
                self.movement.stop()

if __name__ == "__main__":
    controller = RobotController()
    controller.run()
