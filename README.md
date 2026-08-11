# Job Market Analytics

## Overview

Job Market Analytics is a data analysis project that collects job listing data through web scraping and analyzes the job market using Python, MySQL, and Power BI.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- MySQL
- SQL
- Power BI

## Project Workflow

Web Scraping → Data Cleaning → CSV → MySQL → SQL Analysis → Power BI Dashboard

## Features

- Scraped 100 job listings from a job listing website.
- Extracted job title, company, location, and job URL.
- Stored the scraped data in a CSV file.
- Loaded the data into a MySQL database using Python.
- Used SQL queries to analyze job listings by:
  - Location
  - Company
  - Job title
  - Python-related jobs
  - Data-related jobs
  - Developer-related jobs
- Created a Power BI dashboard to visualize job market insights.

## Data Analysis

The project analyzes:

- Total number of job listings
- Number of Python jobs
- Number of Data jobs
- Number of Developer jobs
- Jobs by location
- Jobs by job title
- Top companies by job listings

## Project Structure

```text
Job_Market_Analytics/
│
├── job_scraper.py
├── mysql_insert.py
├── jobs.csv
└── README.md