from roboflow import Roboflow
import os
from dotenv import load_dotenv
from pathlib import Path
root = Path(__file__).resolve().parent.parent
load_dotenv(root/ ".env")

api_key = os.environ["ROBOFLOW_API_KEY"]

# Downloading the player/referee/ball/goalkeeper dataset from roboflow
rf = Roboflow(api_key=api_key) 
project = rf.workspace("yolo-class-anz13").project("football-players-detection-3zvbc-6b0vp")
version = project.version(1)
dataset = version.download("yolov11", location=str(root / "data" / "players"))

# Downloading the pitch keypoints dataset from roboflow
project = rf.workspace("roboflow-jvuqo").project("football-field-detection-f07vi")
version = project.version(18)
dataset = version.download("yolov8", location= str(root / "data" / "pitch"))