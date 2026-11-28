# Password Generator 🔐

A command-line Python program that generates a random, secure password based on the user's choices.

## Features
- Choose the password length (minimum 4 characters)
- Choose to include letters, numbers and symbols
- Uses Python's `secrets` module for secure randomness
- Handles invalid input without crashing
- Shows a password strength rating (Weak, Medium or Strong)

## How to run
1. Install Python 3
2. Download or clone this repository
3. Run the program:
   ```
   python password_generator.py
   ```

## Example
```
Password length: 14
Include letters? (y/n): y
Include numbers? (y/n): y
Include symbols? (y/n): y
Your password: k9#Ax2!MqR7$vL
Strength: Strong
```

## What I learned
- Using `input()`, loops and conditions
- Handling errors with `try` / `except`
- Why `secrets` is safer than `random` for passwords
- Debugging a `NameError` caused by a misplaced line

## Tools
Python 3 · `secrets` · `string`