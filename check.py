import requests
import time
import sys

with open("sites.txt", "r") as file:
    websites = file.readlines()

websites = [site.strip() for site in websites]
websites = [site for site in websites if site]

for website in websites:
    print("To check: ", website)
    response = requests.get(website, timeout=5)
    print(response.status_code)
