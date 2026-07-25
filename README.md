# AI Resume Builder using Google Gemini

A modern, responsive, ATS-friendly AI Resume Builder that allows users to enter their professional details, sends the information to the Google Gemini API, and generates a professional resume that can be previewed, edited, and downloaded as a PDF.

## Features
- **Modern UI**: Built with Bootstrap 5, featuring a premium design with gradient backgrounds and smooth animations.
- **AI-Powered**: Uses Google Gemini API to generate professional ATS-friendly bullet points, summaries, and career objectives based on user input.
- **Editable Preview**: The generated resume is displayed in an editable view, allowing users to make manual tweaks before downloading.
- **PDF Export**: One-click download of the generated resume to a PDF document.

## Project Structure
```
AI-Resume-Builder/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── templates/
│     └── index.html
├── static/
│     ├── style.css
│     └── script.js
└── generated_resumes/
```

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file in the root directory (you can copy `.env.example`):
```bash
GEMINI_API_KEY=YOUR_API_KEY
```
*Note: You can obtain a Gemini API Key from Google AI Studio.*

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## Technologies Used
- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **AI Engine**: Google Gemini API
- **PDF Export**: html2pdf.js

## License
MIT
