#include <stdio.h>
#include <stdlib.h>

/* Suppose we again number the bytes in a 32-bit word from 0 
   (least significant) to 3 (most significant). Write code for
   the following C function that will return an unsigned int
   such that byte i of x is replaced by byte b.
   */

unsigned int replace (unsigned int x, int i, unsigned char b) {
    // Left shift index i by 3 to get shift amount (2^3 = 8)
    unsigned int shiftAmount = i << 3;

    // Left shift byte b by shiftAmount to align 
    unsigned int shiftedB = b << shiftAmount;
    
    // Create mask isolating ith byte
    unsigned int mask = ~(0xFF << shiftAmount);

    // Extract x part
    unsigned int x_part = x & mask;

    // Combine x part and shifted b
    return x_part | shiftedB;
}

int main(int argc, char *argv[]) {
  if (argc == 4) {
    unsigned int x = strtoul(argv[1], NULL, 16);
    int i = strtol(argv[2], NULL, 10);
    unsigned char b = (unsigned char)strtoul(argv[3], NULL, 16);
    printf("replace(0x%X, %d, 0x%X): 0x%X\n", x, i, b, replace(x, i, b));
  } else {
    // TODO - add test cases here!
      printf("replace(0x12345678, 3, 0xAB): %X\n", replace(0x12345678, 3, 0xAB));
      printf("replace(0x12345678, 2, 0xAB): %X\n", replace(0x12345678, 2, 0xAB));
      printf("replace(0x12345678, 1, 0xAB): %X\n", replace(0x12345678, 1, 0xAB)); 
      printf("replace(0x12345678, 0, 0xAB): %X\n", replace(0x12345678, 0, 0xAB));
  }
  return 0;
}


