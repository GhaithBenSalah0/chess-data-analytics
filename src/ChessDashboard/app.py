import streamlit as st

st.set_page_config(
    
    page_title="Chess Dashboard",
    page_icon="♟️",
    layout="wide"
)

overview = st.Page(
    "pages/overview.py",
    title="Overview",
    default=True
)
rating = st.Page(
    "pages/rating.py",
    title="Rating"
)
gameExplorer = st.Page("pages/gameExplorer.py",title="Game Explorer")

opening = st.Page("pages/openings.py",title="Openings")
pg = st.navigation([overview,rating,opening,gameExplorer])

pg.run()