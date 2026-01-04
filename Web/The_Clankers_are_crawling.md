# The Clankers are Crawling

In this challenge we have to find a hidden page called 'robots.txt' and hence hidden webpages of a seemingly empty website to find the flag.

**Author** - Sexa

**Points** - 50

### Files provided:
- `https://ctfg-clanker.vercel.app/` A URL to the webapage.

### Analysing the files

On opening the site, we see a page with completely dark background with a single line of text in bold red that says
```
Who is that clanker bastard who keeps crawling on the hidden pages of my site ?
```

This is a hint to the fact that the page has hidden page which we have to find. Also the challenge mentions '**Clankers**' which is a slang term for '**AIs**' or '**bots**' indicating that the challenge is in some way related to bots.

The statement also mentions the term '**Crawling**' which is a clear reference to the web-crawlers that constantly visit or 'crawl' various website to map them and/or gather information. 

These are direct indictions that,the challenge is talking about the 'robots.txt' file that most sites have to prevent crawlers from accessing them. It contains a list of pages instructing a crawler about which pages it has access to and which it doesn't.

We can simply access the robots.txt file by appending the name of the file after the url of the website as `example.com/robots.txt`. From there we can find the pages that are hidden from crawlers and in this case from the user as well.

The robots.txt file of the provided website contains the following text:

```
User-agent: *
Disallow: /Fuck_Cl4nk3rs_938rh349xn231c23ur89uux9823e982x38ryb.html
```

From here, we can find the name of the hidden webpage that the challenge mentions. We can visit this webpage by entering `https://ctfg-clanker.vercel.app/Fuck_Cl4nk3rs_938rh349xn231c23ur89uux9823e982x38ryb.html`

On visiting this page, we see that it looks similar to the original site with black background and a single line of text in bold red saying

```
So many secrets lost to fucking clankers , only the realist of the humans can see this one.
```

While the flag is also there right beneath it but it cannot be seen directly since its font color is set to black making it hidden in plain site.

## Solution Walkthrough

**Step One** - Open the URL of the webpage provided.

**Step Two** - Open the robots.txt file of the page by appending the name after the URL.

**Step Three** - Copy the name of the webpage given in it and open it by now appendng its name in place of robots.txt.

**Step Four** - Copy the flag from the page which isn't directly viisble.

### Final flag : 
`IDC{Y0_hUman_c0me_joIn_tHi5_m0vem3n7_4gaiNst_th3se_cl4nk_baStards}`

## Key Concepts

- Search engine **Crawlers** and there function
- The exisence and function of the 'robots.txt' file of websites.