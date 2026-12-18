
import streamlit as st

# ==========================================
# 1. 페이지 설정
# ==========================================
st.set_page_config(
    page_title="FIND YOUR PATH | Career Discovery",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. 디자인 CSS
# ==========================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Pretendard:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Pretendard', sans-serif;
}

.stApp {
    background: #F5F5F2;
    color: #17233C;
}

header {visibility: hidden;}
footer {visibility: hidden;}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0 28px 0;
    border-bottom: 1px solid #E3E4E0;
    margin-bottom: 45px;
}

.logo {
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 2px;
    color: #17233C;
}

.nav-right {
    font-size: 12px;
    color: #777F8E;
    letter-spacing: 2px;
}

.hero {
    background: #17233C;
    padding: 52px 45px;
    border-radius: 24px;
    color: white;
    margin-bottom: 35px;
    position: relative;
}

.eyebrow {
    color: #B9C7E4;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
    margin-bottom: 20px;
}

.hero-title {
    font-size: 43px;
    font-weight: 800;
    line-height: 1.25;
    letter-spacing: -2px;
    margin-bottom: 15px;
}

.hero-desc {
    font-size: 14px;
    color: #C5CDDB;
    line-height: 1.9;
    font-weight: 300;
}

.hero-number {
    font-size: 75px;
    font-weight: 800;
    color: #334363;
    text-align: right;
}

.section-label {
    color: #8C93A0;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2.5px;
    margin-bottom: 10px;
}

.section-title {
    font-size: 25px;
    font-weight: 800;
    color: #17233C;
    letter-spacing: -1px;
    margin-bottom: 10px;
}

.section-desc {
    color: #858B96;
    font-size: 13px;
    line-height: 1.8;
}

.info-card {
    background: white;
    padding: 25px;
    border: 1px solid #E9EAE6;
    border-radius: 18px;
    height: 100%;
}

.job-card {
    background: white;
    border: 1px solid #E6E8E5;
    border-radius: 18px;
    padding: 25px;
    min-height: 285px;
}

.job-number {
    font-size: 11px;
    letter-spacing: 2px;
    color: #A0A7B1;
    font-weight: 700;
}

.job-name {
    font-size: 22px;
    font-weight: 800;
    color: #17233C;
    margin-top: 13px;
    margin-bottom: 13px;
}

.job-desc {
    color: #747D8B;
    font-size: 13px;
    line-height: 1.9;
    min-height: 72px;
}

.job-meta {
    font-size: 11px;
    color: #89909B;
    font-weight: 700;
    margin-top: 18px;
    margin-bottom: 6px;
    letter-spacing: 1px;
}

.job-value {
    color: #344967;
    font-size: 12px;
    line-height: 1.8;
}

.tag {
    display: inline-block;
    padding: 7px 12px;
    border-radius: 20px;
    background: #EDF1F8;
    color: #344967;
    font-size: 11px;
    font-weight: 600;
    margin: 3px;
}

.stButton > button {
    background: #17233C !important;
    color: white !important;
    border: none !important;
    border-radius: 11px !important;
    height: 49px !important;
    font-weight: 700 !important;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #334967 !important;
    transform: translateY(-2px);
}

.stSelectbox > div > div {
    background: white;
    border-radius: 12px;
    border-color: #E3E6EA;
}

.result-banner {
    background: #E9EDF3;
    border-radius: 18px;
    padding: 25px;
    margin: 15px 0 25px 0;
}

.result-type {
    font-size: 35px;
    font-weight: 800;
    color: #17233C;
}

.result-sub {
    color: #64748B;
    font-size: 13px;
    margin-top: 5px;
}

.footer {
    border-top: 1px solid #E3E4E0;
    margin-top: 55px;
    padding-top: 22px;
    text-align: center;
    color: #9BA0A8;
    font-size: 11px;
    line-height: 2;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E9EAE6;
    border-radius: 15px;
    padding: 18px;
}

@media(max-width: 700px) {
    .hero {padding: 32px 22px;}
    .hero-title {font-size: 30px;}
    .hero-number {font-size: 40px;}
    .section-title {font-size: 21px;}
    .block-container {padding: 1rem;}
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. MBTI 데이터
# ==========================================

career_data = {
    "INTJ": {
        "name": "전략가",
        "keyword": "전략 · 분석 · 독립성",
        "intro": "복잡한 문제를 분석하고 장기적인 목표를 설계하는 데 관심을 가질 수 있는 유형입니다.",
        "jobs": [
            ("01", "전략 컨설턴트", "기업의 문제를 분석하고 장기적인 성장 전략과 해결 방안을 제안합니다.", "분석력 · 전략적 사고 · 문제 해결", "경영학과 · 경제학과"),
            ("02", "AI 연구원", "인공지능 기술과 알고리즘을 연구하고 새로운 기술을 개발합니다.", "논리력 · 수학적 사고 · 탐구력", "컴퓨터공학과 · 인공지능학과"),
            ("03", "소프트웨어 아키텍트", "소프트웨어 시스템의 전체 구조와 기술적 설계를 담당합니다.", "설계 능력 · 논리력 · 기술 이해", "소프트웨어학과 · 컴퓨터공학과")
        ]
    },
    "INTP": {
        "name": "논리술사",
        "keyword": "논리 · 탐구 · 창의성",
        "intro": "새로운 개념을 탐구하고 원리를 이해하는 활동에 흥미를 느낄 수 있는 유형입니다.",
        "jobs": [
            ("01", "데이터 사이언티스트", "데이터를 분석하고 통계와 인공지능을 활용해 의미 있는 결과를 찾습니다.", "통계 · 분석력 · 프로그래밍", "통계학과 · 데이터사이언스학과"),
            ("02", "과학 연구원", "자연 현상과 과학적 원리를 연구하고 새로운 지식을 발견합니다.", "탐구력 · 논리력 · 실험 능력", "물리학과 · 화학과 · 생명과학과"),
            ("03", "소프트웨어 개발자", "다양한 프로그래밍 기술로 소프트웨어를 개발합니다.", "코딩 · 문제 해결 · 논리력", "컴퓨터공학과 · 소프트웨어학과")
        ]
    },
    "ENTJ": {
        "name": "통솔자",
        "keyword": "리더십 · 목표 · 실행력",
        "intro": "목표를 설정하고 사람과 자원을 조직하여 결과를 만들어 가는 활동에 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "경영 전략가", "기업의 목표와 성장 방향을 설정하고 주요 의사결정을 지원합니다.", "리더십 · 전략 · 의사결정", "경영학과 · 경제학과"),
            ("02", "기업가", "시장 기회를 발견하고 새로운 사업을 기획하고 운영합니다.", "도전 정신 · 기획력 · 실행력", "경영학과 · 창업학과"),
            ("03", "프로젝트 매니저", "프로젝트의 일정과 인력, 예산 및 성과를 관리합니다.", "조직력 · 소통 · 계획력", "산업공학과 · 경영학과")
        ]
    },
    "ENTP": {
        "name": "변론가",
        "keyword": "아이디어 · 도전 · 혁신",
        "intro": "다양한 가능성을 탐색하고 기존의 방식에 새로운 아이디어를 더하는 활동에 흥미가 있을 수 있습니다.",
        "jobs": [
            ("01", "브랜드 전략 기획자", "브랜드의 정체성과 시장 전략을 기획합니다.", "창의력 · 분석력 · 기획력", "광고홍보학과 · 경영학과"),
            ("02", "스타트업 창업가", "새로운 사업 아이디어를 발굴하고 사업 모델을 구축합니다.", "도전 정신 · 창의력 · 실행력", "경영학과 · 창업학과"),
            ("03", "마케팅 전략가", "소비자와 시장을 분석해 효과적인 마케팅 전략을 수립합니다.", "분석력 · 기획력 · 소통", "마케팅학과 · 경영학과")
        ]
    },
    "INFJ": {
        "name": "옹호자",
        "keyword": "통찰 · 공감 · 가치",
        "intro": "사람과 사회에 대한 깊은 이해와 의미 있는 변화를 추구하는 활동에 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "심리 상담사", "상담을 통해 개인의 고민과 심리적 어려움을 이해하고 지원합니다.", "경청 · 공감 · 상담 기술", "심리학과 · 상담학과"),
            ("02", "사회복지 전문가", "사회적 지원이 필요한 사람들에게 복지 서비스를 제공합니다.", "공감 · 의사소통 · 책임감", "사회복지학과"),
            ("03", "콘텐츠 작가", "생각과 메시지를 글과 콘텐츠로 전달합니다.", "글쓰기 · 통찰력 · 표현력", "문예창작학과 · 국어국문학과")
        ]
    },
    "INFP": {
        "name": "중재자",
        "keyword": "창의성 · 가치 · 표현",
        "intro": "자신만의 관점과 가치를 창의적인 방식으로 표현하는 활동에 흥미가 있을 수 있습니다.",
        "jobs": [
            ("01", "UX/UI 디자이너", "사용자가 편리하게 이용할 수 있는 웹사이트와 앱을 설계합니다.", "창의력 · 사용자 이해 · 디자인", "시각디자인학과 · 산업디자인학과"),
            ("02", "스토리텔러", "이야기와 메시지를 글, 영상 등으로 창작합니다.", "글쓰기 · 상상력 · 표현력", "문예창작학과 · 미디어학과"),
            ("03", "일러스트레이터", "그림과 시각적 이미지로 다양한 아이디어를 표현합니다.", "미적 감각 · 창의력 · 표현력", "미술학과 · 시각디자인학과")
        ]
    },
    "ENFJ": {
        "name": "선도자",
        "keyword": "소통 · 성장 · 협력",
        "intro": "사람들과 소통하고 다른 사람의 성장과 발전을 지원하는 활동에 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "교육 기획자", "학습자의 성장에 필요한 교육 프로그램을 설계합니다.", "소통 · 기획력 · 교육 이해", "교육학과 · 교육공학과"),
            ("02", "인재 개발 전문가", "조직 구성원의 역량 개발과 교육 프로그램을 담당합니다.", "리더십 · 공감 · 조직 이해", "경영학과 · 교육학과"),
            ("03", "진로 상담 전문가", "개인의 흥미와 역량을 탐색하고 진로 설계를 지원합니다.", "경청 · 분석력 · 상담 기술", "상담학과 · 심리학과")
        ]
    },
    "ENFP": {
        "name": "활동가",
        "keyword": "창의성 · 열정 · 소통",
        "intro": "새로운 경험과 아이디어를 탐색하고 사람들과 활발하게 소통하는 활동에 흥미가 있을 수 있습니다.",
        "jobs": [
            ("01", "콘텐츠 크리에이터", "영상과 SNS 등 다양한 플랫폼에서 독창적인 콘텐츠를 제작합니다.", "창의력 · 기획력 · 표현력", "미디어학과 · 영상학과"),
            ("02", "브랜드 마케터", "브랜드의 이미지를 만들고 고객과 소통하는 전략을 기획합니다.", "소통 · 창의력 · 분석력", "광고홍보학과 · 경영학과"),
            ("03", "문화 이벤트 기획자", "공연, 축제, 전시 등 다양한 문화 행사를 기획합니다.", "기획력 · 추진력 · 협업", "문화콘텐츠학과 · 관광학과")
        ]
    },
    "ISTJ": {
        "name": "현실주의자",
        "keyword": "체계 · 책임감 · 정확성",
        "intro": "정확한 정보와 체계적인 계획을 바탕으로 업무를 수행하는 활동에 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "회계 전문가", "기업의 재무 정보를 기록하고 분석하며 회계 업무를 수행합니다.", "정확성 · 분석력 · 수리력", "회계학과 · 경영학과"),
            ("02", "데이터 분석가", "자료를 정리하고 데이터에서 의미 있는 패턴을 찾아냅니다.", "통계 · 분석력 · 꼼꼼함", "통계학과 · 데이터사이언스학과"),
            ("03", "행정 전문가", "기관과 조직의 행정 업무 및 운영을 관리합니다.", "책임감 · 문서 작성 · 조직력", "행정학과 · 법학과")
        ]
    },
    "ISFJ": {
        "name": "수호자",
        "keyword": "배려 · 성실 · 지원",
        "intro": "꼼꼼하게 주변을 살피고 다른 사람에게 실질적인 도움을 주는 활동에 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "간호사", "환자의 건강 회복과 치료 과정을 간호합니다.", "관찰력 · 책임감 · 의사소통", "간호학과"),
            ("02", "초등 교사", "학생의 기초 학습과 학교생활을 지도합니다.", "인내심 · 소통 · 책임감", "초등교육과"),
            ("03", "기록 관리 전문가", "문서와 기록물을 체계적으로 분류하고 보존합니다.", "정리 능력 · 꼼꼼함 · 정보 관리", "문헌정보학과 · 기록관리학과")
        ]
    },
    "ESTJ": {
        "name": "경영자",
        "keyword": "관리 · 실행 · 체계",
        "intro": "명확한 목표와 계획을 바탕으로 조직의 운영과 성과를 관리하는 활동에 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "운영 관리자", "조직의 업무 프로세스와 운영 효율을 관리합니다.", "관리 능력 · 책임감 · 계획력", "경영학과 · 산업공학과"),
            ("02", "프로젝트 매니저", "프로젝트의 일정과 업무를 조정하고 목표 달성을 관리합니다.", "조직력 · 리더십 · 소통", "산업공학과 · 경영학과"),
            ("03", "공공 행정 전문가", "공공기관의 정책과 행정 업무를 수행합니다.", "책임감 · 분석력 · 문서 작성", "행정학과 · 정치외교학과")
        ]
    },
    "ESFJ": {
        "name": "집정관",
        "keyword": "협력 · 관계 · 배려",
        "intro": "사람들과 협력하고 원활한 관계를 만들어 가는 활동에 흥미가 있을 수 있습니다.",
        "jobs": [
            ("01", "인사 전문가", "조직의 채용과 인재 관리, 직원 지원 업무를 담당합니다.", "소통 · 협력 · 조직 관리", "경영학과 · 심리학과"),
            ("02", "교육 전문가", "학습자의 성장을 지원하는 교육 프로그램을 운영합니다.", "소통 · 책임감 · 지도력", "교육학과"),
            ("03", "서비스 기획자", "사용자에게 편리한 서비스를 기획하고 개선합니다.", "사용자 이해 · 협력 · 기획력", "경영학과 · 산업디자인학과")
        ]
    },
    "ISTP": {
        "name": "장인",
        "keyword": "기술 · 분석 · 실용성",
        "intro": "실제 문제를 관찰하고 기술적인 방법으로 해결하는 활동에 흥미가 있을 수 있습니다.",
        "jobs": [
            ("01", "기계 엔지니어", "기계 시스템을 설계하고 기술적인 문제를 해결합니다.", "기술 이해 · 분석력 · 문제 해결", "기계공학과"),
            ("02", "소프트웨어 개발자", "프로그래밍으로 다양한 기술적 문제를 해결합니다.", "코딩 · 논리력 · 집중력", "컴퓨터공학과"),
            ("03", "자동차 연구원", "자동차의 성능과 기술을 연구하고 개발합니다.", "공학 지식 · 분석력 · 설계", "자동차공학과 · 기계공학과")
        ]
    },
    "ISFP": {
        "name": "모험가",
        "keyword": "감각 · 창작 · 자유",
        "intro": "감각적인 표현과 직접적인 창작 활동을 통해 자신만의 결과물을 만드는 데 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "비주얼 디자이너", "브랜드와 서비스에 필요한 시각적 결과물을 제작합니다.", "디자인 감각 · 창의력 · 표현력", "시각디자인학과"),
            ("02", "사진작가", "사진을 통해 다양한 순간과 이야기를 기록합니다.", "관찰력 · 구도 감각 · 창의력", "사진학과 · 영상학과"),
            ("03", "공간 디자이너", "사람들이 생활하는 공간의 구조와 분위기를 설계합니다.", "공간 감각 · 창의력 · 설계력", "실내디자인학과 · 건축학과")
        ]
    },
    "ESTP": {
        "name": "사업가",
        "keyword": "도전 · 행동 · 현장 감각",
        "intro": "빠르게 상황을 파악하고 현장에서 직접 행동하며 문제를 해결하는 활동에 관심이 있을 수 있습니다.",
        "jobs": [
            ("01", "영업 전략가", "고객과 시장을 분석하고 효과적인 영업 전략을 수립합니다.", "소통 · 설득력 · 실행력", "경영학과 · 유통학과"),
            ("02", "스포츠 코치", "선수와 팀의 훈련 및 경기 전략을 지도합니다.", "지도력 · 분석력 · 소통", "체육학과 · 스포츠과학과"),
            ("03", "이벤트 디렉터", "공연과 행사 등의 기획 및 현장 운영을 총괄합니다.", "현장 대응 · 추진력 · 협업", "문화콘텐츠학과 · 관광학과")
        ]
    },
    "ESFP": {
        "name": "연예인",
        "keyword": "표현 · 관계 · 경험",
        "intro": "사람들과 함께하는 활동과 생생한 경험, 표현 중심의 업무에 흥미가 있을 수 있습니다.",
        "jobs": [
            ("01", "방송 콘텐츠 기획자", "방송과 디지털 미디어 콘텐츠를 기획하고 제작합니다.", "표현력 · 기획력 · 창의력", "미디어학과 · 방송학과"),
            ("02", "공연 기획자", "공연과 문화 행사의 기획 및 운영을 담당합니다.", "협업 · 소통 · 기획력", "공연예술학과 · 문화콘텐츠학과"),
            ("03", "여행 콘텐츠 에디터", "여행 경험과 관광 정보를 콘텐츠로 제작합니다.", "글쓰기 · 소통 · 콘텐츠 제작", "관광학과 · 미디어학과")
        ]
    }
}


# ==========================================
# 4. 상단 네비게이션
# ==========================================

st.markdown("""
<div class="nav">
    <div class="logo">✦ FIND YOUR PATH</div>
    <div class="nav-right">CAREER DISCOVERY · 2026</div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 5. 메인 히어로 영역
# ==========================================

left, right = st.columns([3, 1])

with left:
    st.markdown("""
    <div class="hero">
        <div class="eyebrow">DISCOVER YOUR POTENTIAL</div>
        <div class="hero-title">
            당신의 성향에서<br>
            새로운 가능성을 찾다.
        </div>
        <div class="hero-desc">
            16가지 MBTI 유형을 바탕으로<br>
            다양한 직업과 진로의 가능성을 탐색해 보세요.
        </div>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="hero" style="height:100%; display:flex;
         flex-direction:column; justify-content:center;">
        <div class="eyebrow">EXPLORE</div>
        <div class="hero-number">16</div>
        <div class="hero-desc">PERSONALITY TYPES</div>
        <br>
        <div class="hero-number">48</div>
        <div class="hero-desc">CAREER IDEAS</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 6. MBTI 선택 영역
# ==========================================

st.markdown('<div class="section-label">01 / PERSONALITY</div>',
            unsafe_allow_html=True)

st.markdown('<div class="section-title">나의 MBTI를 선택하세요.</div>',
            unsafe_allow_html=True)

st.markdown("""
<div class="section-desc">
자신의 성격 유형을 선택하면 그에 맞는 진로 탐색 정보를 확인할 수 있습니다.
</div>
""", unsafe_allow_html=True)

st.write("")

mbti_list = list(career_data.keys())

col1, col2 = st.columns([2, 1])

with col1:
    selected_mbti = st.selectbox(
        "PERSONALITY TYPE",
        mbti_list,
        index=7,
        format_func=lambda x: f"{x}  |  {career_data[x]['name']}"
    )

with col2:
    st.write("")
    st.write("")
    analyze = st.button(
        "EXPLORE MY CAREER  →",
        use_container_width=True
    )


# ==========================================
# 7. 결과 화면
# ==========================================

if analyze:
    st.session_state["show_result"] = True
    st.session_state["selected_mbti"] = selected_mbti

if st.session_state.get("show_result", False):

    mbti = st.session_state["selected_mbti"]
    data = career_data[mbti]

    st.write("")
    st.divider()

    st.markdown('<div class="section-label">02 / YOUR PROFILE</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">당신의 성향 분석</div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="result-banner">
        <div class="section-label">YOUR PERSONALITY TYPE</div>
        <div class="result-type">{mbti}</div>
        <div style="font-size:18px; font-weight:700; color:#344967;">
            {data['name']}
        </div>
        <div class="result-sub">{data['keyword']}</div>
        <br>
        <div style="font-size:14px; line-height:2; color:#586579;">
            {data['intro']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">03 / CAREER MATCHING</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">당신을 위한 커리어 제안</div>
    <div class="section-desc">
    다양한 분야에서 탐색해 볼 수 있는 세 가지 직업을 소개합니다.
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    cards = st.columns(3)

    for i, job in enumerate(data["jobs"]):

        number, name, desc, skills, major = job

        with cards[i]:
            st.markdown(f"""
            <div class="job-card">
                <div class="job-number">CAREER / {number}</div>
                <div class="job-name">{name}</div>
                <div class="job-desc">{desc}</div>
                <div class="job-meta">KEY SKILLS</div>
                <div class="job-value">{skills}</div>
                <div class="job-meta">RELATED MAJORS</div>
                <div class="job-value">{major}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.markdown('<div class="section-label">04 / NEXT STEP</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">진로 탐색을 시작해 보세요.</div>
    <div class="section-desc">
    추천 직업을 하나의 정답으로 생각하기보다,
    자신의 흥미와 경험을 바탕으로 더 깊이 알아보세요.
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("다른 MBTI 유형 탐색하기 ↗"):
        st.session_state["show_result"] = False
        st.rerun()


# ==========================================
# 8. 하단 안내
# ==========================================

st.markdown("""
<div class="footer">
    ✦ FIND YOUR PATH<br>
    DISCOVER YOUR POTENTIAL, DESIGN YOUR FUTURE.<br><br>
    본 서비스는 MBTI를 활용한 진로 탐색용 참고 자료입니다.
    실제 직업 적성은 개인의 흥미, 역량, 경험 등에 따라 달라질 수 있습니다.<br>
    © 2026 FIND YOUR PATH
</div>
""", unsafe_allow_html=True)
