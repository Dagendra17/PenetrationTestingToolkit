import os

while True:
    print("\n===== Penetration Testing Toolkit =====")
    print("1. Port Scanner")
    print("2. ZIP Password Brute Forcer")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        os.system("python port_scanner.py")

    elif choice == "2":
        os.system("python brute_forcer.py")

    elif choice == "3":
        print("Exiting Toolkit...")
        break

    else:
        print("Invalid Choice! Please try again.")