# The GitHub profile README

`github-readme/build.py` writes a `README.md` and its pictures: a banner, a toolkit, two large project cards, small project cards and contact buttons. Each picture exists in light and dark, and GitHub shows the one that matches the reader's theme.

```bash
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r github-readme/requirements.txt
python3 check.py
python3 github-readme/build.py                     # writes dist/github-readme/
```

The first build downloads the Google Sans Flex font (about 4 MB). To use a copy you already have, add `--font path/to/GoogleSansFlex.ttf`.

Open `dist/github-readme/preview-light.html` and `preview-dark.html` to see the result before publishing.

## Fields

The README uses the same `profile.json` as the website. Most fields are explained in the [website guide](../website/GUIDE.md#fields). It uses `name_lines`, `place`, `tagline`, `readme_intro`, `toolkit`, `projects`, `socials`, `email`, `site_url` and `github_user`, plus these:

| Field | Notes |
| --- | --- |
| `readme.cards_per_row` | `2`, `3` or `4` small cards side by side. The default is 3. See [Cards per row](#cards-per-row). |
| `readme.banner` | `"flowing"` for the shape that keeps changing, or `"scalloped"` for the slowly turning flower |
| `readme.hero_icon` | The drawing in the banner: a name from `shared/icons.json`, or `android` for the robot's head, which looks around, tilts, wiggles its antennae and hops |
| `readme.snake` | `true` adds the animated contribution graph |
| `readme_short` in a project | Optional. A shorter sentence for the README card, which holds three or four short lines. |
| `readme_link` in a project | Optional. Where the card goes, if not to the project's first link. |

If you are making only the README, the website fields can keep their sample values. In that case run `check.py` without `--publish`, and read `dist/github-readme/README.md` yourself for leftover sample text.

Toolkit items get a logo when their name is in `shared/brand-icons.json`; the others show text only. To add one, copy the `d` path of a 24 × 24 icon from [Simple Icons](https://simpleicons.org) and use the exact toolkit name as its key.

## Cards per row

Set `readme.cards_per_row` in `profile.json`, then build again. The website has its own setting, `website.cards_per_row`, so the two can differ.

| Setting | Card | Fits well with | Longest description |
| --- | --- | --- | --- |
| `2` | Wide, icon beside the title | 4, 6, 8 or 10 small projects | about 125 characters |
| `3` | Tall, icon above the title | 3, 6, 9 or 12 | about 85 characters |
| `4` | Narrow, icon above the title | 4, 8 or 12 | about 90 characters |

The two featured projects are not counted. `check.py` warns when the last row would not be full, and suggests a number that works. On a narrow window or a phone, GitHub puts fewer cards in a row.

## Publish

GitHub shows a README on your profile when it is in a **public repo with the same name as your username**.

```bash
python3 github-readme/build.py
gh repo create <username> --public --clone     # skip this if the repo exists; clone it instead
cd <username>
git switch -c new-readme
cp -r ../dist/github-readme/assets ../dist/github-readme/README.md .
mkdir -p .github/workflows && cp ../dist/github-readme/.github/workflows/snake.yml .github/workflows/
git add README.md assets .github && git commit -m "Redesign profile README"
git push -u origin new-readme
```

This replaces an existing `README.md`. The old one stays in the git history, but look through it first for anything you want to keep. If the repo has a `main` branch, open a pull request with `gh pr create` and merge it when it looks right. In a new, empty repo, push straight to `main` instead.

**The contribution snake.** The workflow draws the picture every day and saves it on a branch called `output`.

1. After the files are on `main`, open the repo's **Actions** tab, choose **snake**, and press **Run workflow**. The picture is missing until this has finished once.
2. If it fails with a permission error, open **Settings → Actions → General → Workflow permissions** and choose **Read and write permissions**.
3. Do not delete the `output` branch. The picture is stored there.

## Update it later

Change `profile.json`, build again, and copy `README.md` and `assets/` over. If you removed a project, delete the old `assets` folder in your profile repo before copying, so that no unused pictures stay behind.

Check your links after renaming, deleting or hiding a repo: `python3 check.py --links` lists the ones that no longer open.

## Problems

| What you see | Cause and fix |
| --- | --- |
| The README is not on your profile | The repo must be public and have exactly your username as its name |
| "the description is too long for a card" | Shorten `short`, or add `readme_short` |
| "The font has no glyph" | The font lacks that letter or symbol. Use Latin text in the pictures, or a different font with `--font`. |
| GitHub shows an old picture | GitHub keeps pictures for a few minutes. Wait, then reload with Ctrl+Shift+R. |
| The snake is a broken picture | Run the workflow once, as described above |
