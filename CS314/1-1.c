#include <stdlib.h>
#include <stdio.h>

/* Suppose we number the bytes in a 32-bit word from 0 (least significant) to 3 (most significant). 
Write code for the following C function that will return an unsigned int consisting of bytes 3 through 
1 from x and byte 0 from y.
 */

unsigned int combine (unsigned int x, unsigned int y) {
    // Mask out only bytes 3 to 1 with 0xFFFFFF00
    unsigned int a = x & 0xFFFFFF00;  
    
    // Extract only byte 0 from y with 0x000000FF mask
    unsigned int b = y & 0x000000FF;

    // Combine the parts
    return a | b;
}

int main(int argc, char *argv[]) {
  if (argc == 3) {
    unsigned int x = strtoul(argv[1], NULL, 16);
    unsigned int y = strtoul(argv[2], NULL, 16);
    printf("combine(0x%X, 0x%X): 0x%X\n", x, y, combine(x, y));
  } else {
    // TODO - add test cases here!
      printf("combine(0x12345678, 0xABCDEF12): 0x%08X\n", combine(0x12345678, 0xABCDEF12));
      printf("combine(0xABCDEF12, 0x12345678): 0x%08X\n", combine(0xABCDEF12, 0x12345678));

  }
  return 0;
}
