# Public profile edits

Keep the writing direct and specific. Use the Google developer documentation
style guide as a reference; favor short sentences and consistent terms.

`python3 tools/check.py` enforces commit emails, README asset links, the
terminal header, home paths, emails, the private-name denylist, and no
ASD-STE100 claim. Run its tests with `python3 -m unittest discover tools`.

Before publishing, review the exact diff and new assets for secrets and
personal information. Inspect visible image content and embedded metadata. Do
not copy customer records or private logs into this repo. Pattern scans support
review; they do not prove that content is safe.

Describe experiments with their limits. Link results to evidence, and do not
turn usage statistics into performance claims. Check the rendered GitHub profile
after changing its layout, images, or links.
