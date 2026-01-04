# All hail Agartha

Desc

**Author** - SEXA

**Points** - 100

### Files provided:
- [https://daily.iitbhucybersec.in/files/agartha/kirk.zip](https://daily.iitbhucybersec.in/files/agartha/kirk.zip) Link to the zip file `kirk.zip` 

### Analysing the files
We download the archived file and extract it giviing us `kirk.png` and the folder `__MACOSX` which is an extra folder that IOS creates while compressing files indicating that is was created on an Apple product and the creator was rich.

We try to open the image `kirk.png` but it turns out to be a corrupt image file indicating that it is not really a PNG file but something else instead.

We use the `file` command to check the file type:
```bash
$ file kirk.png
```
Output:
```text
kirk.png: Linux rev 1.0 ext4 filesystem data, UUID=82e5e445-421d-49d3-9a43-47fe100a8b4e (extents) (64bit) (large files) (huge files)
```

It is a mountable file for Linux which can be mouted just like a physical drive like USB, CD etc. To mount a it we use the following commands:

```bash
$ ls -l /dev/loop*                      # to check available loop devices
$ df -a                                 # to check which loops are in use
$ sudo losetup /dev/loop23 kirk.png
$ sudo mount /dev/loop23 /mnt           # to mount it to loop23(free in my case)
```
Now we open `/mnt/lost+found` as admin to inspect the recovered files, but it appears to be empty. This indicates that the mountable file was either corrupted or intentionally empty.

Then we use the `head` and `tail` commands to see its binary data.

```bash
$ head kirk.png
```
Output:
```
�
 �������ܧiܧi��S���i
                   <�"k���EBIӚCG�
�N/mnt/challengV�#�KrEݙ�g�]*j@
                              ��i
�!�  F ={��
           ����!#%�o��u��jW_�Wx"$�o�����Ɨ������	�
�
 �
������������������
```

```bash
$ tail kirk.png
```
Output:
```
rof. Luis Kim Sr.
Prof. Miguel Kim Sr.
Prof. Pedro Kim Sr.
Prof. Diego Kim Sr.
Prof. Santiago Kim Sr.
Prof. Andres Kim Sr.
Prof. Mateo Kim Sr.
Prof. Sebastian Kim Sr.
Prof. Alonso Kim Sr.
```

The output of the `tail` command indicates that the file contains readable data within itself and hence possibly the flag in its raw form as well.

Then we use the `strings` command to see contained strings:
```bash
$ strings kirk.png
```
Output:
```
/mnt/challenge
lost+found
lost+found
epstein_file.txt
/mnt/challenge
lost+found
Elon Musk
Jeff Bezos
Prince Andrew 
Bill Clinton
Donald Trump 
Alan Dershowitz 
Jean-Luc Brunel 
Ghislaine Maxwell
Jean-Luc Brunel
...
```

This prints thousands of names which must mean that the flag is hidden somewhere in the list of names and we must use the `grep` command to find it.

## Solution Walkthrough

**Step One** - Open terminal and change to drectory containing the `kirk.png` file.

**Step Two** - Use the `strings` command and pass its output to `grep` to find the right string:
```bash
$ strings | grep 'IDC'
```
Output:
```
IDC{tRuMp_Us3d_t33tH_w1th_biLl_cl1nt0n}
IDC{tH3_f1le5_c4n_n3Ver_Be_h1dD3n_fr0m_ag4rTha}
```

**Step Three** - Try both to find the right one.

### Final flag : 
`IDC{tH3_f1le5_c4n_n3Ver_Be_h1dD3n_fr0m_ag4rTha}`

## Key Concepts

- Mountable files for Linux and how to mount them.
- Using commands like `head`, `tail` and `strings` to find hidden content in a file's binary data.