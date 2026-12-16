import streamlit as st
 
from agents.business_agent import (
    generate_business_advice
)
 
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
 
    if not question:
        st.warning(
            "Please describe your business challenge."
        )
 
    else:
 
        with st.spinner(
            "Analyzing your business..."
        ):
 
            answer = generate_business_advice(
                question
            )
 
        st.markdown("## Analysis")
 
        st.write(answer)



#User Interface

#Inputs

#Output

#Not AI logic.