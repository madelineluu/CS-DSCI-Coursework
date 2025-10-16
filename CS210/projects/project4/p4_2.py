# CS 210 Winter 2024 Proj 4 Three-Rail Cipher
# Author: Madeline Luu
# Credits:
# Description: Define encrypting and decrypting functions with three-rail method

def encrypt(msg:str) -> str:
    """
    Return encrypted message using three-rail cipher.
    
    """

    rail_1 = ""
    rail_2 = ""
    rail_3 = ""
    char_count = 0

    for ch in msg:
        if char_count % 3 == 0:
            rail_1 += ch
        elif char_count % 3 == 1:
            rail_2 += ch
        else:
            rail_3 += ch
        
        char_count += 1

    cipher_text = rail_1 + rail_2 + rail_3
    return cipher_text



def decrypt(msg: str) -> str:
    """
    Return decrypted message using three-rail cipher.
    
    """

    third_length = len(msg) // 3

    if len(msg) % 3 == 0:
        rail_1 = msg[:third_length]
        rail_2 = msg[third_length:2 * third_length]
        rail_3 = msg[2 * third_length:]

    elif len(msg) % 3 == 1:
        rail_1 = msg[:third_length + 1]
        rail_2 = msg[third_length + 1:2 * third_length + 1]
        rail_3 = msg[2 * third_length + 1:]

    else:
        rail_1 = msg[:third_length + 1]
        rail_2 = msg[third_length + 1:2 * third_length + 2]
        rail_3 = msg[2 * third_length + 2:]

    decipher_text = ""

    for i in range(third_length):
        decipher_text += rail_1[i]
        decipher_text += rail_2[i]
        decipher_text += rail_3[i]

    # Add the remaining characters if the length of the message is not divisible by 3
    if len(msg) % 3 == 1:
        decipher_text += rail_1[-1]
    elif len(msg) % 3 == 2:
        decipher_text += rail_1[-1]
        decipher_text += rail_2[-1]

    return decipher_text



# print(encrypt("There is no reason anyone would want a computer in their home."))
# print(decrypt("Trinrs yeoda cpeitihehesoeoao u naournhro.e   annnwlwt mt  e m"))