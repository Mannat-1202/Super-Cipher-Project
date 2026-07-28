from utils import encrypt, decrypt

def encrypt_text():
    text = input("Enter text: ")
    key = input("Enter key: ")

    if not key.isalpha():
        print("Key must contain only letters!")
        return

    print("Encrypted:", encrypt(text, key))


def decrypt_text():
    text = input("Enter encrypted text: ")
    key = input("Enter key: ")

    if not key.isalpha():
        print("Key must contain only letters!")
        return

    print("Decrypted:", decrypt(text, key))


def encrypt_file():
    filename = input("Enter input file name: ")
    key = input("Enter key: ")

    try:
        with open(filename, "r") as f:
            data = f.read()

        encrypted = encrypt(data, key)

        with open("encrypted_output.txt", "w") as f:
            f.write(encrypted)

        print("File encrypted → encrypted_output.txt")

    except FileNotFoundError:
        print("File not found!")


def decrypt_file():
    filename = input("Enter encrypted file name: ")
    key = input("Enter key: ")

    try:
        with open(filename, "r") as f:
            data = f.read()

        decrypted = decrypt(data, key)

        with open("decrypted_output.txt", "w") as f:
            f.write(decrypted)

        print("File decrypted → decrypted_output.txt")

    except FileNotFoundError:
        print("File not found!")


def menu():
    while True:
        print("\n===== SUPER CIPHER MENU =====")
        print("1. Encrypt Text")
        print("2. Decrypt Text")
        print("3. Encrypt File")
        print("4. Decrypt File")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            encrypt_text()
        elif choice == '2':
            decrypt_text()
        elif choice == '3':
            encrypt_file()
        elif choice == '4':
            decrypt_file()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()