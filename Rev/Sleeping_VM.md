# Sleeping VM

This challenge requires us to analyse an linux executable file to find the hidden flag.

**Author** - MarshmalloQi

**Points** - 150

### Files provided:
- `exe` An executable file with no extension.

### Analysing the files

At fisrt to find out what type of file it is, we use the `file` terminal command:
```bash
$ file exe
```
Output:
```text
exe: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=f9b339ce154e1628f3232d0b1cd25c8f05a93bd8, for GNU/Linux 6.1.0, not stripped
```

This means that the file is an ELF executable file that can be executed directly from the terminal. So we execute the file using the following commands:
```bash
$ chmod +x exe
$ ./exe
```

```
What DOES A DOES DO when it DOES a DOES DOES? 
SHould sleep ig
Choose:
A. Yes, you should sleep
B. No, let me try guessing
```

If we enter 'A', the program just exits while on entering 'B' it asks for a passphrase:

```
What DOES A DOES DO when it DOES a DOES DOES? 
SHould sleep ig
Choose:
A. Yes, you should sleep
B. No, let me try guessing
B
Enter passphrase: 
```

We try to enter different passphrases to observe that entering a longer passphrase gives more distorted output while single character passphrases output somewhat structured output;

```
AB:v{|DUJLK`H^QK
                   [`L
                      ss`LR
`YLW`^~B

A:OBE}lsurYqghr5bY16Yu5JJYu6k3Y`7unY??66gG{
```
To find the right passphrase, we could try different characters one-by-one or we could analyse the internal working of the program which is the right way.

So we use **ghidra**, a decompiling tool to predict the code of a compiled executable program.

On analysing with ghidra we find a `main` function -
```cpp
undefined8 main(void)

{
  char cVar1;
  int iVar2;
  undefined4 uVar3;
  size_t sVar4;
  long in_FS_OFFSET;
  char local_58 [72];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  do {
    cVar1 = call_me();
    do {
      iVar2 = getchar();
      if (iVar2 == 10) break;
    } while (iVar2 != -1);
    if (cVar1 == 'A') {
                    /* WARNING: Subroutine does not return */
      exit(0);
    }
    if (cVar1 == 'B') {
      printf("Enter passphrase: ");
      fgets(local_58,0x40,stdin);
      sVar4 = strcspn(local_58,"\n");
      local_58[sVar4] = '\0';
      sVar4 = strlen(local_58);
      uVar3 = run_vm((long)local_58,(int)sVar4);
      decrypt_and_print((byte)uVar3);
      if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
        __stack_chk_fail();
      }
      return 0;
    }
    printf("\nTry again the allowed input is A or B only\nplease hurry I need to sleep");
  } while( true );
}
```

Here we can see that the code first generates a key `uVar3` from our input using the function `run_vm` and then passes that key to the `decrypt_and_print` function.

The `run-vm` function is very complicated and difficult to read so we directly go to the `decrypt_and_print` function:

```cpp
void decrypt_and_print(byte param_1)

{
  int local_c;
  
  printf("Flag: ");
  for (local_c = 0; local_c < flag_len; local_c = local_c + 1) {
    putchar((uint)(enc_flag[local_c] ^ param_1));
  }
  putchar(10);
  return;
}
```

This function simply takes each character of a predefined encoded string `enc-flag`, does an XOR with the passed key byte `param_1` and then prints it. We find the `enc_flag` value directly from ghidra.

Since we dont know the key byte, we can simply use **XOR_bruteforce** tool from **cyberchef.io** to get the flag.


## Solution Walkthrough

There are two ways to solve this challenge:

### Solution 1:

**Step One** - Open ghidra and upload the `exe` file.

**Step Two** - Open the file and click on 'Analyse'.

**Step Three** - Go to `Symbol tree > LABELS > enc_flag` and copy the byte-wise value which should look like `7c 71 76 4e 5f 40 46 41 ...` and so on. These are the bytes in *hex*.

**Step Four** - Go to [cyberchef.io](https://cyberchef.io), paste the values and use the recipe `From hex > XOR Brute Force` and look for the flag in the output:

```
...
Key = 33: OBE}lsurYqghr5bY16Yu5JJYu6k3Y`7unY??66gG{
Key = 34: HEBzktru^v`ou2e^61^r2MM^r1l4^g0ri^8811`@|
Key = 35: IDC{just_want3d_70_s3LL_s0m5_f1sh_9900aA}
Key = 36: JG@xivpw\tbmw0g\43\p0OO\p3n6\e2pk\::33bB~
Key = 37: KFAyhwqv]uclv1f]52]q1NN]q2o7]d3qj];;22cC.
Key = 38: DINvgx~yRzlcy>iR:=R~>AAR~=`8Rk<~eR44==lLp
...
```

### Solution 2:

**Step One** - Open the terminal and use `cd` to change go to the directory containing the file.

**Step Two** - Run the file using the commands:
```bash
$ chmod +x exe
$ ./exe
```

**Step Three** - Chose option 'B' and try different single byte characters to find the right one a to get the flag as output.

```
What DOES A DOES DO when it DOES a DOES DOES? 
SHould sleep ig
Choose:
A. Yes, you should sleep
B. No, let me try guessing
B
Enter passphrase: G
Flag: IDC{just_want3d_70_s3LL_s0m5_f1sh_9900aA}
```


**Note:** The flag for this challenge is system dependent so it would be different in case of others.

### Final flag : 
`IDC{just_want3d_70_s3LL_s0m5_f1sh_9900aA}`

## Key Concepts

- Using decompiler software like ghidra to analyse the internal working of a compiled ELF file.
- Using decrypting tools like [Cyberchef](https://cyberchef.io) for decoding.