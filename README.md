# 🛡️ Phishing Email Detector (Python GUI Project)

A simple cybersecurity tool built using Python and Tkinter that detects suspicious or phishing messages based on predefined security rules.

---

## 🚀 Project Overview

This project analyzes text messages or emails and determines whether they are:
- Safe ✅
- Suspicious ⚠️
- High Risk (Phishing) 🚨

It highlights red flags such as:
- Suspicious keywords
- Malicious links
- Pressure / urgency language

---

## 🧠 Features

✔ Graphical User Interface (GUI) using Tkinter  
✔ Detects phishing-related keywords  
✔ Detects suspicious URLs (http / www)  
✔ Identifies social engineering tactics  
✔ Calculates Risk Percentage (%)  
✔ Loads text files (.txt / emails)  
✔ Clears input easily  
✔ Saves analysis results to CSV file  
✔ Supports custom icon for branding  

---

## 🛠️ Tech Stack

- Python 3
- Tkinter (GUI)
- Regular Expressions (re module)
- CSV handling
- File handling (open/save)

---

## 📷 How It Works

1. User enters or loads a message/email
2. The system scans for:
   - Suspicious words
   - Links
   - Threat language
3. A risk score is calculated
4. Final result is displayed:
   - Safe / Medium / High Risk
5. Data can be saved in a CSV file

---

## 📁 Project Structure