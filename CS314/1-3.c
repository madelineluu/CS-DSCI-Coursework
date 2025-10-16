#include <stdio.h>
#include <stdlib.h>

/* Suppose we number the bits in a 32-bit word from 0 (least
   significant) to 31 (most significant). Write code for the 
   following C function that will return 1 if x has at least 
   one bit with a value of 1 at an odd index, 0 otherwise. */

int oddBit(unsigned int x) {
    // Isolate odd bits: A -> 1010
    unsigned int mask = 0xAAAAAAAA;
    unsigned int x_odd = x & mask;

    // If at least one 1 in odd position, decimal value > 0. If true, return 1
    return x_odd != 0;
}

int main(int argc, char *argv[]) {
  if (argc == 2) {
    unsigned int x = strtoul(argv[1], NULL, 16);
    printf("oddBit(0x%X): %d\n", x, oddBit(x));
  } else {
    // TODO - add test cases here!
      printf("oddBit(0x1): %d\n", oddBit(0x1));
      printf("oddBit(0x2): %d\n", oddBit(0x2));
      printf("oddBit(0x3): %d\n", oddBit(0x3));
      printf("oddBit(0x4): %d\n", oddBit(0x4));
      printf("oddBit(0xFFFFFFFF): %d\n", oddBit(0xFFFFFFFF));
      printf("oddBit(0xAAAAAAAA): %d\n", oddBit(0xAAAAAAAA));
      printf("oddBit(0x55555555): %d\n", oddBit(0x55555555));
  }
  return 0;
}


