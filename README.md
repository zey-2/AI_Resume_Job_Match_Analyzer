---
title: AI Resume Job Match Analyzer
emoji: 💼
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: "4.16.0"
app_file: app.py
pinned: false
---

# AI Resume Job Match Analyzer

An AI-powered tool that analyzes resume-job description compatibility using Google's Gemini 2.5 Flash model. Simply paste your resume and job description text to get detailed feedback on strengths, weaknesses, and actionable recommendations to improve your job fit.

## Features

- **Text-Based Analysis**: No file uploads required - just copy and paste your resume and job description
- **Comprehensive Feedback**: Get insights on:
  - Strengths: Clear matches and advantages
  - Weaknesses: Gaps, risks, or mismatches
  - Recommendations: Specific, actionable edits to increase job fit
  - Summary Pitch: A tailored 1-2 sentence pitch for the job
- **Powered by Gemini 2.5 Flash**: State-of-the-art AI analysis for accurate and relevant feedback
- **User-Friendly Interface**: Clean Gradio web interface for easy interaction

## Deployment on Hugging Face Spaces

### Prerequisites

- A Hugging Face account
- Google Gemini API key (get one from [Google AI Studio](https://aistudio.google.com/))

### Steps to Deploy

1. **Create a New Hugging Face Space**

   - Go to [Hugging Face Spaces](https://huggingface.co/spaces)
   - Click "Create new Space"
   - Choose "Gradio" as the SDK
   - Give your space a name (e.g., "ai-resume-job-analyzer")
   - Select visibility (public or private)

2. **Upload Project Files**

   - Upload all files from this repository to your Space
   - The configuration header in this README.md will automatically configure your Space

3. **Set Up Secrets**

   - In your Space settings, go to "Secrets" tab
   - Add a new secret:
     - Name: `GEMINI_API_KEY`
     - Value: Your Google Gemini API key

4. **Deploy**
   - The app will automatically build and deploy
   - Once ready, you'll get a public URL to access your app

### Local Development (Optional)

If you want to run the app locally:

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your API key as an environment variable:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
4. Run the app:
   ```bash
   python app.py
   ```

## Usage

1. Open the deployed app on Hugging Face Spaces
2. Paste your resume text in the first text box
3. Paste the job description in the second text box
4. Click "Submit" to get AI-powered analysis
5. Review the feedback and use the recommendations to improve your resume

## Technologies Used

- **Gradio**: Web interface framework
- **Google Generative AI (Gemini 2.5 Flash)**: AI analysis engine
- **Python**: Programming language

## Acknowledgements

This app was originally created by Dr Teoh Teik Toe from NTU and modified for deployment on Hugging Face.

## License

This project is open-source. Feel free to use and modify as needed.

---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
