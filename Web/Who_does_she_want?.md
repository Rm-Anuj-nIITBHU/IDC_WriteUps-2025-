# Title

In this challenge we have to manipulate a cookie file to bypass authorization to reveal the flag.

**Author** - SEXA

**Points** - 50

### Files provided:
- https://ctfg-who-she-wants.vercel.app/ The link to a webpage containing the hidden flag.

### Analysing the files

On visiting the webpage, initially it simply reirects us to to youtube to a Rick Roll video. On going back once, we can see a mostly empty page with just the phrase 
>Get lost 😡

written on it providing no other useful information about the challenge.

So we use Inspect Element tool in the browser in order to analyse the source. Now the challenge becomes unexpectedly easy because of what can only be thought of as a flaw. For some reason the flag is present in the page's source files without any kind of encryption. Hence we can find the flag by simply recursive searching for the term '**IDC**' in the files giving us the flag.

If our only aim was to find the flag, we are done here!

But we can try to further analyse the behaviour of the page by looking at the script that contains the flag. The js script named `6b390d06972e355c.js` has the following code:

```js
!async function () {
    document.cookie.split('; ').some(e => e.startsWith('isAdmin=')) ||
    await fetch('/api/set-cookie');
    let e = await fetch('/api/check-cookie');
    (await e.json()).isAdmin ? (i(!0), c('IDC{4dm1n_1s_7he_Only_oNe_1_waNt}')) : window.open('https://youtu.be/xvFZjo5PgG0?si=BoOw_A_sIzgCOp5b', '_self')
}()
```

This code seems to check for a cookie file named '**isAdmin**' to be true and reveal the flag if it does and otherwise it rick rolls us. Since this authorization is being done on the client-side, it should be possible to bypass it by manipulating the locally existing cookie file.

So we can check for the cookie file by going in the storage tab to find the cookie file named 'isAdmin' right there which has the default value as '**false**'.

So what we do is change the value of the 'isAdmin' file from *false* to *true* and then reload the page. This time the code finds the value of the cookie to be true and hence it reveals the flag by changing the content of the page into:

>My Secret ☺️
\
IDC{4dm1n_1s_7he_Only_oNe_1_waNt}

## Solution Walkthrough

**Step One** - Open the link provided.

**Step Two** - Open Inspect Element and go to Sources/Deubugger to see the resources.

**Step Three** - Use the search bar and enter 'IDC' to find the flag and the js file that contains it.

### Final flag : 
`IDC{4dm1n_1s_7he_Only_oNe_1_waNt}`

## Key Concepts

- Manipulation of locally saved cookies to bypass client-side authorization.