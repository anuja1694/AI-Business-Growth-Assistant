# Import required libraries

import os

from dotenv import load_dotenv

from openai import OpenAI

from utils.prompts import RESPONSIBLE_AI_PROMPT


# Load environment variables

load_dotenv()


# Function to create Azure OpenAI client

def create_client():

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")

    api_key = os.getenv("AZURE_OPENAI_API_KEY")

    if not endpoint or not api_key:
        raise ValueError(
            "Azure OpenAI configuration is missing."
        )

    client = OpenAI(
        api_key=api_key,
        base_url=endpoint
    )

    return client


# Function to generate AI business recommendations

def generate_business_advice(
    user_question,
    system_prompt
):

    client = create_client()

    model_name = os.getenv("BASE_MODEL")

    if not model_name:
        raise ValueError(
            "BASE_MODEL is missing from .env."
        )

    # Combine specialized prompt and safety instructions

    final_prompt = (
        system_prompt
        + "\n\n"
        + RESPONSIBLE_AI_PROMPT
    )

    # Send the request to Azure OpenAI

    response = client.chat.completions.create(

        model=model_name,

        messages=[
            {
                "role": "system",
                "content": final_prompt
            },
            {
                "role": "user",
                "content": user_question
            }
        ],

        temperature=0.7,

        max_tokens=1200
    )

    # Extract generated response

    answer = response.choices[0].message.content

    if not answer:
        raise ValueError(
            "The AI model returned an empty response."
        )

    return answer