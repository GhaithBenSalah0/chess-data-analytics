import pandas as pd
import streamlit as st
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

DATA_PATH = DATA_DIR / "cleaned_chess.csv"

@st.cache_data
def load_data() : 
    df = pd.read_csv(DATA_PATH)
    
    return df

def total_data(df) : 
    return df.shape[0]

