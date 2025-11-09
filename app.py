# ✅ AI Resume–Job Match Analyzer (Text Input, Gemini 2.5 Flash + Gradio)
# Single cell; copy–paste resume and JD directly. No file uploads.

import os, gradio as gr, google.generativeai as genai

# 🔐 Secure key from environment (Hugging Face Spaces secrets)
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY
    
model = genai.GenerativeModel("gemini-2.5-flash")

# --- Core analysis function ---
def analyze_resume(resume_text, job_text):
    resume_text = (resume_text or "").strip()
    job_text = (job_text or "").strip()
    if not resume_text or not job_text:
        return "⚠️ Please paste both the resume and the job description."

    prompt = f"""
You are an expert career advisor.
Compare the following resume and job description and provide:

1) Strengths — clear matches and advantages
2) Weaknesses — gaps, risks, or mismatches
3) Recommendations — specific, actionable edits to increase job fit
4) Optional: A 1–2 sentence summary pitch tailored to this job

### Resume
{resume_text}

### Job Description
{job_text}
"""
    resp = model.generate_content(prompt)
    return (resp.text or "").strip()

# --- Gradio UI (Text areas for copy–paste) ---
resume_box = gr.Textbox(
    label="Paste Resume (text)",
    placeholder="Paste your resume text here…",
    lines=18
)
jd_box = gr.Textbox(
    label="Paste Job Description (text)",
    placeholder="Paste the job description here…",
    lines=18
)

demo = gr.Interface(
    fn=analyze_resume,
    inputs=[resume_box, jd_box],
    outputs=gr.Markdown(label="AI Feedback"),
    title="💼 AI Resume vs Job Fit Analyzer (Paste Text)",
    description="Paste your resume and the job description. Gemini 2.5 Flash will analyze strengths, weaknesses, and improvements."
)

# 🚀 Launch
demo.launch()
