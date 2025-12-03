# 📘 Password Strength Checker  
A simple yet effective Python-based tool to evaluate the strength of a password using character-type checks, length validation, weak-pattern detection, and repetition analysis.  
It also includes a **Streamlit web app** for an interactive UI experience.

---

## 🔐 Features
- ✔ Minimum length validation  
- ✔ Checks for Uppercase, Lowercase, Numbers, and Symbols  
- ✔ Detects common weak patterns (e.g., `12345`, `password`, `qwerty`)  
- ✔ Detects repeated characters (`aaaa`, `1111`, etc.)  
- ✔ Generates an overall **Strength Score** + **Weak, Moderate, Strong** label  
- ✔ Provides improvement **suggestions**  
- ✔ Includes a Streamlit UI for easy testing  

---

## 📁 Project Structure
password-strength-checker/
│── password.py # Core backend password evaluation logic
│── app.py # Streamlit UI application
│── README.md # Project documentation
│── requirements.txt # Project dependencies

---
## 🖥️ Running the Project
🔧 Option 1: Run the CLI Tool
      
      python password.py

You will be prompted to enter a password, and the script will display:

. Score

. Strength label

. Detailed breakdown

. Warnings (patterns, repetition)

🌐 Option 2: Run the Streamlit Web App
     
     streamlit run app.py

.

## 📊 Example Output (CLI)

Score: 5
Strength: Strong
Details:
 - Length: 14 (OK: True)
 - Uppercase: True
 - Lowercase: True
 - Digit: True
 - Symbol: True
 - Repeated characters: False
 - Common patterns found: None

## 🧠 How It Works (Logic Summary)

Check	Points
Minimum length met	+1
Uppercase exists	+1
Lowercase exists	+1
Digit exists	+1
Symbol exists	+1
Repetition detected	−1
Common weak pattern detected	−2 each

Final score → Strength label:

0–1 → Weak

2–3 → Moderate

4+ → Strong

## 📌 Important Notes

This project is for learning/demo purposes only, not production password security.

Real applications should use:

Strong server-side hashing (bcrypt / argon2)

MFA

Rate limiting

Breached password detection

Server-side validation
