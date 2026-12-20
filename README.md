# AnthroSoftware | Security

Public governance for defensive reviews across the application portfolio. See [review policy](GOVERNANCE.md) and [private reporting guidance](SECURITY.md).

Only approved policy and validation files belong here. Do not submit findings, incident evidence or personal data. Review all content before pushing, including branch commits. CI checks tracked paths after submission and cannot undo publication.

Run `python3 -I tests/check.py` from the repository root.

## Dashboard preview

Serve locally with `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`. Only site/ is intended for future publication. No deployment is enabled by this change.

Review the public text and both file hashes before pushing. Update the reviewed hashes in tests/check.py only after disclosure review. Hash checks detect drift, so reviewers must inspect any simultaneous policy and content edits. The public dashboard uses manually curated coverage only. It has no private data connection.

For browser tests install Playwright 1.56.0 and its Chromium, WebKit and Firefox binaries, then run `python3 -I tests/browser.py`.
