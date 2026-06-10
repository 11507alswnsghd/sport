import streamlit as st
import pandas as pd
import numpy as np
import time

# 0. 페이지 기본 설정
st.set_page_config(
    page_title="CORE AI | Premium Condition Care",
    page_icon="⚡",
    layout="wide"
)

# --- 🔥 [간지 핵심] 커스텀 CSS 주입 (애플 & 테크 대시보드 감성) ---
st.markdown("""
    <style>
        /* 메인 배경 및 폰트 깔끔하게 정리 */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
        html, body, [data-testid="stAppViewContainer"] {
            font-family: 'Inter', sans-serif;
        }
        
        #root > div:nth-child(1) > div.withScreencast > div > div > div > section > div.stMainBlockContainer.block-container {
            padding-top: 3rem;
        }

        /* 슬라이더 라벨 디자인 변경 */
        .stSlider p {
            font-weight: 600 !important;
            color: #E2E8F0 !important;
        }
        
        /* 메인 분석 버튼 최고급 그라데이션 및 애니메이션 효과 */
        div.stButton > button:first-child {
            background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
            color: white;
            border: none;
            padding: 14px 28px;
            font-size: 16px;
            font-weight: 700;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(124, 58, 237, 0.3);
            transition: all 0.3s ease;
        }
        div.stButton > button:first-child:hover {
            background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%);
            transform: translateY(-2px);
            box-shadow: 0 6px 24px rgba(124, 58, 237, 0.5);
        }
        div.stButton > button:first-child:active {
            transform: translateY(1px);
        }
    </style>
""", unsafe_allow_html=True)


# --- 🛠️ 가상 모델 및 데이터 세팅 (기존 로직 유지) ---
@st.cache_resource
def load_ai_models():
    class DummyModel:
        def predict(self, x): 
            # 재미를 위해 랜덤하게 부상 위험도가 나오도록 설정 (테스트용)
            return [np.random.choice([0, 1])] 
    class DummyScaler:
        def transform(self, x): return x
    return DummyScaler(), DummyModel(), DummyScaler(), DummyModel()

stretching_scaler, stretching_model, injury_scaler, injury_model = load_ai_models()

stretching_guide = {
    0: "⚡ 하체 가동성 확보를 위한 '햄스트링 & 고관절 이완 스트레칭'",
    1: "🪵 폼롤러를 활용한 '등, 어깨 근막 이완 및 동적 워밍업'",
    2: "🧘 심신 안정을 돕는 정적 요가 '아기 자세 & 소고양이 자세'"
}


# --- 🎴 상단 네온 그라데이션 헤더 ---
st.markdown("""
    <div style="background: linear-gradient(90deg, #0F172A 0%, #1E1B4B 100%); padding: 35px; border-radius: 20px; border: 1px solid #312E81; margin-bottom: 35px; box-shadow: 0 10px 30px rgba(0,0,0,0.2);">
        <span style="background-color: #4F46E5; color: #E0E7FF; padding: 6px 12px; font-size: 0.75rem; font-weight: 700; border-radius: 20px; text-transform: uppercase; letter-spacing: 1px;">Next-Gen AI Solution</span>
        <h1 style="color: #FFFFFF; margin: 12px 0 6px 0; font-size: 2.5rem; font-weight: 700; letter-spacing: -1px;">CORE <span style="background: linear-gradient(90deg, #818CF8, #C084FC); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">INTELLIGENCE</span></h1>
        <p style="color: #94A3B8; margin: 0; font-size: 1.05rem; font-weight: 400;">생체 메트릭 분석 기반 실시간 부상 예측 및 맞춤형 가동성 처방 시스템</p>
    </div>
""", unsafe_allow_html=True)


# --- 📦 레이아웃 구획 배치 ---
col1, col2 = st.columns([1, 1.1], gap="large")

with col1:
    st.markdown("<h3 style='font-size: 1.35rem; font-weight: 700; margin-bottom: 15px;'>📊 BIOMETRIC INPUT</h3>", unsafe_allow_html=True)
    
    with st.container(border=True):
        st.caption("현재 상태를 정밀하게 반영할수록 AI 예측도가 향상됩니다.")
        st.write("")
        
        sleep_hours = st.slider("💤 수면 시간 (Sleep Hours)", min_value=0.0, max_value=12.0, value=7.0, step=0.5)
        flexibility_score = st.slider("🎯 유연성 팩터 (Flexibility Score)", min_value=1, max_value=100, value=55)
        stress_level = st.select_slider("🧠 뇌파/스트레스 로드 (Stress Level)", options=list(range(1, 11)), value=7)
        training_intensity = st.select_slider("🔥 예정된 운동 강도 (Target Intensity)", options=list(range(1, 11)), value=8)
    
    st.write("")
    submit_btn = st.button("RUN DIAGNOSIS (종합 분석 실행)", use_container_width=True)


with col2:
    st.markdown("<h3 style='font-size: 1.35rem; font-weight: 700; margin-bottom: 15px;'>🔮 AI ANALYSIS REPORT</h3>", unsafe_allow_html=True)
    
    if submit_btn:
        # 데이터프레임 빌드 및 연산
        new_patient = pd.DataFrame(
            [[sleep_hours, flexibility_score, stress_level, training_intensity]],
            columns=['수면 시간', '유연성 점수', '스트레스 수준', '운동 강도']
        )
        
        # 간지 포인트 2: 진짜 AI가 분석하는 듯한 고급 실시간 스테이터스 애니메이션
        with st.status("🔮 바이오메트릭 데이터 분석 및 모델 연산 중...", expanded=True) as status:
            time.sleep(0.6)
            st.write("- 스케일러 단위 정규화 완료...")
            new_patient_scaled_injury = injury_scaler.transform(new_patient)
            new_patient_scaled_stretch = stretching_scaler.transform(new_patient)
            time.sleep(0.5)
            
            st.write("- 부상 예측 인공신경망 커널 가동...")
            pred_injury = injury_model.predict(new_patient_scaled_injury)
            time.sleep(0.4)
            
            st.write("- 클러스터링 가동성 알고리즘 매칭 중...")
            pred_cluster = stretching_model.predict(new_patient_scaled_stretch)
            recommended_stretch = stretching_guide.get(pred_cluster[0], "🏃 전신 가벼운 스트레칭")
            status.update(label="✅ 분석 완료! 리포트가 생성되었습니다.", state="complete")
        
        # 결과 대시보드 카드 출력
        with st.container(border=True):
            
            # [결과 1: 부상 위험도 커스텀 카드 박스]
            if pred_injury[0] == 1:
                st.markdown("""
                    <div style="background: rgba(239, 68, 68, 0.1); border-left: 5px solid #EF4444; padding: 20px; border-radius: 12px; margin-bottom: 20px;">
                        <h4 style="color: #EF4444; margin: 0 0 8px 0; font-size: 1.15rem; font-weight: 700;">🚨 CRITICAL: 부상 위험군 감지</h4>
                        <p style="color: #FCA5A5; margin: 0; font-size: 0.95rem; line-height: 1.5;">현재 컨디션 대비 목표 운동 강도가 매우 높습니다. 근육 및 관절 손상 위험이 감지되었으니 <b>금일 운동은 세트 수나 중량을 20% 하향 조정</b>할 것을 권장합니다.</p>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                    <div style="background: rgba(16, 185, 129, 0.1); border-left: 5px solid #10B981; padding: 20px; border-radius: 12px; margin-bottom: 20px;">
                        <h4 style="color: #10B981; margin: 0 0 8px 0; font-size: 1.15rem; font-weight: 700;">✅ STABLE: 최적의 신체 밸런스</h4>
                        <p style="color: #A7F3D0; margin: 0; font-size: 0.95rem; line-height: 1.5;">부상 지표가 매우 안전한 수준입니다. 신체 가동성과 회복력이 준비된 상태이므로 설계하신 루틴대로 안전하고 과감하게 수행하셔도 좋습니다.</p>
                    </div>
                """, unsafe_allow_html=True)
            
            # [결과 2: 스트레칭 알고리즘 매칭 결과]
            st.markdown(f"""
                <div style="background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255,255,255,0.08); padding: 20px; border-radius: 12px;">
                    <span style="color: #A78BFA; font-size: 0.8rem; font-weight: 700; text-transform: uppercase;">Prescribed Warm-up (유형 {pred_cluster[0]}번)</span>
                    <h4 style="color: #FFFFFF; margin: 6px 0 0 0; font-size: 1.2rem; font-weight: 600; line-height: 1.4;">{recommended_stretch}</h4>
                </div>
            """, unsafe_allow_html=True)
            
            # 하단 미니 스펙 시트
            st.write("")
            st.markdown("<p style='font-size:0.8rem; color:#64748B; font-weight:600; margin-bottom:5px;'>📊 METRIC SUMMARY</p>", unsafe_allow_html=True)
            m_col1, m_col2, m_col3, m_col4 = st.columns(4)
            m_col1.metric("SLEEP", f"{sleep_hours}h")
            m_col2.metric("FLEX", f"{int(flexibility_score)}%")
            m_col3.metric("STRESS", f"Lv.{int(stress_level)}")
            m_col4.metric("INTENSITY", f"Lv.{int(training_intensity)}")
            
    else:
        # 대기 상태 화면도 심심하지 않게 플레이스홀더 디자인 적용
        st.markdown("""
            <div style="border: 2px dashed rgba(255,255,255,0.1); padding: 60px 20px; text-align: center; border-radius: 15px;">
                <p style="color: #64748B; font-size: 1.1rem; margin: 0;">좌측에서 컨디션 메트릭을 설정하고<br><b style="color:#818CF8;">[RUN DIAGNOSIS]</b> 버튼을 누르면 인공지능 분석 리포트가 출력됩니다.</p>
            </div>
        """, unsafe_allow_html=True)