import re
from typing import Dict, List


class LoginForm:
    MIN_PASSWORD_LENGTH = 8
    MAX_PASSWORD_LENGTH = 15

    def __init__():
        errors: List[str] = []

    def validate_email(email: str) -> bool:
        if not email:
            errors.append("Email is required.")
            return False

        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(pattern, email):
            errors.append("Invalid email format.  Please try again")
            return False

        return True

    def validate_password(password: str) -> bool:
        if not password:
            errors.append("Password is required.")
            return False

        if len(password) < MIN_PASSWORD_LENGTH:
            errors.append(
                f"Password has to be a minimum of {MIN_PASSWORD_LENGTH}"
            )
            return False

        if len(password) > MAX_PASSWORD_LENGTH:
            errors.append(
                f"Password has to be a maximum of {MAX_PASSWORD_LENGTH}"
            )
            return False

        pattern = r"[A-Z]"
        if not re.match(pattern, password):
            errors.append("Password must contain at least one uppercase letter.")
            return False

        return True
    
def main():
    print("=" * 50)
    print("Login Form")
    print("=" * 50)

    form = LoginForm()

    #Get user input for Email
    email = input("\nEmail: ").strip()

    #Get user input for the password
    password = input("\nPassword: ").strip()

    #Validate the email and password
    email_valid = form.validate_email(email)

    password_valid = form.validate_password(password)

    if email_valid and password_valid:
        print("\nLogin successful!")
    else:
        print("\nLogin Failed. Validation error.")
        for errors in form.errors:
            print(f"- {errors}")

print("=" * 50)

if __name__ == "__main__":
    main()

    #Parametrize turns variables into an argument 