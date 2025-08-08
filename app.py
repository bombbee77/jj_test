import streamlit as st
import os
import re
import google.genai as genai
from google.genai import types

# Initialize Gemini client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", "default_key"))

def extract_korean_syllables(text):
    """Extract Korean syllables from the input text"""
    # Remove whitespace and non-Korean characters, keep only Korean syllables
    korean_only = re.sub(r'[^\uAC00-\uD7AF]', '', text)
    return list(korean_only)

def generate_acrostic_poem(word):
    """Generate Korean acrostic poem using Gemini API"""
    syllables = extract_korean_syllables(word)
    
    if not syllables:
        return None, "한글 단어를 입력해주세요."
    
    # Create prompt for acrostic poem generation
    prompt = f"""
한국어 N행시(acrostic poem)를 만들어주세요.

주어진 단어: {word}
각 음절: {', '.join(syllables)}

규칙:
1. 각 줄은 해당하는 음절로 시작해야 합니다
2. 각 줄에서 시작하는 음절을 대괄호 []로 감싸주세요
3. 의미있고 아름다운 시를 만들어주세요
4. 각 줄은 자연스러운 문장이 되어야 합니다

예시 형식:
[바]람이 불어오는 저녁 하늘
[다]정한 마음으로 바라보네

{len(syllables)}행시로 만들어주세요:
"""
    
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        
        if response.text:
            return response.text.strip(), None
        else:
            return None, "시 생성에 실패했습니다. 다시 시도해주세요."
            
    except Exception as e:
        return None, f"API 오류가 발생했습니다: {str(e)}"

def main():
    # Set page configuration
    st.set_page_config(
        page_title="한국어 N행시 생성기",
        page_icon="📝",
        layout="centered"
    )
    
    # App title and description
    st.title("📝 한국어 N행시 생성기")
    st.markdown("**원하는 단어를 입력하면 AI가 아름다운 N행시를 만들어드립니다!**")
    
    # Instructions
    with st.expander("사용법 안내"):
        st.markdown("""
        1. 아래 입력창에 한글 단어나 구문을 입력하세요
        2. '시 생성하기' 버튼을 클릭하세요
        3. AI가 각 음절로 시작하는 N행시를 만들어줍니다
        4. 각 줄의 시작 음절은 대괄호 []로 표시됩니다
        
        **예시:**
        - 입력: "바다" → 2행시 생성
        - 입력: "사랑해" → 3행시 생성
        - 입력: "행복하자" → 4행시 생성
        """)
    
    # Input section
    st.subheader("단어 입력")
    user_input = st.text_input(
        "N행시로 만들고 싶은 단어를 입력하세요:",
        placeholder="예: 바다, 사랑, 행복하자",
        help="한글 단어나 구문을 입력해주세요. 공백과 특수문자는 자동으로 제거됩니다."
    )
    
    # Generate button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        generate_button = st.button("🎨 시 생성하기", use_container_width=True)
    
    # Process input and generate poem
    if generate_button or (user_input and st.session_state.get('auto_generate', False)):
        if not user_input.strip():
            st.error("단어를 입력해주세요!")
            return
        
        # Extract syllables for preview
        syllables = extract_korean_syllables(user_input)
        
        if not syllables:
            st.error("한글 단어를 입력해주세요!")
            return
        
        # Show what will be generated
        st.info(f"'{user_input}'으로 {len(syllables)}행시를 생성합니다... (음절: {', '.join(syllables)})")
        
        # Generate poem with loading spinner
        with st.spinner("AI가 아름다운 시를 만들고 있습니다..."):
            poem, error = generate_acrostic_poem(user_input)
        
        # Display results
        if error:
            st.error(error)
        elif poem:
            st.success("시 생성 완료!")
            
            # Display the poem in a nice format
            st.subheader(f"'{user_input}' N행시")
            
            # Create a nice container for the poem
            poem_container = st.container()
            with poem_container:
                # Split poem into lines and display each line
                poem_lines = poem.strip().split('\n')
                
                for i, line in enumerate(poem_lines):
                    if line.strip():  # Only display non-empty lines
                        # Style each line with some spacing
                        st.markdown(f"**{line.strip()}**")
                
                # Add some styling
                st.markdown("---")
                st.caption(f"✨ {len(syllables)}행시 by AI")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
        💡 팁: 더 긴 단어를 입력하면 더 많은 행의 시를 만들 수 있습니다!
        </div>
        """, 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
