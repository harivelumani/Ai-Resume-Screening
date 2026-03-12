from fastapi import FastAPI, Form
import os

from app.resume_parser import extract_resume_text
from app.ranking_engine import rank_candidates

app = FastAPI()


@app.post("/rank-resumes/")
async def rank_resumes(job_description: str = Form(...)):

    resume_folder = "Data"

    resumes = {}

    for file in os.listdir(resume_folder):

        if file.endswith(".pdf"):

            path = os.path.join(resume_folder, file)

            text = extract_resume_text(path)

            resumes[file] = text

    ranked_candidates = rank_candidates(resumes, job_description)

    return {
        "job_description": job_description,
        "top_candidates": ranked_candidates[:5]
    }