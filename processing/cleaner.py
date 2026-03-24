import re

def clean_text(text):
    if not text:
        return None
    return re.sub(r"\s+", " ", text).strip()


def clean_job_data(jobs):
    cleaned = []

    for job in jobs:
        cleaned.append({
            "title": clean_text(job.get("title")),
            "company": clean_text(job.get("company")),
            "location": clean_text(job.get("location")),
        })

    return cleaned