import os
from groq import Groq
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure Groq API
API_KEY = os.getenv("GROQ_API_KEY")

if API_KEY:
    client = Groq(api_key=API_KEY)
else:
    print("WARNING: GROQ_API_KEY is not set in the environment.")


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/generate-resume', methods=['POST'])
def generate_resume():

    if not API_KEY:
        return jsonify({
            'error': 'Groq API key is not configured on the server.'
        }), 500

    try:
        data = request.json

        # Required fields validation
        required_fields = ['fullName', 'email', 'phone', 'targetRole']

        for field in required_fields:
            if not data.get(field):
                return jsonify({
                    'error': f'Field "{field}" is required.'
                }), 400


        # Resume generation prompt
        prompt = f"""
You are an expert ATS (Applicant Tracking System) resume writer.

Generate a professional ATS-friendly resume.

Candidate Details:

Full Name:
{data.get('fullName', '')}

Email:
{data.get('email', '')}

Phone:
{data.get('phone', '')}

LinkedIn:
{data.get('linkedin', '')}

Target Job Role:
{data.get('targetRole', '')}


Education:
{data.get('education', 'Not provided')}


Technical Skills:
{data.get('skills', 'Not provided')}


Work Experience:
{data.get('experience', 'Not provided')}


Projects:
{data.get('projects', 'Not provided')}


Certifications:
{data.get('certifications', 'Not provided')}


Instructions:

1. Improve grammar and wording.
2. Create a strong professional summary.
3. Organize sections properly.
4. Convert experience and projects into action-oriented bullet points.
5. Keep the resume concise (preferably one page).
6. Do not invent information.
7. Return ONLY clean HTML.
8. Do not use markdown code blocks.
9. Use HTML tags like h1, h2, h3, p, ul, li.
"""


        # Generate resume using Groq Llama
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )


        generated_html = response.choices[0].message.content.strip()


        # Remove markdown wrappers if AI adds them
        if generated_html.startswith("```html"):
            generated_html = generated_html[7:]

        if generated_html.endswith("```"):
            generated_html = generated_html[:-3]


        return jsonify({
            'html': generated_html.strip()
        })


    except Exception as e:
        print(f"Error generating resume: {e}")

        return jsonify({
            'error': 'Failed to generate resume. Please check server logs.'
        }), 500



if __name__ == '__main__':
    app.run(debug=True)