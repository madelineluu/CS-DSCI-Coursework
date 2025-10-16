"""Closed intervals of integers
Madeline Luu, 2024-4-3, CS 211"""

class Interval:
    """An interval [m..n] represents the set of integers 
    from m to n."""

    def __init__(self, low:int, high:int):
        """Interval(low, high) represents the interval [low...high]"""
        self.low = low
        self.high = high

        if self.low > self.high:
            raise ValueError
        
    def contains(self, i: int) -> bool:
        """Integer i is within the closed interval"""
        return self.low <= i <= self.high

        
    def overlaps(self, other: "Interval") -> bool:
        """i.overlaps(j) if i and j have some elements in common"""
        min = self.low
        max = self.high
        return other.contains(min) or other.contains(max)
    

    def __eq__(self, other: "Interval") -> bool:
        """Intervals are equal if they have the same low and high bounds"""
        return self.low == other.low and self.high == other.high
    
    
    def join(self, other: "Interval"):
        """Create a new Interval that contains the union of elements
        in self and other.
        Precondition: self and other must overlap
        """
        list = [self.low, self.high, other.low, other.high]

        assert(self.overlaps(other) or other.overlaps(self))
        return Interval(min(list), max(list))