import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="PitchVision | Football Analytics", page_icon="⚽", layout="wide")

DATA_DIR = Path(__file__).parent / "data"

@st.cache_data
def load_data():
    players = pd.read_csv(DATA_DIR / "players.csv")
    matches = pd.read_csv(DATA_DIR / "matches.csv")
    return players, matches

players, matches = load_data()

st.title("⚽ PitchVision")
st.caption("Football Performance & Analytics Dashboard")
st.markdown("---")

st.sidebar.header("Dashboard filters")
teams = ["All teams"] + sorted(players["team"].unique().tolist())
selected_team = st.sidebar.selectbox("Choose a team", teams)

if selected_team == "All teams":
    filtered_players = players.copy()
else:
    filtered_players = players[players["team"] == selected_team]

total_players = len(filtered_players)
total_goals = int(filtered_players["goals"].sum())
total_assists = int(filtered_players["assists"].sum())
avg_appearances = round(filtered_players["appearances"].mean(), 1) if total_players else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Players", total_players)
c2.metric("Goals", total_goals)
c3.metric("Assists", total_assists)
c4.metric("Avg. appearances", avg_appearances)

st.markdown("## Player performance")
left, right = st.columns(2)

with left:
    if not filtered_players.empty:
        goals_chart = px.bar(
            filtered_players.sort_values("goals", ascending=False),
            x="player", y="goals", color="team",
            title="Goals by player", text_auto=True
        )
        goals_chart.update_layout(xaxis_title="", yaxis_title="Goals")
        st.plotly_chart(goals_chart, use_container_width=True)

with right:
    if not filtered_players.empty:
        position_chart = px.pie(
            filtered_players, names="position", values="appearances",
            title="Appearances by position", hole=0.45
        )
        st.plotly_chart(position_chart, use_container_width=True)

st.markdown("## Compare players")
if len(filtered_players) >= 2:
    names = filtered_players["player"].tolist()
    col_a, col_b = st.columns(2)
    with col_a:
        player_a = st.selectbox("Player 1", names, index=0)
    with col_b:
        player_b = st.selectbox("Player 2", names, index=1 if len(names) > 1 else 0)

    comparison = filtered_players[filtered_players["player"].isin([player_a, player_b])]
    if not comparison.empty:
        compare_chart = px.bar(
            comparison, x="player", y=["goals", "assists"],
            barmode="group", title="Goals and assists comparison"
        )
        st.plotly_chart(compare_chart, use_container_width=True)
else:
    st.info("Choose a team with at least two players to compare players.")

st.markdown("## Match results")
match_view = matches.copy()
match_view["result"] = match_view.apply(
    lambda r: "Home win" if r.home_goals > r.away_goals
    else ("Away win" if r.home_goals < r.away_goals else "Draw"), axis=1
)
st.dataframe(match_view, use_container_width=True, hide_index=True)

st.markdown("## Player data")
st.dataframe(filtered_players, use_container_width=True, hide_index=True)
st.download_button(
    "Download player data as CSV",
    data=filtered_players.to_csv(index=False).encode("utf-8"),
    file_name="pitchvision_players.csv",
    mime="text/csv"
)

st.markdown("---")
st.caption("PitchVision | IBM AGLE student project | Sample data for learning and demonstration")
