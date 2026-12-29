import sqlite3
import pandas as pd
import plotly.express as px
#import matplotlib.pyplot as plt
#import seaborn as sns
import streamlit as st
from streamlit_option_menu import option_menu

# 1. Page Configuration 

st.set_page_config(
    page_title="THE MOVIES DATABASE ANALYTICS",
    page_icon="🎬",
    layout="wide"
)


#------------------------------------------------page design code---------------------------------------#
# Custom CSS for Layout, Centered Orbitron Title, Compact Sidebar & Background
#-------------------------------------------------------------------------------------------------------#
# Custom CSS for Layout, Fonts, Readable Dropdowns & Cinema Theme
page_bg_and_styles = """
<style>
@import url('https://googleapis.com');

html, body, [class*="css"] {
    font-family: 'Montserrat', sans-serif;
    color: #F5F5F5;
}

.block-container {
    padding-top: 0.8rem !important;
    padding-bottom: 1rem !important;
}

[data-testid="stAppViewContainer"] {
    background-image: linear-gradient(rgba(10, 14, 23, 0.88), rgba(10, 14, 23, 0.95)), 
                      url("https://unsplash.com");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

[data-testid="stHeader"] {
    background: rgba(0, 0, 0, 0);
}

/* Compact Sidebar */
[data-testid="stSidebar"] {
    min-width: 280px !important;
    max-width: 280px !important;
    
    background-color: #0D1117;
    border-right: 1px solid #2A2E39;
}

/* Centered Single-Line Main Title */
.movie-title-container {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 10px;
    margin-top: -18px;
    margin-bottom: 2px;
    width: 100%;
}

.movie-icon {
    font-size: 28px;
}

.movie-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: 2px;
    white-space: nowrap;
    background: linear-gradient(90deg, #E50914 0%, #F5C518 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    padding: 0;
    line-height: 1.1;
}

.movie-subtitle {
    font-family: 'Montserrat', sans-serif;
    font-size: 13px;
    color: #A0AAB5;
    text-align: center;
    margin-top: 0px;
    margin-bottom: 10px;
}

/* Section Headers */
.filter-section-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: #F5C518;
    margin-top: -5px;
    margin-bottom: 6px;
    letter-spacing: 1px;
}

/* Dark Readable Text Inside Genre & Language Dropdowns */
div[data-baseweb="select"] > div {
    background-color: #F8FAFC !important;
    border: 1px solid #F5C518 !important;
    border-radius: 8px !important;
    color: #111827 !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] input,
div[data-baseweb="select"] div {
    color: #111827 !important;
    font-weight: 600 !important;
}

ul[data-baseweb="menu"] {
    background-color: #F8FAFC !important;
}

ul[data-baseweb="menu"] li {
    color: #111827 !important;
    font-weight: 500 !important;
}

ul[data-baseweb="menu"] li:hover {
    background-color: #FDE68A !important;
    color: #000000 !important;
}

/* Selected Genre Tags */
span[data-baseweb="tag"] {
    background-color: #E50914 !important;
    color: #FFFFFF !important;
}
span[data-baseweb="tag"] span {
    color: #FFFFFF !important;
}

/* Widget Labels */
div[data-testid="stWidgetLabel"] p {
    color: #F5F5F5 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    margin-bottom: 2px !important;
}

/* Slider Accent Color */
div[data-testid="stSlider"] div[role="slider"] {
    background-color: #E50914 !important;
    border-color: #F5C518 !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: #161B22;
    border: 1px solid #2A2E39;
    border-left: 4px solid #F5C518;
    padding: 8px 14px;
    border-radius: 8px;
}

[data-testid="stMetricLabel"] {
    font-size: 13px !important;
    color: #A0AAB5 !important;
}

[data-testid="stMetricValue"] {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 20px !important;
    color: #F5C518 !important;
}

/* Action & Download Buttons */
div.stButton > button, div.stDownloadButton > button {
    background-color: #161B22;
    color: #F5C518;
    border: 1px solid #F5C518;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    padding: 0.4rem 0.9rem;
}

div.stButton > button:hover, div.stDownloadButton > button:hover {
    background-color: #E50914;
    color: #FFFFFF;
    border-color: #E50914;
}

/* Full-Width Table Border */
[data-testid="stDataFrame"] {
    border: 2px solid #30363D;
    border-radius: 10px;
    overflow: hidden;
    background-color: #0D1117;
}
</style>
"""


st.markdown(page_bg_and_styles, unsafe_allow_html=True)

# Centered Single-Line Title & Subtitle
st.markdown(
    """
    <div class="movie-title-container">
        <span class="movie-icon">🎬</span>
        <h1 class="movie-title">THE MOVIE DATABASE ANALYTIC</h1>
    </div>
    <p class="movie-subtitle">Explore box office trends, ratings, genres, and custom SQL/data queries.</p>
    """,
    unsafe_allow_html=True,
)

#----------------------------------------------------------------------------------------------------------------#

st.markdown("""
<style>
    /* 1. Brighten Widget Labels (Genre, Language, Release Year, Minimum Rating) */
    div[data-testid="stWidgetLabel"] p {
        color: #F8FAFC !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
        margin-bottom: 2px !important;
    }

    /* 2. Brighten Subheader ("Filtered Movie Results") */
    div[data-testid="stHeading"] h3 {
        color: #F8FAFC !important;
        font-size: 1.15rem !important;
        padding-top: 0.25rem !important;
        padding-bottom: 0.25rem !important;
    }

    /* 3. Compact Filter Inputs & Sliders */
    div[data-testid="stMultiSelect"], 
    div[data-testid="stSelectbox"], 
    div[data-testid="stSlider"] {
        margin-bottom: -10px !important;
    }

    /* Brighten Slider Min/Max Tick Values */
    div[data-testid="stSliderTickBarMin"],
    div[data-testid="stSliderTickBarMax"] {
        color: #CBD5E1 !important;
        font-size: 0.78rem !important;
    }

    /* 4. Compact & Brighten "Matching Movies" Metric */
    div[data-testid="stMetric"] {
        background-color: #1E293B;
        border: 1px solid #334155;
        padding: 8px 14px !important;
        border-radius: 6px;
    }
    div[data-testid="stMetricLabel"] p {
        color: #94A3B8 !important;
        font-size: 0.85rem !important;
    }
    div[data-testid="stMetricValue"] div {
        color: #FBBF24 !important; /* Gold highlight for count */
        font-size: 1.35rem !important;
        line-height: 1.2 !important;
    }
</style>
""", unsafe_allow_html=True)


# Full names for the language codes in movies.csv
LANGUAGE_NAMES = {
    "lv": "Latvian",
    "en": "English",
    "hi": "Hindi",
    "ta": "Tamil",
    "ja": "Japanese",
    "fr": "French",
    "it": "Italian",
    "es": "Spanish",
    "de": "German",
    "ko": "Korean",
    "cn": "Cantonese",
    "zh": "Chinese",
    "ru": "Russian",
    "pt": "Portuguese",
    "da": "Danish",
    "sv": "Swedish",
    "id": "Indonesian",
    "pl": "Polish",
    "tr": "Turkish",
    "fi": "Finnish",
    "el": "Greek",
    "sr": "Serbian",
}



#----------------------------------------------------------------------------------------#
# Text values that really mean "no value"
placeholders = ["", " ", "?", "-", "N/A", "n/a", "null", "NULL"]
#----------------------------------------------------------------------------------------#


#========================================================================================#
#Read the CSV files and data normalization using pandas library
#========================================================================================#
def create_database():
    movies = pd.read_csv("data/movies.csv", na_values=placeholders)
    genres = pd.read_csv("data/genres.csv", na_values=placeholders)
    movie_genres = pd.read_csv("data/movie_genres.csv", na_values=placeholders)
    cast = pd.read_csv("data/cast.csv", na_values=placeholders)
    crew = pd.read_csv("data/crew.csv", na_values=placeholders)
    keywords = pd.read_csv("data/movie_keywords.csv", na_values=placeholders)

#================================# Remove duplicate rows#================================#        
    # ------------------------------------------
    # REMOVE DUPLICATE RECORDS
    # ------------------------------------------
    movies = movies.drop_duplicates(subset="movie_id")
    genres = genres.drop_duplicates()
    movie_genres = movie_genres.drop_duplicates()
    cast = cast.drop_duplicates(subset=["movie_id", "person_id", "character_name"])
    crew = crew.drop_duplicates(subset=["movie_id", "person_id", "job"])
    keywords = keywords.drop_duplicates()
    
#========================================================================================#   
    
    
#===================================#Handle nulls and data types#========================#
    # ------------------------------------------
    # HANDLE UNKNOWN BUDGET AND REVENUE
    # ------------------------------------------
    movies = movies.copy()
    #movies["budget"] = movies["budget"].mask(movies["budget"] == 0)
    movies["budget"] = movies["budget"].mask(movies["budget"] == 0).astype(float)    # 0 -> missing
    #movies["revenue"] = movies["revenue"].mask(movies["revenue"] == 0)
    movies["revenue"] = movies["revenue"].mask(movies["revenue"] == 0).astype(float)

    # ------------------------------------------
    # EXTRACT RELEASE YEAR
    # ------------------------------------------
    
    release_dates = pd.to_datetime(movies["release_date"],errors="coerce")
    
    movies["release_date"] = release_dates.dt.strftime("%Y-%m-%d")
    #movies["release_year"] = release_dates.dt.year.astype("Int64")
    movies["release_year"] = pd.to_datetime(movies["release_date"], errors="coerce", format="mixed").dt.year.astype("Int64")
    
    for col in ["movie_id", "runtime", "vote_count"]:
            movies[col] = movies[col].astype("int64")
#========================================================================================#   
      
 
      
   
    # Keep only rows that belong to a movie in our movies table
    movie_genres = movie_genres[movie_genres["movie_id"].isin(movies["movie_id"])]
    cast = cast[cast["movie_id"].isin(movies["movie_id"])]
    crew = crew[crew["movie_id"].isin(movies["movie_id"])]
    keywords = keywords[keywords["movie_id"].isin(movies["movie_id"])]

    
    
    
#=================================Remove orphaned rows=================================#
     
    valid_movie_ids = set(movies["movie_id"].dropna())
    for name, df in {
        "movie_genres": movie_genres,
        "cast": cast,
        "crew": crew,
        "keywords": keywords
        }.items():
        orphan_count = (~df["movie_id"].isin(valid_movie_ids)).sum()
#=================================Remove orphaned rows=================================#
        

#=====================================================================================#

#=====================================================================================#
# Save all tables in the database
#=====================================================================================#
        
    con = sqlite3.connect("data/movies.db")
    movies.to_sql("movies", con, if_exists="replace", index=False)
    genres.to_sql("genres", con, if_exists="replace", index=False)
    movie_genres.to_sql("movie_genres", con, if_exists="replace", index=False)
    cast.to_sql("movie_cast", con, if_exists="replace", index=False)
    crew.to_sql("crew", con, if_exists="replace", index=False)
    keywords.to_sql("keywords", con, if_exists="replace", index=False)
    con.close()
#=====================================================================================#

#=====================================================================================#
# Run one SQL query and get the result as a table
#=====================================================================================#
def run_query(sql):
    con = sqlite3.connect("data/movies.db")
    result = pd.read_sql(sql, con)
    con.close()
    return result
#=====================================================================================#


#=====================================================================================#
create_database()
movies = run_query("SELECT * FROM movies")
genre_table = run_query("""
    SELECT mg.movie_id, g.genre_name
    FROM movie_genres mg
    JOIN genres g ON mg.genre_id = g.genre_id
""")
cast = run_query("SELECT movie_id, person_id FROM movie_cast")
#=====================================================================================#


# 4. Initialize Session State Defaults
#if movies["release_year"].isna().all():
#    st.error(f"No release years found. Rows in movies table: {len(movies)}")
#    st.dataframe(movies.head())
#    st.stop()

movies["release_year"] = pd.to_numeric(movies["release_year"], errors="coerce")
first_year = int(movies["release_year"].min())

last_year = int(movies["release_year"].max())

if "genres" not in st.session_state:
    st.session_state["genres"] = []
if "years" not in st.session_state:
    st.session_state["years"] = (first_year, last_year)
if "rating" not in st.session_state:
    st.session_state["rating"] = 0.0
if "language" not in st.session_state:
    st.session_state["language"] = "All"

def reset_filters():
    st.session_state["genres"] = []
    st.session_state["years"] = (first_year, last_year)
    st.session_state["rating"] = 0.0
    st.session_state["language"] = "All"

def get_filtered_movies():
    df = movies[movies["release_year"].between(
        st.session_state["years"][0], st.session_state["years"][1]
    )]
    df = df[df["vote_average"] >= st.session_state["rating"]]

    if st.session_state["genres"]:
        ids = genre_table[genre_table["genre_name"].isin(st.session_state["genres"])]["movie_id"]
        df = df[df["movie_id"].isin(ids)]

    if st.session_state["language"] != "All":
        df = df[df["original_language"] == st.session_state["language"]]

    return df


def show_filters(title):
    title_col, reset_col = st.columns([6, 1], vertical_alignment="center")
    title_col.markdown(f'<div class="filter-section-title">{title}</div>', unsafe_allow_html=True)
    reset_col.button("🔄 RESET", on_click=reset_filters, width="content")

    col1, col2, col3, col4 = st.columns([1.4, 1.1, 1.2, 1.2])
    col1.multiselect("Genre", sorted(genre_table["genre_name"].dropna().unique()), key="genres")
    languages = sorted(movies["original_language"].dropna().unique(),
                       key=lambda code: LANGUAGE_NAMES.get(code, code))
    col2.selectbox("Language", ["All", *languages], key="language",
                   format_func=lambda code: LANGUAGE_NAMES.get(code, code))
    col3.slider("Release Year", first_year, last_year, key="years")
    col4.slider("Minimum Rating", 0.0, 10.0, step=0.5, key="rating")


def draw(container, fig):
    fig.update_layout(height=420, margin=dict(l=10, r=10, t=50, b=10))
    container.plotly_chart(fig, width="stretch")


def ranked_bar(data, x, y, title, color):
    """Horizontal bar chart with the largest value on top."""
    fig = px.bar(data, x=x, y=y, orientation="h", title=title,
                 color_discrete_sequence=[color])
    fig.update_yaxes(autorange="reversed", title=None, type="category")
    return fig



def dashboard_page():
    st.subheader("📊 Box Office & Ratings Dashboard")

    
    # Initialize session state BEFORE creating widgets
    default_values = {
        "genres": [],
        "years": (2000, 2025),
        "language": "All",
        "rating": 0.0
    }

    for key, value in default_values.items():
        if key not in st.session_state:
            st.session_state[key] = value

#   selected_genres = st.multiselect("Select Genres",options=available_genres,key="genres")


    show_filters("🎛️ Dashboard Filters")
    filtered = get_filtered_movies()   # uses the choices made on the FILTERS page

    if filtered.empty:
        st.warning("No movies match these filters.")
        return

    cast = run_query("SELECT movie_id, person_id FROM movie_cast")
    selected_genres = genre_table[genre_table["movie_id"].isin(filtered["movie_id"])]
    selected_cast = cast[cast["movie_id"].isin(filtered["movie_id"])]

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total movies", f"{len(filtered):,}")
    col2.metric("Genres", selected_genres["genre_name"].nunique())
    col3.metric("Actors", f"{selected_cast['person_id'].nunique():,}")
    col4.metric("Average rating", f"{filtered['vote_average'].mean():.2f}")

    # Charts
    top10 = filtered.sort_values("revenue", ascending=False).head(10)
    st.plotly_chart(px.bar(top10, x="title", y="revenue", title="Top 10 movies by revenue"))

    genre_count = selected_genres["genre_name"].value_counts().reset_index()
    st.plotly_chart(px.bar(genre_count, x="genre_name", y="count", title="Movies per genre"))

    st.plotly_chart(px.scatter(filtered, x="budget", y="revenue", hover_name="title",
                               title="Budget vs revenue"))

    # Text insight
    money = selected_genres.merge(filtered[["movie_id", "revenue"]], on="movie_id")
    total = money.groupby("genre_name")["revenue"].sum()
    if total.sum() > 0:
        st.info(f"The highest grossing genre in this selection is {total.idxmax()}.")

    # DEFAULTS = {"genres": [], "years": (first_year, last_year), "rating": 0.0, "language": "All"}

    #for key, value in DEFAULTS.items():
    #    st.session_state[key] = st.session_state.get(key, value)

    names = list(queries)
    # Question 9 returns only the winner, so drop LIMIT 1 to compare all genres
    data = [run_query(queries[n][0].replace("LIMIT 1\n", "\n") if n.startswith("9.") else queries[n][0])
            for n in names]

    cells = []
    for _ in range(5):
        cells.extend(st.columns(2))

    for number, (cell, name, df) in enumerate(zip(cells, names, data), start=1):
        if df.empty:
            cell.warning(f"{name}: no results.")
            continue

        if number == 1:
            per_year = df["release_date"].str[:4].value_counts().sort_index().reset_index()
            fig = px.line(per_year, x="release_date", y="count", markers=True, title=name)
            fig.update_xaxes(type="category", title="Release year")

        elif number == 2:
            fig = ranked_bar(df, "revenue", "title", name, "#F5C518")

        elif number == 3:
           fig = px.bar(df, x="genre_name", y=["avg_budget", "avg_revenue"],barmode="group", title=name)

        elif number == 4:
            fig = ranked_bar(df, "movie_count", "actor_name", name, "#E50914")

        elif number == 5:
            fig = ranked_bar(df.head(15), "movie_count", "person_name", name + " (top 15)", "#38BDF8")

        elif number == 6:
            fig = px.treemap(df, path=["keyword_name"], values="movie_count", title=name)

        elif number == 7:
            fig = px.bar(df.head(15), x="title", y=["budget", "revenue"], barmode="group", title=name + " (top 15 by budget)")

        elif number == 8:
            fig = ranked_bar(df.head(15), "movie_count", "actor_name", name + " (top 15)", "#A78BFA")

        elif number == 9:
            df["highlight"] = ["Highest"] + ["Other"] * (len(df) - 1)
            fig = px.bar(df, x="genre_name", y="avg_rating", color="highlight",
                         hover_data=["movie_count"], title=name,
                         color_discrete_map={"Highest": "#F5C518", "Other": "#475569"})
            fig.update_layout(showlegend=False)
        else:
            fig = ranked_bar(df, "keyword_count", "title", name, "#34D399")

        draw(cell, fig)



#Sidebar Option Menu
with st.sidebar:
    selected = option_menu(
        menu_title="MAIN MENU",
        options=["HOME", "FILTERS", "DASHBOARD", "QUERY EXPLORER"],
        icons=["house-fill", "funnel-fill", "bar-chart-line-fill", "search"],
        menu_icon="film",
        default_index=0,
        styles={
            "container": {
                "padding": "8px!important",
                "background-color": "#161B22",
                "border-radius": "10px",
            },
            "menu-title": {
                "white-space": "nowrap",
                "font-family": "'Orbitron', sans-serif",
                "font-size": "16px",
                "font-weight": "700",
                "letter-spacing": "1.5px",
                "color": "#F5C518",
            },
            "menu-icon": {"color": "#E50914", "font-size": "18px"},
            "icon": {"color": "#F5C518", "font-size": "16px"},
            "nav-link": {
                "white-space": "nowrap",
                "font-family": "'Montserrat', sans-serif",
                "font-size": "13px",
                "font-weight": "600",
                "text-align": "left",
                "margin": "4px 0px",
                "padding": "8px 10px",
                "color": "#E6EDF3",
                "border-radius": "8px",
                "--hover-color": "#262C36",
            },
            "nav-link-selected": {
                "background-color": "#E50914",
                "color": "#FFFFFF",
                "font-weight": "700",
            },
        },
    )

# ---------- SQL questions for the Query Explorer ----------
# Each entry has: question -> (SQL, column for chart labels, column for chart values)
queries = {
    "1. Action movies released after 2015": ("""
        SELECT title, release_date
        FROM movies
        JOIN movie_genres USING (movie_id)
        JOIN genres USING (genre_id)
        WHERE genre_name = 'Action' AND release_year > 2015
        ORDER BY release_date, title
    """, None, None),
    
    "2. Top 10 highest-grossing movies": ("""
        SELECT title, revenue, GROUP_CONCAT(genre_name, ', ') AS genres
        FROM movies
        LEFT JOIN movie_genres USING (movie_id)
        LEFT JOIN genres USING (genre_id)
        GROUP BY movie_id
        ORDER BY revenue DESC
        LIMIT 10
    """, "title", "revenue"),
    
    "3. Average budget and revenue by genre": ("""
        SELECT genre_name,
        ROUND(AVG(budget)) AS avg_budget,
        ROUND(AVG(revenue)) AS avg_revenue
        FROM movies
        JOIN movie_genres USING (movie_id)
        JOIN genres USING (genre_id)
        GROUP BY genre_name
        ORDER BY avg_revenue DESC
    """, "genre_name", "avg_revenue"),
    
    "4. Top 10 actors by number of movies": ("""
        SELECT actor_name, COUNT(DISTINCT movie_id) AS movie_count
        FROM movie_cast
        GROUP BY person_id
        ORDER BY movie_count DESC, actor_name
        LIMIT 10
    """, "actor_name", "movie_count"),
    
    "5. Directors with more than 3 movies": ("""
        SELECT person_name, COUNT(DISTINCT movie_id) AS movie_count
        FROM crew
        WHERE job = 'Director'
        GROUP BY person_id
        HAVING movie_count > 3
        ORDER BY movie_count DESC, person_name        
    """, "person_name", "movie_count"),
    
    "6. Top 10 keywords": ("""
        SELECT keyword_name, COUNT(DISTINCT movie_id) AS movie_count
        FROM keywords
        GROUP BY keyword_id
        ORDER BY movie_count DESC, keyword_name
        LIMIT 10        
    """, "keyword_name", "movie_count"),
    
    "7. High budget but low revenue": ("""
        SELECT title, budget, revenue
        FROM movies
        WHERE budget > (SELECT AVG(budget) FROM movies)
        AND revenue < (SELECT AVG(revenue) FROM movies)
        ORDER BY budget DESC, title
    """, "title", "budget"),
    
    "8. Actors directed by Christopher Nolan": ("""
        SELECT actor_name, COUNT(DISTINCT movie_id) AS movie_count
        FROM movie_cast
        JOIN crew USING (movie_id)
        WHERE job = 'Director' AND person_name = 'Christopher Nolan'
        GROUP BY movie_cast.person_id
        ORDER BY movie_count DESC, actor_name
    """, "actor_name", "movie_count"),
    
    "9. Highest rated genre (at least 20 movies)": ("""
        SELECT genre_name,
        ROUND(AVG(vote_average), 2) AS avg_rating,
        COUNT(*) AS movie_count
        FROM movies
        JOIN movie_genres USING (movie_id)
        JOIN genres USING (genre_id)
        GROUP BY genre_name
        HAVING COUNT(*) >= 20
        ORDER BY AVG(vote_average) DESC
        LIMIT 1
    """, "genre_name", "avg_rating"),
    
    "10. Movies with the most keywords": ("""
        SELECT title, COUNT(*) AS keyword_count
        FROM movies
        JOIN keywords USING (movie_id)
        GROUP BY movie_id
        ORDER BY keyword_count DESC, title
        LIMIT 10
    """, "title", "keyword_count"),
}


# 5. Page Routing Based on Selection
if selected == "HOME":
    st.subheader("🏠 Welcome to the Movie Analytics Hub")
#   st.write("Select an option from the sidebar to filter movies, view visual dashboards, or run custom queries.")
    st.write(":rainbow[Select an option from the sidebar to filter movies, view visual dashboards, or run custom queries.]")
    st.divider()

    col1, col2, col3 = st.columns(3)
    for col, label, value in [
        (col1, "Total Films", "2,503"),
        (col2, "Performers", "11,300"),
        (col3, "Category", "19"),
    ]:
        col.markdown(f":gray[{label}]", text_alignment="center")
        col.markdown(f"## :blue[{value}]", text_alignment="center")

    st.divider()

    # Feature cards
    col1, col2, col3 = st.columns(3)

        # Feature cards
    cards = [
        (":blue[:material/filter_alt:] Filter Movies", "Search by genre, rating, votes or duration."),
        ("📊 Dashboard", "See charts of genres, ratings and votes."),
        ("🧮 Custom Query", "Run your own queries on the data."),
    ]

    for col, (title, text) in zip(st.columns(3), cards):
        with col:
            with st.container(border=True, height=150):
                st.subheader(title, text_alignment="center")
                st.markdown(f":blue[{text}]", text_alignment="center")

#=========================================================================================#


elif selected == "FILTERS":

    title_col, reset_col = st.columns([6, 1], vertical_alignment="center")
    title_col.markdown('<div class="filter-section-title">🎬 Movies Finder</div>', unsafe_allow_html=True)
    reset_col.button("🔄 Reset", on_click=reset_filters, width="content")
 
    col1, col2, col3, col4 = st.columns([1.4, 1.1, 1.2, 1.2])
    col1.multiselect("Genre", sorted(genre_table["genre_name"].dropna().unique()), key="genres")
    languages = sorted(movies["original_language"].dropna().unique(),
                       key=lambda code: LANGUAGE_NAMES.get(code, code))
    col2.selectbox("Language", ["All", *languages], key="language",
                   format_func=lambda code: LANGUAGE_NAMES.get(code, code))
    col3.slider("Release Year", first_year, last_year, key="years")
    col4.slider("Minimum Rating", 0.0, 10.0, step=0.5, key="rating")
 
    table = get_filtered_movies()[["title", "release_year", "original_language", "vote_average"]].copy()
    table.columns = ["Movie Title", "Year", "Language", "Rating"]
    table["Language"] = table["Language"].replace(LANGUAGE_NAMES)
    table["Year"] = table["Year"].astype("Int64")
 
    st.markdown("<hr style='margin: 10px 0; border-color: #334155;'>", unsafe_allow_html=True)
 
    # Heading, count and export button in one row, ABOVE the table
    head_col, count_col, export_col = st.columns([4, 1.8, 1.2], vertical_alignment="center")
    head_col.subheader("🎞️ Filtered Movie Results")
    count_col.markdown(
        f"<div style='text-align:right; white-space:nowrap; color:#FFFFFF;'>🎬 Matching Movies :   "
        f"<b style='font-size:1.2rem; color:#FBBF24;'>{len(table):,}</b></div>",
        unsafe_allow_html=True,
    )
    export_col.download_button(
        "📥 Export CSV",
        data=table.to_csv(index=False).encode("utf-8"),
        file_name="filtered_movies.csv",
        mime="text/csv",
        width="content",
    )
 
    if table.empty:
        st.warning("No movies found. Please change the filter conditions.")
        #return
 
     
    st.dataframe(
        table,
        width="stretch",
        hide_index=True,
        height=420,
        column_config={
            "Movie Title": st.column_config.TextColumn("🎞️ Movie Title", width="large"),
            "Year": st.column_config.NumberColumn("📅 Release Year", format="%d", width="small"),
            "Language": st.column_config.TextColumn("🌐 Language", width="medium"),
            "Rating": st.column_config.NumberColumn("⭐ Rating", format="%.1f / 10", width="small"),
        },
    )         
#===================================================================================================#


#===================================================================================================#

elif selected == "DASHBOARD":
    dashboard_page() 
#===================================================================================================#
       
    
    
#===================================================================================================#

elif selected == "QUERY EXPLORER":
    st.subheader("🔍 Custom Database Query")
    st.write("Build your search bar or SQL query runner here.")
    
    #st.title(":blue[Query Explorer]")
    question = st.selectbox("Choose a question", list(queries))
    sql, label, value = queries[question]
    result = run_query(sql)

    st.dataframe(result)

    if question.startswith("1."):
        # Count the movies released in each year
        per_year = result["release_date"].str[:4].value_counts().sort_index().reset_index()
        st.plotly_chart(px.bar(per_year, x="release_date", y="count", title="Movies per year"))
        st.info(f"{len(result)} Action movies were released after 2015.")
    elif len(result) == 0:
        st.warning("No results.")
    else:
        st.plotly_chart(px.bar(result.head(15), x=label, y=value))
        top = result.iloc[0]
        st.info(f"Top result: {top[label]} ({value.replace('_', ' ')}: {top[value]:,.2f})")

    with st.expander("Show the SQL"):
        st.code(sql, language="sql")
    #===================================================================================================#

