# Hunt-Series

This is a series of challenges that require us to extract data and find out different types of information from a single image using OSINT techniques. This Write-up covers all parts of the challenge.

**Author** - MarshmalloQi

**Points** - 90+100+100+100

## Index
- [Hunt-I](#hunt-i)
- [Hunt-II](#hunt-ii)
- [Hunt-III](#hunt-iii)
- [Hunt-IV](#hunt-iv)

### Files provided:
- `osint.jpg` An image file of a random location to identify.

## Hunt-I

### Analysis and solution

The image `osint.jpg` is a high quaity picture of what seems like a theatre or an auditorium hall, though no useful information can be drawn by simply looking at it.

<a id="osint"></a>
![Provided Image](Assets/osint.jpg)

In this part, we are asked for two things- **the city** and **the name of the place**. This means we have to somehow find the exact location of where the picture was taken.

Our first logical step is to analyse the **Exif Data** of the image file. Exif data is a type of metadata that a camera automatically attatches to an image at the time of its creation. To check the exif data of the image, we can use the `exiftool` command:

<a id="exif"></a>
```bash
$ exiftool osint.jpg
```
<details>
<summary>Exif Data of image</summary>

```
ExifTool Version Number         : 12.40
File Name                       : osint.jpg
Directory                       : .
File Size                       : 2.6 MiB
File Modification Date/Time     : 2025:12:15 23:04:54+05:30
File Access Date/Time           : 2025:12:23 15:40:40+05:30
File Inode Change Date/Time     : 2025:12:15 23:04:54+05:30
File Permissions                : -rw-rw-r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
Exif Byte Order                 : Little-endian (Intel, II)
Image Description               : None
Orientation                     : Horizontal (normal)
X Resolution                    : 72
Y Resolution                    : 72
Resolution Unit                 : inches
Y Cb Cr Positioning             : Co-sited
Exposure Time                   : 1/33
F Number                        : 1.9
Exposure Program                : Program AE
ISO                             : 2808
Sensitivity Type                : Unknown
Exif Version                    : 0220
Components Configuration        : Y, Cb, Cr, -
Shutter Speed Value             : 1/33
Aperture Value                  : 1.9
Brightness Value                : -2.4
Exposure Compensation           : 0
Max Aperture Value              : 1.9
Metering Mode                   : Center-weighted average
Light Source                    : Other
Flash                           : No Flash
Focal Length                    : 5.6 mm
Maker Note Unknown Text         : (Binary data 168 bytes, use -b option to extract)
Flashpix Version                : 0100
Color Space                     : sRGB
Exif Image Width                : 4080
Exif Image Height               : 3072
Interoperability Index          : R98 - DCF basic file (sRGB)
Interoperability Version        : 0100
Exposure Mode                   : Auto
Digital Zoom Ratio              : 1
Focal Length In 35mm Format     : 24 mm
Scene Capture Type              : Standard
GPS Latitude Ref                : North
GPS Longitude Ref               : East
Compression                     : JPEG (old-style)
Thumbnail Offset                : 1080
Thumbnail Length                : 18146
Profile CMM Type                : 
Profile Version                 : 4.3.0
Profile Class                   : Display Device Profile
Color Space Data                : RGB
Profile Connection Space        : XYZ
Profile Date Time               : 2025:12:13 18:08:40
Profile File Signature          : acsp
Primary Platform                : Unknown ()
CMM Flags                       : Not Embedded, Independent
Device Manufacturer             : Google
Device Model                    : 
Device Attributes               : Reflective, Glossy, Positive, Color
Rendering Intent                : Perceptual
Connection Space Illuminant     : 0.9642 1 0.82491
Profile Creator                 : Google
Profile ID                      : 61473528d5aaa311e143dfc93efaa268
Profile Description             : Display P3 Gamut with sRGB Transfer
Red Matrix Column               : 0.51512 0.2412 -0.00104
Green Matrix Column             : 0.29198 0.69225 0.04189
Blue Matrix Column              : 0.1571 0.06657 0.78407
Media White Point               : 0.9642 1 0.82491
Media Black Point               : 0 0 0
Red Tone Reproduction Curve     : (Binary data 40 bytes, use -b option to extract)
Green Tone Reproduction Curve   : (Binary data 40 bytes, use -b option to extract)
Blue Tone Reproduction Curve    : (Binary data 40 bytes, use -b option to extract)
Chromatic Adaptation            : 1.04788 0.02292 -0.05019 0.02959 0.99048 -0.01704 -0.00922 0.01508 0.75168
Profile Copyright               : Copyright (c) 2023 Google Inc.
Image Width                     : 4080
Image Height                    : 3072
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Aperture                        : 1.9
Image Size                      : 4080x3072
Megapixels                      : 12.5
Scale Factor To 35 mm Equivalent: 4.3
Shutter Speed                   : 1/33
Thumbnail Image                 : (Binary data 18146 bytes, use -b option to extract)
GPS Latitude                    : 30 deg 19' 52.02" N
GPS Longitude                   : 76 deg 23' 25.01" E
Circle Of Confusion             : 0.007 mm
Field Of View                   : 73.7 deg
Focal Length                    : 5.6 mm (35 mm equivalent: 24.0 mm)
GPS Position                    : 30 deg 19' 52.02" N, 76 deg 23' 25.01" E
Hyperfocal Distance             : 2.37 m
Light Value                     : 2.1

```
</details>

We can see that there is actually a lot of information provided to us about the image in the first place including the location itself in the form of **latitudes** and **longitudes**.

```
GPS Latitude                    : 30 deg 19' 52.02" N
GPS Longitude                   : 76 deg 23' 25.01" E
```
```
GPS Position                    : 30 deg 19' 52.02" N, 76 deg 23' 25.01" E
```

We can directly search the location on [Google Maps](https://maps.google.com) to find the exact place:

![The Place on Map](Assets/phul_cinema_map.png)

This location quite precisely coincides with the location of a place known as '**Phul Cinema Hall**' in the city **Patiala**, Punjab. This means that the place is indeed most certainly Phul Cinema Hall.

On trying some variations, we can the flag.

### Final flag : 
`IDC{PATIALA_PHUL_CINEMA}`

## Hunt-II

### Analysis and solution

This part again asks for two things, first-**Name of the Movie** and second-**Start time of the movie**. Now, neither the image itself nor the [Exif Data](#exif) of the file indicate the name of the movie. But what it does tell us is its date and time of creation which is indicated by the parameter:

```
File Modification Date/Time     : 2025:12:15 23:04:54+05:30
```

This shows that the file was created on **2025:12:15** at the time of 11:04 **P.M.** at night. This will help us in finding the right movie.

We head to the site [BookMyShow]() and search for **Phul Cinema: Patiala** to find the movie schedueles and timings where we can see that BookMyShow does not show past schedules and we could only see the schedule of after the date **2025:12:16**.

But we could still observe that the only movie continuously running in it at that time was the recently released '**Dhurandhar**" but there were 4 possible slots for its starting time.

We had to try each of the four timing slots in SS_MM__HH format to get the right answer which turned out to be **08:45 P.M.**

*(Note:This Write-up was made long after I completed the challenge and I did not make any records at the time of solving it. The unavailability of the right flag or a screenshot from that time makes me unsure of the exact answer. Hence for the time being, I am going to assume, from what I can remember now, that the correct timing was 08:45 P.M.)*

### Final flag:
`IDC{DHURANDHAR_00_45_20}`

## Hunt-III

The next two things that the third part asks for are **Nearest Landmark** and **The type of seat**. Firstly, for the nearest landmark, we go to google maps and visit the location of 'Phul Cinema, Patiala'. There we can find a few candidates for nearest landmark which are:

- **Smaller and less likely** -  
- Dhruv Institute
- Nagpal Dhaba

    etc

- **Most likely** - 
- Fountain Chowk (More visible and probably known to people)

Secondly, as for the type of seat, we can observe from the [image](#osint) itself that the person who took the picture is sitting farthest from the screenn and on a higher platform. Matching these features from the seat matrix from BookMyShow:

![Seat types of Phul Cinema](Assets/seat_types.png)

We can see that the seat type was almost certainly '**Diamond**'. We have thus, narrowed our search down to very few possiblilties. Trying these out with patience reveals the right flag.

### Final flag:
`IDC{FOUNTAIN_CHOWK_DIAMOND}`

## Hunt-IV

*Unfinished*

## Key Concepts

- Extracting the EXIF data of an image file.
- Finding appropriate sites to find information about a place e.g. Google Maps, BookMyShow.