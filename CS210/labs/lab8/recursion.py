def get_vowel_count(s:str) -> int:
    if len(s) == 0:
        return 0
    elif s[0] in 'aeiou':
        return 1 + get_vowel_count(s[1:])
    else:
        return get_vowel_count(s[1:])
    

def multiply(a:float, b:int) -> float:
    if b>0:
        return a + multiply(a, b-1)
    if b<0:
        return -a + multiply(a, b+1)
    if b==0:
        return 0
    

def deep_reverse(a_list: list) -> list:
    if len(a_list) == 0:
        return []
    if isinstance(a_list[0], list):
        return deep_reverse(a_list[1:]) + [deep_reverse(a_list[0])]
    else:
        return deep_reverse(a_list[1:]) + [a_list[0]]