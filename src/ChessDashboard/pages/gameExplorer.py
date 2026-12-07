from typing import Annotated

import pandas as pd
import streamlit as st
import plotly.express as px
from utils import data_loader,data_process

def exploreGame() :
    chess = data_loader.load_data()

    with st.form("game_filters"):

        col1, col2 = st.columns(2)

        with col1:
            white_rating = st.slider(
                "White rating",
                int(chess['white_rating'].min()),
                int(chess['white_rating'].max()),
                value=(int(chess['white_rating'].min()),
                    int(chess['white_rating'].max()))
            )

        with col2:
            black_rating = st.slider(
                "Black rating",
                int(chess['black_rating'].min()),
                int(chess['black_rating'].max()),
                value=(int(chess['black_rating'].min()),
                    int(chess['black_rating'].max()))
            )

        winner = st.multiselect(
            "Who Wins ?",
            chess['winner'].unique()
        )

        status = st.multiselect(
            "How The Game Ends ?",
            chess['victory_status'].unique()
        )

        apply_filters = st.form_submit_button("Apply Filters")

        
        if apply_filters :
            filtered_chess = chess.loc[
                chess['white_rating'].between(*white_rating)&
                chess['black_rating'].between(*black_rating)&
                chess['victory_status'].isin(status)&
                chess['winner'].isin(winner)
                ]
            st.subheader("Game Explorer")
            
            col1, col2, col3 = st.columns(3)

            col1.metric("Games Found", len(filtered_chess))

            col2.metric(
                "Average Turns",
                round(filtered_chess['turns'].mean(), 1)
                if not filtered_chess.empty else 0
            )

            col3.metric(
                "Average Rating Difference",
                round(filtered_chess['rating_diff'].mean(), 1)
                if not filtered_chess.empty else 0
            )

            st.dataframe(filtered_chess, width='stretch')
            


exploreGame()