# Gordon's Silent Request

This challenge requires us to analyse file using bit plane slicing to find scattered flag.

**Author** - Sexa

**Points** - 50

### Files provided:
- `sexa_slicing.png` An image of a chef cutting bread.

### Analysing the files

The provided image shows the hands of a chef slicing bread:
![sexa_slicing](Assets/sexa_slicing.png)

The image does not appear to contains any information directly. We check its Exif data:

```bash
$ exiftools sexa_slicing.png
```
```
ExifTool Version Number         : 12.40
File Name                       : sexa_slicing.png
Directory                       : .
File Size                       : 1084 KiB
File Modification Date/Time     : 2025:11:30 21:07:45+05:30
File Access Date/Time           : 2026:01:02 20:26:22+05:30
File Inode Change Date/Time     : 2025:12:19 21:12:27+05:30
File Permissions                : -rw-rw-r--
File Type                       : PNG
File Type Extension             : png
MIME Type                       : image/png
Image Width                     : 1000
Image Height                    : 1000
Bit Depth                       : 8
Color Type                      : RGB with Alpha
Compression                     : Deflate/Inflate
Filter                          : Adaptive
Interlace                       : Noninterlaced
SRGB Rendering                  : Perceptual
Exif Byte Order                 : Big-endian (Motorola, MM)
Color Space                     : sRGB
Exif Image Width                : 1000
Exif Image Height               : 1000
Comment                         : IDC{Gord0n_is_7hE_GorDeN_oF_g0thaM}
Image Size                      : 1000x1000
Megapixels                      : 1.0
```

The exif data of the image seems to directly contain the flag `IDC{Gord0n_is_7hE_GorDeN_oF_g0thaM} but it is a fake flag. There is no other useful information in the exif data.

We can try to upload the image on [Aperi'Solve](https://www.aperisolve.com/) but it returns a *413 error* which is due to the large size of the image.

So we use another tool called [StegOnline](https://georgeom.net/StegOnline/upload) which is a great tool to analyse bit planes easily. We upload the image and click on '**Browse bit planes**'. Then look at each bit plane to find the flag hidden in pieces:

<img src="Assets/sexa_slice_3.png" width="300px"/><img src="Assets/sexa_slice_1.png" width="300px"/><img src="Assets/sexa_slice_2.png" width="300px"/>

## Solution Walkthrough

**Step One** - Download the image in a desired location.

**Step Two** - Upload the image on [StegOnline](https://georgeom.net/StegOnline/upload).

**Step Three** - *Browse bit planes* to find scattered flag.

### Final flag : 
`IDC{giV3_mE_4_5Lice_pWe4s3_uWu}`

## Key Concepts

- Steganography using bit plane slicing.