from scrapers.static_scraper import scrape_static_jobs
from scrapers.dynamic_scraper import scrape_dynamic_jobs
from scrapers.api_scraper import scrape_api_jobs

from processing.cleaner import clean_job_data
from processing.validator import validate_jobs
from processing.deduplicator import deduplicate_jobs
from output.exporter import export_to_csv


def run_pipeline():
    print("Starting pipeline...")

    static_jobs = scrape_static_jobs("https://realpython.github.io/fake-jobs/")
    api_jobs = scrape_api_jobs("https://remotive.com/api/remote-jobs")

    # Optional: add dynamic later
    # dynamic_jobs = scrape_dynamic_jobs("some_url")

    all_jobs = static_jobs + api_jobs

    print(f"Total raw jobs: {len(all_jobs)}")

    cleaned = clean_job_data(all_jobs)
    valid, _ = validate_jobs(cleaned)
    unique = deduplicate_jobs(valid)

    print(f"Final jobs: {len(unique)}")

    export_to_csv(unique)


if __name__ == "__main__":
    run_pipeline()