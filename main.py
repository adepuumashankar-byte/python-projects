
import secrets
import string


def generate_password(length, use_uppercase, use_lowercase,
                      use_digits, use_symbols):

    characters = ""
    password = []

    if use_uppercase:
        characters += string.ascii_uppercase
        password.append(secrets.choice(string.ascii_uppercase))

    if use_lowercase:
        characters += string.ascii_lowercase
        password.append(secrets.choice(string.ascii_lowercase))

    if use_digits:
        characters += string.digits
        password.append(secrets.choice(string.digits))

    if use_symbols:
        characters += string.punctuation
        password.append(secrets.choice(string.punctuation))

    if not characters:
        raise ValueError("Select at least one character type.")

    if length < len(password):
        raise ValueError("Password length is too small for selected options.")

    for _ in range(length - len(password)):
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def main():

    print("\n===== SMART PASSWORD GENERATOR =====")

    try:

        length = int(input("Enter password length: "))

        if length < 1 or length > 128:
            raise ValueError("Password length must be between 1 and 128.")

        uppercase = input("Include uppercase? (y/n): ").lower() == "y"
        lowercase = input("Include lowercase? (y/n): ").lower() == "y"
        digits = input("Include numbers? (y/n): ").lower() == "y"
        symbols = input("Include symbols? (y/n): ").lower() == "y"

        password = generate_password(
            length,
            uppercase,
            lowercase,
            digits,
            symbols
        )

        print("\nGenerated Password:", password)
        print("Password Length:", len(password))

    except ValueError as error:
        print("\nError:", error)


if __name__ == "__main__":
    main()
