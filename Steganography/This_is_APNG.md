# This is APNG

In this challenge we have to analyse the frame-wise animation of a file of APNG format to find the flag.

**Author** - Sexa

**Points** - 50

### Files provided:
- `p3p3.png` A png file that is animated.

### Analysing the files

We have been provided the file named `p3p3.png` which in first look, seems lke a normal `png` file but on opening it, appears as an animated slideshow. This format is what is called as '**APNG**' which stands for **Animated Portable Network Graphics** which is an extension to the pre-existing PNG format allowing it to be animated.

<img src="Assets/p3p3.png" width="300px"/>

To analyse the animation of this APNG file, we can use the tool named 'APNGdisassmebler' that disassembles the APNG into eahc of its frames along with the data for its animation.

We can install 'APNGdisassembler' using the following command:

```bash
$ sudo apt install apngdis
```

After the package is installed, we can directly use it by heading to the directory that contains our file `p3p3.png` and then run the following command:

```bash
$ apngdis p3p3.png
```
```
APNG Disassembler 2.9

Reading 'p3p3.png'...
extracting frame 1 of 22
extracting frame 2 of 22
extracting frame 3 of 22
extracting frame 4 of 22
extracting frame 5 of 22
extracting frame 6 of 22
extracting frame 7 of 22
extracting frame 8 of 22
extracting frame 9 of 22
extracting frame 10 of 22
extracting frame 11 of 22
extracting frame 12 of 22
extracting frame 13 of 22
extracting frame 14 of 22
extracting frame 15 of 22
extracting frame 16 of 22
extracting frame 17 of 22
extracting frame 18 of 22
extracting frame 19 of 22
extracting frame 20 of 22
extracting frame 21 of 22
extracting frame 22 of 22
all done
```

This output indicates that the APNG was successfully disassembled into its frames in the same directory as the original file. We can head to the directory and see that it has created a separate `png` file and also a text file for each of the frame. To avoid confusion, we can create a new folder named 'p3p3 frames' (say) and move the files into it.

On checking the contents of the text file, we can find this:

```bash
$ cat apngframe01.txt apngframe02.txt
```
```
delay=73/1000
delay=68/1000
```

This indicates that each of the text files actually contains the delay or duration of each of the frame of the animation. We can note down each of the delay values manually by using `grep` command to output content of each file sorted by file name:

```bash
$ grep -o -r "delay=.*/1000" | sort
```
```
apngframe01.txt:delay=73/1000
apngframe02.txt:delay=68/1000
apngframe03.txt:delay=67/1000
apngframe04.txt:delay=123/1000
apngframe05.txt:delay=112/1000
apngframe06.txt:delay=51/1000
apngframe07.txt:delay=80/1000
apngframe08.txt:delay=101/1000
apngframe09.txt:delay=95/1000
apngframe10.txt:delay=116/1000
apngframe11.txt:delay=72/1000
apngframe12.txt:delay=105/1000
apngframe13.txt:delay=53/1000
apngframe14.txt:delay=95/1000
apngframe15.txt:delay=105/1000
apngframe16.txt:delay=115/1000
apngframe17.txt:delay=95/1000
apngframe18.txt:delay=52/1000
apngframe19.txt:delay=80/1000
apngframe20.txt:delay=78/1000
apngframe21.txt:delay=71/1000
apngframe22.txt:delay=125/1000
```

This gives us the list of numbers as `73 68 67 123 112 51 80 101 95 116 72 105 53 95 105 115 95 52 80 78 71 125`. This looks like the ASCII code for characters since all of these fall in the readble character range.

So, we finally use [Cyberchef](https://cyberchef.io) to convert the numbers from decimal to get the final flag.

## Solution Walkthrough

**Step One** - Download the provided `png` file.

**Step Two** - Use `apngdis` command line tool to disassemble the APNG frames along with their delay timing.

**Step Three** - Note down the delay of each frame.

**Step Four** - Use [Cyberchef](https://cyberchef.io) to convert the numbers from decimal to ASCII.

### Final flag : 
`IDC{p3Pe_tHi5_is_4PNG}`

## Key Concepts

- **APNG** files and their structure.