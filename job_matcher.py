from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_score(resume, job):
    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform([resume, job])
    return cosine_similarity(vectors)[0][1] * 100
