# CS 210 Winter 2024 Proj 4 ROT-13 Cipher
# Author: Madeline Luu
# Credits:
# Description: Define encrypting and decrypting functions with ROT-13 cipher

def encrypt(msg:str) -> str:
    """
    Return encrypted message with ROT-13 cipher.

    """
    msg = msg.lower()

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    cipher_text = ""

    for ch in msg:
        if ch.isalpha():
            idx = (alphabet.find(ch) + 13) % 26
            cipher_text += alphabet[idx]
        else:
            cipher_text += ch

    return cipher_text


def decrypt(msg:str) -> str:
    """
    Return decrypted message using ROT-13 cipher
    
    """
    msg = msg.lower()

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    cipher_text = ""

    for ch in msg:
        if ch.isalpha():
            idx = (alphabet.find(ch) + 13) % 26
            cipher_text += alphabet[idx]
        else:
            cipher_text += ch

    return cipher_text


# print(encrypt("Ahoy, there!"))
# print(decrypt("gjb qevira wbpxf uryc snk zl ovt dhvm"))