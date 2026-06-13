import pyzipper

zip_file = input("Enter ZIP file name (with .zip): ")
password_file = input("Enter password list file name: ")

try:
    with open(password_file, "r") as passwords:
        for password in passwords:
            password = password.strip()

            try:
                with pyzipper.AESZipFile(zip_file) as zf:
                    zf.extractall(pwd=password.encode())

                print(f"\nPassword Found: {password}")
                break

            except:
                print(f"Trying: {password}")

        else:
            print("\nPassword not found in the given list.")

except FileNotFoundError:
    print("ZIP file or password list file not found.")