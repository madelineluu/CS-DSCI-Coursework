# CS 210 Winter 2024 Proj 4 Two-Rail Cipher
# Author: Madeline Luu
# Credits:
# Description: Define encrypting and decrypting functions with two-rail method

def encrypt(msg:str) -> str:
    """
    Return encrypted message using two-rail cipher.
    
    """

    even_chars = ""
    odd_chars = ""
    char_count = 0

    for ch in msg:
        if char_count % 2 == 0:
            even_chars += ch
        else:
            odd_chars += ch
        
        char_count += 1

    cipher_text = odd_chars + even_chars
    return cipher_text


def decrypt(msg: str) -> str:
    """
    Return decrypted message using two-rail cipher.
    
    """

    half_length = len(msg) // 2
    odd_chars = msg[:half_length]
    even_chars = msg[half_length:]
    decipher_text = ""

    for i in range(half_length):
        decipher_text += even_chars[i]
        decipher_text += odd_chars[i]

    if len(odd_chars) < len(even_chars):
        decipher_text += msg[-1]

    return decipher_text
