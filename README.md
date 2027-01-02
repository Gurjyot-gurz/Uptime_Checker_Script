# Uptime Checker Script & Git Project

A simple python-based website status checker that monitors the multiple websites and reports whether they are UP or DOWN.

THe check.py script reads the website URLs from the sites.txt file, sends HTTP Requests using the Python's Requests library and measures the reponse time of each website.

Also, It supports both normal output (Table Form) and the output through command line argument --json (IN JSON Form).

## Internship

This project was built during the remote [DevOps internship](https://www.skill-me-intern.in/internships/devops?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe DevOps internship](https://img.shields.io/static/v1?label=SkillMe&message=DevOps%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5498)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5498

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

## 🎥 Project Demo
Watch the project demonstration to see the Website Status Checker in action.

[![Watch Demo](/images/web_check.webm)](https://github.com/user-attachments/assets/d77a1a8d-f298-40d5-86e7-5db530d0161c)

## 📸 Screenshots

1. Sites.txt File Content
![Displays the list of websites to be checked.](/images/sites_file.png)

2. Python File Script Logic
The below script is the complete logic used for the Web Status Checking.
![Python Scriting File Part 1](/images/check_file_1.png)
![Python Scripting File Part 2](/images/check_file_2.png)

3. Website Status Checker – Table Output

Displays website URLs, their UP/DOWN status, HTTP status codes, and response time.

![Displays the command python3 check.py output as table.](/images/cmd_1.png)

4. JSON Output

Displays website monitoring results in structured JSON format, including error details for unreachable websites.

![Displays the command python3 check.py --json output as JSON Format.](/images/cmd_2.png)

5. Exit Code Output if any servers are DOWN

Displays exit code, if the any status id DOWN. Python exits code as 1. If all the status are UP, exit code will be 0.
![Display the command python3 check.py; echo $? ](/images/cmd_3.png)

# 👨‍💻 Author
Gurjyot Singh

GitHub: https://github.com/Gurjyot-gurz

LinkedIn: www.linkedin.com/in/gurjyot-singh-gurz

⭐ If you find this project useful, feel free to explore and improve it!

