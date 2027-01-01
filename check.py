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
results = []

if not args.json:
    print("\nWebsite Status!\n")
    print(f"{'WEBSITE':<45} {'STATUS':<10} {'CODE':<8} {'TIME'}")
    print("-" * 85)

if args.json:
    print("[", flush=True)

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

        result = {
            "website":website,
            "status":status,
            "status_code":response.status_code,
            "response_time_in_ms":round(response_time, 2)}

    except requests.exceptions.RequestException as error:
        end_time = time.perf_counter()
        response_time = (end_time - start_time) * 1000
        if_any_down -  True

        results = {
            "website":website,
            "status":"DOWN",
            "status_code":None,
            "response_time_in_ms":round(response_time,2),
            "error":str(error)}
results.append(result)

if args.json:
    if website != websites[0]:
        print(",", flush=True)

    print(json.dumps(result, indent=4), flush=True)

else:
    print(
        f"{result['website']:<45} "
        f"{result['status']:<10} "
        f"{str(result['status_code']):<8} "
        f"{result['response_time_in_ms']:.2f} ms",
        flush=True
    )

if args.json:
    print("[", flush = True)
else:
    print("\nWebbsite Status!\n")
    print(f"{'WEBSITE':<45} {'STATUS':<10} {'CODE':<8} {'TIME'}")
    print("-" * 85)import requests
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
results = []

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

        results.append({
            "website":website,
            "status":status,
            "status_code":response.status_code,
            "response_time_in_ms":round(response_time, 2)})

    except requests.exceptions.RequestException as error:
        end_time = time.perf_counter()
        response_time = (end_time - start_time) * 1000
        if_any_down -  True

        results.append({
            "website":website,
            "status":"DOWN",
            "status_code":None,
            "response_time_in_ms":round(response_time,2),
            "error":str(error)})

if args.json:
    print(json.dumps(results, indent=4))
else:
    print("\nWebbsite Status!\n")
    print(f"{'WEBSITE':<45} {'STATUS':<10} {'CODE':<8} {'TIME'}")
    print("-" * 85)
    for result in results:
          print(
              f"{result['website']:<45} "
              f"{result['status']:<10} "
              f"{str(result['status_code']):<8} "
              f"{result['response_time_in_ms']:.2f} ms"
              )

if if_any_down:
    sys.exit(1)
else:
    sys.exit(0))
