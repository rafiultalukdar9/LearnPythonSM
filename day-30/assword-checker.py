def check_password(password):
    if len(password) < 8:
        return False, "Too Short"

    if not any(char.isdigit() for char in password):
        return False, "Add a Number"

    if not any(char.isupper() for char in password):
        return False, "Add an Uppercase Letter"

    return True, "Strong Password"


def validate_user(name, password):
    valid, message = check_password(password)

    if not valid:
        return {"user": name, "status": "Rejected", "reason": message}

    return {"user": name, "status": "Accepted", "message": message}


result = validate_user("Rafiul", "Python123")
print(result)