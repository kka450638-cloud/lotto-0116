import streamlit as st
import random

def generate_lotto_numbers(count):
    """지정한 개수만큼 로또 번호 세트를 생성합니다."""
    all_lotto_sets = []
    for _ in range(count):
        # 1부터 45까지의 숫자 중 6개를 중복 없이 추출 후 정렬
        numbers = sorted(random.sample(range(1, 46), 6))
        all_lotto_sets.append(numbers)
    return all_lotto_sets

# --- 페이지 설정 ---
st.set_page_config(page_title="로또 번호 생성기", page_icon="🎰")

st.title("🎰 로또 번호 생성기")
st.write("행운의 번호를 확인해보세요!")

# --- 사용자 입력 ---
with st.sidebar:
    st.header("설정")
    num_sets = st.slider("생성할 조합 개수", min_value=1, max_value=10, value=5)
    generate_btn = st.button("번호 생성하기 ✨")

# --- 번호 생성 및 출력 ---
if generate_btn:
    lotto_results = generate_lotto_numbers(num_sets)
    
    st.subheader(f"✨ 추출된 {num_sets}개 조합")
    
    for idx, numbers in enumerate(lotto_results):
        # 스트림릿의 컬럼 기능을 활용해 번호를 가로로 배치
        cols = st.columns(6)
        
        # 각 번호의 크기에 따라 색상을 다르게 표시 (선택 사항)
        for i, num in enumerate(numbers):
            if num <= 10: color = "orange"
            elif num <= 20: color = "blue"
            elif num <= 30: color = "red"
            elif num <= 40: color = "gray"
            else: color = "green"
            
            cols[i].markdown(
                f"""
                <div style="
                    background-color: {color};
                    color: white;
                    border-radius: 50%;
                    width: 40px;
                    height: 40px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-weight: bold;
                    margin: auto;
                ">
                    {num}
                </div>
                """, 
                unsafe_allow_html=True
            )
        st.divider()
    
    st.balloons()  # 성공적인 생성을 축하하는 애니메이션
else:
    st.info("왼쪽 사이드바에서 개수를 정하고 '번호 생성하기' 버튼을 눌러주세요.")

# --- 하단 안내 ---
st.caption("주의: 이 번호는 무작위로 생성되며 당첨을 보장하지 않습니다.")