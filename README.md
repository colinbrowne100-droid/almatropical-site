# almatropical.ie

The website for alma tropical. One hand-written page, no shop system, no cookies, no tracking, no outside fonts or scripts.
It is hosted free on GitHub Pages. This file is the owner's guide: it is written so that someone who did not build the site can run it.

## What is where

| Path | What it is |
|---|---|
| `site/index.html` | The home page. All the words and all the styling are in this one file |
| `site/404.html` | The "page not found" page |
| `site/llms.txt` | A plain-text summary of the business for AI assistants. Keep it in step with the home page |
| `site/robots.txt`, `site/sitemap.xml` | Tell search engines what to read. Add a line to the sitemap for every new page |
| `site/CNAME` | The domain name the site answers to. Do not delete |
| `site/assets/fonts/` | The two typefaces (Cormorant Garamond, Raleway), served from the site itself |
| `tools/site_facts.json` | The facts that must always be on the site (company name, number, registered office, contact) and wording that must never be |
| `tools/pre_publish_check.py` | Run before publishing: refuses to publish if a required fact is missing |
| `tools/site_check.py` | Run every morning against the live site: page up, links work, certificate valid, facts present |
| `.github/workflows/` | The two automatic jobs: publish on change, and the daily check |

## How to change the words (no software needed)

1. Sign in to github.com and open this repository.
2. Open `site/index.html` and press the pencil (Edit).
3. Change the text between the tags. Leave the tags themselves (`<p>`, `<h1>`, `</p>` ...) alone.
4. Press "Commit changes" and write one line saying what you changed.
5. Wait about two minutes, then reload https://almatropical.ie/ (hold Shift while reloading).

The "Actions" tab shows a green tick when the change has been published. A red cross means the check stopped it - open the run to read why. Nothing is published when the check fails, so the live site is never left half-changed.

To undo a change: open the file, press "History", open the earlier version and copy it back, or ask whoever supports the site to revert the commit.

## Rules for any change

- The footer must always show the company name, company number and registered office. This is a legal requirement for an Irish company website. If the registered office changes, change it in `site/index.html` (twice: once in the footer and once in the block near the top that starts `application/ld+json`), in `site/llms.txt` and in `tools/site_facts.json`, all in the same change.
- No prices and no "buy" wording until the shop is really open. Search engines and AI assistants repeat what the page says as fact.
- Say what a product is made of. Do not use "eco-friendly", "biodegradable", "sustainable" or health wording unless there is written evidence on file.
- Photographs: save as JPEG or WebP, no wider than 1600 pixels, under 300 KB each, into `site/assets/img/`, and always give the picture a short description in `alt="..."`.
- No outside scripts, fonts, trackers or embedded widgets. The page has a security rule (the `Content-Security-Policy` line near the top) that blocks them, and the site's "no cookies, no tracking" statement depends on it.
- When the page stops saying "opening soon", change the first line of `must` in `tools/site_facts.json` to match, or the checks will fail.

## Adding a page

Copy `site/index.html` to a new file (for example `site/about.html`), change the `<title>`, the description and the `canonical` address near the top, add the page to `site/sitemap.xml`, and add it to `tools/site_facts.json` with the wording it must contain.

## The automatic jobs

- **Publish site** runs whenever something in `site/` changes on the `master` branch. It runs the pre-publish check and then copies `site/` to the `gh-pages` branch, which is what visitors see.
- **Daily site check** runs every morning. If something is wrong it opens an issue in this repository (the "Issues" tab), and GitHub emails the repository owner.

From a computer with the repository downloaded, `tools/publish.sh` does the same as the Publish job.

## What this repository does not hold

The domain names, the DNS records, the email addresses and the search-engine accounts are separate services with their own log-ins. They are listed in the private hand-over note kept with the company's papers, not here, because this repository is public.
