import hashlib

# storage
vehicles = {}

# fake keys (conceptual)
PRIVATE_KEY = "my_private_key_123"
PUBLIC_KEY = "my_public_key_123"


def sha256_hash():
    msg = input("Enter message to hash: ")
    hashed = hashlib.sha256(msg.encode()).hexdigest()
    print("SHA-256 Hash:", hashed)


def digital_signature():
    msg = input("Enter message to sign: ")

    # sign = hash(message + private_key)
    signature = hashlib.sha256((msg + PRIVATE_KEY).encode()).hexdigest()
    print("Digital Signature:", signature)

    # verify
    verify = hashlib.sha256((msg + PRIVATE_KEY).encode()).hexdigest()

    if verify == signature:
        print("Signature Verified: VALID")
    else:
        print("Signature Verification Failed")


def register_vehicle():
    number = input("Enter Number Plate: ")

    if number in vehicles:
        print("Error: Vehicle already registered")
        return

    owner = input("Enter Owner Name: ")
    model = input("Enter Vehicle Model: ")

    vehicles[number] = {
        "owner": owner,
        "model": model
    }
    print("Vehicle Registered Successfully")


def get_vehicle():
    number = input("Enter Number Plate to search: ")

    if number not in vehicles:
        print("Vehicle not found")
        return

    print("Owner:", vehicles[number]["owner"])
    print("Model:", vehicles[number]["model"])


def menu():
    print("\n--- Cryptography & Blockchain Menu ---")
    print("1. Generate SHA-256 Hash")
    print("2. Digital Signature")
    print("3. Register Vehicle")
    print("4. Get Vehicle Details")
    print("5. Exit")


while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        sha256_hash()
    elif choice == "2":
        digital_signature()
    elif choice == "3":
        register_vehicle()
    elif choice == "4":
        get_vehicle()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")
