import argparse
import json
import os
import sys

# Try to import openai, but fail gracefully if not installed
try:
    import openai
except ImportError:
    openai = None

def load_file(filepath):
    """Load content from a file."""
    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}")
        sys.exit(1)
    
    with open(filepath, 'r') as f:
        return f.read()

def save_file(filepath, content):
    """Save content to a file."""
    with open(filepath, 'w') as f:
        f.write(content)
    print(f"Saved: {filepath}")

def get_job_description(source):
    """
    Get job description from a file path or URL (URL support mocked for MVP).
    """
    if source.startswith("http"):
        # TODO: Implement URL scraping for v2
        print("URL input detected. For MVP, please paste the job description text into a file.")
        print("mocking URL fetch for now...")
        return "Senior AI Engineer at FutureTech (Mocked content from URL)"
    else:
        return load_file(source)

def analyze_job(job_text, api_key):
    """
    Analyze the job description using LLM.
    """
    system_prompt = """You are a Job Intelligence Agent.
Analyze the following job description and return a strict JSON object with:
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
Return JSON only."""

    if not api_key:
        print("No API Key. Using mock job analysis.")
        return {
            "role_title": "Senior AI Engineer",
            "must_have_skills": ["Python", "AI"],
            "nice_to_have_skills": ["React"],
            "keywords_and_phrases": ["Scalable", "LLM"],
        }

    client = openai.OpenAI(api_key=api_key)
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": job_text}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"Analysis Failed: {e}")
        sys.exit(1)

def tailor_resume(resume_json, job_analysis, api_key):
    """
    Tailor the resume and generate fit score.
    """
    system_prompt = """You are a Resume Tailoring Agent.
INPUTS: 1. Canonical Resume JSON 2. Job Analysis JSON.

TASK:
1. Calculate a Fit Score (0-100).
2. IF Fit Score < 65:
   - RETURN ONLY {"fit_score": <score>, "recommendation": "DO NOT APPLY", "reason": "..."}
   - DO NOT generate a tailored resume.
3. IF Fit Score >= 65:
   - Generate a tailored resume (JSON).
   - Generate a cover letter (Markdown).
   - Strict Rules:
     - NEVER change name, email, phone, dates, or degrees.
     - Optimize summary and bullet points for the job.

OUTPUT FORMAT (JSON):
{
  "fit_score": 0-100,
  "recommendation": "APPLY" or "DO NOT APPLY",
  "reason": "Explanation...",
  "tailored_resume": { ... } (Only if APPLY),
  "cover_letter": "Markdown text..." (Only if APPLY)
}
"""
    
    user_prompt = f"Resume:\n{json.dumps(resume_json)}\n\nJob Analysis:\n{json.dumps(job_analysis)}"

    if not api_key:
        print("No API Key. Using mock tailoring result (APPLY).")
        # Mocking a successful result
        resume_copy = resume_json.copy()
        resume_copy["basics"]["label"] = job_analysis.get("role_title", "Target Role")
        return {
            "fit_score": 88,
            "recommendation": "APPLY",
            "reason": "Strong match on Python and AI skills.",
            "tailored_resume": resume_copy,
            "cover_letter": "# Cover Letter\n\nI am excited to apply..."
        }

    client = openai.OpenAI(api_key=api_key)
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"Tailoring Failed: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Resume Tailor MVP CLI")
    parser.add_argument("--resume", required=True, help="Path to canonical resume JSON")
    parser.add_argument("--job", required=True, help="Path to job description file")
    args = parser.parse_args()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("WARNING: OPENAI_API_KEY not set. Running in MOCK mode.")

    # 1. Load Inputs
    print("1. Loading inputs...")
    resume_content = load_file(args.resume)
    try:
        resume_json = json.loads(resume_content)
    except json.JSONDecodeError:
        print("Error: Resume file is not valid JSON.")
        sys.exit(1)
        
    job_text = get_job_description(args.job)

    # 2. Analyze Job
    print("2. Analyzing job...")
    job_analysis = analyze_job(job_text, api_key)
    save_file("job_analysis.json", json.dumps(job_analysis, indent=2))

    # 3. Tailor Resume
    print("3. Tailoring resume & checking fit...")
    result = tailor_resume(resume_json, job_analysis, api_key)
    
    # 4. Process Output
    fit_score = result.get("fit_score", 0)
    recommendation = result.get("recommendation", "UNKNOWN")
    
    report = f"""MATCH REPORT
------------
Score: {fit_score}/100
Recommendation: {recommendation}
Reason: {result.get('reason')}
"""
    save_file("fit_report.txt", report)
    print(f"\n{report}")

    if fit_score < 65:
        print("⛔️ STOP. Fit score too low. Tailored resume NOT generated.")
        print("Advice: Save your time. Upskill or find a better aligned role.")
    else:
        print("✅ GO. Tailoring resume...")
        tailored_resume = result.get("tailored_resume")
        cover_letter = result.get("cover_letter")
        
        if tailored_resume:
            # Enforce Immutable Fields (Double Check)
            tailored_resume["basics"]["name"] = resume_json["basics"]["name"]
            tailored_resume["basics"]["email"] = resume_json["basics"]["email"]
            
            save_file("tailored_resume.json", json.dumps(tailored_resume, indent=2))
        
        if cover_letter:
            save_file("cover_letter.md", cover_letter)

        print("\nSUCCESS! Files generated:")
        print("- tailored_resume.json")
        print("- cover_letter.md")
        print("- fit_report.txt")

if __name__ == "__main__":
    main()
