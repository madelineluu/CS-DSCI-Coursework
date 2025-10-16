#include <stdio.h>
#include <stdlib.h>

void printBytes(unsigned char *start, int len) {
    /* Prints data byte by byte from location in memory.

    Parameters:
    * start: Pointer to starting address of data to be printed
    * len: length of data in bytes

    Output:
    * Prints bytes incrementally as they are stored in memory as 2-digit hex value
    * No return value
*/

    for (int i = 0; i < len; ++i) {
        printf(" %.2x", start[i]);
    }
    printf("\n");
}

void printInt(int x) {
    printBytes((unsigned char *) &x, sizeof(int));
}

/* printInt represents the int with Little-endian system, with 
   least significant bytes first
   */

void printFloat(float x) {
    printBytes((unsigned char *) &x, sizeof(float));
}

/* printFloat represents the float with a different format 
   (not binary, decimal nor hex). Format seems consistent with
   IEEE 754 system discussed in class.
*/

int main() {
    // Test printInt and printFloat with sample values

    int intValue = 1;
    printf("Integer: %d\n", intValue);
    printInt(intValue);

    intValue = 256;
    printf("Integer: %d\n", intValue);
    printInt(intValue);


    float floatValue = 1.0f;
    printf("Float: %.1f\n", floatValue);
    printFloat(floatValue);

    floatValue = -3.45;
    printf("Float: %.2f\n", floatValue);
    printFloat(floatValue);

    return 0;
}
