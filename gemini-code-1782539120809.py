import streamlit as st
import re

st.set_page_config(page_title="서·논술형 자동 채점 시스템", layout="wide")

# ==========================================
# 공통 유틸리티 함수
# ==========================================
def check_keywords(text, keywords):
    """주어진 키워드 리스트 중 하나라도 포함되어 있으면 True 반환 (유의어 인정)"""
    return any(keyword in text for keyword in keywords)

def check_misconception(text, forbidden_words):
    """오답/오개념 키워드가 포함되어 있으면 True 반환"""
    return any(word in text for word in forbidden_words)

# ==========================================
# 문항별 채점 로직
# ==========================================
def grade_set1(q1_1, q1_2, q1_3, q2, q3_a, q3_b):
    result = {"score": 0, "feedback": []}
    
    # [문항 1]
    if check_keywords(q1_1, ["쉬운", "친숙한", "노력", "취미"]) and not check_misconception(q1_1, ["어려운", "복잡한"]):
        result["score"] += 1
    else: result["feedback"].append("[문항 1-㉠] '쉬운 과제'나 '친숙한 과목' 등의 의미가 포함되어야 하며, 오개념이 없어야 합니다.")
        
    if check_keywords(q1_2, ["혼자", "스스로"]) and check_keywords(q1_2, ["집중", "차분", "연습"]):
        result["score"] += 1
    else: result["feedback"].append("[문항 1-㉡] '혼자'와 '집중(또는 차분/연습)'의 의미가 모두 포함되어야 합니다.")
        
    if "사회적 억제" in q1_3.replace(" ", ""): # 띄어쓰기 무시
        result["score"] += 1
    else: result["feedback"].append("[문항 1-㉢] '사회적 억제'는 전문 용어이므로 정확히 기재해야 합니다.")

    # [문항 2] 결론 방향 및 오개념 확인
    if check_misconception(q2, ["어려운 과제는 함께", "쉬운 과제는 혼자"]):
        result["feedback"].append("[문항 2] 오개념 감점: 과제 난이도와 환경이 잘못 연결되었습니다.")
    elif check_keywords(q2, ["어려운", "도전"]) and check_keywords(q2, ["혼자", "집중"]):
        result["score"] += 2
        # 설명 방법 명칭 기재 확인
        if not re.search(r'\((대조|비교|예시|인과|분석|분류|구분)\)', q2):
            result["feedback"].append("[문항 2] 조건 감점: 괄호 안에 설명 방법 명칭이 명확히 기재되지 않았습니다.")
    else:
        result["feedback"].append("[문항 2] '어려운 과제는 혼자 집중해야 한다'는 결론 방향이 명확히 드러나지 않았습니다.")

    # [문항 3] 시/청각 오개념 방지
    if check_misconception(q3_a, ["친구", "함께", "대화"]) or check_misconception(q3_b, ["음악", "노래", "시끄러운"]):
        result["feedback"].append("[문항 3] 오개념 감점: [장면 1]의 특성(타인, 소음)이 [장면 2]에 혼용되었습니다.")
    else:
        if check_keywords(q3_a, ["혼자", "책상", "방", "독서실"]) and check_keywords(q3_a, ["집중", "어려운"]):
            result["score"] += 1
        else: result["feedback"].append("[문항 3-Ⓐ] '혼자 고립되어 집중하는 시각적 요소'와 '어려운 과제의 특성(효과)'이 부족합니다.")
        
        if check_keywords(q3_b, ["조용", "무음", "연필", "책장", "고요"]):
            result["score"] += 1
        else: result["feedback"].append("[문항 3-Ⓑ] '소음이 차단된 고요한 청각적 요소'와 '효과'가 명확히 서술되지 않았습니다.")
            
    return result

# (참고: Set 2, Set 3 채점 로직도 동일한 패턴으로 check_keywords와 check_misconception을 활용하여 구현)

# ==========================================
# UI 구성
# ==========================================
st.title("📝 서·논술형 자동 채점 및 피드백 시스템")
st.markdown("조건에서 허용한 유의어를 인정하고, 오개념을 필터링하며, 결론 방향을 확인합니다.")

tab1, tab2, tab3 = st.tabs(["[세트 1] 사회적 촉진/억제", "[세트 2] 정전기 (개발예정)", "[세트 3] AI 예술 (개발예정)"])

with tab1:
    st.subheader("문항 1. 표 빈칸 채우기")
    q1_1 = st.text_input("㉠ 답안", key="s1_q1_1")
    q1_2 = st.text_input("㉡ 답안", key="s1_q1_2")
    q1_3 = st.text_input("㉢ 답안", key="s1_q1_3")

    st.subheader("문항 2. 설명문 작성 (과제 난이도에 따른 학습 전략)")
    q2 = st.text_area("답안 작성 (1), (2) 문장 포함", key="s1_q2")

    st.subheader("문항 3. 영상 연출 기획")
    q3_a = st.text_area("Ⓐ 시각 요소 및 효과", key="s1_q3_a")
    q3_b = st.text_area("Ⓑ 청각 요소 및 효과", key="s1_q3_b")

    if st.button("세트 1 채점하기", type="primary"):
        res = grade_set1(q1_1, q1_2, q1_3, q2, q3_a, q3_b)
        
        st.divider()
        st.header(f"총점: {res['score']}점")
        
        if res['feedback']:
            st.error("💡 피드백 및 감점 사유")
            for fb in res['feedback']:
                st.write(f"- {fb}")
        else:
            st.success("🎉 완벽합니다! 모든 채점 기준을 통과했습니다.")

        st.info("""
        **[문항 2 모범 답안 선택지]**
        - **[대조+예시]** (1) 쉬운 과제는 타인과 함께할 때 효율적인 반면, 어려운 과제는 혼자 집중해야 한다. (대조) / (2) 예를 들어 친숙한 과목은 모임을 만들어 함께 하는 것이 좋다. (예시)
        - **[인과+대조]** (1) 어려운 과제는 충분한 연습이 필요하기 때문에 혼자 집중해야 한다. (인과) / (2) 이에 반해 쉬운 과제는 함께 하는 것이 효율적이다. (대조)
        """)