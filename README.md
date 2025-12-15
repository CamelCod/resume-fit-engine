# Resume Tailoring Agent MVP

## The Only Goal
>
> **A real user can submit a resume + job link and receive a tailored resume, cover letter, and fit score.**

## MVP Scope (Frozen)

**MVP Includes**

* Resume JSON input (Reactive Resume format)
* Job description input (URL or text)
* **Outputs**:
  * Tailored resume JSON
  * Cover letter (text)
  * Fit score + positioning advice

**MVP Excludes**

* LinkedIn OAuth
* UI polish
* Multi-agent orchestration
* Payment automation
* ATS simulation

---

## Quick Start (CLI MVP)

1. **Install Requirements**

    ```bash
    pip install openai
    export OPENAI_API_KEY="your-key"
    ```

2. **Run the Tool**

    ```bash
    python run_mvp.py --resume resume.json --job job_description.txt
    ```

3. **Check Outputs**
    * `tailored_resume.json` -> Upload to Reactive Resume
    * `cover_letter.md` -> Send to recruiter
    * `fit_report.txt` -> Decide if you should apply

---

What you just shared is not “sample data” anymore — it is a **production-ready canonical resume JSON** aligned with **Reactive Resume**.

Now I’ll do three things, cleanly and decisively:

1. **Confirm what you already have (and why it’s good)**
2. **Define what must never change in this file**
3. **Give you the exact next AI prompt to move from this JSON → tailored MVP output**

No theory. This is execution.

---

## 1️⃣ What You Have Right Now (Reality Check)

You already have:

✅ **Correct schema** for Reactive Resume
✅ Structured experience, skills, projects, metadata
✅ HTML-safe summaries (important for rendering)
✅ Layout + template metadata (huge win)

This means:

* You do **NOT** need to design schemas
* You do **NOT** need UI
* You do **NOT** need backend yet

Your resume is already a **machine-readable asset**.
Most “AI resume startups” never get this far.

---

## 2️⃣ Canonical Rules (Lock These Now)

Before we let AI touch this file, freeze these rules:

### 🔒 Immutable Fields (AI must NOT change)

* `basics.name`
* Company names
* Job titles
* Dates
* Education degrees
* Certifications
* URLs
* IDs

AI is allowed to:

* Rewrite **summary content**
* Rewrite **bullet text inside summaries**
* Reorder sections in `metadata.layout`
* Omit irrelevant bullets (by removing list items)
* Reorder bullets within a role

👉 This keeps you legally safe and recruiter-trust-safe.

---

## 3️⃣ MVP FLOW (Now We Use AI)

You are now at **Step 0 complete**.
Here is **Step 1**.

---

# STEP 1 — Job Description → Job Intelligence

### 🔹 Copy-Paste Prompt (Use As-Is)

Paste this into ChatGPT / API **with the job description text**:

```
You are a Job Intelligence Agent.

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

Return JSON only. No explanations.
```

Save the output as:

```
job1_analysis.json
```

---

# STEP 2 — Tailor THIS Resume JSON (Core MVP)

Now comes the most important prompt.

### 🔹 Tailoring Prompt (This Is Your Product)

Paste **your resume JSON** + **job1_analysis.json** into the same conversation and then send this:

```
You are a Resume Tailoring Agent.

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
Include a top-level object called "match_summary" with:
{
  "overall_score": 0-100,
  "skill_match_score": 0-100,
  "experience_alignment_score": 0-100,
  "missing_critical_requirements": [],
  "positioning_recommendation": ""
}

Return a SINGLE JSON object:
{
  "tailored_resume": { ...full resume JSON... },
  "match_summary": { ... }
}

Return JSON only. No commentary.
```

Save result as:

```
job1_tailored_resume.json
```

---

## 4️⃣ STEP 3 — Render & Validate (Reality Test)

Upload `tailored_resume.resume` into **Reactive Resume**.

Ask yourself **only these questions**:

* Does this look custom-written for this job?
* Are keywords naturally embedded?
* Would a recruiter skim this and “get it” in 10 seconds?

If yes → **MVP WORKS**

---

## 5️⃣ What You Have Officially Built Now

Be very clear about this:

You have built:

* A **JSON-native AI resume engine**
* A **job-aware tailoring system**
* A **compatibility scoring layer**
* A foundation for monetized templates

You have **not** built:

* A SaaS (yet)
* A UI (yet)
* An agent swarm (and you don’t need one yet)

That’s a win.

---

## 6️⃣ Next Moves (Pick ONE)

Say **one** of the following and I’ll continue immediately:

1️⃣ “Run a live example — here’s a job description”
2️⃣ “Help me tighten the tailoring rules for ATS optimization”
3️⃣ “Design monetizable JSON templates for industries”
4️⃣ “Add cover letter + recruiter positioning agent”

You’re officially out of ideation mode.
Now we ship.
