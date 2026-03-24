# 🧠 Multi-Source Job Scraping & Data Processing System

## 📌 Overview

This project is a Python-based data extraction and processing system designed to scrape job listings from multiple sources, including:

- Static websites (HTML parsing with BeautifulSoup)
- Dynamic websites (Selenium-based scraping)
- Public APIs (structured JSON endpoints)

The system consolidates, cleans, validates, deduplicates, and exports structured job data into usable formats such as CSV and JSON.

---

## 🚀 Features

- Multi-source data extraction (Static, Dynamic, API)
- Handles structured and semi-structured data
- Data cleaning and normalization pipeline
- Deduplication of job listings
- Validation of required fields
- Export to CSV and JSON formats
- Modular and scalable architecture

---

## 🏗️ System Architecture

Scrapers (Static / Dynamic / API)
↓
Data Processing Layer
(Cleaning → Validation → Deduplication)
↓
Output Layer
(CSV / JSON Export)

---

## 📂 Project Structure

job_scraper/
│── scrapers/
│ ├── static_scraper.py
│ ├── dynamic_scraper.py
│ └── api_scraper.py
│
│── processing/
│ ├── cleaner.py
│ ├── validator.py
│ └── deduplicator.py
│
│── output/
│ └── exporter.py
│
│── main.py
│── requirements.txt

---

## ⚙️ Technologies Used

- Python
- BeautifulSoup (HTML parsing)
- Selenium (dynamic content scraping)
- Requests (API calls)
- Pandas (data handling)

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/James-oss796/job-scrapper.git
cd job-scraper
pip install -r requirements.txt

python main.py
```

## Outputs

jobs.csv
jobs.json
