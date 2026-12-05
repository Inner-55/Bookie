# Bookie

A Library Management System built with Python and SQLite.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Argon2](https://img.shields.io/badge/Argon2id-Password_Hashing-2E6D5B?style=for-the-badge)](https://argon2-cffi.readthedocs.io/)
[![Mailtrap](https://img.shields.io/badge/Mailtrap-Email_Sandbox-22A6B3?style=for-the-badge)](https://mailtrap.io/)

**Project status:** In development — Sign-Up and Login implemented and tested.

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

Bookie is a Python-based Library Management System.

The project is being developed in small, testable stages, with application logic organized into handler modules and SQLite used for data storage.

### Current Achievement

Both the Sign-Up and Login flows have been implemented and successfully tested.

The current authentication system includes:

- User registration with input validation.
- Existing email detection.
- Email-based OTP verification during registration.
- Argon2 password hashing.
- Secure password verification during login.
- Email-based OTP verification during login.
- SQLite database integration.

The project remains under development, with additional security improvements and library-management features planned.

### Built With

- [Python](https://www.python.org/)
- [SQLite](https://www.sqlite.org/)
- [argon2-cffi](https://argon2-cffi.readthedocs.io/) — Password hashing with Argon2id.
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Environment variable management.
- [Mailtrap](https://mailtrap.io/) — SMTP email delivery and testing.

Python standard-library modules are used for SMTP communication and secure OTP generation.

### Project Structure

```text
Bookie/
├── Database/
├── Handlers/
│   ├── DB_connection_handler.py
│   ├── Login_handler.py
│   └── Sign-Up_handler.py
├── tests/
├── main.py
├── .env
├── .gitignore
└── .venv/
```

**Notes:**

- `.env` contains local configuration and secrets. It must not be committed.
- `.venv/` is the local virtual environment and should not be committed.
- The exact contents of the database and handler files may evolve during development.
- Python module filenames containing hyphens cannot be imported using ordinary dotted import syntax.

### Database Overview

Bookie currently uses SQLite and has five existing tables:

| Table | Description |
|---|---|
| `books` | Book records |
| `members` | Library member records |
| `rented_books` | Book rental records |
| `staff` | Staff records |
| `events` | Library event records |

The existing five-table database structure is being preserved.

Exact column definitions, primary keys, foreign keys, constraints, indexes, and relationships will be documented from the actual database schema.

---

## Getting Started

Follow these steps to set up a local development copy of Bookie.

### Prerequisites

- Python.
- Git.
- A code editor or IDE such as PyCharm.
- A GitHub repository containing the Bookie project.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR_GITHUB_USERNAME/Bookie.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Bookie
   ```

3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

4. Activate the virtual environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Install the required libraries:

   ```bash
   python -m pip install argon2-cffi python-dotenv
   ```

6. Configure your `.env` file.

7. Run the application:

   ```bash
   python main.py
   ```

### Environment Configuration

Create a `.env` file in the project root:

```dotenv
SMTP_HOST=YOUR_SMTP_HOST
SMTP_PORT=YOUR_SMTP_PORT
SMTP_USERNAME=YOUR_SMTP_USERNAME
SMTP_PASSWORD=YOUR_SMTP_PASSWORD
```

Use the exact SMTP configuration provided by your email provider.

**Security notes:**

- Never commit `.env` or publish its contents.
- Keep `.env` listed in `.gitignore`.
- Keep `.venv/` listed in `.gitignore`.
- Rotate any credentials that have been exposed.
- Mailtrap demo sending domains may restrict recipients. Sending verification emails to arbitrary users requires an appropriately verified sending domain or another suitable email provider.

SMTP email delivery has been tested as part of the Sign-Up and Login verification flows.

---

## Usage

Run the project from the repository root:

```bash
python main.py
```

### Sign-Up Flow

The registration process:

1. Collects user information.
2. Validates the submitted information.
3. Checks whether the email already exists.
4. Generates a secure OTP.
5. Sends the OTP to the user's email.
6. Verifies the submitted OTP.
7. Hashes the password using Argon2.
8. Inserts the verified member into the existing SQLite database.

### Login Flow

The authentication process:

1. Collects the user's email and password.
2. Checks whether the email exists in the database.
3. Retrieves the stored password hash.
4. Verifies the entered password using Argon2.
5. Generates and sends an OTP.
6. Verifies the submitted OTP.
7. Grants access after successful verification.

Both flows have passed development testing.

---

## Roadmap

### Completed

- [x] Set up the initial Python project environment.
- [x] Install `argon2-cffi` for Argon2id password hashing.
- [x] Install `python-dotenv` and prepare local `.env` configuration.
- [x] Configure `.gitignore` to exclude local secrets and environment files.
- [x] Implement Sign-Up input collection and basic validation.
- [x] Configure and test SMTP email delivery.
- [x] Generate and send secure OTP codes.
- [x] Check whether an account already exists before registration.
- [x] Verify the Sign-Up OTP before creating an account.
- [x] Hash member passwords with Argon2id.
- [x] Insert verified member accounts into SQLite.
- [x] Implement Login email lookup.
- [x] Implement password verification using Argon2.
- [x] Add OTP verification to the Login flow.
- [x] Successfully test both Sign-Up and Login flows.

### Upcoming

- [ ] Add OTP expiration.
- [ ] Implement a maximum number of OTP verification attempts.
- [ ] Improve error handling for database and email failures.
- [ ] Document database columns, keys, constraints, indexes, and relationships.
- [ ] Continue implementing the remaining library-management features.

---

## Contributing

Bookie is currently a learning and development project.

Work is being completed incrementally, with each feature reviewed and tested before moving to the next stage.

If you would like to contribute:

1. Fork the project.
2. Create a feature branch:

   ```bash
   git checkout -b feature/YourFeature
   ```

3. Commit your changes:

   ```bash
   git commit -m "Add YourFeature"
   ```

4. Push the branch:

   ```bash
   git push origin feature/YourFeature
   ```

5. Open a pull request describing your changes.

Please do not include `.env`, SMTP credentials, database secrets, or your local `.venv/` directory in a contribution.

---

## License

No license has been selected for this project yet.

Until a license is added to the repository, do not assume that the project is released under an open-source license.

---

## Contact

**Project maintainer:** Add your preferred name or GitHub profile here.

**Project link:**

`https://github.com/YOUR_GITHUB_USERNAME/Bookie`

Replace the placeholders with your actual GitHub username, repository URL, and contact details before publishing the README.

---

## Acknowledgments

- [Python](https://www.python.org/)
- [SQLite](https://www.sqlite.org/)
- [argon2-cffi](https://argon2-cffi.readthedocs.io/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [Mailtrap](https://mailtrap.io/)
- [Best-README-Template](https://github.com/othneildrew/Best-README-Template)
- [Shields.io](https://shields.io/)
