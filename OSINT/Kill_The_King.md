# Kill The King

This challenge requires us to find the names of a famous person and his killer in related to the provided image.

**Author** - Aerex

**Points** - 100

### Files provided:
- `person.jpeg` Photo of a person who appears to be in the armed forces.

### Analysing the files

We are given a picture of a person from an army posing for the camera with others who have been cropped out which indicates that it is a part of a bigger photo.

![Photo of soldier](Assets/person.jpeg)

The challenge statement itself contains multiple hints to who the famous person could be-
- The place **Medellin** is mentioned which should be the place of origin of this famous person.
- "Dream of a football pitch, a giant dollhouse, a bar, a jacuzzi, and a waterfall" is mentioned.

Those, on doing a google search, are found to be the characteristic features of the prison called **La Catedral** that the infamous drug cartel leader **'Pablo Escobar'** lived in for some time. Since Pablo Escobar also belonged to Medellin, this confirms that the famous person mentioned in the challenge is none other than him.

Now since the challenge talks about his death, a little more digging we find [this]() wikipedia article titled **"Death of Pablo Escobar"** which immediately features the complete picture that we were looking for.

![Death of Pablo Escobar](Assets/Death_of_Pablo_Escobar.jpg)

Alternatively we could also just upload the image on [Yandex](yandex.com) to find the original uncropped image along with the wikipedia article.

The next step would be to find the name of the person who *killed* Pablo Escobar.

Even though this as well as other articles suggest that there is no confirmed name as to whom the fatal shot belong, we still need a name.

He was killed in a crossfire between him, his bodyguard and Search Bloc, the Columbian Special Forces appointed especially to hunt and capture/kill Pablo Escobar. But there is no substantial evidence to prove who shot the fatal bullet.

The challenge also highlights the **COMMANDER** and according to wikipedia

>Its original commander was Colonel Hugo Martinez.

Which gives us a candidate name for Escobar's killer. We can find his full name on his [Wikipedia page](https://en.wikipedia.org/wiki/Hugo_Mart%C3%ADnez_(police_officer)) but this is not the right answer meaning we have to loo further.

On observing further, we find that on the same wikipedia page about *Hugo Martinez*, we can find this line:

>The younger Martínez had announced that Escobar was shot three times in the back, leg, and right temple from an AR-15 fired by Sgt. Jorge Armando Guerrero Pasichana

This being a direct statement from one of the persons invloved in the hunt for Escobar is a strong suggestion that the mentioned person '*Jore Armando Guerrero Paschiana*' could be the right name for the killer. So we try this name and it turns out to be the right answer.

## Solution Walkthrough

**Step One** - Upload the provided photo on yandex to find the full image and wikipedia article revealing the famous person to be Pablo Escobar and note his full name *'Pablo Emilio Escobar Gaviria'*.

**Step Two** - Search 'Hugo Martinez' on google and open the wikipedia article about him.

**Step Three** - Go to the line that mentions the killer and copy the name from it.

### Final flag : 
`IDC{PABLO_EMILIO_ESCOBAR_GAVIRIA_JORGE_ARMANDO_GUERRERO_PASCHIANA}`

## Key Concepts

- Use of reverse image search sites like [Yandex](yandex.com)
- Finding details about a person on public sites like wikipedia.