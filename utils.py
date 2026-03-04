import secrets
import string
import re


# SECURE PASSWORD GENERATOR

def generate_password(length=12):
    """
    Generate a secure random password.
    Default length = 12
    """

    letters = string.ascii_letters
    digits = string.digits
    symbols = "!@#$%^&*()_+-="

    all_characters = letters + digits + symbols

    password = ''.join(secrets.choice(all_characters) for _ in range(length))

    return password


# PASSWORD STRENGTH CHECKER

def check_password_strength(password):
    """
    Returns password strength level:
    Weak / Medium / Strong
    """

    length_score = len(password) >= 8
    digit_score = re.search(r"\d", password)
    upper_score = re.search(r"[A-Z]", password)
    lower_score = re.search(r"[a-z]", password)
    symbol_score = re.search(r"[!@#$%^&*()_+\-=]", password)

    score = sum([
        bool(length_score),
        bool(digit_score),
        bool(upper_score),
        bool(lower_score),
        bool(symbol_score)
    ])

    if score <= 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Medium"
    else:
        return "Strong"


# OPTIONAL: COPY TO CLIPBOARD

def copy_to_clipboard(text):
    """
    Copy text to system clipboard.
    Works in most environments.
    """
    try:
        import pyperclip
        pyperclip.copy(text)
        return True
    except:
        return False