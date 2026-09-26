import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
keys = chars.copy()
random.shuffle(keys)
# print(f"chars : {chars}")
# print(f"keys : {keys}")


#ENCRIPT

plain_text = input("Enter what you want to encripyt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += keys[index]
print(f"original text = {plain_text}")
print(f"encrypted text = {cipher_text}")

#decript

cipher_text = input("Enter what you want to encripyt: ")
plain_text = ""

for letter in cipher_text:
    index = keys.index(letter)
    plain_text += chars[index]
print(f"encrypted text = {cipher_text}")
print(f"original text = {plain_text}")
