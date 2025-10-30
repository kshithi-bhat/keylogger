from cryptography.fernet import Fernet

key = Fernet.generate_key()
file = open("encryption_key.txt", "wb")
file.write(key)
file.close() #everytime you want to generate a key just run this program!