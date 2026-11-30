---
name: update-mattech-dos
description: After any MatTech DOS app or source change, rebuild both .deb packages and push the GitHub repo. Use whenever mattech-dos, vboxlike, or the website package is updated.
---

# Update MatTech DOS

Whenever MatTech DOS source changes, finish the task by publishing the code and refreshing both local packages. Do not stop after editing source.

## Packages

Run:

```bash
bash build_mattech.sh
```

That writes both of these from `vboxlike/`:

- `mattech-dos_1.1.12_all.deb`
- `website/mattech-dos_1.1.12_all.deb`

`.deb` files are gitignored. Do not commit them. Confirm the two files have the same checksum before pushing.

## GitHub

Commit the source changes on `main` and push to `origin`:

```bash
git add -A
git status
git commit -m "<what changed>"
git push origin main
```

Do not commit ignored build artifacts, VM media, or secrets. If there is nothing to commit, still rebuild both `.deb` files and say the repo was already current.
