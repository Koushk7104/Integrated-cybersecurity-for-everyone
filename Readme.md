Integrated Cybersecurity for Everyone: An Educational Toolkit
A hands-on, educational toolkit designed to teach the fundamentals of phishing attacks and defensive URL analysis. This project provides simple, command-line tools to demonstrate how phishing works in a safe, controlled environment.
🌟 Project Purpose
The goal of this project is to bridge the gap between complex cybersecurity concepts and the everyday user. By providing interactive tools, it aims to foster a security-first mindset and empower individuals to better protect themselves online. It focuses on "learning by doing" rather than passive instruction.
✨ Features
This toolkit is composed of two main components:
URL Analyzer (url_analyzer.py): A defensive command-line tool that inspects a given URL for common phishing red flags.
Checks for IP addresses in the hostname.
Scans for suspicious keywords (e.g., "login," "secure," "account").
Performs a WHOIS lookup to check the domain's age.
Provides a simple, easy-to-understand verdict.
Educational Phishing Demo Server (demo_server.py): A simple Python web server that simulates a phishing attack to demonstrate how credentials can be stolen.
Hosts a fake login page on localhost.
Captures any username and password entered into the form.
Prints the captured credentials directly to the terminal.
Important: This tool is for educational demonstration only and operates strictly on your local machine.
🛠️ Tech Stack & Environment
Language: Python 3
Key Libraries: whois, http.server, urllib
Environment: Developed and tested on Kali Linux
🚀 Getting Started
Follow these instructions to set up and run the toolkit on your local machine.
Prerequisites
Python 3.9 or higher
pip (Python package installer)
A Linux-based operating system (Kali Linux recommended)
Installation & Setup
Clone the repository:

cd phishing-toolkit


Create and activate a Python virtual environment:
This is the recommended way to manage dependencies and avoid conflicts with system-wide packages.
python3 -m venv venv
source venv/bin/activate

You will see (venv) at the beginning of your terminal prompt.
Install the required dependency:
pip install python-whois


🏃‍♀️ How to Use the Toolkit
Make sure your virtual environment is activated before running the scripts.
1. Using the URL Analyzer
The URL Analyzer is your defensive tool for checking suspicious links before you click on them.
Run the script from your terminal:
python3 url_analyzer.py


Enter a URL at the prompt:
When prompted with URL>, paste the link you want to analyze and press Enter.
Example Output:
URL> [http://1.2.3.4/login/secure-update/](http://1.2.3.4/login/secure-update/)
--- Analysis Report ---
[!] Reason: URL uses an IP address instead of a domain name. This is highly suspicious.
[!] Reason: URL contains the keyword 'login', often used in phishing links.
[!] Reason: URL contains the keyword 'secure', often used in phishing links.
---
[!] VERDICT: This URL is HIGHLY SUSPICIOUS based on the analysis.
-------------------------


2. Running the Phishing Demo Server
This tool demonstrates how a fake website can capture your login information.
Run the server script from your terminal:
python3 demo_server.py

The terminal will indicate that the server is running. It will appear to be "stuck," which is normal as it's actively listening for connections.
Open your web browser:
Navigate to the address http://localhost:8080. You will see a generic "ACME Corp" login page.
Enter any information:
Type a fake username (e.g., testuser) and a fake password (e.g., P@ssword123!) and click "Sign In".
Observe the terminal:
Go back to the terminal where you are running the server. You will see the credentials you just entered have been printed to the screen.
Stop the server:
To shut down the server, go back to its terminal and press Ctrl+C.
⚠️ Disclaimer
This toolkit is intended for educational and ethical purposes ONLY. The information and tools provided are meant to help individuals understand and defend against phishing attacks. Do not use any part of this project for malicious activities. The author is not responsible for any misuse of this toolkit.
