from dotenv import load_dotenv
import os
from openai import OpenAI

# Load API key from .env
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

tasks = [
    {
        "task": "Resume Generation",
        "weak": "Make a resume",
        "strong": "Create a professional resume for a Computer Science student with skills in Python, Java, and Machine Learning. Include education, projects, internships, and technical skills. Keep it concise and ATS-friendly."
    },
    {
        "task": "Business Idea",
        "weak": "Give me a business idea",
        "strong": "Suggest an innovative business idea in sustainability for college students, including problem statement, solution, target audience, and revenue model."
    },
    {
        "task": "Study Plan",
        "weak": "Make a study plan",
        "strong": "Create a 30-day study plan for learning Data Structures and Algorithms for beginners, including daily topics and practice problems."
    }
]

def get_response(prompt):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


# Save results to file
with open("output.txt", "w", encoding="utf-8") as f:
    for item in tasks:
        f.write(f"\n==============================\n")
        f.write(f"Task: {item['task']}\n")

        weak_output = get_response(item["weak"])
        strong_output = get_response(item["strong"])

        f.write("\nWeak Prompt Output:\n")
        f.write(weak_output + "\n")

        f.write("\nStrong Prompt Output:\n")
        f.write(strong_output + "\n")

print("✅ Done! Check output.txt")