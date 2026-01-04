# My Cheater's Number

In this challenge we have to obtain a phone number from an audio file of the dial tones of that number using the DTMF decoder tool.

**Author** - SEXA

**Points** - 50

### Files provided:
- `cheater.wav` An audio file containing dial pad sounds.

### Analysing the files

We can the audio file using any audio or video software like *VLC Media Player* and clearly hear the sounds made by a telephone dial pad when a number is dialed.

So we need to use a **DTMF** decoder to find the number. DTMF stands for **Dual Tone Multi-Frequency** which is a technique used by Telephone companies to process the keys dialed by a user.

Each key of the dial pad produces a sound containing a unique pair of frequencies which is sent via a voice channel. These frequencies are recieved by the system which then identifies the key.

We can search for a decoder on google to find many of them, one such being [dtmf.netlify.app](https://dtmf.netlify.app) to decode the key combination from the DTMF sounds.

## Solution Walkthrough

**Step One** - Download the provided audio file.

**Step Two** - Open the link [dtmf.netlify.app](https://dtmf.netlify.app) on your web browser.

**Step Three** - Upload the audio file and click on 'Decode' to obtain the number.

![Cheater's Number](Assets/cheaters_number.png)

### Final flag : 
`IDC{92348792342}`

## Key Concepts

- Concept of DTMF(Dual Tone Multi Frequency) used to identify keys from dial pad sounds.