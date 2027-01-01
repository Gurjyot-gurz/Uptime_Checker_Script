import requests
import time
import sys

import argparse
import json

parser = argparse.ArgumentParser(
        description = "Checking the status of Websites")

parser.add_argument(
        "--json",
        action="store_true",
        help="Displaying output in JSON Format")
args = parser.parse_args()



with open("sites.txt", "r") as file:
    websites = file.readlines()

websites = [site.strip() for site in websites]
websites = [site for site in websites if site]

if_any_down = False

print("\nWebsite Status!\n")

print(f"{'WeBSITE':<45} {'STATUS':<10} {'CODE':<8} {'TIME'}")

print("-" * 85)

for website in websites:
    try:
        start_time = time.perf_counter()
        response = requests.get(website, timeout=5)
        end_time = time.perf_counter()
        response_time= (end_time - start_time) * 1000

        if response.status_code < 400:
            status = "UP"
        else:
            status= "DOWN"
        if status == "DOWN":
            if_any_down= True
        print(f"{website:<45} {status:<10} {response.status_code:<8} {response_time:.2f} ms")

    except requests.exceptions.RequestException as error:
        print(f"{website:<45} {'DOWN':<10} {'N/A':<8} Request FAiled")
        print("Error: ", error)

if if_any_down:
    sys.exit(1)
