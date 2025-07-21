import os
import sys

# Agregar el directorio src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from core.agent import run_agent

if __name__ == "__main__":
    run_agent()
