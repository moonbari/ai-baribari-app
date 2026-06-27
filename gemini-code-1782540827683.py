import streamlit as st
import re

# ==========================================
# 1. 페이지 설정 및 UX 적용 (이미지 반영)
# ==========================================
st.set_page_config(page_title="서·논술형 답안 작성 연습", layout="wide")

st.markdown("## ✏️ [국어] 서·논술형 답안 작성 연습")
st.markdown("""
작성한 답안을 입력한 뒤 문제의 조건에 맞게 작성하였는지의 여부를 확인하세요. 수업시간에 배운 내용을 복습할 때 마음이 막막할까봐 만든 자료이므로, 참고로만 활용하세요. 선생님과 수업 시간에 공부한 내용이 답안 작성의 초점이에요 😉
""")
st.divider()

# ==========================================
# 2. 공통 채점 유틸리티 함수
# ==========================================
def check_keywords(text, keywords):
    """허용 범위 반영: 유의어 중 하나라도 포함되면 인정"""
    return any(keyword in text for keyword in keywords)

def check_misconception(text, forbidden_words):
    """오개념 방지: 금지어/오답 패턴이 포함되면 True 반환"""
    return any(word in text for word in forbidden_words)

def extract_methods(text):
    """설명 방법 명칭 추출"""
    methods = re.findall(r'\((정의|예시|인과|분석|비교와 대조|비교|대조|분류와 구분|분류|구분)\)', text)
    return set(methods)

# ==========================================
# 3. 세트별 채점 로직
# ==========================================
def grade_set1(q1_1, q1_2, q1_3, q2, q3_a, q3_b):
    feedback = []
    
    # [문항 1] 요약 표
    if not (check_keywords(q1_1, ["쉬운", "친숙한", "노력", "취미"]) and not check_misconception(q1_1, ["어려운", "복잡한"])):
        feedback.append("[문항 1-㉠] '쉬운 과제'나 '친숙한 과목' 등 큰 노력이 필요 없다는 의미가 포함되어야 합니다.")
    if not (check_keywords(q1_2, ["혼자", "스스로"]) and check_keywords(q1_2, ["집중", "차분", "연습"])):
        feedback.append("[문항 1-㉡] '혼자'와 '집중(또는 차분/연습)'의 의미가 모두 포함되어야 합니다.")
    if "사회적 억제" not in q1_3.replace(" ", ""):
        feedback.append("[문항 1-㉢] '사회적 억제'는 심리학 용어이므로 정확히 기재해야 합니다.")

    # [문항 2] 설명문 (결론 방향 및 오개념 확인)
    methods = extract_methods(q2)
    if check_misconception(q2, ["어려운 과제는 함께", "쉬운 과제는 혼자"]):
        feedback.append("[문항 2] 오개념: 과제 난이도와 효율적인 환경이 잘못 연결되었습니다.")
    elif not (check_keywords(q2, ["어려운", "도전"]) and check_keywords(q2, ["혼자", "집중"])):
        feedback.append("[문항 2] 결론 오류: '어려운 과제는 혼자 집중해야 한다'는 결론 방향이 명확히 드러나야 합니다.")
    if len(methods) < 2:
        feedback.append("[문항 2] 조건 위반: 서로 다른 2가지의 설명 방법 명칭이 괄호 안에 명확히 기재되지 않았습니다.")

    # [문항 3] 영상 연출 (오개념 필터링)
    if check_misconception(q3_a, ["친구", "함께", "대화"]) or check_misconception(q3_b, ["음악", "노래", "시끄러운"]):
        feedback.append("[문항 3] 오개념: 타인과 함께하거나 소음이 있는 환경은 '어려운 과제'를 할 때 적절하지 않습니다.")
    else:
        if not (check_keywords(q3_a, ["혼자", "책상", "방", "독서실"]) and check_keywords(q3_a, ["집중", "어려운"])):
            feedback.append("[문항 3-Ⓐ] '혼자 고립되어 집중하는 시각적 요소'와 '어려운 과제의 특성(효과)'이 부족합니다.")
        if not check_keywords(q3_b, ["조용", "무음", "연필", "책장", "고요"]):
            feedback.append("[문항 3-Ⓑ] '소음이 차단된 고요한 청각적 요소'가 명확히 서술되지 않았습니다.")
            
    return feedback

def grade_set2(q1_1, q1_2, q1_3, q2, q3_a, q3_b):
    feedback = []
    
    if not check_keywords(q1_1, ["고여", "떨어지지"]):
        feedback.append("[문항 1-㉠] '높은 곳에 고여 있는 물'이라는 비유적 표현이 들어가야 합니다.")
    if not (check_keywords(q1_2, ["이동하지", "정지", "머물러", "변화하지"]) and not check_misconception(q1_2, ["이동함", "흐름"])):
        feedback.append("[문항 1-㉡] '전하가 이동하지 않고 머물러 있음'의 의미가 포함되어야 합니다.")
    if not check_keywords(q1_3, ["위험하지", "피해가 없"]):
        feedback.append("[문항 1-㉢] '위험하지 않음'이라는 결론이 필요합니다.")

    methods = extract_methods(q2)
    if check_misconception(q2, ["정전기는 흐르는 물", "감전", "전하가 이동"]):
        feedback.append("[문항 2] 오개념: 실생활 전기와 정전기의 특성을 혼동하여 서술했습니다.")
    elif not (check_keywords(q2, ["고여", "머물러"]) and check_keywords(q2, ["위험하지", "피해"])):
        feedback.append("[문항 2] 결론 오류: '정전기는 머물러 있어 위험하지 않다'는 인과적 결론이 명확해야 합니다.")
    if len(methods) < 2:
        feedback.append("[문항 2] 조건 위반: 서로 다른 2가지 이상의 설명 방법 명칭이 기재되어야 합니다.")

    if check_misconception(q3_a, ["폭포", "콸콸", "흐르는", "역동적"]):
        feedback.append("[문항 3] 오개념: 물이 흐르거나 떨어지는 동적인 묘사는 정전기의 특성에 맞지 않습니다.")
    else:
        if not check_keywords(q3_a, ["고여", "정적인", "댐", "가만히"]):
            feedback.append("[문항 3-Ⓐ] 물이 떨어지지 않고 고여 있는 정적인 시각 요소가 부족합니다.")
        if not check_keywords(q3_b, ["소리 없", "고요", "적막", "무음"]):
            feedback.append("[문항 3-Ⓑ] 물이 흐르는 소리가 없는 적막한 배경음에 대한 묘사가 부족합니다.")
            
    return feedback