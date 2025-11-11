# geopark_app.py
# Streamlit 지질공원 소개 + 간단 퀴즈 앱 예시 코드

import streamlit as st
import pandas as pd

# -----------------------------
# 기본 설정
# -----------------------------
st.set_page_config(
    page_title="지질공원 탐방",
    layout="wide"
)

st.title("🗺️ 지질공원 탐방 앱")
st.write("지질공원의 위치와 특징, 학습활동, 퀴즈를 한 번에 볼 수 있는 간단한 예시 앱입니다.")

# -----------------------------
# 예시용 지질공원 데이터
# (원하면 나중에 더 추가해서 쓰면 됨)
# -----------------------------
geoparks = [
    {
        "name": "제주도 세계지질공원",
        "region": "제주특별자치도",
        "type": "세계지질공원",
        "lat": 33.389,
        "lon": 126.53,
        "summary": "화산섬 전체가 야외 지질 박물관인 대표적인 세계지질공원.",
        "features": [
            "한라산 순상화산과 분화구(백록담)",
            "용암 동굴(만장굴 등)",
            "오름(측화산)과 주상절리"
        ],
        "learning_ideas": [
            "화산 활동 과정 모형 만들기",
            "용암 동굴 형성 과정 조사 후 발표",
            "주상절리 사진을 활용한 기하학적 패턴 찾기"
        ],
        "quiz": {
            "question": "제주도 지질공원을 대표하는 지형이 아닌 것은 무엇일까요?",
            "options": [
                "한라산 순상화산",
                "용암 동굴",
                "빙하 U자 계곡",
                "주상절리"
            ],
            "answer_index": 2,  # 0부터 시작(빙하 U자 계곡)
            "explanation": "제주도는 화산섬이라 화산 지형이 발달했지만, 빙하 작용으로 만들어지는 U자 계곡은 나타나지 않습니다."
        }
    },
    {
        "name": "울릉도·독도 국가지질공원",
        "region": "경상북도 울릉군",
        "type": "국가지질공원",
        "lat": 37.484,
        "lon": 130.905,
        "summary": "화산섬 울릉도와 화산체가 침식된 독도의 지질을 관찰할 수 있는 지질공원.",
        "features": [
            "화산암(조면암, 안산암 등)",
            "해식애와 해식동굴",
            "독도의 화산체 잔해"
        ],
        "learning_ideas": [
            "화산암의 색·입자 크기 관찰 후 분류 활동",
            "해식동굴 형성 과정 카드 정렬 활동",
            "독도의 형성 과정을 지도로 정리하기"
        ],
        "quiz": {
            "question": "울릉도·독도 지질공원과 가장 관련 깊은 자연 작용은 무엇일까요?",
            "options": [
                "조륙운동",
                "화산 활동과 파랑에 의한 침식",
                "빙하 침식",
                "사막화"
            ],
            "answer_index": 1,
            "explanation": "울릉도·독도는 화산 활동으로 형성되었고, 이후 파랑 작용에 의해 해식애·해식동굴 등이 발달했습니다."
        }
    },
    {
        "name": "무등산권 유네스코 세계지질공원",
        "region": "광주광역시·전라남도",
        "type": "세계지질공원",
        "lat": 35.139,
        "lon": 126.988,
        "summary": "주상절리로 유명한 무등산 서석대·입석대를 중심으로 한 세계지질공원.",
        "features": [
            "수직 주상절리(서석대, 입석대)",
            "응회암과 화산쇄설암 지층",
            "하천 침식에 의한 계곡 발달"
        ],
        "learning_ideas": [
            "주상절리 모형(스펀지, 종이 등) 만들기",
            "암석 기록을 통해 화산 분출 순서 추리하기",
            "지형 단면도 그리기 활동"
        ],
        "quiz": {
            "question": "무등산 서석대·입석대의 주상절리는 어떤 과정으로 만들어졌을까요?",
            "options": [
                "용암이 천천히 식으면서 수축하여 기둥 모양으로 갈라짐",
                "빙하가 암석을 깎아내면서 형성됨",
                "바람에 의해 사암층이 침식됨",
                "석회암이 물에 녹아 없어지면서 생김"
            ],
            "answer_index": 0,
            "explanation": "뜨거운 용암이 식으면서 수축해 기둥 모양의 균열이 생기면 주상절리가 만들어집니다."
        }
    }
]

# 지도 표시용 데이터프레임
map_df = pd.DataFrame(
    [
        {"name": g["name"], "lat": g["lat"], "lon": g["lon"]}
        for g in geoparks
    ]
)

# 이름 → 데이터 매핑
geopark_dict = {g["name"]: g for g in geoparks}

# -----------------------------
# 사이드바: 지질공원 선택 & 보기 모드 선택
# -----------------------------
with st.sidebar:
    st.header("⚙️ 설정")
    selected_name = st.selectbox(
        "지질공원을 선택하세요",
        [g["name"] for g in geoparks]
    )

    view_mode = st.radio(
        "보기 모드",
        ["기본 정보", "지형·지질 특징", "학습 활동 아이디어", "퀴즈 풀기", "모든 지질공원 지도"],
        index=0
    )

selected_geopark = geopark_dict[selected_name]

# -----------------------------
# 본문 레이아웃
# -----------------------------
col_info, col_extra = st.columns([2, 1])

with col_info:
    st.subheader(f"📍 {selected_geopark['name']}")
    st.caption(f"{selected_geopark['type']} · {selected_geopark['region']}")

    if view_mode == "기본 정보":
        st.markdown("### 📝 개요")
        st.write(selected_geopark["summary"])

        st.markdown("### 🔍 위치")
        st.map(
            pd.DataFrame(
                [{"lat": selected_geopark["lat"], "lon": selected_geopark["lon"]}]
            ),
            zoom=8
        )

    elif view_mode == "지형·지질 특징":
        st.markdown("### 🪨 지형·지질 특징")
        for i, f in enumerate(selected_geopark["features"], start=1):
            st.markdown(f"- {i}. {f}")

    elif view_mode == "학습 활동 아이디어":
        st.markdown("### 🧪 수업·학습 활동 아이디어")
        st.info("수업 시간이나 프로젝트 활동에 바로 활용할 수 있는 간단한 아이디어 예시입니다.")
        for i, idea in enumerate(selected_geopark["learning_ideas"], start=1):
            st.markdown(f"**활동 {i}.** {idea}")

    elif view_mode == "퀴즈 풀기":
        st.markdown("### ❓ 지질 퀴즈")
        quiz = selected_geopark["quiz"]
        st.write(quiz["question"])

        user_answer = st.radio(
            "정답이라고 생각되는 보기를 고르세요.",
            quiz["options"],
            index=None
        )

        if st.button("정답 확인"):
            if user_answer is None:
                st.warning("먼저 보기를 선택해 주세요!")
            else:
                correct_option = quiz["options"][quiz["answer_index"]]
                if user_answer == correct_option:
                    st.success("✅ 정답입니다! 잘했어요 👏")
                else:
                    st.error(f"❌ 아쉽네요. 정답은 **『{correct_option}』** 입니다.")
                st.markdown(f"**설명:** {quiz['explanation']}")

    elif view_mode == "모든 지질공원 지도":
        st.markdown("### 🌏 우리나라 지질공원 위치")
        st.write("예시로 입력된 지질공원들의 위치를 지도에서 한눈에 볼 수 있어요.")
        st.map(map_df, zoom=5)

with col_extra:
    st.markdown("### ℹ️ 안내")
    st.write(
        """
        이 앱은 **Streamlit 연습용 예시 코드**입니다.  
        실제 수업에서 활용할 때는:
        - 지질공원 목록과 설명을 더 추가하고
        - 사진, 동영상, 자료 링크 등을 붙이고
        - 퀴즈 문항을 학년 수준에 맞게 수정해 보세요.
        """
    )

    st.markdown("---")
    st.markdown("#### 🔧 코드 수정 팁")
    st.write(
        """
        - `geoparks` 리스트에 새로운 지질공원 딕셔너리를 추가하면 됩니다.  
        - `features`, `learning_ideas`, `quiz` 부분도 같은 형식으로 확장 가능해요.  
        - 필요하면 CSV 파일이나 구글 스프레드시트에서 데이터를 불러오도록 바꿀 수도 있습니다.
        """
    )

if __name__ == "__main__":
    # Streamlit에서는 필요 없지만,
    # 일반 파이썬 실행을 고려해 관습적으로 넣어둘 수 있음.
    pass
