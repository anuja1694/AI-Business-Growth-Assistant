import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT")
)


def generate_business_advice(user_question):

    response = client.chat.completions.create(
        model=os.getenv("BASE_MODEL"),
        messages=[
            {
                "role": "system",
                "content": """
                You are an expert business consultant.

                Help small and medium businesses with:

                - Business Growth
                - Marketing
                - Sales
                - SWOT Analysis
                - Strategic Planning

                Always provide:

                1. Situation Analysis
                2. Key Challenges
                3. Recommendations
                4. Action Plan
                """
            },
            {
                "role": "user",
                "content": user_question
            }
        ],
        temperature=0.7,
        max_tokens=1000
    )

    return response.choices[0].message.content



#User
 #↓
#Streamlit
# ↓
#Business Agent
# ↓
#GPT-4.1
 #↓
#Business Recommendations



#Azure OpenAI connection

#Sending prompts

#Getting responses

#Returning answers

#Professional projects separate AI logic from UI