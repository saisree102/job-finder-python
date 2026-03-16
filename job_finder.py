import requests
import csv

print("========== REAL TIME JOB FINDER ==========\n")

# Ask user for keyword
keyword = input("Enter job keyword (example: python, developer, data): ").lower()

# API URL
url = "https://remotive.com/api/remote-jobs"

response = requests.get(url)
data = response.json()

jobs = data["jobs"]

job_list = []

print("\n========== ALL AVAILABLE JOBS ==========\n")

# Show first 30 jobs
for i, job in enumerate(jobs[:30], start=1):

    title = job["title"]
    company = job["company_name"]
    location = job["candidate_required_location"]
    link = job["url"]

    job_list.append((title, company, location, link))

    print(f"{i}. {title}")
    print("   Company:", company)
    print("   Location:", location)
    print("   Apply:", link)
    print()

print("\nTotal jobs collected:", len(job_list))

# Filter jobs
filtered = []

print("\n========== FILTERED JOBS ==========\n")

for title, company, location, link in job_list:

    if keyword in title.lower():

        print(title)
        print("Company:", company)
        print("Location:", location)
        print("Apply:", link)
        print()

        filtered.append((title, company, location, link))

# If no jobs matched
if len(filtered) == 0:
    print("No matching jobs found. Saving all jobs instead.")
    filtered = job_list

# Save CSV
with open("real_jobs.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow(["Job Title", "Company", "Location", "Apply Link"])
    writer.writerows(filtered)

print("\nCSV file saved successfully as real_jobs.csv")
