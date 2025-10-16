# CS 210 Winter 2024 Proj 4 Cipher Chooser
# Author: Madeline Luu
# Credits:
# Description: Define cipher chooser function using imported functions

import p4_1, p4_2, p4_3

def crypt(msg:str, cipher_function) -> str:
    """
    Apply cipher function given message string and function call

    """
    return cipher_function(msg)

# print(crypt("hy hr!Ao,tee", p4_1.decrypt))
# print(crypt("Aytrh,heo e!", p4_2.decrypt))
# print(crypt("nubl, gurer!", p4_3.decrypt))



