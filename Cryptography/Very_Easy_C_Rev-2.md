# Very Easy C Rev-2

In this challenge, we reverse an encryption to obtain original flag from the encrypted text.

**Author** - MarshmalloQi

**Points** - 100

### Resources provided:
- `main.c` having the encryption algorithm.
- `data.bin` containing the output of the program.

### Analysing the files

`main.c` file contains the code-
``` c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define redacted "IDC{7357_FL4G}"

char *solve(char *inp, int len){    
    unsigned int key = 0xdeadbeaf;
    for (int i = 0; i < len; ++i){
        inp[i] = inp[i] ^ (key & 0xFF);
        key = (key >> 1) | (key << 31);
    }
    
    return inp;
}

char *solve_2(char *inp, char inp_2, int len){
  char *stng = (char *)malloc(len + 1);
  
  for(int i=0;i<len;i++){
    stng[i] = inp[i]; 
    stng[i] = stng[i]^inp_2;
  }
  stng[len] = '\0';
  return stng;
}


void write(char *stng, int len){
  FILE *fptr;
  fptr = fopen("data1.bin", "wb");
  size_t w = fwrite(stng, 1, len, fptr);
  fputc('\0', fptr);
  fclose(fptr);
}

int main(){
    char str[] = redacted;
    int len = 34;
    char *enc = solve(str, len);
    char *enc_final = solve_2(enc, enc[5], len);  
    write(enc_final, len);
    return 0;
}

```

We see two main functions `solve()`-
``` c
char *solve(char *inp, int len){    
    unsigned int key = 0xdeadbeaf;
    for (int i = 0; i < len; ++i){
        inp[i] = inp[i] ^ (key & 0xFF);
        key = (key >> 1) | (key << 31);
    }
    
    return inp;
}
```
Which rotates a 32 bit integer value `0xdeadbeaf` once for each character of the input string i.e. 32 times and performs XOR operation on them

and `solve_2`-
```c
char *solve_2(char *inp, char inp_2, int len){
  char *stng = (char *)malloc(len + 1);
  
  for(int i=0;i<len;i++){
    stng[i] = inp[i]; 
    stng[i] = stng[i]^inp_2;
  }
  stng[len] = '\0';
  return stng;
}
```
which performs XOR on each character of input string with a key charcter `inp_2`.

We can see that the algorithm is composed only of XOR operations.

Since XOR is *commutative* and *associative* in nature, the order of applied operations doesn't matter and hence applying the same algorithm on the output string should give the flag.

But in the 'solve_2' a key character is used for which the character at 5th index is passed `char *enc_final = solve_2(enc, enc[5], len); `

Since we don't know the flag and hence the key character, we have to brute force this step with all 256 possible charcters.



## Solution Walkthrough

- **Step One** - We modify the code to take input from the file.
- **Step Two** - Add modify the line calling the solve_2 function to loop through all 8 bit chars as key and print all outputs.

Final code `main2` -
``` c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define redacted "IDC{7357_FL4G}"

char *solve(char *inp, int len){    
    unsigned int key = 0xdeadbeaf;
    key = (key << 1) | (key >> 31);
    for (int i = 0; i < len; ++i){
        inp[i] = inp[i] ^ (key & 0xFF);
        key = (key >> 1) | (key << 31);
    }
    
    return inp;
}

char *solve_2(char *inp, char inp_2, int len){
  char *stng = (char *)malloc(len + 1);
  
  for(int i=0;i<len;i++){
    stng[i] = inp[i]; 
    stng[i] = stng[i]^inp_2;
  }
  stng[len] = '\0';
  return stng;
}

int main(){
    char str[35];
    int len = 34;
    FILE *f=fopen("data.bin", "rb");
    fgets(str, 35, f);
    for(int i=0; i<35; i++){
        printf("%c", str[i]);
    }
    printf("\n");
    for(int i=0; i<255; i++){
        unsigned char p=(unsigned char)i;
        char *enc = solve(str, len);
        char *enc_final = solve_2(enc, p, len);

        printf("%c:%s\n\n", p, enc_final);
    }
    return 0;
}
```

We can find the required flag in the output.
![output of main2.c](Assets/Output_of_main2.png)

### Final flag : 
`IDC{1_l1k3_70_5l33p_bu7_d33db34f}`

## Key Concepts

- Knowledge of XOR operation and its nature.
- Basic c programming.