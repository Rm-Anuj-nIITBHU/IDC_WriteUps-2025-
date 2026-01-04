# Latina Ex Gone Missing

In this challenge, we have to translate a given string which is in a fictional script used used in the popular series '**The Mandalorian**'

**Author** - Aerex

**Points** - 50

### Files provided:
- `Notebook_pic.png` An image file showing the string to be translated.

### Analysing the files

The image a single line of text in a language that cannot be understood directly at all.

![Notebook_pic.png](Assets/Notebook_pic.png)

It is obvious that it is in an unknown language which we have to figure out and then translate. Since it is hinted that the challenge is related to the very popular 2019 Star Wars series '**The Mandalorian**', the language might possibly from this series as it is very common for such fictional movie-series franchises to have their own well defined languages to be used in them.

The Mandalorian series features many languages and as can be seen from its Wikipedia page (Or somwthing fans of the series would already know). We can go through the [wikipedia](https://en.wikipedia.org/wiki/Languages_in_Star_Wars) page for all the languages used in Star Wars and match the characters of their scripts with the ones given in the image to identify the language.

We can quickly identify the language to be one named **Mando'a** which was most heavily used in The Mandalaorian. The script for the Mando'a language is given on the wikipedia page and is as follows:

![Mando'a language script](Assets/Mandalorian_alphabet_updated.svg.png)

From this alphabet we can match the letters manually to retrieve the translated string and finally try variations with small and capital letters to find the correct flag.

## Solution Walkthrough

**Step One** - Visit the [wikipedia](https://en.wikipedia.org/wiki/Languages_in_Star_Wars) page on languages used in Star Wars.

**Step Two** - Match the letters to find find the right language i.e. **Mando'a**.

**Step Three** - Manually map each of the characters given in the image using the alphabet to find the string.

**Step Four** - Write the string in all small letters and add an underscore '_' in between each word to find the exact flag.

### Final flag : 
`IDC{i_l0v3_m4nd4l0r14n5_n07_y0u}`

## Key Concepts

- Using a fictional language to encode/decode a message making it difficult to intercept.