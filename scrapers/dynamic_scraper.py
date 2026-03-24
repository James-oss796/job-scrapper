from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def scrape_dynamic_jobs(url):
    options = Options()
    options.add_argument("--headless")  # run without opening browser

    driver = webdriver.Chrome(options=options)
    driver.get(url)

    time.sleep(5)  # wait for JS to load

    jobs = []

    job_cards = driver.find_elements(By.CLASS_NAME, "card-content")

    for job in job_cards:
        try:
            title = job.find_element(By.CLASS_NAME, "title").text
            company = job.find_element(By.CLASS_NAME, "company").text
            location = job.find_element(By.CLASS_NAME, "location").text

            jobs.append({
                "title": title,
                "company": company,
                "location": location
            })
        except:
            continue

    driver.quit()
    return jobs