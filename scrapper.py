import requests
from trafilatura import fetch_url, extract
import time

def extract_course_details(url):
    response = fetch_url(url)
    if response:
        extracted = extract(
            response,
            favor_precision=False,
            include_comments=True,
            include_tables=True,
            include_formatting=True
        )
        return extracted if extracted else "⚠️ Trafi returned empty content"
    else:
        return "❌ Failed to retrieve page content"

# Example usage
# course_urls = [
#     "https://commercialtechedu.in/bluejava.html",
#     # "https://commercialtechedu.in/ccc.html",
# ]

# for course in course_urls:
#     print(f"🕵️ Extracting details for {course}...")
#     details = extract_course_details(course)
#     print(details)
#     time.sleep(15) # You can customize what to print or store here



# import trafilatura
# import requests

# def extract_text_from_url(url):
#     downloaded = trafilatura.fetch_url(url)
#     if downloaded:
#         return trafilatura.extract(downloaded)
#     return ""
