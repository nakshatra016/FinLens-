import json
from utils.gemini_helper import model

def extract_financials(text):

    prompt = f"""
You are a STRICT financial data extraction engine.

CRITICAL RULES:
- Output ONLY valid JSON
- NO explanations
- NO markdown
- NO extra text
- If value not found → use "N/A"

Return EXACT format:

{{
  "revenue": "string",
  "net_income": "string",
  "cash_flow": "string",
  "eps": "string",
  "currency": "USD"
}}

TEXT:
{text[:20000]}
"""

    response = model.generate_content(prompt)

    raw = response.text.strip()

    # clean possible markdown
    raw = raw.replace("```json", "").replace("```", "")

    try:
        return json.loads(raw)
    except:
        return {
            "revenue": "N/A",
            "net_income": "N/A",
            "cash_flow": "N/A",
            "eps": "N/A",
            "error": "JSON parse failed",
            "raw": raw
        }