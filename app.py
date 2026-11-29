import html
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# PitchVision | Football Analytics
# A polished, browser-hosted Streamlit dashboard.
# The CSV files stay in the repository root beside this file.
# -----------------------------------------------------------------------------

st.set_page_config(
    page_title="PitchVision | Football Intelligence",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_DIR = Path(__file__).parent

# --- Visual system ------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --pv-bg: #080d17;
    --pv-panel: #101827;
    --pv-panel-2: #111f30;
    --pv-line: rgba(160, 183, 213, .13);
    --pv-muted: #91a1b8;
    --pv-text: #eef4ff;
    --pv-cyan: #4de2d0;
    --pv-blue: #5a8cff;
    --pv-lime: #b8f36b;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background:
      radial-gradient(ellipse at 84% 0%, rgba(42, 105, 164, .18), transparent 32%),
      radial-gradient(ellipse at 6% 20%, rgba(40, 186, 169, .09), transparent 28%),
      var(--pv-bg);
    color: var(--pv-text);
}
[data-testid="stHeader"] { background: rgba(8, 13, 23, .72); }
[data-testid="stToolbar"] { right: 1.5rem; }
.block-container { max-width: 1480px; padding-top: 2rem; padding-bottom: 3rem; }

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1625 0%, #0a111d 100%);
    border-right: 1px solid var(--pv-line);
}
section[data-testid="stSidebar"] > div { padding-top: 1.5rem; }
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: var(--pv-muted); }

h1, h2, h3, [data-testid="stMetricValue"] {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -.035em;
}
h1 { color: var(--pv-text) !important; font-weight: 700 !important; }
h2, h3 { color: #e8f0ff !important; }
p, label, .stCaption { color: var(--pv-muted); }

/* Sidebar navigation and inputs */
.stRadio [role="radiogroup"] { gap: .35rem; }
.stRadio [role="radio"] {
    background: rgba(255,255,255,.025);
    border: 1px solid transparent;
    padding: .65rem .8rem;
    border-radius: 12px;
}
.stRadio [role="radio"]:hover { background: rgba(77,226,208,.07); border-color: rgba(77,226,208,.2); }
.stSelectbox > div > div, .stMultiSelect > div > div, .stDateInput > div > div {
    background: #111c2c !important;
    border-color: var(--pv-line) !important;
    border-radius: 11px !important;
}
[data-baseweb="select"] * { color: var(--pv-text) !important; }

/* Metric cards */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(20,33,51,.95), rgba(13,23,37,.96));
    border: 1px solid var(--pv-line);
    border-radius: 17px;
    padding: 18px 20px;
    box-shadow: 0 12px 34px rgba(0,0,0,.16);
    min-height: 118px;
}
div[data-testid="stMetricLabel"] { color: #9cacc2 !important; font-size: .82rem; }
div[data-testid="stMetricValue"] { color: #f2f7ff !important; font-size: 2rem; font-weight: 700; }
div[data-testid="stMetricDelta"] { font-size: .76rem; }

/* Containers, charts, tables */
div[data-testid="stPlotlyChart"] {
    background: linear-gradient(150deg, rgba(16,24,39,.8), rgba(11,19,31,.72));
    border: 1px solid var(--pv-line);
    border-radius: 17px;
    padding: 9px 10px 0 10px;
}
div[data-testid="stDataFrame"] {
    border: 1px solid var(--pv-line);
    border-radius: 14px;
    overflow: hidden;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: var(--pv-line) !important;
    border-radius: 16px !important;
    background: rgba(16,24,39,.58);
}
.stButton > button, .stDownloadButton > button {
    background: linear-gradient(100deg, #4de2d0, #82edb0);
    color: #07151b !important;
    border: 0;
    border-radius: 11px;
    font-weight: 700;
    padding: .55rem 1rem;
    transition: transform .18s ease, filter .18s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover { transform: translateY(-1px); filter: brightness(1.05); }
hr { border-color: var(--pv-line); }

.pv-brand { display:flex; align-items:center; gap:11px; margin-bottom: 1.4rem; }
.pv-mark {
    width:42px; height:42px; border-radius:14px; display:flex; align-items:center; justify-content:center;
    background: linear-gradient(140deg, rgba(77,226,208,.22), rgba(90,140,255,.22));
    border: 1px solid rgba(77,226,208,.35); font-size:22px;
}
.pv-brand-name { color:#eff7ff; font:700 18px 'Space Grotesk',sans-serif; letter-spacing:-.04em; }
.pv-brand-sub { color:#8394aa; font-size:10px; letter-spacing:.16em; text-transform:uppercase; margin-top:1px; }
.pv-hero {
    position:relative; overflow:hidden; padding:26px 28px; border-radius:21px;
    border:1px solid rgba(104,178,215,.2);
    background: linear-gradient(110deg, rgba(18,41,58,.96), rgba(15,27,47,.94) 58%, rgba(23,42,67,.92));
    box-shadow: 0 20px 50px rgba(0,0,0,.18); margin-bottom: 22px;
}
.pv-hero:after {
    content:'⚽'; position:absolute; right:34px; top:-30px; font-size:155px; opacity:.055;
    transform:rotate(-18deg); pointer-events:none;
}
.pv-eyebrow { color:var(--pv-cyan); font-size:11px; font-weight:700; letter-spacing:.18em; text-transform:uppercase; }
.pv-hero-title { color:#f1f7ff; font:700 clamp(25px,3vw,37px) 'Space Grotesk',sans-serif; letter-spacing:-.055em; margin:7px 0 5px; }
.pv-hero-copy { color:#a8b8cc; font-size:13px; max-width:650px; }
.pv-status { display:inline-flex; align-items:center; gap:7px; border-radius:99px; padding:6px 10px; background:rgba(184,243,107,.09); border:1px solid rgba(184,243,107,.18); color:#c8f58e; font-size:11px; font-weight:600; }
.pv-dot { width:6px; height:6px; background:#b8f36b; border-radius:50%; box-shadow:0 0 9px #b8f36b; }
.pv-section-head { display:flex; justify-content:space-between; align-items:end; gap:10px; margin: 24px 0 12px; }
.pv-section-title { color:#edf4ff; font:600 19px 'Space Grotesk',sans-serif; letter-spacing:-.035em; }
.pv-section-note { color:#7f91a9; font-size:11px; }
.pv-card {
    background:linear-gradient(145deg, rgba(18,31,48,.94), rgba(12,21,34,.94));
    border:1px solid var(--pv-line); border-radius:16px; padding:17px 18px;
}
.pv-card-label { color:#8fa2ba; font-size:11px; text-transform:uppercase; letter-spacing:.12em; }
.pv-card-value { color:#f3f7ff; font:700 25px 'Space Grotesk',sans-serif; margin-top:8px; }
.pv-card-foot { color:#7f91a8; font-size:11px; margin-top:3px; }
.pv-tag { display:inline-block; border-radius:7px; padding:4px 8px; background:rgba(77,226,208,.09); color:#77e9dc; font-size:10px; font-weight:700; }
.pv-player-row { display:flex; justify-content:space-between; gap:12px; align-items:center; padding:11px 0; border-bottom:1px solid var(--pv-line); }
.pv-player-row:last-child { border-bottom:0; }
.pv-player-name { color:#eaf2ff; font-weight:600; font-size:13px; }
.pv-player-meta { color:#8092a9; font-size:11px; margin-top:3px; }
.pv-player-score { color:#b8f36b; font:700 18px 'Space Grotesk',sans-serif; }
.pv-footer { color:#667990; font-size:10px; text-align:center; padding-top:25px; letter-spacing:.04em; }
@media (max-width: 800px) {
    .block-container { padding-left:1rem; padding-right:1rem; }
    .pv-hero { padding:20px; }
    .pv-hero:after { right:-8px; font-size:105px; }
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# --- Data loading and validation ---------------------------------------------
@st.cache_data

def load_data():
    players_path = DATA_DIR / "players.csv"
    matches_path = DATA_DIR / "matches.csv"
    if not players_path.exists() or not matches_path.exists():
        missing = [p.name for p in (players_path, matches_path) if not p.exists()]
        raise FileNotFoundError("Missing data file(s): " + ", ".join(missing))

    players_df = pd.read_csv(players_path)
    matches_df = pd.read_csv(matches_path)

    required_players = {"player", "team", "position", "goals", "assists", "appearances"}
    required_matches = {"date", "home_team", "away_team", "home_goals", "away_goals"}
    if not required_players.issubset(players_df.columns):
        raise ValueError("players.csv is missing required columns: " + ", ".join(sorted(required_players - set(players_df.columns))))
    if not required_matches.issubset(matches_df.columns):
        raise ValueError("matches.csv is missing required columns: " + ", ".join(sorted(required_matches - set(matches_df.columns))))

    for col in ["goals", "assists", "appearances"]:
        players_df[col] = pd.to_numeric(players_df[col], errors="coerce").fillna(0)
    for col in ["home_goals", "away_goals"]:
        matches_df[col] = pd.to_numeric(matches_df[col], errors="coerce").fillna(0)
    if "home_possession" in matches_df.columns:
        matches_df["home_possession"] = pd.to_numeric(matches_df["home_possession"], errors="coerce")
    if "away_possession" in matches_df.columns:
        matches_df["away_possession"] = pd.to_numeric(matches_df["away_possession"], errors="coerce")
    matches_df["date"] = pd.to_datetime(matches_df["date"], errors="coerce")
    players_df["player"] = players_df["player"].fillna("Unknown")
    players_df["team"] = players_df["team"].fillna("Unknown")
    players_df["position"] = players_df["position"].fillna("Unknown")
    return players_df, matches_df


try:
    players, matches = load_data()
except Exception as exc:
    st.error(f"PitchVision could not load its data: {exc}")
    st.info("Check that app.py, players.csv and matches.csv are all in the repository's main folder.")
    st.stop()


# --- Analysis helpers ---------------------------------------------------------
def build_standings(match_df: pd.DataFrame) -> pd.DataFrame:
    stats = {}

    def ensure(team):
        if team not in stats:
            stats[team] = {"Team": team, "MP": 0, "W": 0, "D": 0, "L": 0, "GF": 0, "GA": 0, "Pts": 0}

    for row in match_df.itertuples(index=False):
        home, away = row.home_team, row.away_team
        hg, ag = int(row.home_goals), int(row.away_goals)
        ensure(home)
        ensure(away)
        stats[home]["MP"] += 1
        stats[away]["MP"] += 1
        stats[home]["GF"] += hg
        stats[home]["GA"] += ag
        stats[away]["GF"] += ag
        stats[away]["GA"] += hg
        if hg > ag:
            stats[home]["W"] += 1
            stats[home]["Pts"] += 3
            stats[away]["L"] += 1
        elif hg < ag:
            stats[away]["W"] += 1
            stats[away]["Pts"] += 3
            stats[home]["L"] += 1
        else:
            stats[home]["D"] += 1
            stats[away]["D"] += 1
            stats[home]["Pts"] += 1
            stats[away]["Pts"] += 1

    table = pd.DataFrame(stats.values())
    if table.empty:
        return table
    table["GD"] = table["GF"] - table["GA"]
    return table.sort_values(["Pts", "GD", "GF"], ascending=False).reset_index(drop=True)


def result_label(row):
    if row.home_goals > row.away_goals:
        return "Home win"
    if row.home_goals < row.away_goals:
        return "Away win"
    return "Draw"


def style_chart(fig, height=340):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "DM Sans, sans-serif", "color": "#a8b8cc", "size": 11},
        title={"font": {"family": "Space Grotesk, sans-serif", "size": 15, "color": "#eaf2ff"}, "x": 0.02},
        margin={"l": 12, "r": 12, "t": 54, "b": 12},
        legend={"bgcolor": "rgba(0,0,0,0)", "font": {"color": "#a8b8cc", "size": 10}},
        hoverlabel={"bgcolor": "#152338", "font": {"color": "#f4f7ff", "family": "DM Sans"}},
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor="rgba(150,175,205,.13)", tickfont={"color": "#93a5bb"})
    fig.update_yaxes(showgrid=True, gridcolor="rgba(150,175,205,.10)", zeroline=False, tickfont={"color": "#93a5bb"})
    return fig


def section(title, note=""):
    note_html = f'<div class="pv-section-note">{html.escape(note)}</div>' if note else ""
    st.markdown(
        f'<div class="pv-section-head"><div class="pv-section-title">{html.escape(title)}</div>{note_html}</div>',
        unsafe_allow_html=True,
    )


def metric_card(label, value, foot=""):
    st.markdown(
        f'<div class="pv-card"><div class="pv-card-label">{html.escape(str(label))}</div>'
        f'<div class="pv-card-value">{html.escape(str(value))}</div>'
        f'<div class="pv-card-foot">{html.escape(str(foot))}</div></div>',
        unsafe_allow_html=True,
    )


def hero(title, subtitle, kicker="FOOTBALL INTELLIGENCE / PERFORMANCE SUITE"):
    st.markdown(
        f'<div class="pv-hero"><div class="pv-eyebrow">{html.escape(kicker)}</div>'
        f'<div class="pv-hero-title">{html.escape(title)}</div>'
        f'<div class="pv-hero-copy">{html.escape(subtitle)}</div></div>',
        unsafe_allow_html=True,
    )


# --- Sidebar ------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        '<div class="pv-brand"><div class="pv-mark">⚽</div><div>'
        '<div class="pv-brand-name">PITCHVISION</div><div class="pv-brand-sub">Football intelligence</div></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown("<div class='pv-eyebrow'>WORKSPACE</div>", unsafe_allow_html=True)
    page = st.radio(
        "Navigate",
        ["Overview", "Player Lab", "Team Intelligence", "Match Centre", "Data Explorer"],
        label_visibility="collapsed",
        format_func=lambda x: {
            "Overview": "◈   Overview",
            "Player Lab": "◎   Player Lab",
            "Team Intelligence": "▦   Team Intelligence",
            "Match Centre": "◷   Match Centre",
            "Data Explorer": "⌘   Data Explorer",
        }[x],
    )
    st.markdown("---")
    st.markdown("<div class='pv-eyebrow'>GLOBAL FILTERS</div>", unsafe_allow_html=True)
    team_options = ["All teams"] + sorted(players["team"].dropna().unique().tolist())
    selected_team = st.selectbox("Team", team_options, index=0)
    position_options = ["All positions"] + sorted(players["position"].dropna().unique().tolist())
    selected_position = st.selectbox("Position", position_options, index=0)
    min_apps = int(players["appearances"].min()) if not players.empty else 0
    max_apps = int(players["appearances"].max()) if not players.empty else 0
    appearance_range = st.slider("Appearances", min_apps, max_apps, (min_apps, max_apps)) if max_apps >= min_apps else (0, 0)
    st.markdown("---")
    st.markdown("<span class='pv-status'><span class='pv-dot'></span> DATA WORKSPACE ONLINE</span>", unsafe_allow_html=True)
    st.caption("Demo dataset · CSV powered")

filtered_players = players.copy()
if selected_team != "All teams":
    filtered_players = filtered_players[filtered_players["team"] == selected_team]
if selected_position != "All positions":
    filtered_players = filtered_players[filtered_players["position"] == selected_position]
filtered_players = filtered_players[
    filtered_players["appearances"].between(appearance_range[0], appearance_range[1])
]

filtered_matches = matches.copy()
if selected_team != "All teams":
    filtered_matches = filtered_matches[
        (filtered_matches["home_team"] == selected_team) | (filtered_matches["away_team"] == selected_team)
    ]
filtered_matches = filtered_matches.sort_values("date")
standings = build_standings(matches)

# --- Top line -----------------------------------------------------------------
head_left, head_right = st.columns([4, 1])
with head_left:
    st.markdown("<div class='pv-eyebrow'>PITCHVISION / ANALYTICS PLATFORM</div>", unsafe_allow_html=True)
with head_right:
    st.markdown("<div style='text-align:right'><span class='pv-status'><span class='pv-dot'></span> SYSTEM READY</span></div>", unsafe_allow_html=True)

# --- Pages --------------------------------------------------------------------
if page == "Overview":
    hero("See the game differently.", "A focused command centre for player output, team trends and match performance.")
    goals = int(filtered_players["goals"].sum())
    assists = int(filtered_players["assists"].sum())
    avg_apps = round(filtered_players["appearances"].mean(), 1) if not filtered_players.empty else 0
    total_matches = len(filtered_matches)
    total_match_goals = int(filtered_matches["home_goals"].sum() + filtered_matches["away_goals"].sum()) if not filtered_matches.empty else 0

    k1, k2, k3, k4 = st.columns(4)
    with k1: metric_card("Players in view", len(filtered_players), "Based on current filters")
    with k2: metric_card("Goals scored", goals, "Player dataset total")
    with k3: metric_card("Assists created", assists, "Player dataset total")
    with k4: metric_card("Matches in view", total_matches, f"{total_match_goals} match goals recorded")

    section("Performance snapshot", "Live view from the selected filters")
    left, right = st.columns([1.45, 1])
    with left:
        if not filtered_players.empty:
            chart_data = filtered_players.sort_values("goals", ascending=True)
            fig = px.bar(chart_data, x="goals", y="player", orientation="h", color="goals",
                         color_continuous_scale=[[0, "#28517b"], [.55, "#398fbb"], [1, "#4de2d0"]],
                         title="Goal contribution by player", text="goals")
            fig.update_traces(textposition="outside", marker_line_width=0)
            fig.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Goals")
            st.plotly_chart(style_chart(fig, 390), use_container_width=True)
        else:
            st.info("No players match the current filters.")
    with right:
        if not filtered_players.empty:
            pos = filtered_players.groupby("position", as_index=False)["appearances"].sum()
            fig = px.pie(pos, names="position", values="appearances", hole=.72,
                         color_discrete_sequence=["#4de2d0", "#5a8cff", "#b8f36b", "#f6a86b"] ,
                         title="Appearances by position")
            fig.update_traces(textposition="outside", textinfo="percent", marker={"line": {"color": "#0d1725", "width": 3}})
            fig.update_layout(showlegend=True)
            st.plotly_chart(style_chart(fig, 390), use_container_width=True)
        else:
            st.info("No position data available for the current filters.")

    section("Top performers", "Ranked by goals")
    if not filtered_players.empty:
        top = filtered_players.sort_values(["goals", "assists"], ascending=False).head(5)
        for rank, row in enumerate(top.itertuples(index=False), start=1):
            st.markdown(
                f'<div class="pv-player-row"><div><div class="pv-player-name">{rank:02d} &nbsp; {html.escape(str(row.player))}</div>'
                f'<div class="pv-player-meta">{html.escape(str(row.team))} &nbsp;·&nbsp; {html.escape(str(row.position))}</div></div>'
                f'<div style="text-align:right"><div class="pv-player-score">{int(row.goals)}</div><div class="pv-player-meta">GOALS</div></div></div>',
                unsafe_allow_html=True,
            )

elif page == "Player Lab":
    hero("Player Lab", "Explore individual output, compare attacking contributions and identify standout performers.", "PLAYER PERFORMANCE / SCOUTING VIEW")
    if filtered_players.empty:
        st.warning("No players match the selected filters. Adjust the filters in the sidebar.")
    else:
        c1, c2, c3 = st.columns(3)
        with c1: metric_card("Players analysed", len(filtered_players), "Current selection")
        with c2: metric_card("Goals per player", round(filtered_players["goals"].mean(), 1), "Average output")
        with c3: metric_card("Assists per player", round(filtered_players["assists"].mean(), 1), "Average creation")
        section("Player comparison", "Choose any two players")
        names = filtered_players["player"].tolist()
        ca, cb = st.columns(2)
        with ca: player_a = st.selectbox("First player", names, index=0, key="player_a")
        with cb: player_b = st.selectbox("Second player", names, index=min(1, len(names)-1), key="player_b")
        compare = filtered_players[filtered_players["player"].isin([player_a, player_b])].copy()
        if player_a == player_b:
            st.info("Choose two different players to make a comparison.")
        else:
            metrics = compare.melt(id_vars="player", value_vars=["goals", "assists", "appearances"], var_name="metric", value_name="value")
            fig = px.bar(metrics, x="metric", y="value", color="player", barmode="group", text="value",
                         color_discrete_sequence=["#4de2d0", "#5a8cff"], title="Output comparison")
            fig.update_traces(textposition="outside")
            st.plotly_chart(style_chart(fig, 360), use_container_width=True)
        section("Player leaderboard", "Sortable performance data")
        show = filtered_players.sort_values(["goals", "assists"], ascending=False)
        st.dataframe(show, use_container_width=True, hide_index=True)
        st.download_button("↓  Export player view", show.to_csv(index=False).encode("utf-8"), "pitchvision_players.csv", "text/csv")

elif page == "Team Intelligence":
    hero("Team Intelligence", "A league-table style view built from the matches included in your dataset.", "TEAM PERFORMANCE / COMPETITIVE VIEW")
    if selected_team != "All teams":
        team_table = standings[standings["Team"] == selected_team] if not standings.empty else standings
    else:
        team_table = standings
    if team_table.empty:
        st.info("No match records are available for this team in the current match dataset.")
    else:
        total_teams = standings["Team"].nunique()
        total_games = int(standings["MP"].sum() / 2)
        leaders = standings.iloc[0]
        a, b, c, d = st.columns(4)
        with a: metric_card("Teams tracked", total_teams, "Across the match file")
        with b: metric_card("Matches played", total_games, "Total recorded fixtures")
        with c: metric_card("Top team", leaders["Team"], f"{int(leaders['Pts'])} points")
        with d: metric_card("Goals recorded", int(standings["GF"].sum()), "Across all fixtures")
        section("Performance table", "3 points for a win · 1 for a draw")
        st.dataframe(team_table, use_container_width=True, hide_index=True)
        if selected_team == "All teams":
            fig = px.bar(standings.sort_values("Pts"), x="Pts", y="Team", orientation="h", color="Pts",
                         color_continuous_scale=[[0, "#294567"], [1, "#4de2d0"]], text="Pts", title="Points by team")
            fig.update_layout(coloraxis_showscale=False, xaxis_title="Points", yaxis_title="")
            fig.update_traces(textposition="outside")
            st.plotly_chart(style_chart(fig, 400), use_container_width=True)
        else:
            one = team_table.iloc[0]
            m1, m2, m3, m4 = st.columns(4)
            with m1: metric_card("Wins", int(one["W"]), "Recorded matches")
            with m2: metric_card("Draws", int(one["D"]), "Recorded matches")
            with m3: metric_card("Losses", int(one["L"]), "Recorded matches")
            with m4: metric_card("Goal difference", f"{int(one['GD']):+d}", "Goals for minus against")

elif page == "Match Centre":
    hero("Match Centre", "Review scorelines, match outcomes and possession patterns in one clean view.", "FIXTURES / RESULTS / MATCH INSIGHT")
    match_view = filtered_matches.copy()
    if match_view.empty:
        st.info("No match records for the selected team. Choose All teams to see the full sample schedule.")
    else:
        match_view["result"] = match_view.apply(result_label, axis=1)
        match_view["score"] = match_view.apply(lambda r: f"{int(r.home_goals)} – {int(r.away_goals)}", axis=1)
        total_goals = int(match_view["home_goals"].sum() + match_view["away_goals"].sum())
        avg_goals = round(total_goals / len(match_view), 2)
        wins_home = int((match_view["result"] == "Home win").sum())
        draws = int((match_view["result"] == "Draw").sum())
        a, b, c, d = st.columns(4)
        with a: metric_card("Matches", len(match_view), "Fixtures in view")
        with b: metric_card("Goals", total_goals, "Total match goals")
        with c: metric_card("Goals / match", avg_goals, "Average scoring")
        with d: metric_card("Draws", draws, f"{wins_home} home wins")
        section("Scoreline timeline", "Recorded matches")
        score_plot = match_view.copy()
        score_plot["fixture"] = score_plot["home_team"] + " vs " + score_plot["away_team"]
        score_plot["total_goals"] = score_plot["home_goals"] + score_plot["away_goals"]
        fig = px.bar(score_plot, x="fixture", y="total_goals", color="result", text="score",
                     color_discrete_map={"Home win": "#4de2d0", "Away win": "#5a8cff", "Draw": "#b8f36b"},
                     title="Goals by fixture")
        fig.update_layout(xaxis_title="", yaxis_title="Total goals")
        fig.update_xaxes(tickangle=-30)
        fig.update_traces(textposition="outside")
        st.plotly_chart(style_chart(fig, 370), use_container_width=True)
        section("Match log", "Full score and possession records")
        columns = [c for c in ["date", "home_team", "home_goals", "away_goals", "away_team", "result", "home_possession", "away_possession"] if c in match_view.columns]
        st.dataframe(match_view[columns], use_container_width=True, hide_index=True)
        st.download_button("↓  Export match data", match_view.to_csv(index=False).encode("utf-8"), "pitchvision_matches.csv", "text/csv")

elif page == "Data Explorer":
    hero("Data Explorer", "Inspect the source tables behind PitchVision and export filtered data for further analysis.", "DATASETS / TRANSPARENCY / EXPORTS")
    st.markdown("<span class='pv-tag'>DEMO DATASET</span>", unsafe_allow_html=True)
    st.caption("The included records are illustrative sample data for this student project. They are not verified live or official football statistics.")
    section("Dataset inventory", "CSV files loaded from the GitHub repository")
    a, b, c, d = st.columns(4)
    with a: metric_card("Player records", len(players), "players.csv")
    with b: metric_card("Match records", len(matches), "matches.csv")
    with c: metric_card("Player teams", players["team"].nunique(), "Unique teams in player file")
    with d: metric_card("Match teams", len(standings), "Unique teams in match file")
    tab_players, tab_matches = st.tabs(["Player dataset", "Match dataset"])
    with tab_players:
        st.dataframe(players, use_container_width=True, hide_index=True)
        st.download_button("↓  Download players.csv", players.to_csv(index=False).encode("utf-8"), "players.csv", "text/csv", key="download_players")
    with tab_matches:
        st.dataframe(matches, use_container_width=True, hide_index=True)
        st.download_button("↓  Download matches.csv", matches.to_csv(index=False).encode("utf-8"), "matches.csv", "text/csv", key="download_matches")

st.markdown(
    '<div class="pv-footer">PITCHVISION &nbsp;·&nbsp; FOOTBALL PERFORMANCE & ANALYTICS &nbsp;·&nbsp; IBM AGLE STUDENT PROJECT</div>',
    unsafe_allow_html=True,
)
