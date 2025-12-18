# AI Resume Analyzer & Job Match Predictor

This project is an AI-powered application that analyzes resumes and compares them with job descriptions to calculate a match score.

The system uses Natural Language Processing (TF-IDF) and Machine Learning techniques to measure similarity between resume content and job requirements.

## Features
- Upload resume in PDF format
- Paste job description
- Generate job match percentage
- Simple and user-friendly web interface

## Tech Stack
- Python
- Streamlit
- NLP (TF-IDF)
- Machine Learning
- PyPDF2
- Scikit-learn

## Use Case
This project can be useful for students, job seekers, and recruiters to quickly evaluate resume relevance for specific roles.

## How to Run
1. Install dependencies  
   `pip install streamlit scikit-learn PyPDF2`

2. Run the app  
   `streamlit run app.py`

3. Open browser at  
   `http://localhost:8501`

## Future Enhancements
- Skill extraction
- ATS score analysis
- Interview question recommendations
