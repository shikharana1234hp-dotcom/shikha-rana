from pathlib import Path
import zipfile, textwrap
from docx import Document

root = Path("/mnt/data/Fake_Website_Detector_Project")
root.mkdir(parents=True, exist_ok=True)

main_code = r'''"""
Fake Website Detector - Beginner Python Project
This is an educational, rule-based URL checker. It is NOT a guarantee that
a website is safe or fake. Do not enter passwords or personal information
on a website just because this tool gives it a low-risk result.
"""

import tkinter as tk
from tkinter import messagebox
from urllib.parse import urlparse
import re

SUSPICIOUS_WORDS = [
    "login", "verify", "account", "update", "secure",
    "banking", "password", "free", "gift", "prize"
]

SHORTENED_DOMAINS = [
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd"
]

def check_website(url):
    """Check a URL for a few common warning signs and return a score and reasons."""
    url = url.strip()

    if not url:
        return None, ["Please enter a website address."]

    # Add https:// only to help the URL parser understand a plain domain.
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.netloc.lower().split("@")[-1].split(":")[0]
    full_text = url.lower()

    if not domain or "." not in domain:
        return None, ["This does not look like a valid website address."]

    score = 0
    reasons = []

    if parsed.scheme != "https":
        score += 2
        reasons.append("The address does not use HTTPS.")

    if "@" in parsed.netloc:
        score += 3
        reasons.append("The address contains an '@' symbol before the domain.")

    if len(url) > 75:
        score += 1
        reasons.append("The website address is unusually long.")

    if domain.count("-") >= 2:
        score += 1
        reasons.append("The domain contains several hyphens.")

    if re.search(r"\d+\.\d+\.\d+\.\d+", domain):
        score += 3
        reasons.append("The address uses an IP address instead of a normal domain name.")

    if domain in SHORTENED_DOMAINS:
        score += 2
        reasons.append("This is a URL-shortening service, so the final destination is hidden.")

    found_words = [word for word in SUSPICIOUS_WORDS if word in full_text]
    if found_words:
        score += min(2, len(found_words))
        reasons.append("It contains words sometimes used in misleading links: "
                       + ", ".join(found_words[:5]) + ".")

    if score >= 5:
        result = "HIGHER RISK — be very careful"
    elif score >= 2:
        result = "POSSIBLY SUSPICIOUS — check carefully"
    else:
        result = "FEWER WARNING SIGNS FOUND"

    if not reasons:
        reasons.append("The simple checks did not find the warning signs listed in this project.")

    return result, reasons


def analyse():
    result, reasons = check_website(url_entry.get())

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)

    if result is None:
        output_box.insert(tk.END, reasons[0])
    else:
        output_box.insert(tk.END, result + "\n\n")
        output_box.insert(tk.END, "Reasons:\n")
        for reason in reasons:
            output_box.insert(tk.END, "• " + reason + "\n")
        output_box.insert(
            tk.END,
            "\nImportant: This is a basic educational checker, not a real-time "
            "security scanner. A low-risk result does NOT prove that a website is safe."
        )

    output_box.config(state="disabled")


def clear():
    url_entry.delete(0, tk.END)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")


# ---------------- GUI ----------------
window = tk.Tk()
window.title("Fake Website Detector")
window.geometry("720x560")
window.configure(bg="#17152B")
window.resizable(False, False)

title = tk.Label(
    window, text="FAKE WEBSITE DETECTOR",
    font=("Arial", 22, "bold"), bg="#17152B", fg="#FFFFFF"
)
title.pack(pady=(25, 8))

subtitle = tk.Label(
    window, text="Enter a website address to check for common warning signs",
    font=("Arial", 11), bg="#17152B", fg="#C9C5E8"
)
subtitle.pack(pady=(0, 20))

url_entry = tk.Entry(
    window, font=("Arial", 13), width=55,
    bg="#FFFFFF", fg="#222222", relief="flat"
)
url_entry.pack(ipady=10, padx=30)

button_frame = tk.Frame(window, bg="#17152B")
button_frame.pack(pady=18)

check_button = tk.Button(
    button_frame, text="CHECK WEBSITE", command=analyse,
    font=("Arial", 11, "bold"), bg="#8B5CF6", fg="white",
    activebackground="#7444D8", relief="flat", padx=22, pady=10
)
check_button.grid(row=0, column=0, padx=8)

clear_button = tk.Button(
    button_frame, text="CLEAR", command=clear,
    font=("Arial", 11, "bold"), bg="#393653", fg="white",
    activebackground="#514B70", relief="flat", padx=22, pady=10
)
clear_button.grid(row=0, column=1, padx=8)

result_title = tk.Label(
    window, text="ANALYSIS RESULT",
    font=("Arial", 12, "bold"), bg="#17152B", fg="#D9D2FF"
)
result_title.pack(anchor="w", padx=45, pady=(8, 8))

output_box = tk.Text(
    window, height=13, width=75, wrap="word",
    font=("Arial", 11), bg="#25223F", fg="#FFFFFF",
    insertbackground="white", relief="flat", padx=14, pady=12
)
output_box.pack(padx=35)
output_box.config(state="disabled")

footer = tk.Label(
    window,
    text="Learning project • Uses simple URL rules • Not a substitute for security software",
    font=("Arial", 9), bg="#17152B", fg="#A9A4C8"
)
footer.pack(pady=18)

window.mainloop()
'''

(root / "fake_website_detector.py").write_text(main_code, encoding="utf-8")

readme = """FAKE WEBSITE DETECTOR
=====================

ABOUT
This is a beginner-friendly Python project with a simple graphical interface.
It checks a website address for a few common warning signs, such as:
- No HTTPS
- Very long website address
- Several hyphens in the domain
- IP address used instead of a domain name
- Known URL-shortening services
- Words sometimes used in misleading links

IMPORTANT
This is a basic rule-based educational project. It does NOT use a trained AI
model, does not check a live website's reputation, and cannot prove that a
website is safe or fake. A low-risk result only means that these simple rules
did not find many warning signs. Never enter passwords, banking details, or
personal information on a site you do not trust.

REQUIREMENTS
- Python 3
- Tkinter (usually included with standard Python installations)
- No pip packages required

HOW TO RUN IN VS CODE
1. Extract this ZIP file.
2. Open the extracted folder in VS Code.
3. Open fake_website_detector.py.
4. Run it, or open the VS Code terminal and type:
   python fake_website_detector.py

HOW IT WORKS
1. The user enters a website address.
2. Python reads the URL using urllib.parse.
3. The program checks the address against simple warning-sign rules.
4. Each warning sign adds points to a risk score.
5. The app displays a result and the reasons it found.

TRY THESE EXAMPLES
- https://www.wikipedia.org
- http://secure-login-example.test
- http://192.168.1.1/login

These are demonstration examples only; the result is not a statement about
the real-world safety of any website.
"""
(root / "README.txt").write_text(readme, encoding="utf-8")

doc = Document()
doc.add_heading("Fake Website Detector", 0)
doc.add_paragraph("Python Project Report", style="Subtitle")

sections = [
    ("1. Introduction",
     "Fake Website Detector is a beginner-level Python application. It checks a website address for common warning signs that may appear in misleading or suspicious links. The project has a simple graphical user interface made with Tkinter."),
    ("2. Objectives",
     "The objective is to understand how Python can read website addresses, apply conditions, calculate a simple score, and display results through a GUI."),
    ("3. Technologies Used",
     "Programming language: Python 3\nGUI library: Tkinter\nOther modules: urllib.parse and re\nExternal packages: None"),
    ("4. Main Features",
     "• Accepts a website address from the user.\n• Checks for HTTPS, long URLs, unusual domain patterns, IP addresses, URL shorteners, and selected suspicious words.\n• Calculates a simple warning score.\n• Displays the result with reasons.\n• Includes Check and Clear buttons."),
    ("5. Working of the Project",
     "First, the user enters a website address. The program prepares the address for parsing and separates its domain. It then checks the address using a set of simple rules. Each warning sign adds points to a score. Finally, the program displays one of three messages: higher risk, possibly suspicious, or fewer warning signs found."),
    ("6. Python Concepts Used",
     "The project uses variables, strings, lists, functions, if-elif-else statements, loops, regular expressions, URL parsing, and Tkinter widgets such as labels, entry boxes, buttons, and text boxes."),
    ("7. How to Run",
     "Install Python 3 and open fake_website_detector.py in Visual Studio Code. Run the file using the Run button or type this command in the terminal:\n\npython fake_website_detector.py"),
    ("8. Limitations",
     "This is a rule-based learning project, not a trained AI model or a professional security scanner. It does not contact a threat-intelligence service or verify a website's reputation. A website with few warning signs may still be harmful, and a legitimate website may sometimes trigger a warning."),
    ("9. Future Improvements",
     "The project could be improved by connecting to a trusted website-reputation API, adding more detection rules, keeping a scan history, and training a machine-learning model on a properly labelled dataset."),
    ("10. Conclusion",
     "This project demonstrates how Python can be used to build a simple website-warning tool. It helps students practise conditions, functions, string handling, URL parsing, and GUI development.")
]
for heading, body in sections:
    doc.add_heading(heading, level=1)
    doc.add_paragraph(body)

doc.add_heading("Sample Output", level=1)
doc.add_paragraph("The application shows a result heading followed by warning reasons. The exact result depends on the website address entered.")
doc.save(root / "Project_Report.docx")

zip_path = Path("/mnt/data/Fake_Website_Detector_Project.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for file in root.rglob("*"):
        if file.is_file():
            z.write(file, file.relative_to(root.parent))

print(f"Created: {zip_path}")
print(f"Included: {', '.join(p.name for p in root.iterdir())}")
