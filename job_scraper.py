import requests
from bs4 import BeautifulSoup
import pandas as pd
url = "https://realpython.github.io/fake-jobs/"

response = requests.get(url)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="card-content")

data = []

for job in jobs:

    title = job.find("h2", class_="title").text.strip()

    company = job.find("h3", class_="company").text.strip()

    location = job.find("p", class_="location").text.strip()

    link = job.find("a")["href"]

    data.append({
        "Job Title": title,
        "Company": company,
        "Location": location,
        "Job URL": link
    })
df = pd.DataFrame(data)
print(df)
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
df.to_csv("jobs.csv", index=False)
print("Data saved successfully!")