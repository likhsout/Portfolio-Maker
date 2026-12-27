# The website

`website/build.py` writes one file, `index.html`, with the styles, script, fonts, icons and pictures inside it. It works on any static host and loads nothing from other servers.

```bash
python3 check.py
python3 website/build.py              # writes dist/website/index.html
```

It needs Python 3.9 or newer and no packages.

## What is on the page

| Section | Comes from |
| --- | --- |
| Intro tiles: name, photo, availability, city | `person`, `images` |
| Four number tiles | `stats` |
| Two large project cards | projects with `"featured": true` |
| Filter buttons and small project cards | the other projects, `categories` |
| Case study window for each project | the same project entry |
| About, "How I build", toolkit | `about`, `principles`, `toolkit` |
| Services and process | `services`, `steps` |
| Contact details and form | `contact`, `email`, `socials` |

It also has a side rail that becomes a bottom bar on phones, a light and dark switch, and a rail that can be hidden. Both choices are remembered.

## Fields

All of these are in `profile.json`, and the README build uses the same file.

**`person`**

| Field | Example | Notes |
| --- | --- | --- |
| `name` | `"Alex Rivera"` | Used in the page title and search results |
| `name_lines` | `["Alex", "Rivera"]` | The large name, on one or two lines |
| `short_name` | `"Alex"` | |
| `role` | `"Mobile & Web Developer"` | Page title |
| `place`, `city` | `"Lisbon, Portugal"`, `"Lisbon"` | |
| `place_note` | `"Remote friendly"` | Small line under the city |
| `timezone` | `"Europe/Lisbon"` | [IANA name](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones), for the local clock |
| `tagline` | One sentence | Keep it under 110 characters |
| `seo_description` | One or two sentences | Shown by search engines |
| `readme_intro` | A short paragraph | Only in the README; markdown links work |
| `availability`, `open_to`, `languages` | Short lines | |

**Other top-level fields**

| Field | Notes |
| --- | --- |
| `sample` | Set to `false` when the content is yours. While it is `true` the contact form does not send. |
| `github_user`, `email`, `site_url` | `site_url` is the final address of the site, with `https://` and a slash at the end |
| `socials` | List of `label`, `url`, `icon` |
| `images.portrait` | File in `assets/`. See [Pictures](#pictures). |
| `images.signature` | Optional. Leave it as `""` to show `logo_letter` in the logo instead. |
| `images.logo_letter` | One letter. Also used in the browser tab icon. |
| `website.cards_per_row` | `2`, `3` or `4` small project cards side by side on a computer. The default is 3. Smaller screens always show fewer. |
| `stats` | Exactly 4: `value`, `unit` (may be empty), `label` |
| `principles` | About 3: `title`, `text` |
| `toolkit` | About 3 groups: `group`, `items` |
| `services` | `icon`, `title`, `text`, `points`, `tags`, `form_value` (the choice shown in the form) |
| `steps` | Exactly 4: `title`, `text` |
| `categories` | The filters: `key`, `label`. Filters with no small cards are hidden. |

**Each entry in `projects`**

| Field | Notes |
| --- | --- |
| `id` | Lower-case letters, digits and hyphens |
| `icon` | A name from `shared/icons.json` |
| `category` | One of the `categories` keys |
| `title`, `short` | `short` is the sentence on the card |
| `tags` | Two or three technologies |
| `kicker`, `tagline`, `overview`, `highlights`, `stack` | The case study |
| `links` | `label`, `url`, `icon`. The first is the main button. |
| `featured`, `eyebrow`, `app_icon`, `stats` | Only for the two large cards. `eyebrow` is the small label, such as "Flagship". |

To add an icon, put a 24 × 24 stroke drawing (the inside of an SVG, with no colours) into `shared/icons.json`.

## Pictures

**Portrait.** Use a square picture of about 800 × 800 pixels, under 100 KB, as WebP. The frame is round and keeps changing shape, so leave space around the head: the face should take up about half the height. A bright, plain background stands out best against the dark tile.

With [Pillow](https://pypi.org/project/pillow/) installed, this crops the largest square from the top of a photo:

```bash
python3 -c "
from PIL import Image, ImageOps
im = ImageOps.exif_transpose(Image.open('photo.jpg')).convert('RGB')
s = min(im.size); x = (im.width - s) // 2
im.crop((x, 0, x + s, s)).resize((832, 832)).save('assets/portrait.webp', quality=84)"
```

**App icons.** Square, about 192 × 192 pixels. The builder rounds the corners.

**Signature.** A PNG with a transparent background, cropped close to the ink and about 240 pixels wide. Only its shape is used, and the theme supplies the colour. Thicken thin strokes, or they disappear at logo size. Anyone can copy a signature from a website, so do not use the one you sign documents with.

## Colours

Change `theme.json`, then run `python3 check.py`. It fails if text would be hard to read. The tokens are explained in [DESIGN.md](../DESIGN.md#colour).

## Contact form

A static site cannot send email by itself. The form tries these in order:

1. **Your own Google Apps Script** (recommended). It is free, and the message goes straight to your Gmail.
2. **FormSubmit**, only if `contact.formsubmit_fallback` is `true`. This is an outside service, it must be activated once from your inbox, and many ad blockers block it.
3. **The visitor's email app**, with their text already filled in. This always works.

To set up the first:

1. Open [script.google.com](https://script.google.com), signed in to the account that should receive the messages, and press **New project**.
2. Replace everything in the editor with the contents of [`contact-form.gs`](contact-form.gs), then save.
3. Press **Deploy → New deployment**, click the gear, and choose **Web app**.
4. Set **Execute as** to **Me** and **Who has access** to **Anyone** (not "Anyone with a Google account"). Press **Deploy**.
5. Approve the permission. Google warns that the app is not verified because it is your own script: choose **Advanced**, then continue.
6. Copy the address that ends in `/exec` into `contact.form_url` in `profile.json`, and build again.

Send yourself a test message from the built page. If you edit the script later, use **Deploy → Manage deployments → Edit → New version** so that the address stays the same.

## Publish

**GitHub Pages, at `https://<username>.github.io/`**

```bash
python3 check.py --publish --links && python3 website/build.py
gh repo create <username>.github.io --public --clone     # skip this if the repo exists; clone it instead
cp dist/website/index.html <username>.github.io/
cd <username>.github.io
git add index.html && git commit -m "Add portfolio site" && git push -u origin HEAD
```

Then open the repo's **Settings → Pages**, choose **Deploy from a branch**, and select `main` and `/ (root)`. The site appears after about a minute.

If the repo already has a site, put the new file on a branch and open a pull request, so that the old version stays online until you approve.

**Other hosts.** Upload `dist/website/index.html` to Netlify, Vercel, Cloudflare Pages or any web server.

## Problems

| What you see | Cause and fix |
| --- | --- |
| The old page still shows | Browser cache. Press Ctrl+Shift+R. |
| The form says the message could not be sent | `form_url` is wrong, or access is not set to **Anyone**. Open the `/exec` address in a browser: it should say the endpoint is running. |
| The form says this is the demo page | Set `sample` to `false` and build again. |
| A name in another script looks different | The included fonts cover Latin letters only; the visitor's own font is used for the rest. |
| A gap at the end of the project grid | Use a multiple of `website.cards_per_row` small projects, or change that number. |
