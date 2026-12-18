
import streamlit as st

# =====================================
# 1. 웹페이지 기본 설정
# =====================================

st.set_page_config(
    page_title="MBTI 직업 추천",
    page_icon="💼",
    layout="centered"
)

# =====================================
# 2. 웹페이지 디자인
# =====================================

st.markdown("""
<style>
    .main {
        background-color: #F7F9FC;
    }

    .title {
        text-align: center;
        color: #365486;
        font-size: 38px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        color: #777777;
        font-size: 17px;
    }

    .job-card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #E2E8F0;
        margin-bottom: 15px;
    }
</style>
""", unsafe_allow_html=True)

# =====================================
# 3. 제목
# =====================================

st.markdown(
    '<div class="title">💼 MBTI 직업 추천</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">나의 성격 유형에 어울리는 직업을 찾아보세요!</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# =====================================
# 4. MBTI별 직업 데이터
# =====================================

jobs = {
    "INTJ": [
        {
            "name": "전략 컨설턴트",
            "description": "기업의 문제를 분석하고 효율적인 발전 방향을 제시합니다.",
            "skills": "분석력, 논리적 사고, 문제 해결 능력",
            "major": "경영학과, 경제학과"
        },
        {
            "name": "소프트웨어 개발자",
            "description": "컴퓨터 프로그램과 소프트웨어를 개발합니다.",
            "skills": "논리력, 프로그래밍, 창의적 사고",
            "major": "컴퓨터공학과, 소프트웨어학과"
        },
        {
            "name": "연구원",
            "description": "새로운 지식과 기술을 탐구하고 연구합니다.",
            "skills": "탐구력, 분석력, 집중력",
            "major": "자연과학계열, 공학계열"
        }
    ],

    "INTP": [
        {
            "name": "데이터 분석가",
            "description": "다양한 데이터를 분석하여 의미 있는 정보를 찾아냅니다.",
            "skills": "수리력, 분석력, 통계 능력",
            "major": "통계학과, 데이터사이언스학과"
        },
        {
            "name": "과학 연구원",
            "description": "과학적 원리를 탐구하고 새로운 사실을 발견합니다.",
            "skills": "탐구력, 논리력, 실험 능력",
            "major": "물리학과, 화학과, 생명과학과"
        },
        {
            "name": "프로그래머",
            "description": "컴퓨터 언어를 활용하여 프로그램을 개발합니다.",
            "skills": "논리력, 문제 해결 능력, 코딩 능력",
            "major": "컴퓨터공학과"
        }
    ],

    "ENTJ": [
        {
            "name": "경영 관리자",
            "description": "조직의 목표를 설정하고 구성원과 업무를 관리합니다.",
            "skills": "리더십, 의사결정 능력, 소통 능력",
            "major": "경영학과"
        },
        {
            "name": "기업가",
            "description": "새로운 사업 아이디어를 실현하고 사업을 운영합니다.",
            "skills": "도전 정신, 기획력, 리더십",
            "major": "경영학과, 창업 관련 학과"
        },
        {
            "name": "프로젝트 매니저",
            "description": "프로젝트의 목표와 일정, 진행 상황을 관리합니다.",
            "skills": "계획력, 책임감, 협업 능력",
            "major": "경영학과, 산업공학과"
        }
    ],

    "ENTP": [
        {
            "name": "광고 기획자",
            "description": "창의적인 아이디어로 광고와 홍보 전략을 기획합니다.",
            "skills": "창의력, 기획력, 의사소통",
            "major": "광고홍보학과, 미디어학과"
        },
        {
            "name": "창업가",
            "description": "새로운 사업 기회를 발견하고 아이디어를 실현합니다.",
            "skills": "도전 정신, 창의력, 문제 해결 능력",
            "major": "경영학과, 창업 관련 학과"
        },
        {
            "name": "마케팅 전문가",
            "description": "소비자의 관심을 분석하고 제품과 서비스를 홍보합니다.",
            "skills": "분석력, 창의력, 소통 능력",
            "major": "마케팅학과, 경영학과"
        }
    ],

    "INFJ": [
        {
            "name": "상담사",
            "description": "사람들의 고민을 듣고 해결 방향을 찾도록 돕습니다.",
            "skills": "공감 능력, 경청, 의사소통",
            "major": "심리학과, 상담학과"
        },
        {
            "name": "작가",
            "description": "자신의 생각과 이야기를 글로 표현합니다.",
            "skills": "글쓰기, 창의력, 표현력",
            "major": "문예창작학과, 국어국문학과"
        },
        {
            "name": "사회복지사",
            "description": "도움이 필요한 사람들에게 복지 서비스를 제공합니다.",
            "skills": "공감 능력, 책임감, 소통 능력",
            "major": "사회복지학과"
        }
    ],

    "INFP": [
        {
            "name": "작가",
            "description": "상상력과 창의력을 바탕으로 글을 작성합니다.",
            "skills": "창의력, 글쓰기, 표현력",
            "major": "문예창작학과, 국어국문학과"
        },
        {
            "name": "디자이너",
            "description": "아이디어를 시각적인 디자인으로 표현합니다.",
            "skills": "창의력, 미적 감각, 표현력",
            "major": "시각디자인학과, 산업디자인학과"
        },
        {
            "name": "심리 상담사",
            "description": "사람들의 감정과 고민을 이해하고 상담을 진행합니다.",
            "skills": "공감 능력, 경청, 소통 능력",
            "major": "심리학과, 상담학과"
        }
    ],

    "ENFJ": [
        {
            "name": "교사",
            "description": "학생들의 학습과 성장을 지도하고 지원합니다.",
            "skills": "의사소통, 책임감, 지도력",
            "major": "교육학과, 사범대학"
        },
        {
            "name": "인사 담당자",
            "description": "기업의 인재 채용과 직원 교육을 담당합니다.",
            "skills": "소통 능력, 공감 능력, 조직 관리",
            "major": "경영학과, 심리학과"
        },
        {
            "name": "상담사",
            "description": "사람들의 고민을 듣고 긍정적인 변화를 지원합니다.",
            "skills": "경청, 공감 능력, 문제 해결 능력",
            "major": "상담학과, 심리학과"
        }
    ],

    "ENFP": [
        {
            "name": "콘텐츠 크리에이터",
            "description": "새로운 아이디어로 영상과 다양한 콘텐츠를 제작합니다.",
            "skills": "창의력, 표현력, 기획력",
            "major": "미디어학과, 영상학과"
        },
        {
            "name": "광고 기획자",
            "description": "독창적인 아이디어를 활용해 광고를 기획합니다.",
            "skills": "창의력, 소통 능력, 기획력",
            "major": "광고홍보학과"
        },
        {
            "name": "이벤트 기획자",
            "description": "축제와 행사 등 다양한 이벤트를 기획하고 운영합니다.",
            "skills": "기획력, 추진력, 대인관계 능력",
            "major": "이벤트학과, 관광학과"
        }
    ],

    "ISTJ": [
        {
            "name": "회계사",
            "description": "기업의 재무 정보를 분석하고 회계 업무를 담당합니다.",
            "skills": "정확성, 분석력, 수리력",
            "major": "회계학과, 경영학과"
        },
        {
            "name": "공무원",
            "description": "국민을 위한 행정 업무와 공공 서비스를 제공합니다.",
            "skills": "책임감, 꼼꼼함, 규칙 준수",
            "major": "행정학과, 법학과"
        },
        {
            "name": "데이터 분석가",
            "description": "자료를 체계적으로 정리하고 분석합니다.",
            "skills": "분석력, 꼼꼼함, 통계 능력",
            "major": "통계학과, 데이터사이언스학과"
        }
    ],

    "ISFJ": [
        {
            "name": "간호사",
            "description": "환자의 건강 회복과 간호를 지원합니다.",
            "skills": "책임감, 관찰력, 의사소통",
            "major": "간호학과"
        },
        {
            "name": "교사",
            "description": "학생들의 학습과 성장을 돕습니다.",
            "skills": "인내심, 책임감, 소통 능력",
            "major": "교육학과, 사범대학"
        },
        {
            "name": "사서",
            "description": "도서와 다양한 정보를 체계적으로 관리합니다.",
            "skills": "정리 능력, 꼼꼼함, 정보 탐색 능력",
            "major": "문헌정보학과"
        }
    ],

    "ESTJ": [
        {
            "name": "경영 관리자",
            "description": "조직의 업무와 목표를 체계적으로 관리합니다.",
            "skills": "리더십, 계획력, 책임감",
            "major": "경영학과"
        },
        {
            "name": "프로젝트 매니저",
            "description": "프로젝트 일정과 인력, 진행 상황을 관리합니다.",
            "skills": "조직력, 계획력, 협업 능력",
            "major": "산업공학과, 경영학과"
        },
        {
            "name": "행정 전문가",
            "description": "조직의 행정 업무와 운영을 효율적으로 관리합니다.",
            "skills": "꼼꼼함, 책임감, 문서 작성 능력",
            "major": "행정학과"
        }
    ],

    "ESFJ": [
        {
            "name": "교사",
            "description": "학생들과 소통하며 학습을 지도합니다.",
            "skills": "소통 능력, 책임감, 협력",
            "major": "교육학과"
        },
        {
            "name": "간호사",
            "description": "환자의 건강 관리와 간호 서비스를 제공합니다.",
            "skills": "공감 능력, 관찰력, 책임감",
            "major": "간호학과"
        },
        {
            "name": "인사 담당자",
            "description": "직원 채용과 조직 내 소통을 지원합니다.",
            "skills": "대인관계 능력, 소통 능력, 협력",
            "major": "경영학과, 심리학과"
        }
    ],

    "ISTP": [
        {
            "name": "엔지니어",
            "description": "기술적인 문제를 분석하고 해결합니다.",
            "skills": "분석력, 기술 이해, 문제 해결 능력",
            "major": "기계공학과, 전자공학과"
        },
        {
            "name": "기계 설계자",
            "description": "기계와 장치의 구조를 설계하고 개선합니다.",
            "skills": "공간 지각력, 분석력, 설계 능력",
            "major": "기계공학과"
        },
        {
            "name": "프로그래머",
            "description": "컴퓨터 프로그램을 개발하고 오류를 해결합니다.",
            "skills": "논리력, 집중력, 코딩 능력",
            "major": "컴퓨터공학과"
        }
    ],

    "ISFP": [
        {
            "name": "사진작가",
            "description": "사진을 통해 순간과 다양한 이야기를 표현합니다.",
            "skills": "관찰력, 창의력, 표현력",
            "major": "사진학과, 영상학과"
        },
        {
            "name": "일러스트레이터",
            "description": "그림과 이미지를 활용해 아이디어를 표현합니다.",
            "skills": "그림 실력, 창의력, 표현력",
            "major": "시각디자인학과, 미술학과"
        },
        {
            "name": "플로리스트",
            "description": "꽃과 식물을 활용하여 다양한 작품을 만듭니다.",
            "skills": "미적 감각, 창의력, 세심함",
            "major": "원예학과, 화훼 관련 학과"
        }
    ],

    "ESTP": [
        {
            "name": "영업 전문가",
            "description": "고객과 소통하며 제품과 서비스를 소개합니다.",
            "skills": "소통 능력, 설득력, 대인관계",
            "major": "경영학과, 유통학과"
        },
        {
            "name": "스포츠 코치",
            "description": "운동 기술과 훈련 방법을 지도합니다.",
            "skills": "지도력, 소통 능력, 전문 지식",
            "major": "체육학과, 스포츠과학과"
        },
        {
            "name": "이벤트 기획자",
            "description": "다양한 행사와 프로그램을 기획하고 진행합니다.",
            "skills": "추진력, 기획력, 순발력",
            "major": "관광학과, 이벤트학과"
        }
    ],

    "ESFP": [
        {
            "name": "배우",
            "description": "연기와 표현을 통해 다양한 이야기를 전달합니다.",
            "skills": "표현력, 창의력, 협업 능력",
            "major": "연극영화과, 공연예술학과"
        },
        {
            "name": "여행 가이드",
            "description": "여행객에게 관광 정보와 여행 경험을 제공합니다.",
            "skills": "소통 능력, 친화력, 외국어 능력",
            "major": "관광학과, 호텔관광학과"
        },
        {
            "name": "방송 진행자",
            "description": "방송 프로그램을 진행하고 시청자와 소통합니다.",
            "skills": "표현력, 순발력, 전달력",
            "major": "방송학과, 미디어학과"
        }
    ]
}

# =====================================
# 5. MBTI 선택
# =====================================

st.subheader("🔍 나의 MBTI 선택하기")

mbti = st.selectbox(
    "자신의 MBTI를 선택하세요!",
    list(jobs.keys()),
    index=7
)

st.write("선택한 MBTI:", mbti)

# =====================================
# 6. 추천 버튼 및 결과 출력
# =====================================

if st.button("✨ 직업 추천받기", use_container_width=True):

    st.balloons()

    st.success(f"🎉 {mbti} 유형의 추천 직업 TOP 3")

    for i, job in enumerate(jobs[mbti], 1):

        with st.container(border=True):

            st.subheader(f"🏆 {i}위. {job['name']}")

            st.write(job["description"])

            st.markdown("**💡 필요한 역량**")
            st.write(job["skills"])

            st.markdown("**🎓 관련 학과**")
            st.write(job["major"])

# =====================================
# 7. 안내 문구
# =====================================

st.divider()

st.caption(
    "※ 본 서비스는 MBTI를 활용한 재미와 진로 탐색을 위한 참고 자료입니다. "
    "MBTI만으로 실제 직업 적성을 판단할 수는 없습니다."
)

st.caption("Made with Python & Streamlit 💙")
