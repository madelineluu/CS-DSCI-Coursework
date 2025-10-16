""" Lab 06 BinaryNumbers
    Harsha Siddagangaiah
"""
from typing import List

class BinaryNumber:

    def __init__(self, bits: List[int]):
        self.bits = bits

    def __str__(self):
        return f'{self.bits}'

    def __or__(self, other):
        assert len(self.bits) == len(other.bits)
        or_bit = [1 if self.bits[i]==1 or other.bits[i]==1 else 0 for i in range(len(self.bits))]
        return BinaryNumber(or_bit)

    def __and__(self, other):
        assert len(self.bits) == len(other.bits)
        and_bit = [1 if self.bits[i]==1 and other.bits[i]==1 else 0 for i in range(len(self.bits))]
        return BinaryNumber(and_bit)


    def left_shift(self):
        self.bits.pop(0)
        self.bits.append(0)

    def right_shift(self):
        self.bits.insert(0, 0)
        self.bits.pop()

    def extract(self, start: int, end: int):
        assert 0 <= start < end and start < end <= len(self.bits)
        
        bit_start = len(self.bits) - start - 1
        bit_end = len(self.bits) - end - 1
        # create mask bitstring that contains 1s in the positions between start and end
        mask_bits = [1 if bit_end <= i <= bit_start else 0 for i in range(len(self.bits))]    
        mask = BinaryNumber(mask_bits)    
        
        # original & mask
        extracted = self & mask

        # right shift up to start position
        for i in range(start):
            extracted.right_shift()

        return extracted


if __name__ == "__main__":
    # execute and verify

    bn = BinaryNumber([1, 0, 1, 0, 1])
    bn2 = BinaryNumber([1, 1, 1, 0, 0])
    print("1st binary number =", bn)

    print("2nd binary number =", bn2)

    print("AND", bn & bn2)
    print("OR", bn | bn2)

    bn.right_shift()
    print("1st number right-shifted =", bn)

    bn.left_shift()
    print("1st number left-shifted =", bn)

    bn = BinaryNumber([1, 0, 0, 1, 0, 1, 1, 1])
    extracted = bn.extract(2, 4)
    print(extracted)
    