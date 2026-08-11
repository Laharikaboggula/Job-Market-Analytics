import pandas as pd
import mysql.connector
# Read the CSV file
df = pd.read_csv("jobs.csv")

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="job_market"
)

cursor = connection.cursor()

# Insert each job into MySQL
for index, row in df.iterrows():

    sql = """
    INSERT INTO jobs (job_title, company, location, job_url)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        row["Job Title"],
        row["Company"],
        row["Location"],
        row["Job URL"]
    )

    cursor.execute(sql, values)

connection.commit()

print("Jobs inserted successfully!")
cursor.close()
connection.close()