import secrets


def generate_secret_key(length: int = 32) -> str:
    return secrets.token_urlsafe(length)


if __name__ == "__main__":
    print("Your new SECRET_KEY:")
    print(generate_secret_key())
    print("\nCopy it to your .env file!")
