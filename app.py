import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.title {
    text-align: center;
    color: #4CAF50;
    font-size: 50px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: white;
    font-size: 18px;
    margin-bottom: 30px;
}

.stTextInput > div > div > input {
    border-radius: 10px;
    border: 2px solid #4CAF50;
}

.stButton > button {
    width: 100%;
    background-color: #4CAF50;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    height: 50px;
    border: none;
}

.stButton > button:hover {
    background-color: #45a049;
}

.response-box {
    background-color: #1E1E1E;
    padding: 20px;
    border-radius: 10px;
    border-left: 5px solid #4CAF50;
    color: white;
    font-size: 18px;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 50px;
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">🤖 AI Technical Chatbot</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Ask Questions on Python, AI, ML, DBMS, HTML, CSS, JavaScript, Networks & More</div>',
    unsafe_allow_html=True
)

# Input
user_input = st.text_input(
    "Enter your question",
    placeholder="Example: What is Machine Learning?"
)

# Button
if st.button("Ask Question"):

    if user_input.strip():

        response = get_response(user_input)

        st.markdown(
            f"""
            <div class="response-box">
                <b>Answer:</b><br><br>
                {response}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("Please enter a question.")

# Footer
st.markdown(
    """
    <div class="footer">
        Developed using Python + Streamlit
    </div>
    """,
    unsafe_allow_html=True
)