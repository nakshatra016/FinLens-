import os

from dotenv import load_dotenv
import google.generativeai as genai

from utils.prompts import SYSTEM_PROMPT

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_report(report_text):

    prompt = f"""
{SYSTEM_PROMPT}

Annual Report:

{report_text[:25000]}
"""

    response = model.generate_content(prompt)

    return response.text