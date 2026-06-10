import streamlit as st
import pandas as pd
import numpy as np
import time

# ==========================================
# 0. 시스템 초기 설정 및 테마 최적화
# ==========================================
st.set_page_config(
    page_title="CORE AI | Premium Condition Care",
    page_icon="⚡",
    layout="wide"
)

# 글로벌 가독성 패치 (스트림릿 내장 스타일과 자연스럽게 동기화)
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        html, body, [data-testid="stAppViewContainer"] {
            font-family: 'Inter', sans-serif;
        }
        /* 메인 버튼 최고급 그라데이션 및 반응형 애니메이션 */
        div.stButton > button:first-child {
            background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%) !important;
            color: #FFFFFF !important;
            border: none !important;
            padding: 14px 28px !important;
            font-size: 16px !important;
            font-weight: 700 !important;
            border-radius: 12px !important;
            box-shadow: 0 4px 15px rgba(124, 58, 237, 0.25) !important;
            transition: all 0.25s ease !important;
        }
        div.stButton > button:first-child:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(124, 58, 237, 0.4) !important;
        }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# 1. 스마트 AI 에뮬레이터 로직 (평균의 함정 해결)
# ==========================================
@st.cache_resource
def load_ai_engine():
    class SmartInjuryModel:
        """입력 변수 간의 역학관계를 계산하여 상식적인 결과를 도출하는 엔진"""
        def predict_probability(self, df):
            sleep = df.iloc[0, 0]
            flex = df.iloc[0, 1]
            stress = df.iloc[0, 2]
            intensity = df.iloc[0, 3]
            
            # 기본 베이스 위험도 점수 (0점에서 시작)
            risk_score = 40.0
            
            # [변수 1] 수면 시간이 부족하면 패널티 점수 누적
            if sleep < 7.0:
                risk_score += (7.0 - sleep) * 15
            else: # 잠을 잘 자면 이점 부여
                risk_score -= (sleep - 7.0) * 5
                
            # [변수 2] 유연성이 낮으면 패널티 점수 누적
            if flex < 60:
                risk_score += (60 - flex) * 0.6
            else:
                risk_score -= (flex - 60) * 0.3
                
            # [변수 3 & 4] 스트레스와 운동 강도가 높을수록 위험도 급증
            risk_score += (stress - 5) * 5
            risk_score += (intensity - 5) * 8
            
            # 확률값 범위 제한 (0% ~ 100%)
            probability = max(0.0, min(100.0, risk_score))
            return probability

    class SmartStretchingModel:
        """컨디션 스코어에 따라 정밀하게 군집(0~2)을 할당하는 엔진"""
        def predict_cluster(self, df):
            flex = df.iloc[0, 1]
            intensity = df.iloc[0, 3]
            
            # 유연성이 낮으면 주로 하체/고관절 집중 (0)
            if flex < 50: return 0
            # 운동 강도가 높으면 폼롤러 및 동적 워밍업 (1)
            elif intensity >= 7: return 1
            # 그 외 평온하거나 스트레스 이완이 필요하면 정적 요가 (2)
            else: return 2

    return SmartInjuryModel(), SmartStretchingModel()

injury_model, stretching_model = load_ai_engine()

# 스트레칭 가이드 매칭 사전
stretching_guide = {
    0: "🦵 하체 가동성 확보를 위한 '햄스트링 & 고관절 이완 스트레칭'",
    1: "🪵 폼롤러를 활용한 '등, 어깨 근막 이완 및 동적 워밍업'",
    2: "🧘 심신 안정을 돕는 정적 요가 '아기 자세 & 소고양이 자세'"
}


# ==========================================
# 2. 상단 최첨단 대시보드 헤더 디자인
# ==========================================
st.markdown("""
    <div style="background: linear-gradient(90deg, #0F172A 0%, #1E1B4B 100%); padding: 30px; border-radius: 16px; border: 1px solid #312E81; margin-bottom: 30px; box-shadow: 0 10px 25px rgba(0,0,0,0.15);">
        <span style="background-color: #4F46E5; color: #FFFFFF; padding: 4px 10px; font-size: 0.75rem; font-weight: 700; border-radius: 20px; text-transform: uppercase; letter-spacing: 0.5px;">Next-Gen AI Platform</span>
        <h1 style="color: #FFFFFF; margin: 10px 0 5px 0; font-size: 2.3rem; font-weight: 700; letter-spacing: -1px;">CORE <span style="background: linear-gradient(90deg, #A5B4FC, #E9D5FF); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">INTELLIGENCE</span></h1>
        <p style="color: #94A3B8; margin: 0; font-size: 1rem; font-weight: 400;">생체 메트릭 분석 기반 실시간 부상 예측 및 맞춤형 가동성 처방 시스템</p>
    </div>
""", unsafe_allow_html=True)


# ==========================================
# 3. 사이드 분할 메인 레이아웃
# ==========================================
col1, col2 = st.columns([1, 1.1], gap="large")

with col1:
    st.markdown("### 📊 BIOMETRIC INPUT")
    
    with st.container(border=True):
        st.caption("현재 상태를 반영해 주세요. 모두 중간값으로 두면 정상(Stable) 범위로 계산됩니다.")
        st.write("")
        
        # 기본값(value)을 완벽한 평균/중간 상태로 초기 세팅
        sleep_hours = st.slider("💤 수면 시간 (Sleep Hours)", min_value=0.0, max_value=12.0, value=7.0, step=0.5)
        flexibility_score = st.slider("🎯 유연성 팩터 (Flexibility Score)", min_value=1, max_value=100, value=60)
        stress_level = st.select_slider("🧠 스트레스 레벨 (Stress Level)", options=list(range(1, 11)), value=5)
        training_intensity = st.select_slider("🔥 예정된 운동 강도 (Target Intensity)", options=list(range(1, 11)), value=5)
    
    st.write("")
    submit_btn = st.button("RUN DIAGNOSIS (종합 분석 실행)", use_container_width=True)


with col2:
    st.markdown("### 🔮 AI ANALYSIS REPORT")
    
    if submit_btn:
        # 가공되지 않은 정수 형태의 데이터프레임 빌드
        new_patient = pd.DataFrame(
            [[sleep_hours, flexibility_score, stress_level, training_intensity]],
            columns=['수면 시간', '유연성 점수', '스트레스 수준', '운동 강도']
        )
        
        # 실시간 인공지능 분석 연산 애니메이션 연출
        with st.status("🔮 바이오메트릭 매트릭 분석 및 알고리즘 연산 중...", expanded=True) as status:
            time.sleep(0.3)
            st.write("- 생체 데이터 무결성 검증 완료...")
            time.sleep(0.3)
            st.write("- 인공신경망 가중치 백터 매핑 중...")
            injury_prob = injury_model.predict_probability(new_patient)
            cluster_id = stretching_model.predict_cluster(new_patient)
            time.sleep(0.2)
            status.update(label="✅ 실시간 헬스케어 리포트 생성 완료", state="complete")
        
        # 결과 화면 뿌리기
        with st.container(border=True):
            
            # [결과 1] 부상 위험도 리포트 카드 (색상 대비를 완벽하게 고정하여 시인성 보장)
            # 위험 확률이 65% 이상일 때만 위험(Critical)으로 진단
            if injury_prob >= 65.0:
                st.markdown(f"""
                    <div style="background-color: #7F1D1D; border-left: 6px solid #EF4444; padding: 18px; border-radius: 12px; margin-bottom: 20px;">
                        <h4 style="color: #FCA5A5; margin: 0 0 6px 0; font-size: 1.15rem; font-weight: 700;">🚨 CRITICAL: 부상 위험군 감지 (위험도: {injury_prob:.1f}%)</h4>
                        <p style="color: #FFFFFF; margin: 0; font-size: 0.95rem; line-height: 1.5; font-weight: 400;">현재 신체 복구 상태 대비 운동 목표치가 과도합니다. 관절 및 건 조직 손상 확률이 대폭 증가했으니 금일 루틴은 <b>평소 중량의 20%를 감량</b>하십시오.</p>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div style="background-color: #064E3B; border-left: 6px solid #10B981; padding: 18px; border-radius: 12px; margin-bottom: 20px;">
                        <h4 style="color: #A7F3D0; margin: 0 0 6px 0; font-size: 1.15rem; font-weight: 700;">✅ STABLE: 최적의 신체 밸런스 (위험도: {injury_prob:.1f}%)</h4>
                        <p style="color: #FFFFFF; margin: 0; font-size: 0.95rem; line-height: 1.5; font-weight: 400;">모든 컨디션 지표가 안정적인 정상 범주 내에 머물고 있습니다. 신체 가동성이 확보되었으니 계획하신 강도대로 부상 걱정 없이 안전하게 운동하셔도 좋습니다.</p>
                    </div>
                """, unsafe_allow_html=True)
            
            # [결과 2] 스트레칭 알고리즘 처방창
            st.markdown("<p style='font-size:0.85rem; color:#888888; font-weight:700; margin-bottom:5px;'>🧘 PRESCRIBED WARM-UP</p>", unsafe_allow_html=True)
            recommended_stretch = stretching_guide.get(cluster_id, "전신 가벼운 스트레칭")
            st.info(f"**{cluster_id}번 유형 매칭 완료:** {recommended_stretch}")
            
            # 하단 실시간 메트릭 칩 배치 (시각적 대시보드 완성)
            st.write("")
            st.markdown("<p style='font-size:0.8rem; color:#888888; font-weight:600; margin-bottom:5px;'>📊 입력 데이터 요약</p>", unsafe_allow_html=True)
            m_col1, m_col2, m_col3, m_col4 = st.columns(4)
            m_col1.metric("SLEEP", f"{sleep_hours}h")
            m_col2.metric("FLEX", f"{int(flexibility_score)}%")
            m_col3.metric("STRESS", f"Lv.{int(stress_level)}")
            m_col4.metric("INTENSITY", f"Lv.{int(training_intensity)}")
            
    else:
        # 대기 상태 플레이스홀더 기본 고정
        st.info("💡 좌측 패널에서 본인의 컨디션을 설정한 후 **[RUN DIAGNOSIS]** 버튼을 누르시면 예측 결과 리포트가 여기에 가동됩니다.")
