"""
prompts.py
-----------
This file holds all the AI prompt templates in ONE place.

Beginner note: Keeping prompts separate from logic makes it easy to:
- tweak wording without touching the workflow code
- reuse the same prompt in multiple places
- see, at a glance, exactly what we're asking the AI to do
"""

SUMMARY_PROMPT = """You are a helpful career assistant.
Read the following job description and write a clear, concise summary
in 3-5 sentences. Focus on the role's purpose, key responsibilities,
and what kind of candidate they are looking for.

Job Description:
{job_description}
"""

EXTRACT_SKILLS_PROMPT = """You are a technical recruiter assistant.
Read the job description below and extract the important skills,
tools, and technologies required for this job.

Return ONLY a comma-separated list of skills (no extra text, no numbering).
Example output: Python, FastAPI, SQL, React, Communication

Job Description:
{job_description}
"""

MISSING_SKILLS_PROMPT = """You are a career coach.
Required skills for the job: {required_skills}
Skills the candidate already has: {user_skills}

Compare the two lists and return ONLY a comma-separated list of the
skills from the required list that the candidate is MISSING.
If the candidate has all required skills, return "None".
"""

COVER_LETTER_PROMPT = """You are an expert cover letter writer.
Write a personalized, {tone} cover letter for the job below.
Keep it under 250 words, in a natural human tone, and highlight how the
candidate's skills ({user_skills}) align with the job's required skills
({required_skills}). Do not use placeholder brackets like [Your Name] -
instead write "the candidate" naturally or leave a simple sign-off.

Company: {company_name}
Job Title: {job_title}
Job Description:
{job_description}
"""

FOLLOW_UP_EMAIL_PROMPT = """You are a professional communication assistant.
Write a short, polite follow-up email to check on the status of a job
application. The candidate applied {days_since_applied} days ago for the
{job_title} role at {company_name}. Keep it under 120 words and professional.
"""

NEXT_ACTION_PROMPT = """You are a job search strategist.
The candidate applied {days_since_applied} days ago for the {job_title}
role at {company_name}. Current status: {status}.

Give ONE short, specific, actionable recommendation for what they should
do next (e.g. "Wait 3 more days before following up", "Send a follow-up
email now", "Prepare for the interview by reviewing X").
Respond in a single sentence.
"""

INTERVIEW_CHECKLIST_PROMPT = """You are an interview preparation coach.
Based on the job description below, create a checklist of 6-8 short,
practical interview preparation tasks (things to study, practice, or
prepare) for this specific role.

Return ONLY a comma-separated list of checklist items (no numbering).

Job Description:
{job_description}
"""
