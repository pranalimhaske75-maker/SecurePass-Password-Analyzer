from flask import Flask, render_template, request
import re

app = Flask(__name__)

COMMON_PASSWORDS = {
    "password", "password123", "123456", "123456789", "qwerty",
    "admin", "letmein", "welcome", "iloveyou", "abc123"
}

def analyze_password(password):
    """Analyze a password locally. Never store or log the submitted value."""
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Lowercase letter": bool(re.search(r"[a-z]", password)),
        "Uppercase letter": bool(re.search(r"[A-Z]", password)),
        "Number": bool(re.search(r"\d", password)),
        "Special character": bool(re.search(r"[^A-Za-z0-9]", password)),
    }

    score = sum(checks.values())
    lower = password.lower()
    warnings = []

    if not password:
        return {
            "score": 0, "level": "Not entered", "checks": checks,
            "warnings": ["Enter a sample password to analyze it."],
            "suggestions": ["Use a long, unique passphrase."]
        }

    if lower in COMMON_PASSWORDS:
        score = min(score, 1)
        warnings.append("This resembles a commonly used weak password.")
    if len(password) < 8:
        warnings.append("This password is very short.")
    elif len(password) < 12:
        warnings.append("Consider using at least 12 characters.")
    if re.search(r"(.)\1{2,}", password):
        warnings.append("It contains repeated characters.")
    if re.search(r"1234|2345|3456|abcd|qwerty", lower):
        warnings.append("It contains a predictable sequence.")

    if score <= 2:
        level = "Weak"
    elif score <= 4:
        level = "Moderate"
    else:
        level = "Strong"

    suggestions = []
    if not checks["At least 12 characters"]:
        suggestions.append("Make it longer; a memorable passphrase can help.")
    if not checks["Lowercase letter"]:
        suggestions.append("Include lowercase letters.")
    if not checks["Uppercase letter"]:
        suggestions.append("Include uppercase letters.")
    if not checks["Number"]:
        suggestions.append("Include at least one number.")
    if not checks["Special character"]:
        suggestions.append("Consider including a special character.")
    if not suggestions:
        suggestions.append("Good variety. Keep it unique and do not reuse it.")
    if not warnings:
        warnings.append("No obvious weak patterns were detected by these basic checks.")

    return {
        "score": score, "level": level, "checks": checks,
        "warnings": warnings, "suggestions": suggestions
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        password = request.form.get("password", "")
        result = analyze_password(password)
        # Do not print, save, or retain the password.
        password = None
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5000)
