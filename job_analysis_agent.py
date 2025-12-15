import json
import os
import sys

# Try to import openai, but fail gracefully if not installed
try:
    import openai
except ImportError:
    openai = None

def analyze_job(job_file_path):
    """
    Reads a job description text file and outputs a JSON analysis.
    """
    
    # 1. Read Job Description
    if not os.path.exists(job_file_path):
        print(f"Error: File {job_file_path} not found.")
        return

    with open(job_file_path, 'r') as f:
        job_description = f.read()

    print(f"--- Analyzing Job: {job_file_path} ---")

    # 2. Construct Prompt
    system_prompt = """You are a Job Intelligence Agent.
Analyze the following job description and return a strict JSON object with the following fields:
{
  "role_title": "",
  "seniority": "",
  "must_have_skills": [],
  "nice_to_have_skills": [],
  "keywords_and_phrases": [],
  "primary_responsibilities": [],
  "hiring_intent_signals": [],
  "red_flags_or_gaps": []
}
Rules:
- Extract skills exactly as written where possible.
- Infer seniority conservatively.
- Hiring intent signals should describe what success in the role looks like.
- Red flags must be requirements that are NOT obviously present in the resume (do not assume they are met).
Return JSON only. No explanations."""

    user_prompt = f"Job Description:\n{job_description}"

    # 3. Call LLM (or Simulate)
    api_key = os.getenv("OPENAI_API_KEY")
    
    if openai and api_key:
        print("Connecting to OpenAI...")
        client = openai.OpenAI(api_key=api_key)
        try:
            response = client.chat.completions.create(
                model="gpt-4o",  # or gpt-3.5-turbo
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            analysis_json = json.loads(content)
        except Exception as e:
            print(f"API Call failed: {e}")
            return
    else:
        print("No OpenAI API Key found (set OPENAI_API_KEY env var) or openai module missing.")
        print("Using SIMULATED output for demo purposes based on 'Senior AI Engineer' role.")
        
        # Simulated Output for Demo
        analysis_json = {
            "role_title": "Senior AI Engineer",
            "seniority": "Senior",
            "must_have_skills": ["Python", "LangChain", "AWS", "FastAPI"],
            "nice_to_have_skills": ["Next.js", "Open Source"],
            "keywords_and_phrases": ["Generative AI", "LLM optimization", "Scalable agents"],
            "primary_responsibilities": ["Build AI agents", "Optimize Prompts", "Mentor juniors"],
            "hiring_intent_signals": ["Looking for core team leader"],
            "red_flags_or_gaps": ["No experience with LLMs"]
        }

    # 4. Save Output
    output_path = "job_analysis.json"
    with open(output_path, 'w') as f:
        json.dump(analysis_json, f, indent=2)
    
    print(f"Success! Analysis saved to {output_path}")

if __name__ == "__main__":
    job_file = "job_description.txt"
    if len(sys.argv) > 1:
        job_file = sys.argv[1]
    
    analyze_job(job_file)
