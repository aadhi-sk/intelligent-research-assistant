def build_analysis_prompt(text):
    return f"""
you are a expert research assistant.

Analyze the following text and return ONLY valid JSON.

text:
{text}

format:
{{
    "summary": "...",
    "entities": ["..."],
    "confidence": 0.0
}}
"""