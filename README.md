# Uptime Checker Script & Git Project

A simple python-based website status checker that monitors the multiple websites and reports whether they are UP or DOWN.

THe check.py script reads the website URLs from the sites.txt file, sends HTTP Requests using the Python's Requests library and measures the reponse time of each website.

Also, It supports both normal output (Table Form) and the output through command line argument --json (IN JSON Form).

## Features
- Checks Multiple websites automatically.
- Reads website URLs from an external sites.txt file.
- Displays the status of website as UP or DOWN.
- Captures HTTP status codes also. Ex. (200, 404 etc). 
- Measures website response time in milliseconds.
- Handles fake or Unreachable URLs without crashing.
- Supports JSON Output using the --json command-line flag.

## Project Structure
Uptime_Checker_Script/
->check.py
->sites.txt
->reuirements.txt
->.gitignore
->README.md

## Installation Setup
1. Clone the Repository

```
git clone https://github.com/Gurjyot-gurz/Uptime_Checker_Script.git
```

2. Navigate to Project Directory

```
cd Uptime_Checker_Script
```

3. Create a Virtual Environment

```
python -m venv .venv
```
**Note:** On Linux and macOS, you may need to use **python3** instead

4. Activate the Virtual Environment

Choose the Command Line according to your System

**- Windows (Command Prompt / VS Code Terminal)** 
```
.venv\Scripts\activate.bat
```
**- Windows (Powershell)**
```
.venv\Scripts\Activate.ps1
```

**-macOS**
```
source .venv/bin/activate
```

**-Linux (Ubuntu and Other Distributions)**
```
source .venv/bin/activate
```

5. Install Dependencies

After activating the virtual environment, install the required python package:
```
pip install -r requirements.py
```

6. Run the Website Checker

```
python check.py
```
The script displays:
- Website URL
- Website status (UP/DOWN)
- HTTP status code
- Response time in milliseconds


To display the results in JSON Format:

```
python check.py --json
```

The JSON output includes website details, status, HTTP status code, and response time. Failed requests also include error information.

**Note:** If your system uses python3 instead of python, use python3 check.py and python3 check.py --json.

## Configuration

Add website  URLs you want to monitor inside the sites.txt file.

Example
https://www.google.com
https://www.python.org

You can add or remove URLs from this file without modifying the python script.

# 👨‍💻 Author
Gurjyot Singh

GitHub: https://github.com/Gurjyot-gurz

LinkedIn: www.linkedin.com/in/gurjyot-singh-gurz

⭐ If you find this project useful, feel free to explore and improve it!

