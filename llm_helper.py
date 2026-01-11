import os
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()

# Get API key safely from .env
openai.api_key = os.getenv("OPENAI_API_KEY")

def llm_evaluate_candidate(resume_text, jd_text):
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an HR assistant."},
                {
                    "role": "user",
                    "content": (
                        f"Evaluate this resume:\n{resume_text}\n\n"
                        f"Against this job description:\n{jd_text}\n\n"
                        "Provide a short explanation of why this candidate is suitable or not."
                    )
                }
            ],
            temperature=0.5,
            max_tokens=300
        )

        return response.choices[0].message["content"].strip()

    except Exception as e:
        return f"AI Evaluation could not be generated: {e}"
