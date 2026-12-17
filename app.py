# ==========================================
# IMPORT LIBRARIES
# ==========================================

import streamlit as st

from openai import OpenAIError

from agents.business_agent import (
    generate_business_advice
)

from utils.prompts import (
    BUSINESS_STRATEGY_PROMPT,
    MARKETING_PROMPT,
    GROWTH_PROMPT,
    SWOT_PROMPT
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Business Growth Assistant",
    page_icon="📈",
    layout="wide"
)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("📈 AI Business Growth Assistant")

st.write(
    "Your AI-powered business strategy and growth advisor."
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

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

st.sidebar.divider()

st.sidebar.info(
    "Choose a business analysis option, "
    "describe your challenge, and generate insights."
)


# ==========================================
# PROMPT ROUTING
# ==========================================

PROMPT_MAPPING = {

    "Business Strategy": BUSINESS_STRATEGY_PROMPT,

    "Marketing": MARKETING_PROMPT,

    "Growth Ideas": GROWTH_PROMPT,

    "SWOT Analysis": SWOT_PROMPT

}


# ==========================================
# USER INPUT
# ==========================================

st.subheader("Describe Your Business Challenge")

question = st.text_area(
    "Enter your business question",
    placeholder=(
        "Example: I own a bakery and want to "
        "increase sales over the next three months."
    ),
    height=150,
    max_chars=4000
)


# ==========================================
# GENERATE BUTTON
# ==========================================

if st.button(
    "Generate Insights",
    type="primary"
):

    if not question.strip():

        st.warning(
            "Please describe your business challenge."
        )

    else:

        selected_prompt = PROMPT_MAPPING[tool]

        try:

            with st.spinner(
                "AI is analyzing your business..."
            ):

                answer = generate_business_advice(
                    user_question=question,
                    system_prompt=selected_prompt
                )

            st.session_state["last_result"] = {
                "tool": tool,
                "question": question,
                "answer": answer
            }

        except (OpenAIError, ValueError):

            st.error(
                "Unable to generate insights. "
                "Please check your Azure configuration "
                "and try again."
            )


# ==========================================
# DISPLAY RESULTS
# ==========================================

if "last_result" in st.session_state:

    result = st.session_state["last_result"]

    st.divider()

    st.subheader(
        f"📊 {result['tool']} Analysis"
    )

    st.markdown(result["answer"])

    st.caption(
        "AI-generated recommendations should be "
        "reviewed before making business decisions."
    )



#User Interface

#Inputs

#Output

#Not AI logic.