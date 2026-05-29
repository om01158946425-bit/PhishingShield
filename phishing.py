import tkinter as tk
from tkinter import filedialog
import re
import csv
import os

# كلمات مشبوهة
suspicious_words = [
    "urgent", "verify", "password", "account suspended",
    "click here", "winner", "prize", "act now"
]

# ===== تحليل الرسالة =====
def analyze_text(message):
    red_flags = []
    score = 0

    message_lower = message.lower()

    for word in suspicious_words:
        if word in message_lower:
            red_flags.append(f"⚠️ Suspicious word: {word}")
            score += 1

    if re.search(r"http|www", message_lower):
        red_flags.append("🔗 Suspicious link detected")
        score += 2

    if "your account" in message_lower or "will be closed" in message_lower:
        red_flags.append("🚨 Threat / Pressure language")
        score += 2

    # حساب Risk %
    risk_percent = min(score * 20, 100)

    if risk_percent >= 60:
        result = "🚨 HIGH RISK: Phishing Message"
        color = "red"
    elif risk_percent >= 40:
        result = "⚠️ MEDIUM RISK: Suspicious Message"
        color = "orange"
    else:
        result = "✅ LOW RISK: Probably Safe"
        color = "green"

    return red_flags, result, color, risk_percent


# ===== زرار التحليل =====
def analyze_message():
    message = text_box.get("1.0", tk.END)

    global last_result

    flags, result, color, risk = analyze_text(message)

    last_result = {
        "message": message.strip(),
        "result": result,
        "risk": risk
    }

    result_label.config(text=f"{result} ({risk}%)", fg=color)

    flags_text.delete("1.0", tk.END)
    for f in flags:
        flags_text.insert(tk.END, f + "\n")


# ===== Clear =====
def clear_all():
    text_box.delete("1.0", tk.END)
    flags_text.delete("1.0", tk.END)
    result_label.config(text="")


# ===== فتح ملف =====
def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    if file_path:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, content)


# ===== حفظ CSV =====
def save_csv():
    if not last_result:
        return

    file_exists = os.path.isfile("results.csv")

    with open("results.csv", "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)

        if not file_exists:
            writer.writerow(["Message", "Result", "Risk %"])

        writer.writerow([
            last_result["message"],
            last_result["result"],
            last_result["risk"]
        ])


# ===== GUI =====
root = tk.Tk()
root.title("Phishing Detector Pro")
root.geometry("650x600")

# Icon (حط ملف icon.ico جنب الكود)
try:
    root.iconbitmap("icon.ico")
except:
    pass

title = tk.Label(root, text="Phishing Email Detector Pro", font=("Arial", 18, "bold"))
title.pack(pady=10)

text_box = tk.Text(root, height=10, width=70)
text_box.pack(pady=10)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Analyze", bg="blue", fg="white", command=analyze_message).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Clear", bg="gray", fg="white", command=clear_all).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Open File", bg="green", fg="white", command=open_file).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Save CSV", bg="purple", fg="white", command=save_csv).grid(row=0, column=3, padx=5)

# Result
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=10)

# Red Flags
flags_text = tk.Text(root, height=10, width=70)
flags_text.pack(pady=10)

last_result = None

root.mainloop()