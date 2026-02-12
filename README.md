CyberQuest CLI – Cybersecurity Training & VAPT Practice Tool
🚀 Overview

CyberQuest CLI is a Python-based command line cybersecurity trainer designed to simulate real-world internship and consultancy tasks.

Instead of passive learning, users must answer questions or execute real commands correctly to unlock the next task.

This forces true understanding, not memorization.

Built for students preparing for:

Cybersecurity internships

SOC roles

VAPT / Pentesting

Red Team / Blue Team fundamentals

✨ Features

✔ One task at a time (focus learning)
✔ Practical command-based challenges
✔ Answer validation system
✔ Progress saved automatically
✔ 1000+ structured tasks
✔ Fully offline
✔ Lightweight CLI (no heavy setup)
✔ Built using Python only

📚 Learning Modules Covered
🌐 Networking

TCP/UDP, DNS, HTTP/HTTPS

Ports & protocols

ping, traceroute, netstat

Packet flow understanding

🐧 Linux Terminal

File management

Permissions

Logs

grep, cat, awk, head, tail

Terminal-only usage

📡 Wireshark

Packet capture

Filters

DNS/HTTP analysis

Credential discovery

TCP handshake tracking

🔎 Nmap

Host discovery

Port scanning

Service detection

OS detection

Output reporting

🌍 Web Security (OWASP Top 10)

SQL Injection

XSS

Auth issues

File upload flaws

Directory traversal

Real lab testing mindset

🛠 Security Tools

Burp Suite

Metasploit

Hydra

OpenVAS/Nessus

Recon tools

🐍 Python Automation

Log parsing

Port scanners

File automation

Regex extraction

Security scripting

📊 Reporting & SOC Basics

Incident analysis

Log investigation

Risk rating

Professional reports

Blue team concepts

🔴 VAPT Methodology

Recon

Scanning

Enumeration

Exploitation

Post-exploitation

Documentation

Cleanup

🧠 How It Works

Each task looks like:

{
"title": "Networking Foundations",
"questions": [
    ("text", "Default HTTPS port number?", "443"),
    ("cmd", "Command to test connectivity to 8.8.8.8", ["ping", "8.8.8.8"]),
]
}


Types:

text → exact answer

contains → keywords required

cmd → real command syntax

You must pass → next task unlocks.

⚙️ Installation
Requirements

Python 3.8+

Run
git clone https://github.com/yourusername/cyberquest-cli.git
cd cyberquest-cli
python trainer.py

🎯 Goal of This Project

This project was built to:

Practice daily cybersecurity skills

Replace passive course watching

Simulate real consultancy tasks

Build muscle memory for commands

Prepare for internships/jobs

Think of it as:

👉 "Gym for Cybersecurity Skills"

📸 Example Usage
Task 12/1000
Command to list open network connections:
> netstat
✅ Correct — next task unlocked

🛠 Tech Stack

Python

JSON

CLI

📈 Skills Demonstrated

This project shows:

Python development

Automation scripting

Cybersecurity fundamentals

Pentesting methodology

Structured learning design

Problem solving

⭐ If you like this project

Star the repo and share feedback!
