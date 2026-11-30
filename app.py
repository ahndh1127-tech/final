from io import BytesIO
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_PATHS = (Path("data/players_clean.csv"), Path("players_clean.csv"))
NUMERIC_COLUMNS = (
    "Min",
    "90s",
    "Gls",
    "Sh",
    "SoT",
    "Expected_Gls_by_Sh",
    "Finishing_Diff",
    "Gls_per90",
    "Sh_per90",
)


@st.cache_data
def load_data(uploaded_bytes=None, source_path=None):
    """Load and prepare the player dataset from a path or uploaded CSV bytes."""
    if uploaded_bytes is not None:
        players = pd.read_csv(BytesIO(uploaded_bytes), encoding="utf-8-sig")
    elif source_path is not None:
        players = pd.read_csv(source_path, encoding="utf-8-sig")
    else:
        raise ValueError("CSV 파일 경로 또는 업로드 데이터가 필요합니다.")

    for column in NUMERIC_COLUMNS:
        if column in players.columns:
            players[column] = pd.to_numeric(players[column], errors="coerce")

    goals = players["Gls"] if "Gls" in players.columns else pd.Series(index=players.index, dtype=float)
    shots = players["Sh"] if "Sh" in players.columns else pd.Series(index=players.index, dtype=float)
    total_shots = shots.sum(min_count=1)
    if pd.notna(total_shots) and total_shots > 0:
        overall_goal_rate = goals.sum(min_count=1) / total_shots
    else:
        overall_goal_rate = float("nan")

    if "Expected_Gls_by_Sh" not in players.columns:
        players["Expected_Gls_by_Sh"] = float("nan")
    missing_expected = players["Expected_Gls_by_Sh"].isna()
    players.loc[missing_expected, "Expected_Gls_by_Sh"] = (
        shots.loc[missing_expected] * overall_goal_rate
    )

    if "Finishing_Diff" not in players.columns:
        players["Finishing_Diff"] = float("nan")
    missing_difference = players["Finishing_Diff"].isna()
    players.loc[missing_difference, "Finishing_Diff"] = (
        goals.loc[missing_difference]
        - players.loc[missing_difference, "Expected_Gls_by_Sh"]
    )

    return players


st.set_page_config(page_title="유럽 5대 리그 결정력 분석", layout="wide")
st.title("유럽 5대 리그 선수 슈팅·결정력 분석")
st.caption(
    "슈팅 기대 득점과 실제 득점을 비교하고, 출전 시간·리그·포지션별 선수 데이터를 탐색합니다."
)

data_path = next((path for path in DATA_PATHS if path.is_file()), None)
if data_path is None:
    uploaded_file = st.file_uploader("선수 CSV 파일 업로드", type="csv")
    if uploaded_file is None:
        st.info("기본 데이터 파일을 찾을 수 없습니다. UTF-8 CSV 파일을 업로드해 주세요.")
        st.stop()
    data = load_data(uploaded_bytes=uploaded_file.getvalue())
else:
    data = load_data(source_path=str(data_path))

required_columns = ("Player", "Squad", "Comp_clean", "Main_Pos", "Min", "Gls", "Sh")
missing_columns = [column for column in required_columns if column not in data.columns]
if missing_columns:
    st.error(f"CSV에 필수 컬럼이 없습니다: {', '.join(missing_columns)}")
    st.stop()

league_options = sorted(data["Comp_clean"].dropna().astype(str).unique())
position_options = sorted(data["Main_Pos"].dropna().astype(str).unique())

with st.sidebar:
    st.header("필터 및 탐색")
    selected_leagues = st.multiselect(
        "리그",
        options=league_options,
        default=league_options,
    )
    selected_positions = st.multiselect(
        "포지션",
        options=position_options,
        default=position_options,
    )
    minimum_minutes = st.slider(
        "최소 출전 시간(분)",
        min_value=0,
        max_value=3500,
        value=450,
        step=50,
    )
    search_term = st.text_input("선수명 또는 소속팀 검색")
    chart_basis = st.radio(
        "산점도 표시 기준",
        options=("시즌 누적", "90분당 환산"),
    )

filtered = data[
    data["Comp_clean"].astype(str).isin(selected_leagues)
    & data["Main_Pos"].astype(str).isin(selected_positions)
    & data["Min"].ge(minimum_minutes)
].copy()

if search_term.strip():
    search = search_term.strip()
    player_match = filtered["Player"].astype(str).str.contains(search, case=False, na=False)
    squad_match = filtered["Squad"].astype(str).str.contains(search, case=False, na=False)
    filtered = filtered[player_match | squad_match]

st.subheader(
    f"현재 조회된 선수: {len(filtered):,}명 / 전체 {len(data):,}명"
)

if filtered.empty:
    st.warning("선택한 필터 조건에 해당하는 선수가 없습니다. 필터를 조정해 주세요.")
    st.stop()

best = filtered.dropna(subset=["Finishing_Diff"]).nlargest(1, "Finishing_Diff")
worst = filtered.dropna(subset=["Finishing_Diff"]).nsmallest(1, "Finishing_Diff")
metric_columns = st.columns(4)
metric_columns[0].metric("조회 선수 수", f"{len(filtered):,}명")
metric_columns[1].metric("평균 득점", f"{filtered['Gls'].mean():.2f}")

if best.empty:
    metric_columns[2].metric("최고 결정력 차이", "데이터 없음")
else:
    row = best.iloc[0]
    metric_columns[2].metric(
        "최고 결정력 차이",
        str(row["Player"]),
        f"{row['Finishing_Diff']:+.2f}",
    )
if worst.empty:
    metric_columns[3].metric("최저 결정력 차이", "데이터 없음")
else:
    row = worst.iloc[0]
    metric_columns[3].metric(
        "최저 결정력 차이",
        str(row["Player"]),
        f"{row['Finishing_Diff']:+.2f}",
    )

if chart_basis == "시즌 누적":
    x_column, y_column = "Expected_Gls_by_Sh", "Gls"
    x_label, y_label = "슈팅 기반 기대 득점", "실제 득점"
else:
    x_column, y_column = "Sh_per90", "Gls_per90"
    x_label, y_label = "90분당 슈팅", "90분당 득점"

plot_data = filtered.dropna(subset=[x_column, y_column, "Finishing_Diff"])
st.subheader("슈팅 대비 득점 산점도")
if plot_data.empty:
    st.warning("선택한 산점도 기준으로 표시할 수 있는 수치 데이터가 없습니다.")
else:
    chart = px.scatter(
        plot_data,
        x=x_column,
        y=y_column,
        color="Finishing_Diff",
        color_continuous_scale="RdYlGn",
        hover_name="Player",
        hover_data={
            "Squad": True,
            "Comp_clean": True,
            "Main_Pos": True,
            "Min": ":,.0f",
            "Gls": ":.1f",
            "Sh": ":.1f",
            "Finishing_Diff": ":+.2f",
            x_column: False,
            y_column: False,
        },
        labels={
            x_column: x_label,
            y_column: y_label,
            "Finishing_Diff": "결정력 차이",
            "Squad": "소속팀",
            "Comp_clean": "리그",
            "Main_Pos": "포지션",
            "Min": "출전 시간(분)",
            "Gls": "득점",
            "Sh": "슈팅",
        },
        title=f"{x_label} 대비 {y_label}",
    )
    axis_values = pd.concat([plot_data[x_column], plot_data[y_column]]).dropna()
    if not axis_values.empty:
        lower, upper = float(axis_values.min()), float(axis_values.max())
        chart.add_shape(
            type="line",
            x0=lower,
            y0=lower,
            x1=upper,
            y1=upper,
            line={"color": "gray", "dash": "dash", "width": 1},
        )
    chart.update_layout(legend_title_text="결정력 차이")
    st.plotly_chart(chart, width="stretch")
    st.caption("대각선 위는 x축 기준값보다 실제 득점이 많은 선수, 아래는 적은 선수입니다.")

st.subheader("결정력 순위")
overperformers, underperformers = st.columns(2)
with overperformers:
    st.markdown("#### 결정력 초과 TOP 10")
    st.dataframe(
        filtered.nlargest(10, "Finishing_Diff")[
            ["Player", "Squad", "Comp_clean", "Main_Pos", "Gls", "Expected_Gls_by_Sh", "Finishing_Diff"]
        ],
        hide_index=True,
        width="stretch",
    )
with underperformers:
    st.markdown("#### 결정력 미달 TOP 10")
    st.dataframe(
        filtered.nsmallest(10, "Finishing_Diff")[
            ["Player", "Squad", "Comp_clean", "Main_Pos", "Gls", "Expected_Gls_by_Sh", "Finishing_Diff"]
        ],
        hide_index=True,
        width="stretch",
    )

st.subheader("개별 선수 상세 조회")
player_labels = (
    filtered["Player"].astype(str)
    + " — "
    + filtered["Squad"].astype(str)
    + " ("
    + filtered["Comp_clean"].astype(str)
    + ")"
)
player_options = dict(zip(player_labels, filtered.index))
selected_player_label = st.selectbox("선수 선택", options=list(player_options))
player = filtered.loc[player_options[selected_player_label]]
detail_columns = st.columns(4)
details = (
    ("소속팀", player.get("Squad")),
    ("리그", player.get("Comp_clean")),
    ("포지션", player.get("Main_Pos")),
    ("나이", player.get("Age")),
    ("출전 시간(분)", player.get("Min")),
    ("득점", player.get("Gls")),
    ("슈팅", player.get("Sh")),
    ("슈팅 기대 득점", player.get("Expected_Gls_by_Sh")),
    ("결정력 차이", player.get("Finishing_Diff")),
)
for index, (label, value) in enumerate(details):
    if pd.isna(value):
        display_value = "데이터 없음"
    elif isinstance(value, (int, float)):
        display_value = f"{value:,.2f}"
    else:
        display_value = str(value)
    detail_columns[index % len(detail_columns)].metric(label, display_value)

st.subheader("필터링된 전체 선수 목록")
sort_column = st.selectbox(
    "정렬 기준",
    options=("Finishing_Diff", "Gls", "Sh", "Min", "Gls_per90"),
    format_func=lambda column: {
        "Finishing_Diff": "결정력 차이",
        "Gls": "득점",
        "Sh": "슈팅",
        "Min": "출전 시간(분)",
        "Gls_per90": "90분당 득점",
    }[column],
)
if sort_column not in filtered.columns:
    st.error(f"정렬에 필요한 컬럼이 없습니다: {sort_column}")
else:
    sorted_players = filtered.sort_values(sort_column, ascending=False, na_position="last")
    st.dataframe(sorted_players, hide_index=True, width="stretch")
    csv_bytes = sorted_players.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "필터링된 전체 목록 CSV 다운로드",
        data=csv_bytes,
        file_name="filtered_players.csv",
        mime="text/csv",
    )
