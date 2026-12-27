# Portfolio Maker

Make a portfolio website and a matching GitHub profile README from one content file.

<a href="https://likhsout.github.io/Portfolio-Maker/"><picture><source media="(prefers-color-scheme: dark)" srcset="./examples/github-readme/assets/dark/hero.svg" /><img src="./examples/github-readme/assets/light/hero.svg" alt="Sample banner made with Portfolio Maker" width="100%" /></picture></a>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./examples/github-readme/assets/dark/card-tempo.svg" /><img src="./examples/github-readme/assets/light/card-tempo.svg" alt="Sample project card" width="272" /></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="./examples/github-readme/assets/dark/card-pocketledger.svg" /><img src="./examples/github-readme/assets/light/card-pocketledger.svg" alt="Sample project card" width="272" /></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="./examples/github-readme/assets/dark/card-reel.svg" /><img src="./examples/github-readme/assets/light/card-reel.svg" alt="Sample project card" width="272" /></picture>
</p>

| | What you get | Guide |
| --- | --- | --- |
| **Website** | One `index.html` with everything inside: tiles, project case studies, filters, dark mode, contact form | [website/GUIDE.md](website/GUIDE.md) |
| **GitHub README** | Animated cards, banner and buttons that follow the reader's light or dark theme | [github-readme/GUIDE.md](github-readme/GUIDE.md) |

**See it:** [demo website](https://likhsout.github.io/Portfolio-Maker/) with sample content · a [real website](https://likhsout.github.io/) and [real README](https://github.com/likhsout) in this design

You can make both or only one. You can also choose [how many project cards sit in a row](github-readme/GUIDE.md#cards-per-row): 2, 3 or 4.

## Let a coding agent do it

This works with Claude Code, Codex, Antigravity, Cursor and any other agent that can read files and run commands.

1. Click **Fork** on GitHub, then clone your copy.
2. Open the folder in your agent.
3. Paste this, with your own details:

```text
Read AGENTS.md in this repo and follow it.

Make my portfolio website and my GitHub profile README.
My GitHub username is: <username>
My name and city: <name, city>
My two most important projects: <project>, <project>
Show me a preview and wait for my approval before you publish anything.
```

To make only one of them, say "only the website" or "only the GitHub README". The agent will ask for whatever is missing, such as your photo.

## Do it yourself

You need Python 3.9 or newer.

```bash
git clone https://github.com/<you>/Portfolio-Maker.git
cd Portfolio-Maker

# 1. Edit profile.json and put your pictures in assets/
# 2. Check it
python3 check.py

# 3. Build the website -> dist/website/index.html
python3 website/build.py

# 4. Build the README -> dist/github-readme/ (needs two packages)
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r github-readme/requirements.txt
python3 github-readme/build.py
```

Open `dist/website/index.html` and `dist/github-readme/preview-light.html` in a browser. When both look right, follow the publishing steps in each guide.

## What is in here

| Path | What it is |
| --- | --- |
| `profile.json` | All your words, links and projects. Both builds read it. |
| `theme.json` | All colours, light and dark. |
| `assets/` | Your photo, signature and app icons. |
| `check.py` | Finds missing fields, wrong icons, weak contrast and leftover sample text. |
| `website/`, `github-readme/` | The two builders, each with its own guide. |
| `AGENTS.md` | Step-by-step instructions for coding agents. |
| `DESIGN.md` | The design rules, and the reasons behind them. |
| `index.html`, `examples/` | The sample output. Your own output goes to `dist/`. |

## বাংলায় সংক্ষেপে

1. GitHub-এ **Fork** চাপুন, তারপর clone করুন।
2. `profile.json` ফাইলে নিজের নাম, লিংক ও প্রজেক্ট লিখুন, আর নিজের ছবি `assets/` ফোল্ডারে রাখুন।
3. `python3 check.py` চালিয়ে ভুল আছে কি না দেখুন।
4. ওয়েবসাইটের জন্য `python3 website/build.py`, আর GitHub README-এর জন্য `python3 github-readme/build.py` চালান।
5. ফলাফল `dist/` ফোল্ডারে পাবেন। অথবা ওপরের লেখাটি আপনার coding agent-কে দিন, সে পুরো কাজটি করে দেবে।

## Licence

The code is [MIT](LICENSE). Outfit and Google Sans Flex are under the SIL Open Font License; their licences are in `website/fonts/`. Toolkit logos come from [Simple Icons](https://simpleicons.org) (CC0) and remain trademarks of their owners.

The version of this template from before December 2026 is still in the [git history](https://github.com/likhsout/Portfolio-Maker/tree/a344b85).
