from cryptography.fernet import Fernet
key = "xo0DK1fWO3Y3dmfowmAFyYlzMNIGNHcSV8YBEIbmliA="

system_information_encrypt = "e_system.txt"
clipboard_information_encrypt = "e_clipboard.txt"
keys_information_encrypt = "e_keys_logged.txt"

encrypted_files = [system_information_encrypt, clipboard_information_encrypt, keys_information_encrypt]
count = 0

for decrypting_file in encrypted_files:
    with open(encrypted_files(count), 'rb') as f:  # read binary and call it f
        data = f.read()

    fernet = Fernet(key)
    decrypted = fernet.decrypt(data)

    # read, encrypt & append it to new file

    with open(encrypted_files(count), 'wb') as f:
        f.write(decrypted)

    count += 1

