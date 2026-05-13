# Veilith
Adaptive Deception & Human Attack Surface Framework

## Overview
Veilith is an offensive security research platform designed for phishing simulation, behavioral analysis, and adaptive social engineering assessment.

The framework dynamically clones authentication portals, analyzes user interaction behavior, and simulates advanced adversarial workflows for authorized security testing environments.

Built for: Red Teamers · Security Awareness Trainers · Penetration Testers

## Features
- Website cloning engine
- Behavioral interaction tracking
- Adaptive social engineering prompts
- OSINT integration
- Campaign dashboard
- Human risk analysis

##Tech Stack
- Backend — Python, FastAPI, SQLAlchemy, SQLite
- Cloning — BeautifulSoup, requests-html
- OSINT — python-whois, dnspython, crt.sh
- Auth — JWT (PyJWT)
- Frontend — Vanilla JS behavior tracker, HTML dashboard
- CLI — Typer

##Project Structure
Veilith/
├── analytics/           # Profiler, DB models
│   ├── models.py
│   ├── profiler.py
│
├── auth/                # JWT authorization system
│   └── consent.py
├── cli/                 # Command line interface
│   └── veilith.py
├── core/                # Website cloning engine
│   └── cloner.py
├── frontend/            # Tracker JS + analytics dashboard
│   ├── tracker.js
│   └── dashboard.html
├── osint/               # Passive recon module
│   └── recon.py
├── scripts/             # Token generator
│   └── gen_token.py
├── server/              # FastAPI app + fear engine
│   ├── app.py
│   └── fear_engine.py
├── requirements.txt
├── setup.py
└── README.md

##Installation Requirements

Python 3.11+
pip

##Step 1 — Clone the repository
git clone https://github.com/yourusername/Veilith.git
cd Veilith

##Step 2 — Install dependencies
pip install -r requirements.txt

##Step 3 — Install as editable package
pip install -e .

##Usage
Step 1 — Generate Authorization Token
Every campaign requires a signed authorization token. 

##Run:
python3 scripts/gen_token.py
You will be prompted to enter:
Operator name:        your name
Target domain:        domain you have permission to test
Authorized IPs:       IP addresses in scope 
Expiry days:          token validity period (default 30)
Token is saved to auth_token.txt.

You must have written authorization from the target organization before proceeding.


##Step 2 — Start the Server
uvicorn server.app:app --reload --port 8080
Server runs at http://127.0.0.1:8080

##Step 3 — Cloning Target Login Page
python3 cli/veilith.py <TARGET_URL> \
  --id <CAMPAIGN_ID> \
  --auth $(cat auth_token.txt) \
  --scope <AUTHORIZED_IP>

##Example:
python3 cli/veilith.py http://target.local/login \
  --id campaign_01 \
  --auth $(cat auth_token.txt) \
  --scope 192.168.1.10

##Step 4 — Serve the Cloned Page
Visit in browser:
http://127.0.0.1:8080/campaign/<CAMPAIGN_ID>
The page now:

Tracks all user behavior via tracker.js
Captures form submissions to the database
Fires adaptive fear triggers based on hesitation


##Step 5 — View Analytics Dashboard
http://127.0.0.1:8080/dashboard
Enter your Campaign ID and click Analyze to see:

Psychological vulnerability profile
Confidence score
Most effective attack vector
Captured submissions
Session behavior stats


##Step 6 — Run OSINT Recon (Optional)
On the dashboard, enter a target domain in the OSINT Recon section and click Recon.

WHOIS data
DNS records
Emails found
Subdomains
Tech stack
Recommended phishing pretext

##Testing in a Lab Environment
For safe local testing use intentionally vulnerable targets Like:
DVWA
OWASP Juice Shop

How the Authorization System Works
Every campaign token is a JWT tied to:

A specific operator name
A specific target domain
A list of authorized IP addresses
An expiry date

Token created for: company.com, scope: [192.168.1.10]

 Clone company.com       → allowed
 Track 192.168.1.10      → allowed

Fear Engine — Adaptive Triggers
Behavior SignalTrigger InjectedHesitation on password field (4s+)"Your session will expire in 30 seconds"Page refreshed 2+ times"Unusual activity detected on your account"Wrong password entered"Your password has expired"Idle for 20+ seconds"Security timeout in progress..."

##Legal
This tool is intended exclusively for 
Authorized penetration testing engagements
Corporate security awareness training programs
Academic research in controlled lab environments
CTF competitions

Always obtain written authorization before testing any system you do not own.
The author is not responsible for any misuse of this tool. Usage without authorization is illegal under the Computer Fraud and Abuse Act (CFAA), Computer Misuse Act, IT Act 2000, and equivalent laws worldwide.

##Author
Built by [0xSandesh]-Cybersecurity Researcher/Penetration Tester

Disclaimer

This tool was built for educational purposes and authorized security testing only.
The developers assume no liability and are not responsible for any misuse or damage
caused by this program.
