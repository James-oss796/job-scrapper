import requests
from bs4 import BeautifulSoup

def scrape_static_jobs(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    job_cards = soup.find_all("div", class_="card-content")

    for job in job_cards:
        title = job.find("h2", class_="title")
        company = job.find("h3", class_="company")
        location = job.find("p", class_="location")

        jobs.append({
            "title": title.text.strip() if title else None,
            "company": company.text.strip() if company else None,
            "location": location.text.strip() if location else None,
        })

    return jobs