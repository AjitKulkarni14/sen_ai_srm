import httpx
import json

import re


OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "qwen2.5:1.5b"


async def classify_email(thread_history , rag_context):

    prompt = f"""
        You are an enterprise CRM classification system.

        Analyze the email thread carefully.

        Classify accurately based on the actual content.

        Possible categories:
        - Complaint
        - Inquiry
        - Billing
        - Spam
        - Feature Request
        - Bug Report
        - Compliance
        - Legal
        - Other

        Possible sentiments:
        - Positive
        - Neutral
        - Negative
        - Mixed

        IMPORTANT RULES:
        - Positive feedback should NOT be classified as Complaint.
        - Spam should NOT be classified as Complaint.
        - Negative sentiment MUST use negative sentiment_score.
        - Neutral sentiment should be near 0.
        - If the customer expresses appreciation, satisfaction, gratitude, or praise, sentiment should be Positive.

        Return ONLY valid JSON.
        Do not use markdown.
        Do not explain anything.

        Required JSON structure:

        {{
            "category": "Other",
            "sentiment": "Neutral",
            "sentiment_score": 0,
            "urgency": "Low",
            "requires_human": false,
            "escalation_reason": "",
            "suggested_reply": "",
            "confidence": 0.90
        }}

        EXAMPLES:

        Email:
        "Your support team was extremely helpful. Great service!"

        Expected Output:
        {{
        "category": "Other",
        "sentiment": "Positive",
        "sentiment_score": 0.8,
        "urgency": "Low",
        "requires_human": false
        }}

        Email:
        "I am very disappointed and want a refund."

        Expected Output:
        {{
        "category": "Complaint",
        "sentiment": "Negative",
        "sentiment_score": -0.9,
        "urgency": "High",
        "requires_human": true
        }}

        Relevant Company Knowledge Base:

        {json.dumps(rag_context, indent=2)}

        Thread History:
        {json.dumps(thread_history, indent=2)}
    """

    async with httpx.AsyncClient(timeout=120.0) as client:

        response = await client.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            }
        )

    result = response.json()

    raw_output = result["response"]

    try:

        # REMOVE MARKDOWN BLOCKS
        cleaned = raw_output.replace("```json", "")
        cleaned = cleaned.replace("```", "")

        # EXTRACT JSON OBJECT
        match = re.search(r"\{.*\}", cleaned, re.DOTALL)

        if not match:
            raise Exception("No JSON found")

        json_text = match.group()

        parsed = json.loads(json_text)

        return parsed

    except Exception as e:

        print("LLM PARSING ERROR:", e)
        print("RAW OUTPUT:", raw_output)

        return {
            "category": "Other",
            "sentiment": "Neutral",
            "sentiment_score": 0,
            "urgency": "Medium",
            "requires_human": True,
            "escalation_reason": "LLM parsing failed",
            "suggested_reply": "",
            "confidence": 0.2
        }