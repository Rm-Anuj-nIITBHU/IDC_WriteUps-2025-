# Grab the Maguc

In this challenge, we have to find the flag hidden in a huge number of text files with random scattered text.

**Author** - Sexa

**Points** - 50

### Files provided:
- `stuff.zip` A zip file containing the text files.

### Analysing the files

On extracting the ZIP file, we get a folder named 'stuff' which further contains a large number of text files and a large number of folders that further contain more text files in a tree like structure. This makes it impossible for us to check the content of each files to find the flag.

We can list the files sorted by time to see that a few of them were modified more recently than the remaining. On checking the contents of these files, we can find fake flags:

```bash
$ ls -l -t stuff/stuff
```
```
drwxrwxr-x 3 amit amit 4096 Oct  9 11:02 folder_xtshijybzy
drwxrwxr-x 3 amit amit 4096 Oct  9 11:01 folder_yyocxcaojm
drwxrwxr-x 3 amit amit 4096 Oct  9 11:01 folder_wxwuccjcgo
drwxrwxr-x 3 amit amit 4096 Oct  9 11:00 folder_oujhxaidup
drwxrwxr-x 2 amit amit 4096 Oct  9 11:00 folder_bhqrhqawuy
-rw-rw-r-- 1 amit amit  108 Oct  9 10:59 gwkbakqqr.txt
-rw-rw-r-- 1 amit amit  104 Oct  9 10:59 acurqdgqyoi.txt
drwxrwxr-x 3 amit amit 4096 May  3  2020 folder_xmhgnljztz
drwxrwxr-x 3 amit amit 4096 May  3  2020 folder_xncqtawnlz
drwxrwxr-x 3 amit amit 4096 May  3  2020 folder_ykefifmclf
drwxrwxr-x 3 amit amit 4096 May  3  2020 folder_ywdgheanll
drwxrwxr-x 3 amit amit 4096 May  3  2020 folder_yxrogskwkf
drwxrwxr-x 3 amit amit 4096 May  3  2020 folder_zcnvekqcsp
...
```

```bash
$ cat -E gwkbakqqr.txt acurqdgqyoi.txt
```
```
clear. Worlds have been devastated. Even we humans have achieved the dubious technical IDC{B4Ba_i5_4_b4TaRd}arm may be produced by the close gravitational encounter of two galaxies, each of course IDC{fake_FILAG}
```

This indicates that the flag must be in one of the files directly in text form, without any encoding. We need to check for every occurance of a flag in each of the files in the folder or its subfolders and so on. For this, we can use the `grep` command with the `-r` flag which makes it do a recursive search in all of the files contained in the folder at all levels.

```bash
$ grep -r 'IDC'
```
```
gwkbakqqr.txt:clear. Worlds have been devastated. Even we humans have achieved the dubious technical IDC{B4Ba_i5_4_b4TaRd}
folder_bhqrhqawuy/mlztxakhaoe.txt:relatively trivial adjustments. The farther in the past such an event is, the more powerful IDC{Th3_stUff_i5_W33d}
folder_xtshijybzy/folder_ciinwksnzo/folder_bomnvnzfcj/folder_cxccmvdzkc/webpvztednctgnklilcnpsa.txt:between spiral arms. IDC{3ast_0r_weSt_Gh47s_4re_the_best}
folder_oujhxaidup/folder_evynhrvjky/folder_twuipgnfgw/folder_fjykjmkood/xxqajctkzgmomeeqmadet.txt:Holland, represent an extension of human vision to the realms of the very small and the IDC{d0n7_TelL_SEXA_that_stuff_is_W33d}
folder_wxwuccjcgo/folder_qhauifbdmw/file_nbfvelpgupfuacdzldgn.txt:he accordingly devised a theory of the phases of the Moon. This doctrine was so dangerous IDC{M0DIHHHHHHHHHHHH_jiiiiiiiiiii_ki_nagri}
folder_pmbymkjcya/folder_cawigcwvgv/folder_ltdayfmktr/folder_fnpfclfyee/whzxrpivpqld.txt:information on the record will last a billion years. Genes and brains and books encode IDC{gr3p_tO_gr4B_7h3_m4g1c}
acurqdgqyoi.txt:arm may be produced by the close gravitational encounter of two galaxies, each of course IDC{fake_FILAG}
folder_yyocxcaojm/folder_ylpgmqszzg/file_tztcpwfqshdlpkrih.txt:Lao-tse in China, the Jewish prophets in Israel, Egypt and Babylon, and Gautama Buddha in India. It is hard IDC{M40_zadoNg_i5_7he_best}

```

This shows that there are actually a bunch of strings that are in the format of the flag and all but one of these should be fake. 

Now, we can either enter each of the flag manually to find the right one, or instead we can do a little more analysis and check that all the fake flags belong to files that were modified recently, while only one of these i.e. `folder_pmbymkjcya/folder_cawigcwvgv/folder_ltdayfmktr/folder_fnpfclfyee/whzxrpivpqld.txt`, existed since the creation of this archive which must be the file that contains the real flag.

## Solution Walkthrough

**Step One** - Download the provided zip file and extract it in a desired location.

**Step Two** - Open terminal and head to the folder using the `cd` command.

**Step Three** - Use the following `grep` command to output all occurrances of the flag format in all the files in the folder:

```bash

$ grep -r 'IDC'
```

**Step Four** - Try each of the flags to find the real one.

### Final flag :

`IDC{gr3p_tO_gr4B_7h3_m4g1c}`

## Key Concepts

- Using `grep` command to find a string in a large number of text files.