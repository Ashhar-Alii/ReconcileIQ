# phase2_engine/utils.py
import pandas as pd
from sqlalchemy import create_engine
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import config

def get_engine():
    return create_engine(
        f"mysql+pymysql://{config.DB_USER}:{config.DB_PASSWORD}"
        f"@{config.DB_HOST}/{config.DB_NAME}"
    )

def log(msg, level="INFO"):
    icons = {"INFO": "•", "OK": "✓", "WARN": "⚠", "ERROR": "✗"}
    print(f"  {icons.get(level,'•')} {msg}")
    