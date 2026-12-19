# SecurePass – Password Security Analyzer

A beginner-friendly TYBSc Computer Science cybersecurity project built with Python Flask, HTML and CSS.

## Features
- Checks for length and character variety.
- Flags a small set of common weak passwords and predictable patterns.
- Shows a simple Weak / Moderate / Strong assessment.
- Provides password improvement suggestions.
- Responsive dashboard interface.
- No password database: submitted values are analyzed in memory and are not saved or printed by this app.

## Important privacy note
Use only made-up sample passwords for demonstrations. Never enter a real account password. This educational project does not check real-world breach databases and cannot guarantee password security.

## Requirements
- Python 3.9 or newer
- Internet is not required after Flask is installed.

## Run on Windows
1. Extract `SecurePass_Project.zip`.
2. Open Command Prompt in the extracted `SecurePass_Project` folder.
3. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   ```
4. Activate it:
   ```bash
   venv\\Scripts\\activate
   ```
5. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```
6. Start the project:
   ```bash
   python app.py
   ```
7. Open `http://127.0.0.1:5000` in your browser.

Press `Ctrl+C` in Command Prompt to stop the server.

## Project structure
```text
SecurePass_Project/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## How it works
1. The user enters a made-up sample password.
2. Flask sends it to the local analyzer function.
3. Python checks five basic criteria and a few predictable patterns.
4. The result page displays the assessment and suggestions.
5. The app does not write submitted passwords to a file or database.

## Limitations
This is a basic educational demonstration, not a professional password-auditing product. Its score is a simple teaching aid and should not be treated as a definitive security measurement.
