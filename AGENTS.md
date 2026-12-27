# Instructions for coding agents

You are helping someone make a **portfolio website**, a **GitHub profile README**, or both, in the design this repo already contains. The builders do the design work. Your job is to collect true content, fill in `profile.json`, build, check the result with your own eyes, and publish only after the person approves.

If they did not say which one they want, make both.

## Rules

1. **Never invent facts.** Numbers, ratings, downloads, job titles, dates and features must come from the person or from a source you opened. If you cannot confirm something, leave it out or ask.
2. **Ask before anything public.** Pushing, opening a pull request, creating or deleting a repo, changing repo settings and replacing an existing README all need a clear yes first. Show the preview, then ask.
3. **Change content in `profile.json` and colours in `theme.json`.** Never edit `index.html`, `README.md` or the SVGs in `dist/`; the next build overwrites them.
4. **Keep private things private.** Do not link to private repos, because visitors see a 404. Link to the live site or store page instead. Do not publish a phone number, home address or real legal signature unless the person asks for it.
5. **Do not redesign unless asked.** If asked, read `DESIGN.md` first.

## Step 1: Collect the content

Read what is public before you ask questions:

```bash
gh api users/<username>
gh repo list <username> --visibility public --limit 100 --json name,description,primaryLanguage,isFork,stargazerCount,pushedAt,homepageUrl
gh api repos/<username>/<repo>/languages
gh api repos/<username>/<username>/readme --jq .content | base64 -d   # their current profile README, if any
```

Without `gh`, use `https://api.github.com/users/<username>/repos?per_page=100`. Open the README of every project you plan to include. If a project is a fork, say so in its text and credit the original.

Then ask, in one message, only for what is still missing:

- Name as it should appear, city and time zone
- One sentence about what they build
- The two projects to feature, and which others to include or leave out
- Public email address and social links
- A photo (square or taller, face near the centre), and app icons for the two featured projects
- Optional: a signature image with a transparent background, to use as the site logo
- Whether to keep the crimson colours
- How many small cards they want in a row: 2, 3 or 4 (`cards_per_row`). Suggest a number that divides their projects evenly: 3 for nine projects, 4 for eight.

## Step 2: Fill in `profile.json`

Every field is explained in the guides: [shared and website fields](website/GUIDE.md#fields), [README fields](github-readme/GUIDE.md#fields). The layout needs:

| Part | Amount |
| --- | --- |
| Featured projects (`"featured": true`) | exactly 2 |
| Other projects | a multiple of `cards_per_row`, so that no card is left alone in the last row |
| `stats` | exactly 4 |
| `steps` | exactly 4 |
| `services` | any number; 3, 5 or 6 look best |

Write short, plain sentences. Put pictures in `assets/` and replace the sample ones. Set `"sample": false` when every value is real; until then the contact form refuses to send.

## Step 3: Check and build

```bash
python3 check.py --publish --links
python3 website/build.py
pip install -r github-readme/requirements.txt      # in a virtual environment
python3 github-readme/build.py
```

Fix every `ERROR`. Read the warnings: some sites answer scripts with an error although the link is fine, so open those by hand.

If you cannot install packages or download the font, you can still build the website. It needs neither.

## Step 4: Look at it

Do not report success from exit codes alone. Take screenshots and look at them.

**Website**, `dist/website/index.html`, at 1440, 980 and 390 pixels wide, in light and dark:

- [ ] The face is centred in the photo frame and not cut off
- [ ] No text is cut off, no sideways scrolling, no gap in the project grid
- [ ] A project card opens its case study, and the filters work
- [ ] The side rail hides, and the arrow tab brings it back
- [ ] The browser console shows no errors

Sections fade in when they are scrolled into view. A screenshot of the whole page can therefore show empty areas: scroll to each section first, or add the class `in` to every `.rv` element.

**README**, `dist/github-readme/preview-light.html` and `preview-dark.html`:

- [ ] Every picture loads and all text is readable in both themes
- [ ] Every card opens the right page

The contribution snake is missing in the preview until its workflow has run once. That is expected.

## Step 5: Show it and ask

Show the person the preview files or screenshots. Tell them what you could not confirm and what you left out. Make the changes they ask for, then ask whether to publish.

## Step 6: Publish

Follow [Publish the website](website/GUIDE.md#publish) and [Publish the README](github-readme/GUIDE.md#publish). Work on a branch and open a pull request when the target repo already has content. Afterwards open the live page, confirm it shows the new version, and tell the person the address.

If they want the contact form to reach their inbox, take them through [the contact form steps](website/GUIDE.md#contact-form). They must do the Google part themselves, because it needs their account.
