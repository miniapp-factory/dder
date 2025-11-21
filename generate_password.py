import secrets
import string

def generate_password(length: int = 12) -> str:
    """Generate a random password containing letters, digits, and symbols."""
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for _ in range(length))

if __name__ == "__main__":
    pwd = generate_password()
    print(f"Generated password: {pwd}")
