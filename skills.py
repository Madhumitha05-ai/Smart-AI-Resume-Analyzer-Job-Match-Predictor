SKILLS = ['python','java','sql','machine learning','ai','deep learning',
          'opencv','nlp','data analysis']

def extract_skills(text):
    text = text.lower()
    return [skill for skill in SKILLS if skill in text]
