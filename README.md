# 🔐 Smart Password Generator

A Python-based Smart Password Generator that creates secure, random passwords using uppercase letters, lowercase letters, numbers, and special characters.

## 🚀 Features

- Generate secure random passwords.
- Customize password length (1–128 characters).
- Include uppercase letters (A–Z).
- Include lowercase letters (a–z).
- Include numbers (0–9).
- Include special characters.
- Guarantee at least one character from each selected category.
- Validate user inputs.
- Handle invalid inputs and errors.
- Secure random generation using Python's `secrets` module.

## 🛠️ Technologies Used

- Python 3
- Secrets module
- String module

## 📂 Project Structure

```text
Password-Generator/
│
├── main.py
├── README.md
└── .gitignore
```

## ⚙️ Installation and Execution

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd Password-Generator
```

**3. Run the application**

```bash
python main.py
```

## 💻 Sample Output

```text
===== SMART PASSWORD GENERATOR =====

Enter password length: 12

Include uppercase? (y/n): y
Include lowercase? (y/n): y
Include numbers? (y/n): y
Include symbols? (y/n): y

Generated Password: aB9@kL2#pQ7$
Password Length: 12
```

*Note: The generated password will be different each time.*

## 🧠 Python Concepts Learned

- Functions
- Conditional statements
- Exception handling
- Loops
- Lists and strings
- Python modules
- Secure random number generation

## 🔒 Security

This application uses Python's `secrets` module for cryptographically secure random generation.

Generated passwords should be stored securely and never shared publicly.

## 👨‍💻 Author

Developed as part of my Daily Python Projects Challenge.

**Day 03 – Smart Password Generator**

---

⭐ If you find this project useful, consider giving the repository a star!