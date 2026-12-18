# AEO round 2 for gradeornot.net

Adds visible "Quick answers" to the 30 guides (same questions in the FAQPage data),
a first home FAQ item that says what the app is, ItemList data on the guide indexes,
and small wording tweaks in llms.txt, llms-full.txt and robots.txt.

Run on the `website/` folder of the iOS repo, branch `next-build`, at or after commit 4243e9c:

    python3 apply_aeo2.py /path/to/website

It is safe to run twice. `expected-sha256.txt` lists the 38 files it changes and their
checksums when applied to 4243e9c (run `sha256sum -c` from inside `website/`).
Diff against the live site before any deploy. Nothing here is published until the owner says so.
