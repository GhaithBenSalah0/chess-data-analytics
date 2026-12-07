import pandas as pd 
import streamlit as st
import plotly.express as px
from .data_process import top_openings,top_games

def display_whiteRate(df):
    fig = px.histogram(df,x='white_rating',title='Distribution of White Player Ratings',nbins=30,color_discrete_sequence=['#76ABAE'])
    st.plotly_chart(fig)

def display_blackRate(df) : 
    fig = px.histogram(df,x='black_rating',title='Distribution of Black Player Ratings',nbins=30,color_discrete_sequence=['#1D356D'])
    st.plotly_chart(fig)

def display_ratingCompare(df) : 
    ratings = df.melt(
        value_vars = ['white_rating','black_rating'],
        var_name='Player Color',
        value_name = 'Rating'
    )
    fig = px.histogram(
    ratings,
    x='Rating',
    color='Player Color',
    barmode='overlay',
    nbins=10,
    title='White vs Black Rating Distribution',
    color_discrete_map={
        'white_rating' : '#654D3E',
        'black_rating' : '#8D9059'
    }
)

    st.plotly_chart(fig)




def display_higherRatingWon(df) :
    df['rating_group'] = pd.cut(df['rating_diff'],bins=[0,100,200,300,500]
                                ,labels=['0-100','100-200,200-300','300-500','500+'])

    decisive_games = df[df['winner'] != 'draw']
    highrate_groups = decisive_games.groupby('rating_group')['higher_rated_won'].mean() *100

    fig = px.bar(highrate_groups,title='Higher-Rated Player Win Percentage',
                 color_discrete_sequence=['#2A1A0E']
                 ,labels={
                     "value":"Win Percentage",
                     "rating_group" : "Rating Difference"
                 },
                 )

    st.plotly_chart(fig)

def display_ratingVictory(df) :
    decisive_games = df[df['victory_status'] != 'draw']
    result = pd.crosstab(decisive_games['victory_status'],decisive_games['higher_rated_won'],normalize='index')*100

    fig = px.bar(result,title='Victory Status by Highe-Rated Player Outcome',
                 labels={
                     "value" : "percentage (%)",
                     "victory_status": "Victory Status Of the Game",
                     "higher_rated_won" : "Higher-Rated Player Won"
                 },
                 barmode='group',
                 color_discrete_sequence=['#D98327','#ECE8AF'])

    st.plotly_chart(fig)


def display_whtvsblk(df):

    white_rating = st.slider(
        "Choose white rating",
        min_value=int(df['white_rating'].min()),
        max_value=int(df['white_rating'].max())
    )

    black_rating = st.slider(
        "Choose black rating",
        min_value=int(df['black_rating'].min()),
        max_value=int(df['black_rating'].max())
    )

    st.subheader('Guess Who Wins?')

    user_guess = st.selectbox(
        "Who do you think will win?",
        ['white', 'black', 'draw']
    )

    btn = st.button('Check result')

    if btn:
        game = df.loc[df['white_rating'].between(white_rating-50,white_rating+50) & 
                      df['black_rating'].between(black_rating-50,black_rating+50)]

        if not game.empty:

            selected_game = game.sample(1).iloc[0]

            if selected_game['winner'] == user_guess:
                st.success('You made it!')
            else:
                st.error(
                    f"Wrong! The winner was {selected_game['winner']}."
                )

        else:
            st.warning("No game found with these exact ratings.")

def display_tabOpenings(df) :
    top_ops = top_openings(df)
    top_gms = top_games(df)

    table = pd.crosstab(index=top_gms['opening_name'],columns=top_gms['winner'],normalize='index') * 100
    return table