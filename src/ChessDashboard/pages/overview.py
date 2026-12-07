
import pandas as pd
import streamlit as st
import plotly.express as px
from utils import data_loader,data_process
def details() :
    chess = data_loader.load_data()

    col1,col2,col3 = st.columns(3)
    with col1.container(border=True) :
        
        tot_games = data_loader.total_data(chess)
        st.metric("Total Games",tot_games)

    white_wins = data_process.calculate_win_percentage(chess,'white')
    black_wins = data_process.calculate_win_percentage(chess,'black')
    with col2.container(border=True) :
        
        st.metric('White Wins',f'{white_wins} %',f'{round(white_wins-black_wins,2)} % points higher than Black wins.')
    with col3.container(border=True) :
            
        st.metric('Black Wins',f'{black_wins} %',f'{round(black_wins-white_wins,2)} % points lower than white wins.')

    col1,col2 = st.columns([2,1])
    with col1.container(border=True) :
        "### Dataset Preview"
        
        btn = st.button('Regenerate')
        
        if btn : 
            st.dataframe(chess.sample(5))
    with col2.container(border=True) : 
        "### Distubtion Of Games"
        
        winner_counts = chess['winner'].value_counts().reset_index()

        fig = px.bar(
            winner_counts,
            x='winner',
            y='count',
            labels={
                "winner" : "Winner Color",
                "count" : "Number Of Games"
            },
            
            height=300,
            color="winner",
            color_discrete_map={
                "white" : "#0B132B",
                "black" :"#1C2541",
                "draw" : "#3A506B"
            }
        )
        st.plotly_chart(fig)
        



details()