# Tan-Tastic Equation

In this challenge, we have to figure out a mathematical expression from the given cyphertext and then evaluate it for the provided values to ultimately obtain the flag.

**Author** - 1C3_B34R

**Points** - 50

### Files provided:
- `eqn.txt` A text file containing an encrypted string.
- `coordinates.txt` A text file containing a set of coordinates seperated by new-lines.

### Analysing the files

We are given two text files namely `eqn.txt` and `coordinates.txt`. Starting form the file `eqn.txt` we first check its text content:

```bash
$ cat eqn.txt
```
```
eSA9ICggZmxvb3IoIHx0YW4oeCl8ICogMTAwMCApICkgJSAyNTY=
```

We can see from the output that the file contains an encrypted cyphertext. We can use cypher identifier tools like [cyberchef.io](https://cyberchef.io) or [dcode.fr](https://dcode.fr/en) to identify the cypher *or* we can judge from its format that it is **Base64**. So straight away, we try to decode it using Base64 giving us:

```bash
$ base64 -d eqn.txt
```
```
y = ( floor( |tan(x)| * 1000 ) ) % 256base64: invalid input
```
>There is an error at the end because the file has an extra unreadable 'Null' character which is invalid for base64.

Ignoring the error, we get the decoded mathematical eqn as `y = ( floor( |tan(x)| * 1000 ) ) % 256`

We can note that in the expression, we take the modulus of a seemingly random equation with *256* so the output of this equation ranges from 0 to 255 which is also the range of a 8 bit character. This indicates that the output of this expression likely represents a string.

Now, looking at the contents of the second file we get:

```bash
$ cat coordinates.txt
```
```
0.07336807223576997938
3.20998581450994846520
6.35058307089782569932
9.54765576060061427199
12.61981965838150365755
15.80713684646701011616
18.96355944653141989420
22.04060820533660347564
25.24477019114433318236
28.32977700276811106050
31.52103771542342158796
34.66757271170636300894
37.80224462779982985694
40.93591574715033942766
44.03175678046515173492
47.17733884786922260446
50.36069370791971522294
53.52206558355997145782
56.66069672704226434234
59.73972004841411376219
62.93102665031390330341
66.09435309460917551405
69.23988565088075120002
```

As the name suggests, these values represents a set of x-coordinates at which, we have to evaluate the obtained expression. This can be done by writing a python script, giving appropriate path of the file as follows:

<a id="code"></a>

```py
import math
x=[0]*23
with open('/path/to/coordinates.txt') as coordinates:
    c=coordinates.readlines()
    for i in range(23):
        x[i]=float(c[i])

for i in range(23):
    print(math.floor(abs(math.tan(x[i]))*1000)%256, end=" ")
```

On executing this pytjon code, we get the predicted output of a lis of numbers in the range of 0-255:

```
73 68 67 123 53 99 114 49 112 55 105 110 103 95 49 53 95 115 112 49 99 121 125
```

Finally we convert these values into there corresponding ASCII characters using [cyberchef.io](https://cyberchef.io) to get the flag:

```
IDC{5cr1p7ing_15_sp1cy}
```

## Solution Walkthrough

**Step One** - Download both the files in a desired location.

**Step Two** - Use base64 to decode the `eqn.txt` file to obtain mathematical expression.

**Step Three** - Write a [python code](#code) to evaluate the same expression using values given in `coordinates.txt`.

**Step Four** - Copy the output and convert into ASCII using cyberchef to get the flag.

### Final flag : 
`IDC{5cr1p7ing_15_sp1cy}`

## Key Concepts

- Identifying and decoding Base64
- Understanding and implementing Mathmatical expressions in programming.
