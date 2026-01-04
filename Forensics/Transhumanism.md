# Transhumanism | The Secret Files | Opening Puffs

In the challenge we are required to analyse a given pdf file's data which contains another file hidden in its binary content and then use the hinted OpenPuff tool to recover the final flag.

**Author** - MarshmalloQi

**Points** - 100

### Files provided:
- [https://jmail.world](https://jmail.world) Link to a gmail duplicate site that contains the mails sent and recieved by JE.
- `data.pdf` which appears as an empty pdf file.

### Analysing  the files
The [Jmail](https://jmail.world) site is a simulation of gmail where you log in as *Jeffrey Epstein* and access all his mails. It was created by two independent developers named *Luke Igel* and *Riley Waltz* using the emails of JE that were made public. Although going through it doesn't provide any useful information about the challenge.

The `data.pdf` file is of size 19.2MBs but shows a single blank page on opening it which indicates the presence of hidden data. So we view it as a text file to analyse its data.

There could be binary data of another file hidden in binary contents of this file. We can use the binwalk command to find headers of other file types in abinary stream of a file:

```bash
$ binwalk data.pdf
```
```
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PDF document, version: "1.6"

```

Binwalk couldn't find any other file headers in the files binary data. We can also use the strings command to look for some identifiable data ourselves:
```bash
$ strings data.pdf
```
```
endstream
endobj
startxref
4576
%%EOF
 ftypisom
isomiso2avc1mp41
E.moov
lmvhd
trak
\tkhd
```

This shows that pdf file's content does not end at '%%EOF' where it should according to the pdf format and that it indeed has more data appended to it at the end. Moreover, the particular strings 'ftypeisom' and 'isomiso2avc1mp41' indicate that the appended data might be that of a video file.

We need to extract or carve this data to obtain the video file. We can use a hex editor to directly remove copy the video file data or rather remove the useless pdf data before it and then save the modified binary with an appropriate video file extension.

On opening the file using a *hex editor* like **101 editor** to view the file's binary data directly, we can find the data that wehad been It is the binary data of a video file which might contains the flag.

The video is an 'edit' on about the JE and Transhumanism case and does not contain any useful hint in itself. So, we use the last hint provided in the name of the challenge itsellf indicating the use of **OpenPuff** steganography tool to extract the flag from the files.

## Solution Walkthrough

**Step One** - Open the `data.pdf` file using a hex editor to view its binary data.

**Step Two** - Copy the contents of the file after the string `%%EOF` into a new file and save it with `.mp4` extension to view it as a video file.

**Step Three** - [Download](https://embeddedsw.net/OpenPuff_download.html) and run the OpenPuff software chose the 'unhide' option.

**Step Four** - Add the obtained video file as Carrier use the password `blowing_Bubba`, select `Mp4 (Stream)>Medium` in the bit selection options and click on 'Unhide!' - 

![Openpuff Decoding](Assets/openpuff_decoding%20.png)

**Step Five** - Chose the dirctory to save the output file and open it to find the following email containing the flag.

![Email containing the flag](Assets/email_with_flag.png)

### Final flag : 
`IDC{s3cr3t5_w3r3_h1dd3n_911}`

## Key Concepts

- Analysing the binary data of a file to find hidden files or data.
- Using the OpenPuff Steganography tool to find hidden data in multimedia files.
