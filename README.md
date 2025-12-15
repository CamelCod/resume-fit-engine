# Resume Tailoring Engine

An AI engine that tells you whether you should apply for a job and rewrites your resume accordingly.

## What This Does

This tool analyzes job descriptions and your resume to:
* Calculate a fit score (0-100) to help you decide whether to apply
* Generate a tailored resume optimized for the specific job
* Create a personalized cover letter
* Highlight gaps between your profile and job requirements

## Who It's For

* Job seekers wanting to increase their interview chances
* Professionals looking to optimize their application materials
* Anyone who wants data-driven insights before applying to jobs

## Prerequisites

```bash
pip install openai
export OPENAI_API_KEY="your-openai-api-key"
```

## Quick Start

```bash
python run_mvp.py --resume resume.json --job job_description.txt
```

## Expected Inputs

1. **Resume** (`resume.json`): Your resume in Reactive Resume JSON format
2. **Job Description** (`job_description.txt`): Full job posting text

## Outputs

After running, you'll get:
* `tailored_resume.json` - Optimized resume for this specific job (upload to Reactive Resume)
* `cover_letter.md` - Personalized cover letter for the position
* `fit_report.txt` - Match score and recommendation on whether to apply

## Example Output

Sample fit report:
```
MATCH REPORT
------------
Score: 88/100
Recommendation: APPLY
Reason: Strong match on Python and AI skills.
```

## Apply / Don't Apply Logic

The system evaluates:
* Skill alignment (technical requirements)
* Experience relevance (years/roles)
* Keywords match (ATS optimization)
* Gap analysis (missing requirements)

Based on this assessment, it recommends whether to apply with supporting rationale.
