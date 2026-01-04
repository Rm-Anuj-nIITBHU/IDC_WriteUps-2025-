# A Simple Math Challenge

In this challenge we have to perform reverse engineering on a compiled program to obtain the hidden flag.

**Author** - NotoAmen

**Points** -100

### Files provided:
- `gojowon.exe` A windows executable file.

### Analysing the files

We first confirm the file type of the program using the `file` command:
``` bash
$ file gojowon.exe
```
```
gojowon.exe: PE32+ executable (console) x86-64, for MS Windows
```
This is a PE32+ executable. **PE** stands for '**Portable Executable**' and it is the most commmon format of executables for windows which is also the format used for most common malwares. Also it says PE32+ where 32+ indicates 64bit which means that it can be run on any windows system with a 64bit architecture. We can attempt to run it either on a `vm` or a sandbox environment like `wine`. On executing it with wine we get:
```bash
$ wine gojowon.exe
```
```
=== 10,000-Round x^2 Gauntlet ===
For each round i from 1 to 10000, you will be given x = i.
You must respond with x^2 within 5 ms, or fail.

1
1
Too slow at round 1. Used 3602.776 ms (limit 5.000 ms).
```

This program gives us an intentionally impossible challenge of entering the cube of a random number within a time frame of 5 milliseconds 1000 times in a row. This means that we have to extract the flag by analysing the program.

So we use a decompiler program named '**ghidra**'. Ghidra is a tool which makes an attempt at guessing the internal structure of a compliled program which in reality is impossilble to reverse. We can either download ghidra from its official [github repo](https://github.com/NationalSecurityAgency/ghidra) or use the [dogbolt.org](https://dogbolt.org) website to use it.

In the decompiled code provided to us by ghidra, we can find a main function which looks like this:

```c
int __cdecl main(int _Argc,char **_Argv,char **_Env)
{
  byte *pbVar1;
  byte *pbVar2;
  int iVar3;
  uint uVar4;
  FILE *pFVar5;
  longlong lVar6;
  int param1;
  double dVar7;
  double dVar8;
  int local_ac;
  longlong local_a8;
  int local_a0;
  undefined1 local_93;
  
  param1 = 1;
  __main();
  pFVar5 = (FILE *)__acrt_iob_func(1);
  setvbuf(pFVar5,(char *)0x0,4,0);
  puts("=== 10,000-Round x^2 Gauntlet ===");
  printf("For each round i from 1 to %d, you will be given x = i.\n",10000);
  printf("You must respond with x^2 within %.0f ms, or fail.\n\n",5.0);
  do {
    printf("%d\n",param1);
    clock_gettime(1,&local_a8);
    dVar7 = (double)local_a0;
    dVar8 = (double)local_a8;
    iVar3 = scanf("%d",&local_ac);
    if (iVar3 != 1) {
      printf("Invalid input. Game over at round %d.\n",param1);
      return 0;
    }
    clock_gettime(1,&local_a8);
    dVar7 = ((double)local_a0 * 1e-09 + (double)local_a8) - (dVar7 * 1e-09 + dVar8);
    if (0.005 < dVar7) {
      printf("Too slow at round %d. Used %.3f ms (limit %.3f ms).\n",param1,dVar7 * 1000.0,5.0);
      return 0;
    }
    if (local_ac != param1 * param1) {
      printf("Wrong answer at round %d. Expected %d, got %d.\n",param1,param1 * param1,local_ac);
      return 0;
    }
    param1 = param1 + 1;
  } while (param1 != 0x2711);
  lVar6 = 0;
  uVar4 = 0xc0ffee12;
  do {
    uVar4 = uVar4 << 7 ^ uVar4;
    uVar4 = uVar4 ^ uVar4 >> 5;
    uVar4 = uVar4 * 8 ^ uVar4;
    pbVar1 = &perm.1 + lVar6;
    if (0x14 < *pbVar1) {
      return 0;
    }
    pbVar2 = &enc_flag.0 + lVar6;
    lVar6 = lVar6 + 1;
    *(byte *)((longlong)&local_a8 + (ulonglong)*pbVar1) = *pbVar2 ^ (byte)uVar4;
  } while (lVar6 != 0x15);
  local_93 = 0;
  usleep(50000);
  printf("\nAll %d rounds cleared.\n",10000);
  printf("FLAG: %s\n",(char *)&local_a8);
  pFVar5 = (FILE *)__acrt_iob_func(1);
  fflush(pFVar5);
  return 0;
}
```

We can see that the entire former half of the function defines the same Math challenge which we faced on executing it which is impossible to defeat while the latter half is the code that decodes the flag and then prints but it gets executed only if the game is completed successfully.

The algorithm for decoding the flag has multiple steps. At first it declares a random 32bit variable, let's call it **key**, and then performs a series of operations in a loop repeating 21 times:

```c
uVar4 = uVar4 << 7 ^ uVar4;
uVar4 = uVar4 ^ uVar4 >> 5;
uVar4 = uVar4 * 8 ^ uVar4;
```

In the loop, it takes each character of a predefined variable named `enc_flag` and xors it with the last 8 bytes of **key** (typecast using the (byte) keyword) that gets modified after each iteration.

It then stores the computed char in a local variable named `local_a8` at indices defined by another predefined array of indices called `perm` indicating that it is a permutation table to decide the order of indices.

Hence all we need to do now is find the `enc_flag` and `perm` data values and rewrite the algorithm from scratch the to obtain the original flag.

## Solution Walkthrough

**Step One** - Download the provided file in a desired location.

**Step Two** - Open Ghidra software and upload the file in a project. Now open it and click on 'Analyze'.

**Step Three** - Go to `Symbol Tree > Labels > enc_flag` and note its byte values. Do the same for `perm`.

**Step Four** - Open the main functiona and rewrite the same algorithm in any desired language. In c:

```c
#include <stdio.h>

int main(){
    int perm[21]={18, 6, 20, 8, 11, 12, 14, 13, 16, 7, 10, 3, 15, 17, 4, 1, 2, 19, 5, 0, 9};
    int enc_flag[21]={21, 57, 210, 209, 73, 239, 22, 187, 236, 203, 14, 243, 220, 187, 251, 175, 11, 195, 62, 224, 6};
    unsigned int u=3237998098;
    char flag[21];
    int l=0;

    do{
        u=(u << 7 ^ u);
        u=(u ^ u >> 5);
        u=(u * 8 ^ u);
        
        *(flag + (*(perm+l)))=(char)(*(enc_flag+l)^(char)u);
        l+=1;
    }while(l!=21);

    printf("%s", flag);
    return 0;
}
```
Run this program to get the flag as output:
```
IDC{haha_fast_eh_boi}
```
### Final flag : 
`IDC{haha_fast_eh_boi}`

## Key Concepts

- Using the **Ghidra** decompiling tool to reverse engineer a compiled program.
- Some basic knowledge of programming.