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
    "SoT%",
    "G/Sh",
)
COLUMN_LABELS = {
    "Player": "선수",
    "Nation_clean": "국적",
    "Pos": "포지션",
    "Main_Pos": "주 포지션",
    "Squad": "소속팀",
    "Comp_clean": "리그",
    "Age": "나이",
    "MP": "경기 수",
    "Starts": "선발 출전",
    "Min": "출전 시간(분)",
    "90s": "90분 환산 출전",
    "Gls": "득점",
    "Ast": "도움",
    "G+A": "득점+도움",
    "G-PK": "페널티킥 제외 득점",
    "PK": "페널티킥 득점",
    "PKatt": "페널티킥 시도",
    "Sh": "슈팅",
    "SoT": "유효 슈팅",
    "SoT%": "유효 슈팅률",
    "G/Sh": "슈팅당 득점",
    "G/SoT": "유효 슈팅당 득점",
    "Gls_per90": "90분당 득점",
    "Sh_per90": "90분당 슈팅",
    "SoT_per90": "90분당 유효 슈팅",
    "Expected_Gls_by_Sh": "슈팅 기대 득점",
    "Finishing_Diff": "결정력 차이",
}
LEAGUE_NAMES_KO = {
    "Premier League": "프리미어리그",
    "La Liga": "라리가",
    "Bundesliga": "분데스리가",
    "Serie A": "세리에 A",
    "Ligue 1": "리그 1",
}
NATION_NAMES_KO = {
    "ALB": "알바니아", "ALG": "알제리", "ANG": "앙골라",
    "ARG": "아르헨티나", "ARM": "아르메니아", "AUS": "호주",
    "AUT": "오스트리아", "BDI": "부룬디", "BEL": "벨기에",
    "BEN": "베냉", "BFA": "부르키나파소", "BIH": "보스니아 헤르체고비나",
    "BRA": "브라질", "BRB": "바베이도스", "BUL": "불가리아",
    "CAN": "캐나다", "CGO": "콩고", "CHI": "칠레",
    "CIV": "코트디부아르", "CMR": "카메룬", "COD": "콩고민주공화국",
    "COL": "콜롬비아", "COM": "코모로", "CPV": "카보베르데",
    "CRO": "크로아티아", "CTA": "중앙아프리카공화국", "CYP": "키프로스",
    "CZE": "체코", "DEN": "덴마크", "DOM": "도미니카공화국",
    "ECU": "에콰도르", "EGY": "이집트", "ENG": "잉글랜드",
    "EQG": "적도기니", "ESP": "스페인", "EST": "에스토니아",
    "FIN": "핀란드", "FRA": "프랑스", "FRO": "페로 제도",
    "GAB": "가봉", "GAM": "감비아", "GEO": "조지아",
    "GER": "독일", "GHA": "가나", "GLP": "과들루프",
    "GNB": "기니비사우", "GRE": "그리스", "GUI": "기니",
    "HAI": "아이티", "HON": "온두라스", "HUN": "헝가리",
    "IDN": "인도네시아", "IRL": "아일랜드", "ISL": "아이슬란드",
    "ISR": "이스라엘", "ITA": "이탈리아", "JAM": "자메이카",
    "JOR": "요르단", "JPN": "일본", "KEN": "케냐",
    "KOR": "대한민국", "KSA": "사우디아라비아", "KVX": "코소보",
    "LBY": "리비아", "LTU": "리투아니아", "LUX": "룩셈부르크",
    "LVA": "라트비아", "MAD": "마다가스카르", "MAR": "모로코",
    "MAS": "말레이시아", "MEX": "멕시코", "MKD": "북마케도니아",
    "MLI": "말리", "MNE": "몬테네그로", "MOZ": "모잠비크",
    "MTN": "모리타니", "NED": "네덜란드", "NGA": "나이지리아",
    "NIG": "니제르", "NIR": "북아일랜드", "NOR": "노르웨이",
    "NZL": "뉴질랜드", "PAN": "파나마", "PAR": "파라과이",
    "PER": "페루", "POL": "폴란드", "POR": "포르투갈",
    "ROU": "루마니아", "RSA": "남아프리카공화국", "RUS": "러시아",
    "SCO": "스코틀랜드", "SEN": "세네갈", "SLE": "시에라리온",
    "SRB": "세르비아", "SUI": "스위스", "SUR": "수리남",
    "SVK": "슬로바키아", "SVN": "슬로베니아", "SWE": "스웨덴",
    "TAN": "탄자니아", "THA": "태국", "TOG": "토고",
    "TRI": "트리니다드 토바고", "TUN": "튀니지", "TUR": "튀르키예",
    "UKR": "우크라이나", "URU": "우루과이", "USA": "미국",
    "UZB": "우즈베키스탄", "VEN": "베네수엘라", "WAL": "웨일스",
    "ZAM": "잠비아", "ZIM": "짐바브웨",
}
SQUAD_NAMES_KO = {
    "Alavés": "알라베스", "Angers": "앙제", "Arsenal": "아스널",
    "Aston Villa": "애스턴 빌라", "Atalanta": "아탈란타",
    "Athletic Club": "아틀레틱 클루브", "Atlético Madrid": "아틀레티코 마드리드",
    "Augsburg": "아우크스부르크", "Auxerre": "오세르", "Barcelona": "바르셀로나",
    "Bayern Munich": "바이에른 뮌헨", "Bologna": "볼로냐",
    "Bournemouth": "본머스", "Brentford": "브렌트퍼드", "Brest": "브레스트",
    "Brighton": "브라이턴", "Burnley": "번리", "Cagliari": "칼리아리",
    "Celta Vigo": "셀타 비고", "Chelsea": "첼시", "Como": "코모",
    "Cremonese": "크레모네세", "Crystal Palace": "크리스털 팰리스",
    "Dortmund": "도르트문트", "Eintracht Frankfurt": "아인트라흐트 프랑크푸르트",
    "Elche": "엘체", "Espanyol": "에스파뇰", "Everton": "에버턴",
    "Fiorentina": "피오렌티나", "Freiburg": "프라이부르크", "Fulham": "풀럼",
    "Genoa": "제노아", "Getafe": "헤타페", "Girona": "지로나",
    "Gladbach": "보루시아 묀헨글라트바흐", "Hamburger SV": "함부르크",
    "Heidenheim": "하이덴하임", "Hellas Verona": "엘라스 베로나",
    "Hoffenheim": "호펜하임", "Inter": "인터 밀란", "Juventus": "유벤투스",
    "Köln": "쾰른", "Lazio": "라치오", "Le Havre": "르아브르",
    "Lecce": "레체", "Leeds United": "리즈 유나이티드", "Lens": "랑스",
    "Levante": "레반테", "Leverkusen": "바이엘 레버쿠젠", "Lille": "릴",
    "Liverpool": "리버풀", "Lorient": "로리앙", "Lyon": "리옹",
    "Mainz 05": "마인츠 05", "Mallorca": "마요르카",
    "Manchester City": "맨체스터 시티", "Manchester Utd": "맨체스터 유나이티드",
    "Marseille": "마르세유", "Metz": "메스", "Milan": "AC 밀란",
    "Monaco": "모나코", "Nantes": "낭트", "Napoli": "나폴리",
    "Newcastle United": "뉴캐슬 유나이티드", "Nice": "니스",
    "Nottingham Forest": "노팅엄 포리스트", "Osasuna": "오사수나",
    "Oviedo": "오비에도", "Paris FC": "파리 FC",
    "Paris Saint-Germain": "파리 생제르맹", "Parma": "파르마", "Pisa": "피사",
    "RB Leipzig": "RB 라이프치히", "Rayo Vallecano": "라요 바예카노",
    "Real Betis": "레알 베티스", "Real Madrid": "레알 마드리드",
    "Real Sociedad": "레알 소시에다드", "Rennes": "렌", "Roma": "AS 로마",
    "Sassuolo": "사수올로", "Sevilla": "세비야", "St Pauli": "장크트 파울리",
    "Strasbourg": "스트라스부르", "Stuttgart": "슈투트가르트",
    "Sunderland": "선덜랜드", "Torino": "토리노",
    "Tottenham Hotspur": "토트넘 홋스퍼", "Toulouse": "툴루즈",
    "Udinese": "우디네세", "Union Berlin": "우니온 베를린",
    "Valencia": "발렌시아", "Villarreal": "비야레알",
    "Werder Bremen": "베르더 브레멘", "West Ham United": "웨스트햄 유나이티드",
    "Wolfsburg": "볼프스부르크", "Wolves": "울버햄프턴 원더러스",
}
PLAYER_NAMES_KO = {
    "Achraf Hakimi": "아슈라프 하키미", "Alexis Sánchez": "알렉시스 산체스",
    "Antoine Griezmann": "앙투안 그리즈만", "Antoine Semenyo": "앙투안 세메뇨",
    "Ante Budimir": "안테 부디미르", "Anastasios Douvikas": "아나스타시오스 두비카스",
    "Bukayo Saka": "부카요 사카",
    "Cristiano Ronaldo": "크리스티아누 호날두", "Dani Olmo": "다니 올모",
    "Donyell Malen": "도니얼 말런", "Erling Haaland": "엘링 홀란",
    "Deniz Undav": "데니즈 운다프", "Dominic Calvert-Lewin": "도미닉 칼버트르윈",
    "Eli Junior Kroupi": "엘리 주니어 크루피", "Esteban Lepaul": "에스테반 르폴",
    "Ferran Torres": "페란 토레스", "Ferrán Torres": "페란 토레스",
    "Folarin Balogun": "폴라린 발로건", "Georges Mikautadze": "조르지 미카우타제",
    "Harry Kane": "해리 케인", "Haris Tabakovic": "하리스 타바코비치",
    "Heung-min Son": "손흥민", "Son Heung-min": "손흥민",
    "Son Heung Min": "손흥민", "Igor Thiago": "이고르 티아고",
    "Jonathan Burkardt": "요나탄 부르카르트", "Joaquín Panichelli": "호아킨 파니첼리",
    "Lassine Sinayoko": "라신 시나요코", "Luis Díaz": "루이스 디아스",
    "Marcus Thuram": "마르쿠스 튀랑", "Mason Greenwood": "메이슨 그린우드",
    "Nadiem Amiri": "나디엠 아미리", "Odsonne Édouard": "오드손 에두아르",
    "Patrik Schick": "파트리크 시크", "Rasmus Højlund": "라스무스 호일룬",
    "Serhou Guirassy": "세루 기라시", "Said El Mala": "사이드 엘 말라",
    "Toni Martínez": "토니 마르티네스", "Vedat Muriqi": "베다트 무리키",
    "Viktor Gyökeres": "빅토르 요케레스", "Yan Diomandé": "얀 디오만데",
    "João Neves": "주앙 네베스", "João Pedro": "주앙 페드루",
    "Jude Bellingham": "주드 벨링엄", "Kylian Mbappé": "킬리안 음바페",
    "Lamine Yamal": "라민 야말", "Lautaro Martínez": "라우타로 마르티네스",
    "Lee Kang-in": "이강인", "Lionel Messi": "리오넬 메시",
    "Luka Modrić": "루카 모드리치",
    "Mohamed Salah": "모하메드 살라", "Mikel Oyarzabal": "미켈 오야르사발",
    "Michael Olise": "마이클 올리세", "Morgan Gibbs-White": "모건 깁스화이트",
    "Neymar": "네이마르", "Ollie Watkins": "올리 왓킨스",
    "Robert Lewandowski": "로베르트 레반도프스키",
    "Pedri": "페드리", "Phil Foden": "필 포든",
    "Raphinha": "하피냐",
    "Rodri": "로드리", "Sadio Mané": "사디오 마네",
    "Alexander Sørloth": "알렉산데르 쇠를로트", "Andrej Kramarić": "안드레이 크라마리치",
    "Borja Iglesias": "보르하 이글레시아스", "Danny Welbeck": "대니 웰벡",
    "Ermedin Demirović": "에르메딘 데미로비치",
    "Christoph Baumgartner": "크리스토프 바움가르트너",
    "Jean-Philippe Mateta": "장필리프 마테타",
    "Vinicius Júnior": "비니시우스 주니오르", "Vini Jr.": "비니시우스 주니오르",
    "Vitinha": "비티냐", "Virgil van Dijk": "버질 판데이크",
    "Warren Zaïre-Emery": "워렌 자이르에메리",
    "Wesley Saïd": "웨슬리 사이드",
}
DISPLAY_VALUE_MAPS = {
    "Player": PLAYER_NAMES_KO,
    "Nation_clean": NATION_NAMES_KO,
    "Squad": SQUAD_NAMES_KO,
    "Comp_clean": LEAGUE_NAMES_KO,
    "선수": PLAYER_NAMES_KO,
    "국적": NATION_NAMES_KO,
    "소속팀": SQUAD_NAMES_KO,
    "리그": LEAGUE_NAMES_KO,
    "구단": SQUAD_NAMES_KO,
}


def format_display_value(value, column):
    if pd.isna(value):
        return "미상"
    parts = [part.strip() for part in str(value).split("/")]
    value_map = DISPLAY_VALUE_MAPS.get(column, {})
    return " / ".join(value_map.get(part, part) or "미상" for part in parts)


def localize_display_values(frame):
    display_frame = frame.copy()
    for column in DISPLAY_VALUE_MAPS:
        if column in display_frame.columns:
            display_frame[column] = display_frame[column].map(
                lambda value: format_display_value(value, column)
            )
    return display_frame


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


def summarize_by_group(players, group_column):
    single_group_players = players.loc[
        ~players[group_column].astype("string").str.contains("/", na=False)
    ]
    grouped_players = single_group_players.assign(
        **{group_column: single_group_players[group_column].fillna("미상")}
    ).groupby(group_column, dropna=False)
    aggregations = {"Player": "size"}
    labels = {"Player": "선수 수"}
    if "Finishing_Diff" in players.columns:
        aggregations["Finishing_Diff"] = "mean"
        labels["Finishing_Diff"] = "평균 결정력 차이"
    if "G/Sh" in players.columns:
        aggregations["G/Sh"] = "mean"
        labels["G/Sh"] = "평균 슈팅당 득점"

    return (
        grouped_players.agg(aggregations)
        .rename(columns=labels)
        .rename_axis(COLUMN_LABELS.get(group_column, group_column))
        .reset_index()
    )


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


def reset_filters():
    st.session_state["selected_leagues"] = league_options
    st.session_state["selected_positions"] = position_options
    st.session_state["minimum_minutes"] = 450
    st.session_state["search_term"] = ""


with st.sidebar:
    st.header("필터 및 탐색")
    st.session_state.setdefault("selected_leagues", league_options)
    st.session_state.setdefault("selected_positions", position_options)
    st.session_state.setdefault("minimum_minutes", 450)
    st.session_state.setdefault("search_term", "")
    st.button("필터 초기화", on_click=reset_filters)
    selected_leagues = st.multiselect(
        "리그",
        options=league_options,
        format_func=lambda value: format_display_value(value, "Comp_clean"),
        key="selected_leagues",
    )
    selected_positions = st.multiselect(
        "포지션",
        options=position_options,
        key="selected_positions",
    )
    minimum_minutes = st.slider(
        "최소 출전 시간(분)",
        min_value=0,
        max_value=3500,
        step=50,
        key="minimum_minutes",
    )
    search_term = st.text_input("선수명 또는 소속팀 검색", key="search_term")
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
    player_match = (
        filtered["Player"].astype(str).str.contains(
            search, case=False, na=False, regex=False
        )
        | filtered["Player"]
        .map(lambda value: format_display_value(value, "Player"))
        .str.contains(search, case=False, na=False, regex=False)
    )
    squad_match = (
        filtered["Squad"].astype(str).str.contains(
            search, case=False, na=False, regex=False
        )
        | filtered["Squad"]
        .map(lambda value: format_display_value(value, "Squad"))
        .str.contains(search, case=False, na=False, regex=False)
    )
    filtered = filtered[player_match | squad_match]

st.subheader(
    f"현재 조회된 선수: {len(filtered):,}명 / 전체 {len(data):,}명"
)

if filtered.empty:
    st.warning("선택한 필터 조건에 해당하는 선수가 없습니다. 필터를 조정해 주세요.")
    st.stop()

player_indices = list(filtered.index)
player_labels = (
    filtered["Player"].map(lambda value: format_display_value(value, "Player"))
    + " — "
    + filtered["Squad"].map(lambda value: format_display_value(value, "Squad"))
    + " ("
    + filtered["Comp_clean"].map(lambda value: format_display_value(value, "Comp_clean"))
    + ")"
)
player_label_by_index = dict(zip(player_indices, player_labels))
if st.session_state.get("selected_player_index") not in player_indices:
    st.session_state["selected_player_index"] = player_indices[0]

st.subheader("개별 선수 상세 조회")
selected_player_index = st.selectbox(
    "선수 선택",
    options=player_indices,
    format_func=lambda index: str(player_label_by_index[index]),
    key="selected_player_index",
)
player = filtered.loc[selected_player_index]

detail_columns = st.columns(4)
details = (
    ("소속팀", format_display_value(player.get("Squad"), "Squad")),
    ("리그", format_display_value(player.get("Comp_clean"), "Comp_clean")),
    ("국적", format_display_value(player.get("Nation_clean"), "Nation_clean")),
    ("포지션", player.get("Main_Pos")),
    ("나이", player.get("Age")),
    ("출전 시간(분)", player.get("Min")),
    ("득점", player.get("Gls")),
    ("슈팅", player.get("Sh")),
    ("유효 슈팅률", player.get("SoT%")),
    ("슈팅당 득점", player.get("G/Sh")),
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
        format_display_value(row["Player"], "Player"),
        f"{row['Finishing_Diff']:+.2f}",
    )
if worst.empty:
    metric_columns[3].metric("최저 결정력 차이", "데이터 없음")
else:
    row = worst.iloc[0]
    metric_columns[3].metric(
        "최저 결정력 차이",
        format_display_value(row["Player"], "Player"),
        f"{row['Finishing_Diff']:+.2f}",
    )

st.info(
    "**결정력 차이 = 실제 득점 − 슈팅 기대 득점**\n\n"
    "- 양수(+)는 기대 득점보다 실제 득점이 많았다는 뜻입니다.\n"
    "- 음수(−)는 기대 득점보다 실제 득점이 적었다는 뜻입니다.\n\n"
    "이는 해당 데이터 범위에서의 비교 지표입니다. 슈팅 표본과 상황을 함께 고려해야 하며, "
    "선수의 장기적인 결정력을 단독으로 확정하는 값은 아닙니다."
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
    chart_data = plot_data.copy()
    chart_data["Player_display"] = chart_data["Player"].map(
        lambda value: format_display_value(value, "Player")
    )
    chart_data["Squad_display"] = chart_data["Squad"].map(
        lambda value: format_display_value(value, "Squad")
    )
    chart_data["Comp_display"] = chart_data["Comp_clean"].map(
        lambda value: format_display_value(value, "Comp_clean")
    )
    chart = px.scatter(
        chart_data,
        x=x_column,
        y=y_column,
        color="Finishing_Diff",
        color_continuous_scale="RdYlGn",
        hover_name="Player_display",
        hover_data={
            "Player": False,
            "Squad": False,
            "Comp_clean": False,
            "Squad_display": True,
            "Comp_display": True,
            "Main_Pos": True,
            "Min": ":,.0f",
            "Gls": ":.1f",
            "Sh": ":.1f",
            "Finishing_Diff": ":+.2f",
            "Player_display": False,
            x_column: False,
            y_column: False,
        },
        labels={
            **COLUMN_LABELS,
            "Player_display": "선수",
            "Squad_display": "소속팀",
            "Comp_display": "리그",
            x_column: x_label,
            y_column: y_label,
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
    overperformer_indices = filtered.dropna(subset=["Finishing_Diff"]).nlargest(
        5, "Finishing_Diff"
    ).index.tolist()
    underperformer_indices = filtered.dropna(subset=["Finishing_Diff"]).nsmallest(
        5, "Finishing_Diff"
    ).index.tolist()
    highlight_groups = (
        ("선택 선수", [selected_player_index], "black", "star"),
        ("결정력 초과 TOP 5", overperformer_indices, "#00a86b", "diamond"),
        ("결정력 미달 TOP 5", underperformer_indices, "#d62728", "x"),
    )
    highlighted_indices = set()
    for label, indices, color, symbol in highlight_groups:
        unique_indices = [
            index for index in indices if index not in highlighted_indices
        ]
        highlighted_indices.update(unique_indices)
        highlight_data = filtered.loc[unique_indices].dropna(
            subset=[x_column, y_column]
        )
        if highlight_data.empty:
            continue
        hover_names = (
            highlight_data["Player"].map(
                lambda value: format_display_value(value, "Player")
            )
            + " — "
            + highlight_data["Squad"].map(
                lambda value: format_display_value(value, "Squad")
            )
        )
        chart.add_scatter(
            x=highlight_data[x_column],
            y=highlight_data[y_column],
            mode="markers",
            marker={
                "color": color,
                "line": {"color": "white", "width": 1},
                "size": 15,
                "symbol": symbol,
            },
            name=label,
            text=hover_names,
            hovertemplate="%{text}<extra>" + label + "</extra>",
        )
    chart.update_layout(legend_title_text="결정력 차이")
    st.plotly_chart(chart, width="stretch")
    st.caption("대각선 위는 x축 기준값보다 실제 득점이 많은 선수, 아래는 적은 선수입니다.")

st.subheader("두 선수 비교")
comparison_data = []
comparison_chart_data = []
if len(player_indices) < 2:
    st.info("비교하려면 현재 필터 조건에 해당하는 선수가 두 명 이상 필요합니다.")
else:
    if st.session_state.get("comparison_player_a") not in player_indices:
        st.session_state["comparison_player_a"] = player_indices[0]
    if st.session_state.get("comparison_player_b") not in player_indices:
        st.session_state["comparison_player_b"] = player_indices[1]
    comparison_columns = st.columns(2)
    comparison_player_a = comparison_columns[0].selectbox(
        "선수 A",
        options=player_indices,
        format_func=lambda index: str(player_label_by_index[index]),
        key="comparison_player_a",
    )
    comparison_player_b_options = [
        index for index in player_indices if index != comparison_player_a
    ]
    if st.session_state.get("comparison_player_b") not in comparison_player_b_options:
        st.session_state["comparison_player_b"] = comparison_player_b_options[0]
    comparison_player_b = comparison_columns[1].selectbox(
        "선수 B",
        options=comparison_player_b_options,
        format_func=lambda index: str(player_label_by_index[index]),
        key="comparison_player_b",
    )
    comparison_metrics = (
        "Gls",
        "Sh",
        "SoT%",
        "G/Sh",
        "Expected_Gls_by_Sh",
        "Finishing_Diff",
        "Gls_per90",
    )
    available_comparison_metrics = [
        column for column in comparison_metrics if column in filtered.columns
    ]
    for column in available_comparison_metrics:
        raw_values = [
            pd.to_numeric(pd.Series([filtered.loc[index, column]]), errors="coerce").iloc[0]
            for index in (comparison_player_a, comparison_player_b)
        ]
        display_values = []
        for value in raw_values:
            if pd.isna(value):
                display_values.append("데이터 없음")
            elif column == "SoT%":
                display_values.append(f"{value:.1f}%")
            else:
                display_values.append(f"{value:,.2f}")
        comparison_data.append(
            {
                "지표": COLUMN_LABELS[column],
                "선수 A": display_values[0],
                "선수 B": display_values[1],
            }
        )

        if all(pd.notna(value) for value in raw_values):
            scale = max(abs(value) for value in raw_values)
            normalized_values = [
                value / scale * 100 if scale else 0 for value in raw_values
            ]
            for player_name, value in zip(
                (
                    str(player_label_by_index[comparison_player_a]),
                    str(player_label_by_index[comparison_player_b]),
                ),
                normalized_values,
            ):
                comparison_chart_data.append(
                    {"지표": COLUMN_LABELS[column], "선수": player_name, "상대 지수": value}
                )

st.subheader("두 선수 비교 차트")
if len(player_indices) < 2:
    st.info("두 선수 비교 차트를 보려면 현재 필터 결과에 선수가 두 명 이상 필요합니다.")
elif comparison_data:
    st.caption(
        f"선수 A: {player_label_by_index[comparison_player_a]} · "
        f"선수 B: {player_label_by_index[comparison_player_b]}"
    )
    comparison_columns = st.columns(2)
    with comparison_columns[0]:
        st.dataframe(pd.DataFrame(comparison_data), hide_index=True, width="stretch")
    with comparison_columns[1]:
        if comparison_chart_data:
            comparison_chart = px.bar(
                pd.DataFrame(comparison_chart_data),
                x="상대 지수",
                y="지표",
                color="선수",
                barmode="group",
                orientation="h",
                range_x=[-110, 110],
                labels={"상대 지수": "상대 지수 (지표별 최댓값 절대값 = 100)"},
                title="핵심 지표 상대 비교",
            )
            comparison_chart.add_vline(x=0, line_color="gray", line_width=1)
            st.plotly_chart(comparison_chart, width="stretch")
            if len(comparison_chart_data) < len(comparison_data) * 2:
                st.info("값이 없는 지표는 비교 차트에서 제외했습니다.")
        else:
            st.info("비교 차트를 만들 수 있는 공통 지표가 없습니다.")
else:
    st.info("현재 데이터에서 비교 가능한 핵심 지표를 찾지 못했습니다.")

st.subheader("추가 분석 차트")
finishing_tab, efficiency_tab, distribution_tab = st.tabs(
    ["결정력 초과/미달", "슈팅 효율", "결정력 분포"]
)

with finishing_tab:
    finishing_values = filtered.dropna(subset=["Finishing_Diff"])
    positive_players = finishing_values.loc[
        finishing_values["Finishing_Diff"] > 0
    ].nlargest(10, "Finishing_Diff")
    negative_players = finishing_values.loc[
        finishing_values["Finishing_Diff"] < 0
    ].nsmallest(10, "Finishing_Diff")
    finishing_chart_data = []
    for group_label, players in (
        ("결정력 초과", positive_players),
        ("결정력 미달", negative_players),
    ):
        for _, row in players.iterrows():
            finishing_chart_data.append(
                {
                    "선수": (
                        f"{format_display_value(row['Player'], 'Player')} — "
                        f"{format_display_value(row['Squad'], 'Squad')}"
                    ),
                    "결정력 차이": row["Finishing_Diff"],
                    "구분": group_label,
                }
            )
    if finishing_chart_data:
        finishing_chart = px.bar(
            pd.DataFrame(finishing_chart_data),
            x="결정력 차이",
            y="선수",
            color="구분",
            orientation="h",
            color_discrete_map={"결정력 초과": "#00a86b", "결정력 미달": "#d62728"},
            labels={"결정력 차이": "실제 득점 − 슈팅 기대 득점"},
            title="결정력 초과/미달 TOP 10",
        )
        finishing_chart.add_vline(x=0, line_color="gray", line_width=1)
        finishing_chart.update_layout(yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(finishing_chart, width="stretch")
    else:
        st.info("현재 필터 결과에 표시할 양수 또는 음수 결정력 차이가 없습니다.")

with efficiency_tab:
    efficiency_columns = st.columns(2)
    for column, display_name, position in (
        ("SoT%", "유효 슈팅률", 0),
        ("G/Sh", "슈팅당 득점", 1),
    ):
        with efficiency_columns[position]:
            if column not in filtered.columns:
                st.info(f"{display_name} 데이터가 없어 비교할 수 없습니다.")
                continue
            filtered_values = pd.to_numeric(filtered[column], errors="coerce")
            player_value = pd.to_numeric(
                pd.Series([player.get(column)]), errors="coerce"
            ).iloc[0]
            average_value = filtered_values.mean()
            if pd.isna(player_value) or pd.isna(average_value):
                st.info(f"{display_name} 값이 없어 비교할 수 없습니다.")
                continue
            player_display_name = format_display_value(
                player.get("Player"), "Player"
            )
            efficiency_data = pd.DataFrame(
                [
                    {"대상": player_display_name, "값": player_value},
                    {"대상": "필터 전체 평균", "값": average_value},
                ]
            )
            efficiency_chart = px.bar(
                efficiency_data,
                x="대상",
                y="값",
                color="대상",
                text="값",
                title=display_name,
                labels={"값": display_name},
                color_discrete_map={
                    player_display_name: "#2878b5",
                    "필터 전체 평균": "#a7a7a7",
                },
            )
            efficiency_chart.update_traces(texttemplate="%{text:.2f}", textposition="outside")
            st.plotly_chart(efficiency_chart, width="stretch")
    st.caption("필터 전체 평균은 현재 필터 결과에 포함된 선수들의 산술 평균입니다.")

with distribution_tab:
    distribution_by = st.selectbox(
        "분포 기준",
        options=("Comp_clean", "Main_Pos"),
        format_func=lambda column: {
            "Comp_clean": "리그",
            "Main_Pos": "포지션",
        }[column],
        key="finishing_distribution_group",
    )
    distribution_data = filtered.dropna(subset=["Finishing_Diff"]).copy()
    if distribution_by == "Comp_clean":
        major_leagues = (
            "Bundesliga",
            "La Liga",
            "Serie A",
            "Premier League",
            "Ligue 1",
        )
        distribution_data = distribution_data[
            distribution_data["Comp_clean"].isin(major_leagues)
        ]
    distribution_data[distribution_by] = distribution_data[distribution_by].fillna(
        "미상"
    )
    if distribution_data.empty:
        st.info("현재 필터 결과에 표시할 결정력 차이 데이터가 없습니다.")
    else:
        distribution_data["표시 그룹"] = distribution_data[distribution_by].map(
            lambda value: format_display_value(value, distribution_by)
        )
        distribution_chart_data = localize_display_values(distribution_data)
        distribution_chart = px.box(
            distribution_chart_data,
            x="표시 그룹",
            y="Finishing_Diff",
            points="outliers",
            hover_data=["Player", "Squad"],
            labels={
                "표시 그룹": COLUMN_LABELS[distribution_by],
                "Finishing_Diff": "결정력 차이",
            },
            title=f"{COLUMN_LABELS[distribution_by]}별 결정력 차이 분포",
        )
        ranked_players = (
            distribution_data.sort_values("Finishing_Diff", ascending=False)
            .groupby(distribution_by, dropna=False)
            .head(5)
            .copy()
        )
        ranked_players["리그별 순위"] = (
            ranked_players.groupby(distribution_by, dropna=False)[
                "Finishing_Diff"
            ]
            .rank(method="first", ascending=False)
            .astype(int)
        )
        rank_styles = {
            1: ("#d62728", "star", "top center"),
            2: ("#ff7f0e", "diamond", "bottom center"),
            3: ("#2ca02c", "square", "top right"),
            4: ("#9467bd", "triangle-up", "bottom right"),
            5: ("#17becf", "cross", "top left"),
        }
        for rank, (color, symbol, text_position) in rank_styles.items():
            rank_players = ranked_players.loc[
                ranked_players["리그별 순위"] == rank
            ]
            if rank_players.empty:
                continue
            distribution_chart.add_scatter(
                x=rank_players[distribution_by].map(
                    lambda value: format_display_value(value, distribution_by)
                ),
                y=rank_players["Finishing_Diff"],
                mode="markers+text",
                marker={
                    "color": color,
                    "symbol": symbol,
                    "size": 12,
                    "line": {"color": "white", "width": 1},
                },
                text=rank_players["Player"].map(
                    lambda value: format_display_value(value, "Player")
                ),
                textposition=text_position,
                name=f"{COLUMN_LABELS[distribution_by]}별 TOP {rank}",
                customdata=rank_players["Squad"]
                .map(lambda value: format_display_value(value, "Squad"))
                .to_frame()
                .to_numpy(),
                hovertemplate=(
                    "%{text}<br>"
                    "소속팀: %{customdata[0]}<br>"
                    + f"{COLUMN_LABELS[distribution_by]}: "
                    + "%{x}<br>결정력 차이: %{y:.2f}"
                    + "<extra></extra>"
                ),
            )
        st.plotly_chart(distribution_chart, width="stretch")

st.subheader("리그·구단 평균 결정력 요약")
league_tab, squad_tab = st.tabs(["리그별", "구단별"])
for summary_tab, group_column, group_label in (
    (league_tab, "Comp_clean", "리그"),
    (squad_tab, "Squad", "구단"),
):
    with summary_tab:
        summary = summarize_by_group(filtered, group_column)
        for metric_label in ("평균 결정력 차이", "평균 슈팅당 득점"):
            if metric_label not in summary.columns or summary[metric_label].isna().all():
                st.info(f"{group_label}별 {metric_label}를 계산할 데이터가 없습니다.")
        st.dataframe(
            localize_display_values(summary),
            hide_index=True,
            width="stretch",
        )

st.subheader("결정력 순위")
overperformers, underperformers = st.columns(2)
with overperformers:
    st.markdown("#### 결정력 초과 TOP 10")
    st.dataframe(
        filtered.nlargest(10, "Finishing_Diff")[
            ["Player", "Squad", "Comp_clean", "Main_Pos", "Gls", "Expected_Gls_by_Sh", "Finishing_Diff"]
        ]
        .pipe(localize_display_values)
        .rename(columns=COLUMN_LABELS),
        hide_index=True,
        width="stretch",
    )
with underperformers:
    st.markdown("#### 결정력 미달 TOP 10")
    st.dataframe(
        filtered.nsmallest(10, "Finishing_Diff")[
            ["Player", "Squad", "Comp_clean", "Main_Pos", "Gls", "Expected_Gls_by_Sh", "Finishing_Diff"]
        ]
        .pipe(localize_display_values)
        .rename(columns=COLUMN_LABELS),
        hide_index=True,
        width="stretch",
    )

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
sort_direction = st.radio(
    "정렬 방향",
    options=("내림차순", "오름차순"),
    horizontal=True,
)
if sort_column not in filtered.columns:
    st.error(f"정렬에 필요한 컬럼이 없습니다: {sort_column}")
else:
    sorted_players = filtered.sort_values(
        sort_column,
        ascending=sort_direction == "오름차순",
        na_position="last",
    )
    display_players = localize_display_values(sorted_players).rename(
        columns=COLUMN_LABELS
    )
    st.dataframe(display_players, hide_index=True, width="stretch")
    csv_bytes = display_players.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "필터링된 전체 목록 CSV 다운로드",
        data=csv_bytes,
        file_name="filtered_players.csv",
        mime="text/csv",
    )
