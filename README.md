# Chess Data Analytics Dashboard

An interactive data analytics project exploring chess games, player ratings, winning patterns and opening strategies using Python and Streamlit.
Link : https://chesslytics.streamlit.app/

## Project Overview

This project analyzes a dataset of chess games to discover patterns and investigate the factors associated with game outcomes.

The analysis follows the CRISP-DM methodology, covering business understanding, data understanding, data preparation and data analysis.

An interactive Streamlit dashboard was developed to make the findings accessible through visualizations and interactive filters.

## Objectives

- Analyze the distribution of chess game outcomes.
- Investigate the relationship between player ratings and winning probabilities.
- Compare White and Black player performance.
- Explore the popularity and performance of chess openings.
- Provide an interactive interface to explore historical chess games.

## Dashboard Features

### 1. Overview
- General dataset statistics.
- Distribution of game winners.
- Victory status analysis.
- Dataset preview.

### 2. Rating Analysis
- White and Black rating distributions.
- Rating difference analysis.
- Higher-rated player performance.
- Interactive Guess Who Wins? game.

### 3. Opening Analysis
- Most frequently played openings.
- Opening popularity.
- Opening performance comparisons.

### 4. Game Explorer
- Filter games by player ratings.
- Explore winners and victory statuses.
- Search games using different criteria.
- Display matching historical games.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook

## Methodology

The project follows the CRISP-DM methodology:

1. Business Understanding
2. Data Understanding
3. Data Preparation
4. Data Analysis

The project focuses on exploratory data analysis and statistical investigation. It does not use machine learning models.

## Installation

Clone the repository:

```bash
git clone https://github.com/GhaithBenSalah0/chess-data-analytics.git
```

Navigate to the project:

```bash
cd chess-data-analytics
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run src/ChessDashboard/app.py
```

## Screenshots

### Overview
![Overview](src/screenshots/overview.png)

### Rating Analysis
![Rating Analysis](src/screenshots/rating_analysis(1).png)
![Rating Analysis](src/screenshots/rating_analysis(2).png)
### Opening Analysis
![Opening Analysis](src/screenshots/openings(1).png)
![Opening Analysis](src/screenshots/openings(2).png)
### Game Explorer
![Game Explorer](src/screenshots/game_explorer(1).png)
![Game Explorer](src/screenshots/game_explorer(2).png)
## Key Findings

- **Winning Percentage by Player Color:** Comparison of White and Black winning percentages to explore whether playing with White provides a noticeable advantage.

- **Impact of Rating Differences on Game Outcomes:** Analysis of the relationship between the rating gap between opponents and the likelihood of the higher-rated player winning.

- **Most Popular Chess Openings:** Identification and comparison of the most frequently played chess openings to highlight players' preferred opening strategies.


## Limitations

Although this project provides insights into chess games and player performance, some limitations affected the scope of the analysis:

- **Missing game duration information:** The dataset contains two timestamp columns, `created_at` and `last_move_at`. However, both columns contain identical values in the available records. Consequently, calculating the actual duration of each game was not possible, and the relationship between game duration and match outcomes could not be investigated.

- **No Machine Learning modeling:** The project focused on data understanding, preparation, exploration, and visualization using the CRISP-DM methodology. The Modeling phase was not implemented. Therefore, no Machine Learning algorithms were developed or evaluated to predict game outcomes.

- **Limited predictive capabilities:** Since the project relies on descriptive and exploratory data analysis rather than predictive modeling, its findings identify statistical patterns and relationships but cannot be used as a trained model to predict the winner of future games.

These limitations provide opportunities for future improvements, such as using a dataset with reliable game duration information and extending the project with a Machine Learning phase to build and evaluate predictive models.

## Author

Ghaith Ben Salah

Computer Science Student

GitHub: [GhaithBenSalah0](https://github.com/GhaithBenSalah0)
