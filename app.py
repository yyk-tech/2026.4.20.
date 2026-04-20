import streamlit as st
import pandas as pd
from datetime import datetime

# 1. 페이지 설정
st.set_page_config(page_title="SafeTech AI 가이드", page_icon="🛡️")
st.title("🛡️ 기술실 안전 교육 AI 가이드")

# 2. 실습 로그 저장을 위한 세션 상태 초기화
if 'log_data' not in st.session_state:
    st.session_state['log_data'] = []

# 3. 사이드바 메뉴 구성
menu = st.sidebar.selectbox("메뉴 선택", ["안전 퀴즈 챌린지", "AI 안전 챗봇", "실습 로그 확인 (교사용)"])

# --- [기능 1] 안전 퀴즈 챌린지 (학생용) ---
if menu == "안전 퀴즈 챌린지":
    st.header("📝 안전 퀴즈 챌린지")
    st.write("안전 퀴즈를 풀고 '실습 승인 로그 남기기' 버튼을 클릭하세요.")

    with st.form("quiz_form"):
        student_name = st.text_input("본인의 이름을 입력하세요")
        q1 = st.radio("1.테이블쏘 사용 시 가장 적절한 복장은?", ["면장갑 착용", "맨손"])
        q2 = st.radio("2. 보안경 착용은 필수인가요?", ["네, 필수입니다", "아니요, 선택 사항입니다"])

        submit_quiz = st.form_submit_button("실습 승인 로그 남기기")

        if submit_quiz:
            if not student_name:
                st.error("이름을 입력해야 로그가 기록됩니다.")
            elif "맨손" in q1 and "네" in q2:
                # 성공 시 로그 데이터 추가
                new_log = {
                    "일시": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "학생명": student_name,
                    "활동": "안전 퀴즈 통과",
                    "상태": "✅ 실습 승인됨"
                }
                st.session_state['log_data'].append(new_log)
                st.success(f"축하합니다, {student_name} 학생! 안전 수칙을 모두 숙지했습니다.")
            else:
                st.error("❌ 오답이 있습니다. 안전 수칙을 다시 확인하고 제출하세요.")

# --- [기능 2] AI 안전 챗봇 (학생용) ---
elif menu == "AI 안전 챗봇":
    st.header("🤖 AI 안전 챗봇")
    st.write("실습 중 위험한 상황이나 궁금한 점을 자유롭게 물어보세요.")

    user_input = st.text_input("질문 입력 (예: 드릴 작업할 때 장갑 껴도 되나요?)")

    if user_input:
        if "장갑" in user_input:
            st.warning("⚠️ 절대 금지! 회전하는 기계에 장갑이 말려들어가 손가락 사고가 발생할 수 있습니다.")
        elif "보안경" in user_input or "안경" in user_input:
            st.success("✅ 필수 착용! 눈에 파편이 튀는 것을 방지해야 합니다.")
        else:
            st.info("💡 안전 매뉴얼에 따라 작업하거나, 반드시 기술 선생님께 먼저 문의하세요.")

        # 챗봇 상담 기록도 로그에 남김
        st.session_state['log_data'].append({
            "일시": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "학생명": "익명(챗봇사용)",
            "활동": f"질문: {user_input}",
            "상태": "상담 완료"
        })

# --- [기능 3] 실습 로그 확인 (교사용 - 비번 기능) ---
elif menu == "실습 로그 확인 (교사용)":
    st.header("🔐 관리자 모드")

    # 비밀번호 입력 창
    password = st.text_input("관리자 비밀번호를 입력하세요", type="password")

    if password == "1234":  # 비밀번호는 '1234'입니다.
        st.success("로그인 성공!")
        st.subheader("📊 실시간 실습 승인 현황")

        if st.session_state['log_data']:
            df = pd.DataFrame(st.session_state['log_data'])
            st.table(df)  # 학생 명단 및 활동 로그 출력

            # 파일 다운로드 기능
            csv = df.to_csv(index=False).encode('utf-8-sig')
            st.download_button("로그 데이터 다운로드(.csv)", csv, "safety_log.csv", "text/csv")
        else:
            st.info("아직 생성된 실습 로그가 없습니다.")
    elif password:
        st.error("비밀번호가 일치하지 않습니다.")

# 4. 하단 푸터 (요청하신 부분 반영)
st.markdown("---")
st.caption("교육대학원 AI융합교육_여유경")