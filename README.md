# Forensics Cyber-Security: The ZYRA / MEMEL Investigation

Lab assignments for the **Forensics Cyber-Security** course at Instituto Superior Técnico, 2025/2026.

Three linked investigations of one fictional case, each working from a different source of digital evidence: **hidden files**, **seized disk images** and **network captures**. Each lab follows the forensic methodology: acquire and hash the evidence, analyse it, reconstruct a **timeline**, and report findings that could hold up as evidence.

<p align="center">
  <img src="docs/lab2-timeline.png" alt="Timeline reconstructed in Lab 2" width="820">
</p>

## Course Objectives

- Study forensic techniques and methodologies for digital evidence
- Follow each phase of the forensic process, from collecting evidence to processing it
- Work with evidence from networks, from volatile and persistent memory, and from mobile devices
- Understand the legal issues around collecting and processing data so it can be used as evidence in court

## The Case

A phishing website imitating **ZYRA** (a bike-sharing company) was stealing users' credentials. Alongside it, files hidden in plain sight pointed to a second scheme: **MEMEL**'s smart parking system quietly exempting certain licence plates from paying, while charging others in a way that worked like a hidden lottery.

## Lab 1: Hidden Artifacts

Given a set of files, find out whether a scam took place and recover everything that was hidden.

- **The phishing site:** its server code saved every login attempt to a file, then showed a fake error.
- **6 hidden artifacts**, each concealed differently:
  - a Python snippet split across the **metadata** of two images, written as dots and dashes that decode to binary
  - a **SQLite database** appended to the end of a WAV file, recovered with `dd`
  - a PDF invoice hidden as **Base64** inside another file
  - a screenshot hidden in an image's **least significant bits**, read in a diagonal pattern by our own script
  - a WhatsApp screenshot hidden with **LSB steganography**, extracted with `zsteg`
  - a PDF annual report disguised inside a file with no extension
- A password-protected zip cracked with **John the Ripper**, using a wordlist we built from one of the PDFs.
- **Conclusion:** the code, database and chat together suggest insiders were adding their own plates to an exemption list, with random pricing for some vehicles.

## Lab 2: Disk Image Analysis

Two seized disk images (the suspect's machine and a backup server). Who built the phishing site, and what happened to the hidden files?

- **Applications:** IRC logs, Thunderbird emails (decoded from Base64) and Firefox history revealed the suspect's motive, an accomplice, and where the evidence files came from.
- **Automated backups:** a cron job zipped the project every 10 minutes and sent it to the backup server, encrypted with passwords from a **chain of SHA-256 hashes**. We **decompiled** the password generator, recovered the starting seed from the suspect's KeePass file, and wrote a script that regenerates the password for every backup.
- **A keylogger inside the hiding tool:** after decompiling one of the HideFiles scripts, we found it secretly logged keystrokes. Its log gave us the KeePass master password.
- **Timeline:** combining the backups, logs, file timestamps and shell history, we reconstructed minute by minute how the files were hidden, the site deployed and the evidence wiped (shown above).

## Lab 3: Network Forensics

Three network captures from inside MEMEL, analysed with **Wireshark**:

- **Reconnaissance:** ARP sweeps for live hosts and SYN port scans, traced to one employee's machine by matching MAC addresses.
- **Data theft over FTP:** the Lab 1 database and two emails exported from the capture, with the exact packets and times.
- **Browsing and conversations:** reconstructed web pages and IRC chats, and ChatGPT conversations rebuilt from their streamed HTTP responses. They showed the attacker asking for an FTP brute-force script and for a fake security email.
- **Encrypted email:** Proton Mail traffic between suspects, identified but protected by PGP.

## Repository Structure

```
Lab1/
├── report.pdf      # Findings, hidden artifacts and timeline
├── timeline.xlsx
└── scripts/        # Binary decoding, diagonal LSB extraction, wordlist from a PDF
Lab2/
├── report.pdf      # Disk image analysis and reconstruction
├── timeline.pdf
└── scripts/        # Backup password recovery, timestamp conversion
Lab3/
└── report.pdf      # Network capture analysis
```

The reports (in English) contain the full analysis, the SHA-256 hashes of every acquired artifact, and screenshots of each step.

## Authors

Group 68
- João Fidalgo
- Tomás Cruz
- Yannis Preker (Labs 1 and 2)
