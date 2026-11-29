import secrets
import string


# Class
class SecurePasswordGenerator:

    # Constructor
    def __init__(self, length=16,
                 uppercase=True,
                 lowercase=True,
                 numbers=True,
                 symbols=True):

        if not isinstance(length, int) or isinstance(length, bool):
            raise ValueError("Password length must be an integer.")

        if length < 8:
            raise ValueError("Password length must be at least 8.")

        self.length = length

        self.character_sets = []

        if uppercase:
            self.character_sets.append(string.ascii_uppercase)

        if lowercase:
            self.character_sets.append(string.ascii_lowercase)

        if numbers:
            self.character_sets.append(string.digits)

        if symbols:
            self.character_sets.append("!@#$%^&*()-_=+[]{}?")

        if not self.character_sets:
            raise ValueError("Select at least one character type.")

        if length < len(self.character_sets):
            raise ValueError(
                "Password length is too short for selected options."
            )

    # Password generation method
    def generate_password(self):

        # Combine all selected character sets
        all_characters = "".join(self.character_sets)

        # Ensure at least one character from each selected set
        password = [
            secrets.choice(char_set)
            for char_set in self.character_sets
        ]

        # Fill remaining password length
        while len(password) < self.length:
            password.append(secrets.choice(all_characters))

        # Securely shuffle the password characters
        secrets.SystemRandom().shuffle(password)

        return "".join(password)


# Main program
if __name__ == "__main__":

    print("================================")
    print("     SECURE PASSWORD GENERATOR")
    print("================================")

    try:
        length = int(input("Enter password length (minimum 8): "))

        # Creating an object
        generator = SecurePasswordGenerator(
            length=length,
            uppercase=True,
            lowercase=True,
            numbers=True,
            symbols=True
        )

        # Calling the object's method
        password = generator.generate_password()

        print("\nYour Secure Password Is:")
        print(password)

        print("\nPassword generated successfully!")

    except ValueError as error:
        print("Error:", error)