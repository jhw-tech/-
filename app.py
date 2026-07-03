import os
import datetime
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# -------------------------------------------------------------
# [초기 설정] CSV 파일 생성 (데이터가 존재하지 않을 때만 최초 1회 실행)
# -------------------------------------------------------------
MASTER_FILE = "T_마스터.csv"
LOG_FILE = "T_로그.csv"

if not os.path.exists(MASTER_FILE):
    master_df = pd.DataFrame([
        {"동": "1동", "입추일": "2026-02-19", "입식일": "2026-06-05"},
        {"동": "2동", "입추일": "2025-05-12", "입식일": "2025-08-23"},
        {"동": "3동", "입추일": "2025-04-03", "입식일": "2025-07-13"},
        {"동": "4동", "입추일": "2024-12-30", "입식일": "2025-04-27"},
        {"동": "5동", "입추일": "2025-10-23", "입식일": "2026-02-09"},
        {"동": "A동", "입추일": "2025-12-11", "입식일": "2026-03-23"},
        {"동": "B동", "입추일": "2025-06-12", "입식일": "2025-09-21"},
        {"동": "C동", "입추일": "2025-09-15", "입식일": "2025-12-28"},
        {"동": "D동", "입추일": "2026-01-22", "입식일": "2026-05-05"},
    ])
    master_df.to_csv(MASTER_FILE, index=False, encoding="utf-8-sig")

if not os.path.exists(LOG_FILE):
    initial_logs = [
        # 1동
        {"동": "1동", "일령": 106, "구분": "입식", "체중": 1347.0, "균일도": 90.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "1동", "일령": 106, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "1동", "일령": 109, "구분": "체중측정", "체중": 1480.0, "균일도": 87.0, "사료": None, "비고": ""},
        {"동": "1동", "일령": 120, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        # 2동
        {"동": "2동", "일령": 103, "구분": "입식", "체중": 1289.0, "균일도": 86.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "2동", "일령": 107, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "2동", "일령": 121, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        {"동": "2동", "일령": 177, "구분": "체중측정", "체중": 2044.0, "균일도": 88.0, "사료": None, "비고": ""},
        {"동": "2동", "일령": 191, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-105", "비고": ""},
        {"동": "2동", "일령": 245, "구분": "체중측정", "체중": 2176.0, "균일도": 83.0, "사료": None, "비고": ""},
        {"동": "2동", "일령": 261, "구분": "체중+사료변경", "체중": 2195.0, "균일도": 80.0, "사료": "k-110", "비고": ""},
        {"동": "2동", "일령": 294, "구분": "체중측정", "체중": 2249.0, "균일도": 82.0, "사료": None, "비고": ""},
        {"동": "2동", "일령": 296, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-115", "비고": ""},
        {"동": "2동", "일령": 331, "구분": "체중측정", "체중": 2303.0, "균일도": 85.0, "사료": None, "비고": ""},
        {"동": "2동", "일령": 334, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-120", "비고": ""},
        {"동": "2동", "일령": 349, "구분": "체중측정", "체중": 2304.0, "균일도": 84.0, "사료": None, "비고": ""},
        # 3동
        {"동": "3동", "일령": 101, "구분": "입식", "체중": 1299.0, "균일도": 81.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "3동", "일령": 107, "구분": "체중측정", "체중": 1391.0, "균일도": 91.0, "사료": None, "비고": ""},
        {"동": "3동", "일령": 110, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "3동", "일령": 122, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        {"동": "3동", "일령": 192, "구분": "체중측정", "체중": 1986.0, "균일도": 85.0, "사료": None, "비고": ""},
        {"동": "3동", "일령": 216, "구분": "체중측정", "체중": 2029.0, "균일도": 80.0, "사료": None, "비고": ""},
        {"동": "3동", "일령": 229, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-105", "비고": ""},
        {"동": "3동", "일령": 240, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-110", "비고": ""},
        {"동": "3동", "일령": 284, "구분": "체중측정", "체중": 2253.0, "균일도": 75.0, "사료": None, "비고": ""},
        {"동": "3동", "일령": 300, "구분": "체중+사료변경", "체중": 2242.0, "균일도": 77.0, "사료": "k-115", "비고": ""},
        {"동": "3동", "일령": 333, "구분": "체중측정", "체중": 2269.0, "균일도": 77.0, "사료": None, "비고": ""},
        {"동": "3동", "일령": 336, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-120", "비고": ""},
        {"동": "3동", "일령": 370, "구분": "체중측정", "체중": 2322.0, "균일도": 71.0, "사료": None, "비고": ""},
        {"동": "3동", "일령": 377, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-125", "비고": ""},
        {"동": "3동", "일령": 388, "구분": "체중측정", "체중": 2314.0, "균일도": 74.0, "사료": None, "비고": ""},
        # 4동
        {"동": "4동", "일령": 118, "구분": "입식", "체중": 1452.0, "균일도": 84.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "4동", "일령": 115, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": "육성기"},
        {"동": "4동", "일령": 201, "구분": "체중측정", "체중": 2127.0, "균일도": 86.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 206, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-105", "비고": ""},
        {"동": "4동", "일령": 234, "구분": "체중측정", "체중": 2134.0, "균일도": 86.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 270, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-110", "비고": ""},
        {"동": "4동", "일령": 286, "구분": "체중측정", "체중": 2188.0, "균일도": 82.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 289, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-115", "비고": ""},
        {"동": "4동", "일령": 310, "구분": "체중측정", "체중": 2224.0, "균일도": 85.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 316, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-120", "비고": ""},
        {"동": "4동", "일령": 378, "구분": "체중측정", "체중": 2339.0, "균일도": 80.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 395, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-125", "비고": ""},
        {"동": "4동", "일령": 396, "구분": "체중측정", "체중": 2325.0, "균일도": 77.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 427, "구분": "체중측정", "체중": 2384.0, "균일도": 75.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 436, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-130", "비고": ""},
        {"동": "4동", "일령": 464, "구분": "체중측정", "체중": 2389.0, "균일도": 73.0, "사료": None, "비고": ""},
        {"동": "4동", "일령": 551, "구분": "체중측정", "체중": 2358.0, "균일도": 65.0, "사료": None, "비고": ""},
        # 5동
        {"동": "5동", "일령": 109, "구분": "입식", "체중": 1362.0, "균일도": 75.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "5동", "일령": 112, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "5동", "일령": 121, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        {"동": "5동", "일령": 185, "구분": "체중측정", "체중": 2096.0, "균일도": 80.0, "사료": None, "비고": ""},
        {"동": "5동", "일령": 228, "구분": "체중측정", "체중": 2231.0, "균일도": 71.0, "사료": None, "비고": ""},
        {"동": "5동", "일령": 230, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-105", "비고": ""},
        # A동
        {"동": "A동", "일령": 102, "구분": "입식", "체중": 1350.0, "균일도": 87.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "A동", "일령": 105, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "A동", "일령": 114, "구분": "체중측정", "체중": 1525.0, "균일도": 91.0, "사료": None, "비고": ""},
        {"동": "A동", "일령": 120, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        {"동": "A동", "일령": 179, "구분": "체중측정", "체중": 2080.0, "균일도": 82.0, "사료": None, "비고": ""},
        {"동": "A동", "일령": 182, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-105", "비고": ""},
        # B동
        {"동": "B동", "일령": 101, "구분": "입식", "체중": 1343.0, "균일도": 83.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "B동", "일령": 105, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "B동", "일령": 112, "구분": "체중측정", "체중": 1482.0, "균일도": 87.0, "사료": None, "비고": ""},
        {"동": "B동", "일령": 115, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        {"동": "B동", "일령": 212, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-105", "비고": ""},
        {"동": "B동", "일령": 214, "구분": "체중측정", "체중": 2187.0, "균일도": 85.0, "사료": None, "비고": ""},
        {"동": "B동", "일령": 226, "구분": "체중측정", "체중": 2214.0, "균일도": 84.0, "사료": None, "비고": ""},
        {"동": "B동", "일령": 233, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-110", "비고": ""},
        {"동": "B동", "일령": 263, "구분": "체중측정", "체중": 2269.0, "균일도": 80.0, "사료": None, "비고": ""},
        {"동": "B동", "일령": 266, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-115", "비고": ""},
        {"동": "B동", "일령": 299, "구분": "체중측정", "체중": 2315.0, "균일도": 77.0, "사료": None, "비고": ""},
        {"동": "B동", "일령": 304, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-120", "비고": ""},
        {"동": "B동", "일령": 318, "구분": "체중측정", "체중": 2349.0, "균일도": 77.0, "사료": None, "비고": ""},
        # C동
        {"동": "C동", "일령": 104, "구분": "입식", "체중": 1319.0, "균일도": 93.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "C동", "일령": 107, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "C동", "일령": 120, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        {"동": "C동", "일령": 204, "구분": "체중측정", "체중": 2091.0, "균일도": 81.0, "사료": None, "비고": ""},
        {"동": "C동", "일령": 207, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-105", "비고": ""},
        {"동": "C동", "일령": 222, "구분": "체중측정", "체중": 2138.0, "균일도": 79.0, "사료": None, "비고": ""},
        {"동": "C동", "일령": 266, "구분": "체중측정", "체중": 2183.0, "균일도": 81.0, "사료": None, "비고": ""},
        # D동
        {"동": "D동", "일령": 103, "구분": "입식", "체중": 1346.0, "균일도": 90.0, "사료": "k-3", "비고": "입식 및 k-3 시작"},
        {"동": "D동", "일령": 106, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-4", "비고": ""},
        {"동": "D동", "일령": 111, "구분": "체중측정", "체중": 1488.0, "균일도": 87.0, "사료": None, "비고": ""},
        {"동": "D동", "일령": 122, "구분": "사료변경", "체중": None, "균일도": None, "사료": "k-100", "비고": ""},
        {"동": "D동", "일령": 137, "구분": "체중측정", "체중": 1901.0, "균일도": 85.0, "사료": None, "비고": ""},
    ]
    log_df = pd.DataFrame(initial_logs)
    log_df.to_csv(LOG_FILE, index=False, encoding="utf-8-sig")

# -------------------------------------------------------------
# [데이터 불러오기 및 가공]
# -------------------------------------------------------------
master_data = pd.read_csv(MASTER_FILE)
log_data = pd.read_csv(LOG_FILE)

# [변경 핵심 ①] 생일을 1일령으로 보므로, 실제 일자(달력 날짜)는 '입추일 + 일령 - 1'로 보정합니다.
def get_calendar_date(row):
    try:
        birth_str = master_data.loc[master_data["동"] == row["동"], "입추일"].values[0]
        birth_dt = datetime.datetime.strptime(birth_str, "%Y-%m-%d").date()
        target_dt = birth_dt + datetime.timedelta(days=int(row["일령"]) - 1)
        return target_dt.strftime("%Y-%m-%d")
    except:
        return None

log_data["일자"] = log_data.apply(get_calendar_date, axis=1)

# -------------------------------------------------------------
# [대시보드 UI 설계]
# -------------------------------------------------------------
st.set_page_config(layout="wide")
st.title("📊 스마트 양계 농가 통합 대시보드")

# 사이드바 1. 기준 날짜
st.sidebar.header("📅 대시보드 설정 및 데이터 기록")
reference_date = st.sidebar.date_input("기준 날짜 설정", datetime.date.today())
ref_date_str = reference_date.strftime("%Y-%m-%d")

# 사이드바 2. 신규 계사(동) 자체 등록 양식
with st.sidebar.expander("🏠 1. 신규 계사(동) 추가하기"):
    with st.form("new_dong_form", clear_on_submit=True):
        new_dong_name = st.text_input("새로운 동 이름 (예: E동)")
        new_birth_date = st.date_input("입추일 설정", datetime.date.today())
        new_housing_date = st.date_input("입식일 설정", datetime.date.today())
        
        dong_save_btn = st.form_submit_button("💾 계사 새로 등록")
        
        if dong_save_btn:
            if new_dong_name:
                if new_dong_name in master_data["동"].values:
                    st.error("이미 존재하는 계사(동) 이름입니다.")
                else:
                    new_dong_row = {
                        "동": new_dong_name,
                        "입추일": new_birth_date.strftime("%Y-%m-%d"),
                        "입식일": new_housing_date.strftime("%Y-%m-%d")
                    }
                    pd.DataFrame([new_dong_row]).to_csv(MASTER_FILE, mode='a', header=False, index=False, encoding="utf-8-sig")
                    st.success(f"{new_dong_name}이 정상 등록되었습니다. 리로딩 중...")
                    st.rerun()
            else:
                st.error("동 이름을 반드시 입력해 주세요.")

# 사이드바 3. 데이터 추가 입력 폼
with st.sidebar.form("new_data_form", clear_on_submit=True):
    st.subheader("📝 2. 신규 데이터 기록")
    in_dong = st.selectbox("계사 선택", master_data["동"])
    in_age = st.number_input("일령(일)", min_value=1, value=120)
    in_type = st.selectbox("기록 구분", ["체중측정", "사료변경", "체중+사료변경"])
    in_weight = st.number_input("체중(g) [측정 시에만 입력]", min_value=0.0, value=0.0, step=1.0)
    in_unif = st.number_input("균일도(%) [측정 시에만 입력]", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    in_feed = st.selectbox("사료명 선택 [변경 시에만 선택]", ["선택 안 함", "k-3", "k-4", "k-100", "k-105", "k-110", "k-115", "k-120", "k-125", "k-130"])
    in_comment = st.text_input("비고", value="")
    
    save_btn = st.form_submit_button("💾 데이터 저장")
    
    if save_btn:
        weight_val = in_weight if in_weight > 0 else None
        unif_val = in_unif if in_unif > 0 else None
        feed_val = in_feed if in_feed != "선택 안 함" else None
        
        new_row = {
            "동": in_dong,
            "일령": int(in_age),
            "구분": in_type,
            "체중": weight_val,
            "균일도": unif_val,
            "사료": feed_val,
            "비고": in_comment
        }
        temp_df = pd.DataFrame([new_row])
        temp_df.to_csv(LOG_FILE, mode='a', header=False, index=False, encoding="utf-8-sig")
        st.success("데이터가 파일에 기록되었습니다. 대시보드를 새로고침합니다.")
        st.rerun()

# -------------------------------------------------------------
# [메인 화면 1] 전체 현황 테이블 산출
# -------------------------------------------------------------
st.subheader(f"🏠 계사별 실시간 전체 현황 ({ref_date_str} 기준)")

dashboard_rows = []
for idx, m_row in master_data.iterrows():
    dong = m_row["동"]
    birth_dt = datetime.datetime.strptime(m_row["입추일"], "%Y-%m-%d").date()
    
    # [변경 핵심 ②] 일령은 입추일 당일을 1일차로 치므로 '+ 1'을 해줍니다.
    current_age = (reference_date - birth_dt).days + 1
    current_week = round(current_age / 7, 1)
    
    # 해당 날짜까지 쌓인 로그 필터링
    dong_hist = log_data[(log_data["동"] == dong) & (log_data["일자"] <= ref_date_str)]
    
    # 현재 사료 도출
    feed_logs = dong_hist.dropna(subset=["사료"]).sort_values("일령")
    curr_feed = feed_logs.iloc[-1]["사료"] if not feed_logs.empty else "-"
    
    # 최근 측정치 및 직전 대비 증체량 산출
    weight_logs = dong_hist.dropna(subset=["체중"]).sort_values("일령")
    
    last_measure_age = "-"
    last_weight = "-"
    last_unif = "-"
    gain_str = "-"
    
    if not weight_logs.empty:
        last_measure_age = int(weight_logs.iloc[-1]["일령"])
        last_weight = int(weight_logs.iloc[-1]["체중"])
        last_unif = int(weight_logs.iloc[-1]["균일도"])
        
        if len(weight_logs) >= 2:
            prev_weight = int(weight_logs.iloc[-2]["체중"])
            diff = last_weight - prev_weight
            gain_str = f"+{diff}g" if diff >= 0 else f"{diff}g"
        else:
            gain_str = "-"
        
    dashboard_rows.append({
        "동": dong,
        "입추일": m_row["입추일"],
        "입식일": m_row["입식일"],
        "현재 일령": f"{current_age}일",
        "현재 주령": f"{current_week}주령",
        "현재 사료": curr_feed,
        "최근 측정일령": f"{last_measure_age}일" if last_measure_age != "-" else "-",
        "최근 체중(g)": f"{last_weight}g" if last_weight != "-" else "-",
        "균일도(%)": f"{last_unif}%" if last_unif != "-" else "-",
        "직전 대비 증체량": gain_str
    })

st.dataframe(pd.DataFrame(dashboard_rows), use_container_width=True)

# -------------------------------------------------------------
# [메인 화면 2] 플롯리(Plotly) 이중 축 시각화 그래프 및 동별 상세 로그 관리
# -------------------------------------------------------------
st.write("---")
st.subheader("📈 동별 세부 성장 곡선 및 데이터 관리")
view_dong = st.selectbox("분석 및 기록 관리할 계사 선택", master_data["동"], index=1)

# 선택된 동의 전체 기록 추출
view_logs = log_data[log_data["동"] == view_dong].sort_values("일령")

if not view_logs.empty:
    # 이중 Y축 서브플롯 설정
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    # 1. 체중 꺾은선 추가 (왼쪽 Y축)
    w_data = view_logs.dropna(subset=["체중"])
    fig.add_trace(
        go.Scatter(
            x=w_data["일령"], 
            y=w_data["체중"], 
            name="평균 체중(g)", 
            mode="lines+markers",
            line=dict(color="#1f77b4", width=3),
            marker=dict(size=8),
            hovertemplate="일령: %{x}일<br>체중: %{y}g<extra></extra>"
        ),
        secondary_y=False
    )
    
    # 2. 균일도 꺾은선 추가 (오른쪽 Y축)
    u_data = view_logs.dropna(subset=["균일도"])
    fig.add_trace(
        go.Scatter(
            x=u_data["일령"], 
            y=u_data["균일도"], 
            name="균일도(%)", 
            mode="lines+markers",
            line=dict(color="#d62728", width=2, dash="dash"),
            marker=dict(size=7, symbol="square"),
            hovertemplate="일령: %{x}일<br>균일도: %{y}%<extra></extra>"
        ),
        secondary_y=True
    )
    
    # 3. 사료 교체 시점 반영 (주황색 세로 점선 및 상단 텍스트 태그)
    feed_changes = view_logs.dropna(subset=["사료"])
    for _, f_row in feed_changes.iterrows():
        fig.add_vline(x=f_row["일령"], line_width=1.5, line_dash="dash", line_color="#ff7f0e")
        fig.add_annotation(
            x=f_row["일령"], 
            y=1.05, 
            yref="paper",
            text=f"<b>{f_row['사료']}</b> 변경",
            showarrow=False,
            font=dict(color="#ff7f0e", size=10),
            bgcolor="white",
            bordercolor="#ff7f0e",
            borderwidth=1,
            borderpad=3
        )
        
    fig.update_layout(
        title=dict(text=f"<b>[{view_dong}]</b> 체중 발육 및 균일도 변화 곡선", font=dict(size=18)),
        xaxis=dict(title="일령 (입추 후 경과일)", gridcolor="#eaeaea", tickmode="linear", dtick=50),
        yaxis=dict(title="평균 체중 (g)", gridcolor="#eaeaea", range=[1000, 3000]),
        yaxis2=dict(title="균일도 (%)", gridcolor="#eaeaea", range=[50, 100], showgrid=False),
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.1, xanchor="right", x=1),
        plot_bgcolor="white"
    )
    
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("시각화할 기록이 존재하지 않습니다.")

# -------------------------------------------------------------
# [변경 핵심 ③] [동별 로그 조회 및 개별 삭제] 
# -------------------------------------------------------------
st.write("---")
st.subheader(f"📋 {view_dong} 상세 데이터 조회 및 개별 행 삭제")
st.markdown(f"선택하신 **[{view_dong}]**의 전체 일자별 기록만 필터링한 내역입니다. 오타가 있는 행 번호를 골라 제거할 수 있습니다.")

# 선택한 동의 기록만 추려 복사
dong_logs_display = view_logs.copy()

if not dong_logs_display.empty:
    # 원본 파일에서 정확한 매칭 및 삭제를 위해 인덱스를 '번호' 칼럼으로 노출
    dong_logs_display.insert(0, "번호", dong_logs_display.index)
    
    # 필터링된 테이블만 깔끔하게 출력
    st.dataframe(dong_logs_display, use_container_width=True)
    
    # 현재 동의 인덱스 내에서만 다중 선택이 가능하도록 설정
    delete_targets = st.multiselect(
        f"❌ {view_dong}에서 잘못 입력되어 삭제할 데이터 번호(Index)를 선택해 주세요.",
        view_logs.index,
        format_func=lambda x: f"[{x}] {view_logs.loc[x, '일령']}일령 | {view_logs.loc[x, '구분']} | 체중: {view_logs.loc[x, '체중']} | 사료: {view_logs.loc[x, '사료']}"
    )
    
    if st.button(f"🗑️ 선택한 {view_dong} 데이터 삭제하기"):
        if delete_targets:
            # 원본 로그에서 선택한 인덱스를 제거
            updated_log_data = log_data.drop(delete_targets)
            # 가상 연산했던 일자 열은 떼어내고 원본 구조로 CSV 덮어쓰기
            updated_log_data.drop(columns=["일자"], errors="ignore").to_csv(LOG_FILE, index=False, encoding="utf-8-sig")
            
            st.success(f"{len(delete_targets)}개의 기록이 성공적으로 삭제되었습니다. 데이터를 다시 불러옵니다.")
            st.rerun()
        else:
            st.warning("삭제 대상이 선택되지 않았습니다. 지울 로그 번호를 먼저 선택해 주세요.")
else:
    st.info(f"{view_dong}에 기입된 데이터 기록이 없습니다.")