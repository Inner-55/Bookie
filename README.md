Bookie
A Library Management System built with Python and SQLite.
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Argon2](https://img.shields.io/badge/Argon2id-Password_Hashing-2E6D5B?style=for-the-badge)
![Mailtrap](https://img.shields.io/badge/Mailtrap-Email_Sandbox-22A6B3?style=for-the-badge)
Project status: In development — sign-up and login flows implemented and tested
---
Table of Contents
About The Project
Built With
Project Structure
Database Overview
Getting Started
Prerequisites
Installation
Environment Configuration
Usage
Roadmap
Contributing
License
Contact
Acknowledgments
---
About The Project
Bookie is a Python-based Library Management System. The project is being developed in small, testable stages, with application logic organized into handler modules and SQLite used for data storage.
The sign-up and login flows are now implemented and have passed the development tests. Both flows use email-based one-time password (OTP) verification, and member passwords are protected with Argon2 hashing. The project remains under development; the roadmap distinguishes completed work from features that still need to be added.
Built With
Python
SQLite
argon2-cffi — password hashing with Argon2id.
python-dotenv — loading configuration values from a local `.env` file.
Mailtrap — SMTP email delivery used during development and testing.
Python standard-library modules provide SMTP/email handling and secure OTP generation.
Project Structure
The project has been organized approximately as follows:
```text
Bookie/
├── Database/
├── Handlers/
│   ├── DB_connection_handler.py
│   ├── Login_handler.py
│   └── Sign-Up_handler.py
├── main.py
├── .env
├── .gitignore
└── .venv/
```
Notes:
`.env` contains local configuration and secrets. It must not be committed.
`.venv/` is a local virtual environment and should not be committed.
The exact contents of `Database/` and the handler files may evolve during development.
A Python module filename containing a hyphen cannot be imported using ordinary dotted import syntax. Use an import-friendly filename (with underscores) if importing the handler as a normal module.
Database Overview
Bookie currently uses SQLite and has five known tables:
Table	Known role
`books`	Book records
`members`	Library member records
`rented_books`	Book rental / borrowing records
`staff`	Staff records
`events`	Library event records
The existing five-table database structure is being preserved. Exact column definitions, primary keys, foreign keys, constraints, indexes, and relationship cardinalities should be documented from the actual database schema; they are intentionally not guessed in this README.
---
Getting Started
Follow these steps to set up a local development copy of Bookie on Windows.
Prerequisites
Python installed and available from the terminal.
Git.
A code editor or IDE such as PyCharm.
A GitHub repository containing the Bookie project.
Installation
Clone the repository. Replace the placeholder URL with the actual repository URL:
```bash
   git clone https://github.com/YOUR_GITHUB_USERNAME/Bookie.git
   ```
Move into the project directory:
```bash
   cd Bookie
   ```
Create a virtual environment:
```powershell
   py -m venv .venv
   ```
Activate the virtual environment in PowerShell:
```powershell
   .\.venv\Scripts\Activate.ps1
   ```
If activation is unavailable or restricted, use the virtual environment's Python executable directly.
Install the libraries used so far:
```bash
   python -m pip install argon2-cffi python-dotenv
   ```
Configure the local environment variables as described below.
Run the application from the project root:
```bash
   python main.py
   ```
Environment Configuration
Create a `.env` file in the project root and add the SMTP settings from the Mailtrap sending method configured in your account:
```dotenv
SMTP_HOST=YOUR_SMTP_HOST
SMTP_PORT=YOUR_SMTP_PORT
SMTP_USERNAME=YOUR_SMTP_USERNAME
SMTP_PASSWORD=YOUR_SMTP_PASSWORD
```
Use the exact host, port, username, and password shown in your Mailtrap SMTP configuration. Do not copy the placeholders as real credentials.
Security notes:
Never commit `.env` or publish its contents.
Keep `.env` listed in `.gitignore`.
Keep `.venv/` listed in `.gitignore`.
If secrets were committed to Git previously, ignoring the file now does not remove it from Git history; remove it from tracking and rotate the exposed credentials.
Mailtrap Email Sandbox captures messages for testing; Live Sending has different sender/domain requirements. A demo sending domain may restrict recipients to the account owner's address. Sending verification emails to arbitrary members requires an appropriately verified sending domain or another suitable email provider.
The project loads environment variables with `python-dotenv`. SMTP email delivery has been tested as part of the sign-up and login verification flows.
---
Usage
Run the project from the repository root after setting up the virtual environment and local `.env` file:
```bash
python main.py
```
The sign-up and login flows have both been implemented and tested. Sign-up checks for an existing email, sends an OTP for verification, hashes the password with Argon2, and stores the new member in the existing SQLite database. Login looks up the email, verifies the entered password against the stored Argon2 hash, and then sends an OTP for an additional verification step.
---
Roadmap
[x] Set up the initial Python project environment.
[x] Install `argon2-cffi` for Argon2id password hashing.
[x] Install `python-dotenv` and prepare local `.env` configuration.
[x] Configure `.gitignore` to exclude local secrets and environment files.
[x] Implement sign-up input collection and basic validation.
[x] Configure and test SMTP email delivery for verification messages.
[x] Generate and send a secure one-time verification code (OTP).
[x] Check whether an account already exists before completing registration.
[x] Verify the sign-up OTP before creating the member account.
[x] Hash member passwords with Argon2id before storing them.
[x] Insert verified member accounts into the existing SQLite database.
[x] Implement login email lookup and password verification.
[x] Add OTP verification to the login flow.
[x] Test both sign-up and login flows successfully.
[ ] Add OTP expiration and a maximum number of verification attempts.
[ ] Review and improve error handling for database and email failures.
[ ] Document the verified database columns, keys, constraints, indexes, and relationships.
[ ] Continue implementing and testing the remaining library-management features.
---
Contributing
Bookie is currently a learning and development project. Work is being completed incrementally, with each feature reviewed and tested before moving to the next stage.
If you would like to contribute:
Fork the project.
Create a feature branch (`git checkout -b feature/YourFeature`).
Commit your changes (`git commit -m "Add YourFeature"`).
Push the branch (`git push origin feature/YourFeature`).
Open a pull request describing your changes.
Please do not include `.env`, SMTP credentials, database secrets, or your local `.venv/` directory in a contribution.
---
License
No license has been selected for this project yet. Until a license is added to the repository, do not assume that the project is released under an open-source license.
---
Contact
Project maintainer: Add your preferred name or GitHub profile here.
Project link: `https://github.com/YOUR_GITHUB_USERNAME/Bookie`
Replace the placeholders with the actual GitHub username, repository URL, and contact details before publishing the README.
---
Acknowledgments
Python
SQLite
argon2-cffi
python-dotenv
Mailtrap
Best-README-Template — the README structure and layout supplied for this project.
Shields.io — project badges.
