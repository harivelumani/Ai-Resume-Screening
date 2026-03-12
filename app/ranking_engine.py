from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')


def calculate_similarity(resume_text, job_description):

    embeddings = model.encode([resume_text, job_description])

    score = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return float(score)


def rank_candidates(resumes, job_description):

    results = []

    for resume_name, resume_text in resumes.items():

        score = calculate_similarity(resume_text, job_description)

        results.append({
            "resume": resume_name,
            "score": score
        })

    ranked = sorted(results, key=lambda x: x["score"], reverse=True)

    return ranked