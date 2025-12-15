import json
import os
import sys

# Try to import openai, but fail gracefully if not installed
try:
    import openai
except ImportError:
    openai = None

def tailor_resume(resume_path, analysis_path):
    """
    Reads a canonical resume and job analysis, outputs a tailored resume.
    """
    
    # 1. Read Inputs
    if not os.path.exists(resume_path):
        print(f"Error: {resume_path} not found.")
        return
    if not os.path.exists(analysis_path):
        print(f"Error: {analysis_path} not found.")
        return

    with open(resume_path, 'r') as f:
        resume_data = json.load(f)
    
    with open(analysis_path, 'r') as f:
        analysis_data = json.load(f)

    print(f"--- Tailoring Resume for: {analysis_data.get('role_title', 'Unknown Role')} ---")

    # 2. Construct Prompt
    system_prompt = """You are a Resume Tailoring Agent.
INPUTS:
1. Canonical resume JSON (Reactive Resume format).
2. Job intelligence JSON.

TASK:
Produce a tailored resume JSON for this job.

STRICT RULES:
- Do NOT add new companies, roles, dates, degrees, certifications, or skills not present.
- You may rewrite bullet points to emphasize relevance using job keywords.
- You may remove bullets that are irrelevant.
- You may reorder sections by modifying metadata.layout.
- You may rewrite the Summary section to align with the role.
- Preserve HTML formatting (<ul><li><p>).

ADDITIONAL OUTPUT:
Include a top-level object called "match_summary" with scores and recommendations.

Return a SINGLE JSON object:
{
  "tailored_resume": { ...full resume JSON... },
  "match_summary": { ... }
}
Return JSON only. No commentary."""

    user_prompt = f"Canonical Resume:\n{json.dumps(resume_data)}\n\nJob Analysis:\n{json.dumps(analysis_data)}"

    # 3. Call LLM (or Simulate)
    api_key = os.getenv("OPENAI_API_KEY")
    
    if openai and api_key:
        print("Connecting to OpenAI...")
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
            content = response.choices[0].message.content
            result_json = json.loads(content)
        except Exception as e:
            print(f"API Call failed: {e}")
            return
    else:
        print("No OpenAI API Key found (set OPENAI_API_KEY env var) or openai module missing.")
        print("Using SIMULATED output based on inputs.")
        
        # In a real run without API, we might just copy the resume and add a dummy match summary
        # But here we assume the agent (me) has already generated the 'tailored_resume.json' manually for the MVP.
        # So we won't overwrite it with a dumb copy if it exists.
        
        if os.path.exists("tailored_resume.json"):
            print("Existing tailored_resume.json found. Keeping it.")
            return

        # Fallback dummy
        result_json = {
            "tailored_resume": resume_data,
            "match_summary": {
                "overall_score": 85,
                "note": "Simulated output."
            }
        }

    # 4. Save Output
    output_path = "tailored_resume.json"
    with open(output_path, 'w') as f:
        json.dump(result_json, f, indent=2)
    
    print(f"Success! Tailored resume saved to {output_path}")

if __name__ == "__main__":
    resume_file = "resume.json"
    analysis_file = "job_analysis.json"
    
    tailor_resume(resume_file, analysis_file)
