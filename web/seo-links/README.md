# Home links to the guides and shorter titles for gradeornot.net

- A "Guides" section in the body of the home page (English and Spanish) with 6 guides and a link to all of them.
- Links to two guides inside the home answers.
- 30 guide titles shortened to 60 characters or fewer, brand included.
- 11 guide descriptions and the Spanish home description trimmed to 160 characters or fewer.
- Alt text on the logo images. Sitemap dates of the pages that changed.

Run on the `website/` folder of the iOS repo, branch `next-build`, at or after commit d09b6fc:

    python3 apply_seo_links.py /path/to/website

It is safe to run twice and does not touch merch.html, tienda.html or the hidden Merch links.
`expected-sha256.txt` lists the files it changes and their checksums when applied to d09b6fc
(run `sha256sum -c` from inside `website/`). Diff against the live site before any deploy.
Nothing here is published until the owner says so.
