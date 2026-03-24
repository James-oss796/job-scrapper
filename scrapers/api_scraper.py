import requests

def scrape_api_jobs(url):
    response = requests.get(url)

    if response.status_code != 200:
        print("API request failed")
        return []

    data = response.json()

    jobs = []

    for job in data.get("jobs", []):
        jobs.append({
            "title": job.get("title"),
            "company": job.get("company_name"),
            "location": job.get("candidate_required_location"),
            "category": job.get("category"),
            "url": job.get("url")
        })

    return jobs