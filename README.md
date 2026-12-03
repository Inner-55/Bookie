# Bookie

A Library Management System built with Python and SQLite.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Argon2](https://img.shields.io/badge/Argon2id-Password_Hashing-2E6D5B?style=for-the-badge)](https://argon2-cffi.readthedocs.io/)
[![Mailtrap](https://img.shields.io/badge/Mailtrap-Email_Sandbox-22A6B3?style=for-the-badge)](https://mailtrap.io/)

**Project status:** In development

---

## Table of Contents

- [About The Project](#about-the-project)
  - [Built With](#built-with)
  - [Project Structure](#project-structure)
  - [Database Overview](#database-overview)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Environment Configuration](#environment-configuration)
- [Usage](#usage)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)
- [Acknowledgments](#acknowledgments)

---

## About The Project

Bookie is a Python-based Library Management System. The project is being developed in small, testable stages, with application logic organized into handler modules and SQLite used for data storage.

The current development focus includes preparing the sign-up and login flows, protecting user credentials, and setting up email-based verification for registration.

The project is still under development. Features described in the roadmap are not necessarily implemented yet.

### Built With

- [Python](https://www.python.org/)
- [SQLite](https://www.sqlite.org/)
- [argon2-cffi](https://argon2-cffi.readthedocs.io/) — password hashing with Argon2id.
- [python-dotenv](https://pypi.org/project/python-dotenv/) — loading configuration values from a local `.env` file.
- [Mailtrap](https://mailtrap.io/) — email sandbox for development and testing.

Python standard-library modules will be used for SMTP/email and OTP functionality as those features are implemented.

### Project Structure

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

- `.env` contains local configuration and secrets. It must not be committed.
- `.venv/` is a local virtual environment and should not be committed.
- The exact contents of `Database/` and the handler files may evolve during development.
- A Python module filename containing a hyphen, such as `Sign-Up_handler.py`, cannot be imported using ordinary dotted import syntax. Rename it if it needs to be imported as a normal module.

### Database Overview

Bookie currently uses SQLite and has five known tables:

| Table | Known role |
|---|---|
| `books` | Book records |
| `members` | Library member records |
| `rented_books` | Book rental / borrowing records |
| `staff` | Staff records |
| `events` | Library event records |

The existing five-table database structure is being preserved. Exact column definitions, primary keys, foreign keys, constraints, indexes, and relationship cardinalities should be documented from the actual database schema; they are intentionally not guessed in this README.

---

## Getting Started

Follow these steps to set up a local development copy of Bookie on Windows.

### Prerequisites

- Python installed and available from the terminal.
- Git.
- A code editor or IDE such as PyCharm.
- A GitHub repository containing the Bookie project.

### Installation

1. Clone the repository. Replace the placeholder URL with the actual repository URL:

   ```bash
   git clone https://github.com/YOUR_GITHUB_USERNAME/Bookie.git
   ```

2. Move into the project directory:

   ```bash
   cd Bookie
   ```

3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

4. Activate the virtual environment in PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If activation is unavailable or restricted, use the virtual environment's Python executable directly.

5. Install the libraries used so far:

   ```bash
   python -m pip install argon2-cffi python-dotenv
   ```

6. Configure the local environment variables as described below.

7. Run the application from the project root:

   ```bash
   python main.py
   ```

### Environment Configuration

Create a `.env` file in the project root. Add your own Mailtrap Email Sandbox credentials:

```dotenv
SMTP_HOST=sandbox.smtp.mailtrap.io
SMTP_PORT=2525
SMTP_USERNAME=YOUR_MAILTRAP_SANDBOX_USERNAME
SMTP_PASSWORD=YOUR_MAILTRAP_SANDBOX_PASSWORD
```

Use the credential values provided by your own Mailtrap account. Do not copy example placeholders as real credentials.

**Security notes:**

- Never commit `.env` or publish its contents.
- Keep `.env` listed in `.gitignore`.
- Keep `.venv/` listed in `.gitignore`.
- If secrets were committed to Git previously, ignoring the file now does not remove it from Git history; remove it from tracking and rotate the exposed credentials.
- Mailtrap Email Sandbox captures development messages. It is not the same as sending email to real users through a production email service.

The project has been prepared to load environment variables with `python-dotenv`. The SMTP connection and test-email flow still need to be tested.

---

## Usage

Run the project from the repository root after setting up the virtual environment and local `.env` file:

```bash
python main.py
```

The sign-up work currently includes collecting user details and basic input validation. Registration is not yet complete: email-format validation, OTP delivery and verification, duplicate-account checking, password hashing during registration, and database insertion remain on the development roadmap.

---

## Roadmap

- [x] Set up the initial Python project environment.
- [x] Install `argon2-cffi` for the planned Argon2id password-hashing workflow.
- [x] Install `python-dotenv` and prepare local `.env` configuration.
- [x] Configure `.gitignore` to exclude local secrets and environment files.
- [x] Work on sign-up input collection and basic validation.
- [ ] Verify that Python loads the Mailtrap settings correctly.
- [ ] Test the SMTP connection and send a test email.
- [ ] Add email-format validation.
- [ ] Generate and send a secure one-time verification code (OTP).
- [ ] Verify OTP submissions and expiration.
- [ ] Check whether an account already exists before completing registration.
- [ ] Hash the password with Argon2id.
- [ ] Insert the verified account into the existing SQLite database.
- [ ] Complete and test the login flow.
- [ ] Document the verified database columns, keys, constraints, indexes, and relationships.
- [ ] Continue implementing and testing the remaining library-management features.

---

## Contributing

Bookie is currently a learning and development project. Work is being completed incrementally, with each feature reviewed and tested before moving to the next stage.

If you would like to contribute:

1. Fork the project.
2. Create a feature branch (`git checkout -b feature/YourFeature`).
3. Commit your changes (`git commit -m "Add YourFeature"`).
4. Push the branch (`git push origin feature/YourFeature`).
5. Open a pull request describing your changes.

Please do not include `.env`, SMTP credentials, database secrets, or your local `.venv/` directory in a contribution.

---

## License

No license has been selected for this project yet. Until a license is added to the repository, do not assume that the project is released under an open-source license.

---

## Contact

Project maintainer: **Add your preferred name or GitHub profile here.**

Project link: `https://github.com/YOUR_GITHUB_USERNAME/Bookie`

Replace the placeholders with the actual GitHub username, repository URL, and contact details before publishing the README.

---

## Acknowledgments

- [Python](https://www.python.org/)
- [SQLite](https://www.sqlite.org/)
- [argon2-cffi](https://argon2-cffi.readthedocs.io/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [Mailtrap](https://mailtrap.io/)
- [Best-README-Template](https://github.com/othneildrew/Best-README-Template) — the README structure and layout supplied for this project.
- [Shields.io](https://shields.io/) — project badges.
