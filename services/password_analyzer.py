import re
import math

def calculate_entropy(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


def password_risk_score(password):
    entropy = calculate_entropy(password)

    # Very weak password
    if len(password) <= 3:
        return 100

    if entropy < 28:
        return 80
    elif entropy < 36:
        return 60
    elif entropy < 60:
        return 40
    else:
        return 20