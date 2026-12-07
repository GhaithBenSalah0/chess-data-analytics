import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path
from utils import data_loader,data_process,data_visualization

PROJECT_DIR = Path(__file__).resolve().parents[1]
IMAGE_PATH = PROJECT_DIR / "images" / "The Sicilian Defense Explained.jpeg"
def openings() :
    chess = data_loader.load_data()
    col1,col2,col3 = st.columns(3)
    with col1.container(border=True) : 
        st.subheader("What is a chess opening ?")
        st.markdown("The opening is the first phase of a chess game, " \
        "starting from the very first move. The opening is followed by the middlegame and then the endgame." \
        " When the opening ends and the middlegame begins is a subjective question that depends on the flow of each game." \
        "Generally, the goal for both players in the opening is to develop the pieces, control the center, and get the king safe.")
    with col2.container(border=True) :
        st.metric("the most popular opening among all the games",data_process.top_opening(chess))
        st.image("IMAGE_PATH",caption="Sicilian Defense",width='content')
    with col3.container(border=True) :
        st.subheader("Top 10 Openins In the 20k games")
        st.write(data_process.top_openings(chess))
    
    col1,col2 = st.columns([2,1])
    with col1.container(border=True) :
        st.write(data_visualization.display_tabOpenings(chess))
    with col2.container(border=True) :
        st.markdown("Interestingly, some openings show noticeable differences in their outcomes. " \
        "For example, Black wins approximately 61(%) of games played with the Van't Kruijs Opening, " \
        "while White wins around 63(%) of games played with the Scandinavian Defense: Mieses-Kotroc Variation." \
        "This raises an interesting question: **Could the choice of opening be associated with a player's chances of winning?** 🤔"
)

openings()
