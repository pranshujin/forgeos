import os
from dotenv import load_dotenv
from openai import OpenAI
from prompts import build_analysis_prompt

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_diff(diff: str) -> str:
    prompt = build_analysis_prompt(diff)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a senior software engineer who reviews code changes for risk, testing needs, and engineering impact."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content