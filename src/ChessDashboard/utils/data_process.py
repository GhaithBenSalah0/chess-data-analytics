import pandas as pd 
import streamlit as st

def calculate_win_percentage(df,winner) :
    wins = df.loc[df.winner == winner]
    if winner != 'draw' :
        decisive_games = df.loc[df.winner != 'draw']
        percent = (len(wins) / len(decisive_games)) * 100
    else :
        percent = (len(wins) / len(df)) * 100
    

    return round(percent,2)

def top_opening(df) : 
    top_op = df.opening_name.value_counts().head(1).index.item()
    return top_op

def top_openings(df) :
    top_ops = df.opening_name.value_counts().head(10).index
    return top_ops

def top_games(df) :
    openings = top_openings(df)
    tops = df.loc[df.opening_name.isin(openings)]
    return tops


def white_rating_average(df) :
    rate = df.white_rating.mean()
    return round(float(rate),2)


def black_rating_average(df) :
    rate = df.black_rating.mean()
    return round(float(rate),2)







