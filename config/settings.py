import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000

# LLM Configuration
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")

# Robot Configuration
MAX_SPEED = 6.28
TIMESTEP = 32

# Vision Configuration
MIN_OBJECT_AREA = 100
REACHED_AREA_THRESHOLD = 50000
