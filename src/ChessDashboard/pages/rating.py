
import pandas as pd
import streamlit as st
import plotly.express as px
from utils import data_loader,data_process,data_visualization

def rate() :
    chess = data_loader.load_data()
    col1,col2,col3,col4 = st.columns(4) 
    with col1 : 
        col1.metric(
            "Average White Rating",
            data_process.white_rating_average(chess),
            border=True
        )
    with col2:
        col2.metric(
                "Average Black Rating",
                data_process.black_rating_average(chess),
                border=True
        )
    with col3 : 
        col3.metric(
            "Highest Rating",
            chess[['white_rating','black_rating']].max().max(),
            border=True
        )
    with col4 :
        col4.metric(
            "Average Rating Difference",
            round(chess.rating_diff.mean(),
                ),
            border=True
        )
    col1,col2 = st.columns(2)
    with col1.container(border=True) : 
        data_visualization.display_ratingCompare(chess)
    with col2.container(border=True) : 
        st.subheader("Mini Game")
        data_visualization.display_whtvsblk(chess)

    col1,col2 = st.columns(2)
    with col1.container(border=True) :
        data_visualization.display_higherRatingWon(chess)
        st.markdown("Interstingly , when the rating difference between the two players becomes more and more larger , the higher rated player has a big chance to win 😶‍🌫️")
    with col2.container(border=True) :
        data_visualization.display_ratingVictory(chess)
        st.markdown(
    """
    When a game ends in checkmate or resignation, approximately
    65(%) of games are won by the higher-rated player.

    Going beyond statistics, we can consider a possible human factor:
    could psychological pressure or fear of playing against a stronger
    opponent influence the lower-rated player's decisions?

    This is only a hypothesis, as our dataset does not contain
    psychological information about the players. 🤓
    """
        )

    
    white_rating =px.scatter(
    chess,
    x='white_rating',
    y='black_rating',
    title='White Rating vs Black Rating',
    
    )

    
        


    
    
        


rate()