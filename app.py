from io import BytesIO
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_PATHS = (Path("data/players_clean.csv"), Path("players_clean.csv"))
NUMERIC_COLUMNS = (
    "Age",
    "Min",
    "90s",
    "Gls",
    "G-PK",
    "PK",
    "PKatt",
    "Ast",
    "G+A",
    "Sh",
    "SoT",
    "Expected_Gls_by_Sh",
    "Finishing_Diff",
    "Gls_per90",
    "Sh_per90",
    "SoT%",
    "G/Sh",
    "G/SoT",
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


@st.cache_data(show_spinner="선수 데이터를 불러오는 중입니다...")
def load_data(uploaded_bytes=None, source_path=None):
    """Load, normalize, and prepare the player dataset."""
    if uploaded_bytes is not None:
        players = pd.read_csv(BytesIO(uploaded_bytes), encoding="utf-8-sig")
    elif source_path is not None:
        players = pd.read_csv(source_path, encoding="utf-8-sig")
    else:
        raise ValueError("CSV 파일 경로 또는 업로드 데이터가 필요합니다.")

    for column in NUMERIC_COLUMNS:
        if column not in players.columns:
            players[column] = float("nan")
        players[column] = pd.to_numeric(players[column], errors="coerce")

    for column in ("Nation_clean", "Squad", "Comp_clean", "Main_Pos"):
        if column not in players.columns:
            players[column] = pd.NA

    goals = players["Gls"]
    shots = players["Sh"]
    expected_rate = goals.sum(min_count=1) / shots.sum(min_count=1)
    if pd.isna(expected_rate) or not shots.gt(0).any():
        expected_rate = float("nan")
    expected_fallback = shots * expected_rate
    missing_expected = players["Expected_Gls_by_Sh"].isna()
    players.loc[missing_expected, "Expected_Gls_by_Sh"] = expected_fallback.loc[
        missing_expected
    ]
    players["Finishing_Diff"] = goals - players["Expected_Gls_by_Sh"]

    if "Player" in players.columns and "Squad" in players.columns:
        is_vitinha = players["Player"].astype("string").str.casefold().eq("vitinha")
        is_psg = players["Squad"].astype("string").str.casefold().eq(
            "paris saint-germain"
        )
        players = players.loc[~is_vitinha | is_psg]

    return players.reset_index(drop=True)


def summarize_by_group(players, group_column):
    if group_column not in players.columns:
        return pd.DataFrame()
    groups = players[group_column].astype("string")
    single_group_players = players.loc[~groups.str.contains("/", na=False)].copy()
    single_group_players[group_column] = single_group_players[group_column].fillna(
        "미상"
    )
    aggregations = {"Player": "size"}
    labels = {"Player": "선수 수"}
    summary_metrics = (
        ("Finishing_Diff", "평균 결정력 차이"),
        ("G/Sh", "평균 슈팅당 득점"),
        ("Gls", "평균 득점"),
        ("G-PK", "평균 페널티킥 제외 득점"),
        ("G+A", "평균 득점+도움"),
        ("Sh_per90", "평균 90분당 슈팅"),
        ("SoT%", "평균 유효 슈팅률"),
        ("Min", "평균 출전 시간(분)"),
        ("Age", "평균 나이"),
    )
    for column, label in summary_metrics:
        if column in single_group_players.columns:
            aggregations[column] = "mean"
            labels[column] = label
    return (
        single_group_players.groupby(group_column, dropna=False)
        .agg(aggregations)
        .rename(columns=labels)
        .reset_index()
    )


def number_or_nan(value):
    return pd.to_numeric(pd.Series([value]), errors="coerce").iloc[0]


def format_number(value, decimals=2, suffix=""):
    value = number_or_nan(value)
    if pd.isna(value):
        return "데이터 없음"
    return f"{value:,.{decimals}f}{suffix}"


def player_label(row):
    return (
        f"{format_display_value(row.get('Player'), 'Player')} — "
        f"{format_display_value(row.get('Squad'), 'Squad')} ("
        f"{format_display_value(row.get('Comp_clean'), 'Comp_clean')})"
    )


def localize_table(frame):
    return localize_display_values(frame).rename(columns=COLUMN_LABELS)


def render_banner():
    st.markdown(
        """<div style="padding:1.2rem 1.5rem;border-radius:0.8rem;"
        "background:linear-gradient(110deg,#102a43,#176b87);color:white;">
        <div style="font-size:0.9rem;opacity:.85">유럽 5대 리그 · 선수 데이터 분석</div>
        <div style="font-size:1.8rem;font-weight:700;margin-top:.25rem">
        슈팅 기대치 대비 실제 득점의 우열</div>
        <div style="margin-top:.35rem">결정력 차이 = 실제 득점 − 슈팅 기대 득점</div>
        </div>""",
        unsafe_allow_html=True,
    )


def render_dashboard(players, selected_index, chart_basis):
    render_banner()
    st.caption(
        f"현재 필터 조건으로 조회 중인 선수는 {len(players):,}명입니다. "
        "결정력 차이는 이 데이터 범위에서 실제 득점과 슈팅 기대 득점의 차이를 나타냅니다."
    )
    best = players.dropna(subset=["Finishing_Diff"]).nlargest(1, "Finishing_Diff")
    worst = players.dropna(subset=["Finishing_Diff"]).nsmallest(1, "Finishing_Diff")
    kpis = st.columns(4)
    kpis[0].metric("조회 선수 수", f"{len(players):,}명")
    kpis[1].metric("평균 득점", format_number(players["Gls"].mean()))
    kpis[2].metric(
        "최고 결정력 차이",
        format_number(best.iloc[0]["Finishing_Diff"], suffix="")
        if not best.empty
        else "데이터 없음",
        format_display_value(best.iloc[0]["Player"], "Player") if not best.empty else None,
    )
    kpis[3].metric(
        "최저 결정력 차이",
        format_number(worst.iloc[0]["Finishing_Diff"])
        if not worst.empty
        else "데이터 없음",
        format_display_value(worst.iloc[0]["Player"], "Player") if not worst.empty else None,
    )

    st.info(
        "**결정력 차이 = 실제 득점 − 슈팅 기대 득점**\n\n"
        "양수(+)는 기대 득점보다 실제 득점이 많았고, 음수(−)는 적었다는 뜻입니다. "
        "CSV의 슈팅 기대 득점이 없거나 결측이면 전체 데이터의 득점/슈팅 비율로 추정합니다. "
        "시즌 데이터의 비교 지표이므로 슈팅 표본과 상황을 함께 고려하세요."
    )

    selected = players.loc[selected_index]
    leaders = players.dropna(subset=["Finishing_Diff"])
    if leaders.empty:
        st.info("결정력 차이를 계산할 수 있는 선수 데이터가 없습니다.")
    else:
        top = leaders.nlargest(1, "Finishing_Diff").iloc[0]
        bottom = leaders.nsmallest(1, "Finishing_Diff").iloc[0]
        shot_leader = players.dropna(subset=["Sh_per90"]).nlargest(1, "Sh_per90")
        contribution = players.dropna(subset=["G+A"]).nlargest(1, "G+A")
        insight_columns = st.columns(3)
        with insight_columns[0]:
            st.markdown("#### 자동 인사이트")
            st.write(
                f"가장 큰 초과 득점은 **{format_display_value(top['Player'], 'Player')}**의 "
                f"{top['Finishing_Diff']:+.2f}골, 미달은 "
                f"**{format_display_value(bottom['Player'], 'Player')}**의 "
                f"{bottom['Finishing_Diff']:+.2f}골입니다."
            )
        with insight_columns[1]:
            st.markdown("#### 선택 선수 요약")
            difference = number_or_nan(selected.get("Finishing_Diff"))
            if pd.isna(difference):
                st.write("선택 선수의 결정력 차이를 계산할 수 없습니다.")
            elif difference > 0:
                st.write(f"**{format_display_value(selected['Player'], 'Player')}**는 기대치보다 {difference:.2f}골 더 득점했습니다.")
            elif difference < 0:
                st.write(f"**{format_display_value(selected['Player'], 'Player')}**는 기대치보다 {abs(difference):.2f}골 적게 득점했습니다.")
            else:
                st.write(f"**{format_display_value(selected['Player'], 'Player')}**의 실제 득점은 기대치와 같습니다.")
            goals, expected = number_or_nan(selected.get("Gls")), number_or_nan(selected.get("Expected_Gls_by_Sh"))
            if pd.notna(goals) and pd.notna(expected):
                st.caption(f"실제 {goals:.1f}골 · 기대 {expected:.1f}골")
        with insight_columns[2]:
            st.markdown("#### 공격 기여·슈팅량")
            if not contribution.empty:
                row = contribution.iloc[0]
                st.write(f"득점+도움 최다: **{format_display_value(row['Player'], 'Player')}** ({row['G+A']:.1f})")
            if not shot_leader.empty:
                row = shot_leader.iloc[0]
                st.write(f"90분당 슈팅 최다: **{format_display_value(row['Player'], 'Player')}** ({row['Sh_per90']:.2f})")
            st.caption(f"필터 평균 득점: {format_number(players['Gls'].mean())}골")

    if chart_basis == "시즌 누적":
        x_column, y_column = "Expected_Gls_by_Sh", "Gls"
        x_label, y_label = "슈팅 기대 득점", "실제 득점"
    else:
        players["Expected_Gls_per90"] = players["Expected_Gls_by_Sh"] / players["90s"].where(players["90s"].gt(0))
        x_column, y_column = "Expected_Gls_per90", "Gls_per90"
        x_label, y_label = "90분당 슈팅 기대 득점", "90분당 실제 득점"

    st.subheader("슈팅 기대치 대비 실제 득점")
    chart_data = players.dropna(subset=[x_column, y_column, "Finishing_Diff"]).copy()
    if chart_data.empty:
        st.info("선택한 산점도 기준으로 표시할 수 있는 수치 데이터가 없습니다.")
        return
    chart_data["선수 표시"] = chart_data["Player"].map(
        lambda value: format_display_value(value, "Player")
    )
    chart_data["구단 표시"] = chart_data["Squad"].map(
        lambda value: format_display_value(value, "Squad")
    )
    chart_data["리그 표시"] = chart_data["Comp_clean"].map(
        lambda value: format_display_value(value, "Comp_clean")
    )
    chart = px.scatter(
        chart_data,
        x=x_column,
        y=y_column,
        color="Finishing_Diff",
        color_continuous_scale="RdYlGn",
        hover_name="선수 표시",
        hover_data={
            "선수 표시": False,
            "구단 표시": True,
            "리그 표시": True,
            "Main_Pos": True,
            "Min": ":,.0f",
            "Finishing_Diff": ":+.2f",
            x_column: False,
            y_column: False,
        },
        labels={
            "구단 표시": "소속팀",
            "리그 표시": "리그",
            "Main_Pos": "주 포지션",
            "Min": "출전 시간(분)",
            "Finishing_Diff": "결정력 차이",
            x_column: x_label,
            y_column: y_label,
        },
        title=f"{x_label} 대비 {y_label}",
    )
    lower = float(pd.concat([chart_data[x_column], chart_data[y_column]]).min())
    upper = float(pd.concat([chart_data[x_column], chart_data[y_column]]).max())
    chart.add_shape(
        type="line", x0=lower, y0=lower, x1=upper, y1=upper,
        line={"color": "gray", "dash": "dash", "width": 1},
    )
    top_indices = players.dropna(subset=["Finishing_Diff"]).nlargest(5, "Finishing_Diff").index.tolist()
    bottom_indices = players.dropna(subset=["Finishing_Diff"]).nsmallest(5, "Finishing_Diff").index.tolist()
    groups = (
        ("선택 선수", [selected_index], "#111111", "star"),
        ("결정력 초과 TOP 5", top_indices, "#00a86b", "diamond"),
        ("결정력 미달 TOP 5", bottom_indices, "#d62728", "x"),
    )
    seen = set()
    for label, indices, color, symbol in groups:
        unique = [index for index in indices if index not in seen]
        seen.update(unique)
        points = chart_data.loc[chart_data.index.intersection(unique)]
        if points.empty:
            continue
        chart.add_scatter(
            x=points[x_column], y=points[y_column], mode="markers",
            marker={"color": color, "size": 15, "symbol": symbol, "line": {"color": "white", "width": 1}},
            name=label,
            text=points["선수 표시"] + " — " + points["구단 표시"],
            hovertemplate="%{text}<extra>" + label + "</extra>",
        )
    chart.update_layout(legend_title_text="하이라이트")
    st.plotly_chart(chart, width="stretch")
    st.caption("대각선 위는 기대 득점보다 실제 득점이 많고, 아래는 적은 선수입니다.")


def render_player_detail(players, indices, labels, selected_index):
    st.title("선수 상세 · 맞대결")
    st.subheader("개별 선수 상세 조회")
    selected_index = st.selectbox(
        "선수 선택", options=indices,
        format_func=lambda index: labels[index], key="selected_player_index",
    )
    selected = players.loc[selected_index]
    details = (
        ("소속팀", format_display_value(selected.get("Squad"), "Squad")),
        ("리그", format_display_value(selected.get("Comp_clean"), "Comp_clean")),
        ("국적", format_display_value(selected.get("Nation_clean"), "Nation_clean")),
        ("포지션", selected.get("Main_Pos")),
        ("나이", format_number(selected.get("Age"), 0)),
        ("출전 시간(분)", format_number(selected.get("Min"), 0)),
        ("득점", format_number(selected.get("Gls"), 1)),
        ("슈팅", format_number(selected.get("Sh"), 1)),
        ("유효 슈팅률", format_number(selected.get("SoT%"), 1, "%")),
        ("슈팅당 득점", format_number(selected.get("G/Sh"), 3)),
        ("슈팅 기대 득점", format_number(selected.get("Expected_Gls_by_Sh"))),
        ("결정력 차이", format_number(selected.get("Finishing_Diff"), suffix="골")),
    )
    detail_columns = st.columns(4)
    for index, (label, value) in enumerate(details):
        detail_columns[index % 4].metric(label, "데이터 없음" if pd.isna(value) else str(value))

    st.subheader("선택 선수 자동 해석")
    difference = number_or_nan(selected.get("Finishing_Diff"))
    average_difference = players["Finishing_Diff"].mean()
    goals, non_penalty, penalties = (number_or_nan(selected.get(column)) for column in ("Gls", "G-PK", "PK"))
    assists, total_contribution = number_or_nan(selected.get("Ast")), number_or_nan(selected.get("G+A"))
    notes = []
    if pd.notna(difference):
        verdict = "기대치보다 높은 득점" if difference > 0 else "기대치보다 낮은 득점" if difference < 0 else "기대치와 같은 득점"
        notes.append(f"결정력 차이는 **{difference:+.2f}골**로, {verdict}입니다.")
        if pd.notna(average_difference):
            notes.append(f"현재 필터 평균({average_difference:+.2f}골)과 비교하면 {'높습니다' if difference > average_difference else '낮습니다'}.")
    if pd.notna(goals) and pd.notna(penalties) and goals > 0:
        notes.append(f"득점 중 페널티킥은 {penalties:.0f}골({penalties / goals:.0%})이며, 페널티킥 제외 득점은 {non_penalty:.0f}골입니다." if pd.notna(non_penalty) else f"득점 중 페널티킥은 {penalties:.0f}골({penalties / goals:.0%})입니다.")
    if pd.notna(total_contribution) and pd.notna(assists):
        notes.append(f"득점+도움은 {total_contribution:.0f}회(도움 {assists:.0f}회 포함)입니다.")
    if notes:
        st.markdown("\n\n".join(f"- {note}" for note in notes))
    else:
        st.info("자동 해석에 필요한 지표가 부족합니다.")

    st.subheader("두 선수 비교")
    if len(indices) < 2:
        st.info("비교하려면 현재 필터 조건에 해당하는 선수가 두 명 이상 필요합니다.")
        return
    if st.session_state.get("comparison_player_a") not in indices:
        st.session_state["comparison_player_a"] = selected_index
    if st.session_state.get("comparison_player_b") not in indices or st.session_state.get("comparison_player_b") == st.session_state.get("comparison_player_a"):
        st.session_state["comparison_player_b"] = next(index for index in indices if index != st.session_state["comparison_player_a"])
    comparison_columns = st.columns(2)
    player_a = comparison_columns[0].selectbox("선수 A", indices, format_func=lambda index: labels[index], key="comparison_player_a")
    player_b_options = [index for index in indices if index != player_a]
    if st.session_state.get("comparison_player_b") not in player_b_options:
        st.session_state["comparison_player_b"] = player_b_options[0]
    player_b = comparison_columns[1].selectbox("선수 B", player_b_options, format_func=lambda index: labels[index], key="comparison_player_b")
    comparison_metrics = (
        "Gls", "G-PK", "PK", "PKatt", "Ast", "G+A", "Sh_per90", "SoT%",
        "G/Sh", "G/SoT", "Min", "90s", "Age", "Expected_Gls_by_Sh", "Finishing_Diff",
    )
    rows, chart_rows = [], []
    for column in comparison_metrics:
        value_a, value_b = number_or_nan(players.loc[player_a, column]), number_or_nan(players.loc[player_b, column])
        rows.append({
            "지표": COLUMN_LABELS.get(column, column),
            "선수 A": format_number(value_a, 1 if column == "SoT%" else 2, "%" if column == "SoT%" else ""),
            "선수 B": format_number(value_b, 1 if column == "SoT%" else 2, "%" if column == "SoT%" else ""),
        })
        if pd.notna(value_a) and pd.notna(value_b):
            scale = max(abs(value_a), abs(value_b))
            chart_rows.extend((
                {"지표": COLUMN_LABELS.get(column, column), "선수": labels[player_a], "상대 지수": value_a / scale * 100 if scale else 0},
                {"지표": COLUMN_LABELS.get(column, column), "선수": labels[player_b], "상대 지수": value_b / scale * 100 if scale else 0},
            ))
    chart_columns = st.columns([1, 1.4])
    with chart_columns[0]:
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    with chart_columns[1]:
        if chart_rows:
            comparison_chart = px.bar(
                pd.DataFrame(chart_rows), x="상대 지수", y="지표", color="선수",
                barmode="group", orientation="h", range_x=[-110, 110],
                title="지표별 상대 지수 (각 지표의 최댓값 절대값 = 100)",
            )
            comparison_chart.add_vline(x=0, line_color="gray", line_width=1)
            st.plotly_chart(comparison_chart, width="stretch")
        else:
            st.info("비교 차트를 만들 수 있는 공통 지표가 없습니다.")


def render_extra_charts(players, selected):
    finishing_tab, efficiency_tab, distribution_tab = st.tabs(
        ["결정력 초과/미달", "슈팅 효율", "결정력 분포"]
    )
    with finishing_tab:
        valid = players.dropna(subset=["Finishing_Diff"])
        over = valid.loc[valid["Finishing_Diff"].gt(0)].nlargest(10, "Finishing_Diff")
        under = valid.loc[valid["Finishing_Diff"].lt(0)].nsmallest(10, "Finishing_Diff")
        chart_rows = []
        for name, group in (("결정력 초과", over), ("결정력 미달", under)):
            for _, row in group.iterrows():
                chart_rows.append({"선수": player_label(row), "결정력 차이": row["Finishing_Diff"], "구분": name})
        if chart_rows:
            chart = px.bar(
                pd.DataFrame(chart_rows), x="결정력 차이", y="선수", color="구분",
                orientation="h", color_discrete_map={"결정력 초과": "#00a86b", "결정력 미달": "#d62728"},
                title="결정력 초과/미달 TOP 10",
            )
            chart.add_vline(x=0, line_color="gray", line_width=1)
            chart.update_layout(yaxis={"categoryorder": "total ascending"})
            st.plotly_chart(chart, width="stretch")
        else:
            st.info("결정력 차이를 계산할 데이터가 없습니다.")

    with efficiency_tab:
        selected_name = format_display_value(selected.get("Player"), "Player")
        available = [column for column in ("SoT%", "G/Sh", "G/SoT") if column in players]
        if not available:
            st.info("슈팅 효율 지표가 없습니다.")
        else:
            chart_columns = st.columns(len(available))
            for position, column in enumerate(available):
                player_value = number_or_nan(selected.get(column))
                average = pd.to_numeric(players[column], errors="coerce").mean()
                with chart_columns[position]:
                    if pd.isna(player_value) or pd.isna(average):
                        st.info(f"{COLUMN_LABELS[column]} 값이 부족합니다.")
                        continue
                    comparison = pd.DataFrame([
                        {"대상": selected_name, "값": player_value},
                        {"대상": "필터 평균", "값": average},
                    ])
                    chart = px.bar(
                        comparison, x="대상", y="값", color="대상", text="값",
                        title=COLUMN_LABELS[column], labels={"값": COLUMN_LABELS[column]},
                    )
                    chart.update_traces(texttemplate="%{text:.2f}", textposition="outside")
                    st.plotly_chart(chart, width="stretch")
        st.caption(f"선택 선수: {selected_name} · 필터 평균은 현재 조건의 산술 평균입니다.")

    with distribution_tab:
        distribution_by = st.selectbox(
            "분포 기준", options=("Comp_clean", "Main_Pos"),
            format_func=lambda column: "리그" if column == "Comp_clean" else "포지션",
            key="finishing_distribution_group",
        )
        distribution = players.dropna(subset=["Finishing_Diff"]).copy()
        distribution = distribution.loc[
            ~distribution[distribution_by].astype("string").str.contains("/", na=False)
        ]
        if distribution_by == "Comp_clean":
            major_leagues = ("Premier League", "La Liga", "Bundesliga", "Serie A", "Ligue 1")
            distribution = distribution.loc[distribution["Comp_clean"].isin(major_leagues)]
        if distribution.empty:
            st.info("선택한 기준에서 표시할 결정력 차이 데이터가 없습니다.")
        else:
            distribution["그룹 표시"] = distribution[distribution_by].map(
                lambda value: format_display_value(value, distribution_by)
            )
            display_players = distribution["Player"].map(lambda value: format_display_value(value, "Player"))
            distribution["선수 표시"] = display_players
            chart = px.box(
                distribution, x="그룹 표시", y="Finishing_Diff", points="outliers",
                hover_data={"선수 표시": True, "Finishing_Diff": ":+.2f"},
                labels={"그룹 표시": COLUMN_LABELS[distribution_by], "Finishing_Diff": "결정력 차이"},
                title=f"{COLUMN_LABELS[distribution_by]}별 결정력 차이 분포",
            )
            st.plotly_chart(chart, width="stretch")
            if distribution_by == "Comp_clean":
                shown = set(distribution["Comp_clean"].dropna())
                st.caption("표시 리그: " + ", ".join(LEAGUE_NAMES_KO[league] for league in major_leagues if league in shown))


def render_advanced_analysis(players, selected):
    st.subheader("슈팅 양과 효율")
    efficiency_metric = st.selectbox(
        "슈팅 효율 지표", options=("SoT%", "G/Sh", "G/SoT"),
        format_func=lambda column: COLUMN_LABELS[column], key="advanced_efficiency_metric",
    )
    scatter = players.dropna(subset=["Sh_per90", efficiency_metric]).copy()
    if scatter.empty:
        st.info("슈팅량과 효율을 비교할 수 있는 데이터가 없습니다.")
    else:
        scatter["주 포지션 표시"] = scatter["Main_Pos"].fillna("미상")
        scatter["선수 표시"] = scatter["Player"].map(lambda value: format_display_value(value, "Player"))
        chart = px.scatter(
            scatter, x="Sh_per90", y=efficiency_metric, color="주 포지션 표시",
            size="Min", size_max=22, hover_name="선수 표시",
            hover_data={"Squad": True, "Comp_clean": True, "Finishing_Diff": ":+.2f"},
            labels={"Sh_per90": "90분당 슈팅", efficiency_metric: COLUMN_LABELS[efficiency_metric], "주 포지션 표시": "주 포지션"},
            title=f"90분당 슈팅과 {COLUMN_LABELS[efficiency_metric]}",
        )
        selected_point = scatter.loc[scatter.index == selected.name]
        if not selected_point.empty:
            chart.add_scatter(
                x=selected_point["Sh_per90"], y=selected_point[efficiency_metric],
                mode="markers", marker={"color": "black", "symbol": "star", "size": 17},
                name=f"선택 선수: {format_display_value(selected['Player'], 'Player')}",
            )
        st.plotly_chart(chart, width="stretch")

    st.subheader("득점 구성과 PK 의존도")
    goal_count = pd.to_numeric(players["Gls"], errors="coerce")
    penalty_goals = pd.to_numeric(players["PK"], errors="coerce")
    non_penalty_goals = pd.to_numeric(players["G-PK"], errors="coerce")
    players_with_pk = players.assign(
        PK_득점_비율=(penalty_goals / goal_count.where(goal_count.gt(0))) * 100
    )
    contribution_columns = st.columns(2)
    with contribution_columns[0]:
        share = players_with_pk.dropna(subset=["PK_득점_비율"]).nlargest(10, "PK_득점_비율")
        if share.empty:
            st.info("PK 의존도를 계산할 득점 데이터가 없습니다.")
        else:
            chart_data = share[["Player", "PK_득점_비율"]].copy()
            chart_data["선수"] = chart_data["Player"].map(lambda value: format_display_value(value, "Player"))
            chart = px.bar(chart_data, x="PK_득점_비율", y="선수", orientation="h", title="PK 득점 비중 TOP 10", labels={"PK_득점_비율": "전체 득점 중 PK 비중(%)"})
            st.plotly_chart(chart, width="stretch")
    with contribution_columns[1]:
        contribution = players.assign(
            비PK득점=non_penalty_goals,
            PK득점=penalty_goals,
            도움=pd.to_numeric(players["Ast"], errors="coerce"),
        ).dropna(subset=["G+A"]).nlargest(10, "G+A")
        if contribution.empty:
            st.info("득점+도움 기여 데이터를 확인할 수 없습니다.")
        else:
            contribution["선수 표시"] = contribution["Player"].map(lambda value: format_display_value(value, "Player"))
            melted = contribution.melt(
                id_vars=["선수 표시"], value_vars=["비PK득점", "PK득점", "도움"],
                var_name="기여 유형", value_name="횟수",
            )
            chart = px.bar(
                melted, x="횟수", y="선수 표시", color="기여 유형", orientation="h",
                title="득점+도움 기여 TOP 10", labels={"선수 표시": "선수"},
            )
            chart.update_layout(barmode="stack")
            st.plotly_chart(chart, width="stretch")

    st.subheader("리그·포지션·구단 및 출전 시간·나이 비교")
    group_column = st.selectbox(
        "비교 기준", options=("Comp_clean", "Main_Pos", "Squad"),
        format_func=lambda column: {"Comp_clean": "리그", "Main_Pos": "포지션", "Squad": "구단"}[column],
        key="advanced_group_column",
    )
    grouped = players.copy()
    if group_column in ("Comp_clean", "Squad"):
        grouped = grouped.loc[~grouped[group_column].astype("string").str.contains("/", na=False)]
    metrics = [column for column in ("Player", "Min", "90s", "Age", "Gls", "G-PK", "PK", "PKatt", "Ast", "G+A", "Sh_per90", "SoT%", "G/Sh", "G/SoT", "Finishing_Diff") if column in grouped]
    if grouped.empty:
        st.info("단일 리그·구단 기준으로 비교할 데이터가 없습니다.")
    else:
        summary = grouped.groupby(group_column, dropna=False)[metrics].agg({"Player": "size", **{column: "mean" for column in metrics if column != "Player"}})
        summary = summary.rename(columns={"Player": "선수 수"}).rename_axis(COLUMN_LABELS.get(group_column, group_column)).reset_index()
        if "Finishing_Diff" in summary:
            summary = summary.sort_values("Finishing_Diff", ascending=False, na_position="last")
        st.dataframe(localize_table(summary.head(25)), hide_index=True, width="stretch")


def render_league_club_summary(players):
    st.subheader("리그·구단 평균 결정력 요약")
    league_tab, club_tab = st.tabs(["리그별", "구단별"])
    for tab, column, label in ((league_tab, "Comp_clean", "리그"), (club_tab, "Squad", "구단")):
        with tab:
            summary = summarize_by_group(players, column)
            if summary.empty:
                st.info(f"{label}별 요약을 만들 데이터가 없습니다.")
                continue
            st.dataframe(localize_table(summary), hide_index=True, width="stretch")
            if "평균 결정력 차이" in summary and summary["평균 결정력 차이"].notna().any():
                chart_data = summary.sort_values("평균 결정력 차이", ascending=False).head(20).copy()
                chart_data["그룹 표시"] = chart_data[column].map(lambda value: format_display_value(value, column))
                chart = px.bar(
                    chart_data, x="평균 결정력 차이", y="그룹 표시", orientation="h",
                    title=f"{label} 평균 결정력 차이 TOP 20",
                    labels={"그룹 표시": label},
                )
                chart.add_vline(x=0, line_color="gray", line_width=1)
                st.plotly_chart(chart, width="stretch")


def render_rankings_and_data(players):
    st.title("순위 · 전체 데이터")
    over, under = st.columns(2)
    columns = ["Player", "Squad", "Comp_clean", "Main_Pos", "Gls", "Expected_Gls_by_Sh", "Finishing_Diff"]
    with over:
        st.markdown("### 결정력 초과 TOP 10")
        table = players.dropna(subset=["Finishing_Diff"]).nlargest(10, "Finishing_Diff")[columns]
        if table.empty:
            st.info("결정력 초과 순위를 표시할 데이터가 없습니다.")
        else:
            st.dataframe(localize_table(table), hide_index=True, width="stretch")
    with under:
        st.markdown("### 결정력 미달 TOP 10")
        table = players.dropna(subset=["Finishing_Diff"]).nsmallest(10, "Finishing_Diff")[columns]
        if table.empty:
            st.info("결정력 미달 순위를 표시할 데이터가 없습니다.")
        else:
            st.dataframe(localize_table(table), hide_index=True, width="stretch")

    st.subheader("필터링된 전체 선수 목록")
    sort_options = ("Finishing_Diff", "Gls", "G-PK", "PK", "Ast", "G+A", "Sh_per90", "SoT%", "G/Sh", "G/SoT", "Min", "90s", "Age")
    sort_column = st.selectbox(
        "정렬 기준", sort_options,
        format_func=lambda column: COLUMN_LABELS.get(column, column),
        key="full_list_sort_column",
    )
    sort_direction = st.radio("정렬 방향", ("내림차순", "오름차순"), horizontal=True, key="full_list_sort_direction")
    sorted_players = players.sort_values(sort_column, ascending=sort_direction == "오름차순", na_position="last")
    display_players = localize_table(sorted_players)
    st.dataframe(display_players, hide_index=True, width="stretch")
    st.download_button(
        "필터링된 전체 목록 CSV 다운로드",
        data=display_players.to_csv(index=False).encode("utf-8-sig"),
        file_name="filtered_players.csv", mime="text/csv",
    )


st.set_page_config(page_title="유럽 5대 리그 결정력 분석", layout="wide")

try:
    data_path = next((path for path in DATA_PATHS if path.is_file()), None)
    if data_path is not None:
        data = load_data(source_path=str(data_path))
        data_source_name = str(data_path)
    else:
        with st.sidebar:
            uploaded_file = st.file_uploader("선수 CSV 파일 업로드", type="csv")
        if uploaded_file is None:
            st.info("기본 데이터 파일을 찾을 수 없습니다. UTF-8 CSV 파일을 업로드해 주세요.")
            st.stop()
        data = load_data(uploaded_bytes=uploaded_file.getvalue())
        data_source_name = uploaded_file.name
except (OSError, UnicodeDecodeError, pd.errors.ParserError, pd.errors.EmptyDataError) as error:
    st.error(f"CSV를 읽지 못했습니다: {error}")
    st.stop()

if data.empty:
    st.warning("CSV에 표시할 선수 데이터가 없습니다.")
    st.stop()
if "Player" not in data.columns:
    st.warning("CSV에 선수 이름을 나타내는 Player 컬럼이 없습니다.")
    st.stop()

for column in ("Nation_clean", "Squad", "Comp_clean", "Main_Pos"):
    if column not in data.columns:
        data[column] = pd.NA
for column in NUMERIC_COLUMNS:
    if column not in data.columns:
        data[column] = float("nan")

league_options = sorted(data["Comp_clean"].dropna().astype(str).unique())
position_options = sorted(data["Main_Pos"].dropna().astype(str).unique())
PAGE_NAMES = ("대시보드", "선수 상세 · 맞대결", "리그 · 포지션 · 구단 분석", "순위 · 전체 데이터")


def reset_filters():
    st.session_state["selected_leagues"] = league_options
    st.session_state["selected_positions"] = position_options
    st.session_state["minimum_minutes"] = 450
    st.session_state["search_term"] = ""


with st.sidebar:
    st.header("페이지")
    st.radio("분석 메뉴", PAGE_NAMES, key="active_page", label_visibility="collapsed")
    st.divider()
    st.header("필터")
    st.button("필터 초기화", on_click=reset_filters, use_container_width=True)
    if "selected_leagues" not in st.session_state:
        st.session_state["selected_leagues"] = league_options
    if "selected_positions" not in st.session_state:
        st.session_state["selected_positions"] = position_options
    st.session_state["selected_leagues"] = [value for value in st.session_state["selected_leagues"] if value in league_options]
    st.session_state["selected_positions"] = [value for value in st.session_state["selected_positions"] if value in position_options]
    selected_leagues = st.multiselect(
        "리그", league_options,
        format_func=lambda value: format_display_value(value, "Comp_clean"),
        key="selected_leagues",
    )
    selected_positions = st.multiselect("주 포지션", position_options, key="selected_positions")
    st.slider("최소 출전 시간(분)", 0, 3500, step=50, key="minimum_minutes")
    st.text_input("영문 또는 한글 선수·팀 검색", key="search_term")
    st.radio("산점도 기준", ("시즌 누적", "90분당 환산"), key="chart_basis")
    st.caption(f"데이터: {data_source_name}")

filtered = data.loc[
    data["Comp_clean"].astype("string").isin(selected_leagues)
    & data["Main_Pos"].astype("string").isin(selected_positions)
    & data["Min"].ge(st.session_state["minimum_minutes"])
].copy()
search = st.session_state["search_term"].strip()
if search:
    searchable_columns = ("Player", "Nation_clean", "Squad", "Comp_clean")
    matches = pd.Series(False, index=filtered.index)
    for column in searchable_columns:
        source = filtered[column].astype("string").fillna("")
        localized = filtered[column].map(lambda value: format_display_value(value, column)).astype("string")
        matches |= source.str.contains(search, case=False, na=False, regex=False)
        matches |= localized.str.contains(search, case=False, na=False, regex=False)
    filtered = filtered.loc[matches].copy()

st.caption(f"현재 조회 선수: **{len(filtered):,}명** / 데이터 전체 {len(data):,}명")
if filtered.empty:
    st.warning("선택한 필터 조건에 해당하는 선수가 없습니다. 필터를 조정하거나 초기화해 주세요.")
    st.stop()

indices = filtered.index.tolist()
labels = {index: player_label(filtered.loc[index]) for index in indices}
if st.session_state.get("selected_player_index") not in indices:
    st.session_state["selected_player_index"] = indices[0]
selected_index = st.session_state["selected_player_index"]
selected_player = filtered.loc[selected_index]

page = st.session_state["active_page"]
if page == "대시보드":
    render_dashboard(filtered, selected_index, st.session_state["chart_basis"])
elif page == "선수 상세 · 맞대결":
    render_player_detail(filtered, indices, labels, selected_index)
elif page == "리그 · 포지션 · 구단 분석":
    st.title("리그 · 포지션 · 구단 분석")
    charts_tab, summary_tab, advanced_tab = st.tabs(
        ["추가 분석 차트", "리그·구단 평균 결정력 요약", "심화 지표 분석"]
    )
    with charts_tab:
        render_extra_charts(filtered, selected_player)
    with summary_tab:
        render_league_club_summary(filtered)
    with advanced_tab:
        render_advanced_analysis(filtered, selected_player)
else:
    render_rankings_and_data(filtered)
