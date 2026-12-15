import streamlit as st

st.set_page_config(
    page_title="AI Business Growth Assistant",
    page_icon="📈",
    layout="wide"
)

st.title("📈 AI Business Growth Assistant")

st.sidebar.title("Business Tools")

tool = st.sidebar.selectbox(
    "Choose analysis type",
    [
        "Business Strategy",
        "Marketing",
        "Growth Ideas",
        "SWOT Analysis"
    ]
)

question = st.text_area(
    "Describe your business challenge"
)

if st.button("Generate Insights"):
    st.success(f"Selected Tool: {tool}")