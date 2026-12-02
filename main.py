import string
import secrets

def generate_password():
    # Your password generation code goes here

    print("===== PASSWORD SECURITY TOOLKIT =====")

    # Step 1: Get password length
    try:
        length = int(input("Enter password length (2-128): "))

        if length > 128 or length <= 0:
            print("Invalid password length!")
            return None

    except ValueError:
        print("Please enter a valid number!")
        return None


    # Step 2: Ask user preferences
    use_numbers = input("Include numbers? (yes/no): ").lower()

    if use_numbers not in ["yes", "no"]:
        print("Invalid input! Enter yes or no.")
        return None

    use_symbols = input("Include symbols? (yes/no): ").lower()

    if use_symbols not in ["yes", "no"]:
        print("Invalid input! Enter yes or no.")
        return None


    # Step 3: Create character pool
    characters = string.ascii_letters

    if use_numbers == "yes":
        characters += string.digits

    if use_symbols == "yes":
        characters += string.punctuation


    # Step 4: Check minimum password length
    minimum_length = 2

    if use_numbers == "yes":
        minimum_length += 1

    if use_symbols == "yes":
        minimum_length += 1

    if length < minimum_length:
        print("Password length is too short!")
        return None

    # Step 5: Guarantee required character types
    password_chars = []

    password_chars.append(
        secrets.choice(string.ascii_lowercase)
    )

    password_chars.append(
        secrets.choice(string.ascii_uppercase)
    )

    if use_numbers == "yes":
        password_chars.append(
            secrets.choice(string.digits)
        )

    if use_symbols == "yes":
        password_chars.append(
            secrets.choice(string.punctuation)
        )


    # Step 6: Generate remaining characters
    remaining = length - len(password_chars)

    for i in range(remaining):
        password_chars.append(secrets.choice(characters))


    # Step 7: Shuffle password characters
    secrets.SystemRandom().shuffle(password_chars)


    # Step 8: Combine characters
    password = "".join(password_chars)


    # Step 9: Display password
    print("\n===== GENERATED PASSWORD =====")
    print("Password:", password)
    print("Length:", len(password))
    print("================================")

    return password

def analyze_password(password):
    print("Analyzing password...")
    score = 0

    has_uppercase = any(char.isupper() for char in password)
    has_lowercase = any(char.islower() for char in password)
    has_number = any(char.isdigit() for char in password)
    has_symbol = any(not char.isalnum() for char in password)

    lower_password = password.lower()
    repeated = len(password) - len(set(password))

    is_predictable = (
        "password" in lower_password
        or "123" in lower_password
        or "qwerty" in lower_password
    )
    has_excessive_repetition = repeated > 3
 
    sequences = [
        "abc", "bcd", "cde", "def", "efg",
        "123", "234", "345", "456", "567",
        "678", "789", "987", "876", "765",
        "654", "543", "432", "321",
        "xyz", "wxy", "vwx"
    ]

    has_sequence = any(
        sequence in lower_password
        for sequence in sequences
    )

    if len(password) >= 12:
        score += 1

    if has_uppercase:
        score += 1

    if has_lowercase:
        score += 1

    if has_number:
        score += 1

    if has_symbol:
        score += 1

    print("\n===== PASSWORD ANALYSIS =====")
    print("Length check:", "Passed" if len(password) >= 12 else "Failed")
    print("Uppercase check:", "Passed" if has_uppercase else "Failed")
    print("Lowercase check:", "Passed" if has_lowercase else "Failed")
    print("Number check:", "Passed" if has_number else "Failed")
    print("Symbol check:", "Passed" if has_symbol else "Failed")

    total_checks = 5
    percentage = (score / total_checks) * 100
    print("Password Score:", score, "/", total_checks)
    print(f"Password Rating: {percentage:.0f}%")

    if is_predictable or has_excessive_repetition or has_sequence:
        print("Password Strength: Weak (Predictable Pattern)")

    elif score <= 2:
        print("Password Strength: Weak")

    elif score <= 4:
        print("Password Strength: Medium")

    else:
        print("Password Strength: Strong")

    print("\nNote: This score checks basic password rules.")
    print("It does not guarantee that a password is secure.")

    if is_predictable:
        print("Warning: Common password pattern detected!")

    if has_excessive_repetition:
        print("Warning: Too many repeated characters!")

    if has_sequence:
        print("Warning: Sequential pattern detected!")

while True:
    print("\n===== MAIN MENU =====")
    print("1. Generate Password")
    print("2. Analyze Password")
    print("3. Password Security Tips")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice! Please try again.")

    elif choice == "1":
        print("\nStarting Password Generator...")
        password = generate_password()

        if password is not None:
            analyze_password(password)
   
    elif choice == "2":
        user_password = input("Enter password to analyze: ")

        if not user_password.strip():
            print("Password cannot be empty!")

        else:
            analyze_password(user_password)

    elif choice == "3":
        print("\n===== PASSWORD SECURITY TIPS =====")
        print("1. Use at least 12-16 characters.")
        print("2. Never reuse passwords.")
        print("3. Avoid personal information.")
        print("4. Enable two-factor authentication.")
        print("5. Never share your passwords.")

    elif choice == "4":
            print("Goodbye!")
            break
