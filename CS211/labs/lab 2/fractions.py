from math import gcd

class Fraction:
    """class Fraction defines object that functions as fractions, 
    mathematically.
    Numerators and denominators must be non-negative integers. 
    Denominator cannot be 0.
    """

    def __init__(self, num, den):
        assert num >= 0 and den > 0 
        self.num = self.simplify().num
        self.den = self.simplify().den

    def __str__(self) -> str:
        return f"{self.num}/{self.den}"
    
    def __repr__(self) -> str:
        return f"Fraction({self.num},{self.den})"
    
    def __add__(self, other):
        return Fraction(self.num * other.den + other.num * self.den, self.den * other.den).simplify()

    def __mul__(self, other):
        return Fraction(self.num * other.num, self.den * other.den).simplify()

    def simplify(self):
        a_gcd = gcd(self.num, self.den)
        return Fraction(int(self.num/a_gcd), int(self.den/a_gcd))
    
