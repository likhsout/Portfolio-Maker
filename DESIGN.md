# Design rules

Read this before you change how something looks. The style is based on Google's Material 3 Expressive: large rounded shapes, strong colour, heavy headings and slow, playful movement.

## Layout

- **Website:** a 12-column grid of rounded tiles. The name takes 7 columns and the photo 5. Featured projects also split 7 and 5, small project cards take 4 by default (`website.cards_per_row`), and number tiles take 3.
- **README:** GitHub shows pictures at up to about 850 pixels wide. The banner and featured cards use the full width, and small cards sit two, three or four in a row (`readme.cards_per_row`). Each choice has its own drawing, made close to the size it is shown at, so the text stays readable. Five would be too narrow for a sentence.
- Corners are 32 to 44 pixels on cards and 12 on small labels. All four corners of a tile are equal.
- The layout stacks at 900 pixels and becomes the phone version at 700. A phone in desktop mode reports about 980 pixels, so a higher switch point would give it the stacked layout.

## Colour

`theme.json` has the same tokens for light and dark.

| Tokens | Used for |
| --- | --- |
| `bg`, `surface`, `on`, `muted`, `outline`, `error`, `scrim` | Page, plain cards, text, lines, form errors, the shade behind a window |
| `primary`, `on-primary`, `pc`, `on-pc` | Main buttons and shapes; quieter buttons and labels |
| `gold`, `on-gold` | One bright accent |
| `hero`, `hero-*` | The name tile and the README banner |
| `crim-*`, `plum-*` | The two featured cards, and other dark tiles |
| `rose-*`, `amber-*` | Small cards, alternating |
| `mark` | The icon on a gold or pink shape |
| `hi`, `e1`, `e2` | Edge highlight, resting shadow, raised shadow |
| `snake` | The contribution graph |

To change the colours, keep the structure: one strong main colour, one deep second colour for the other featured card, one bright accent, and two pale tints for small cards. In dark mode the main colour becomes a light tint with dark text on it, and the pale tints become near-black versions. Change the shadow tint as well. Then run `check.py`, which requires a contrast of at least 4.5 for text.

A label needs a background that clearly differs from the card it sits on **in both themes**. A pair that works in light mode can disappear in dark mode.

## Type

Headings are Outfit at 700 to 800 on the website and Google Sans Flex at 800 in the README. Body text is Google Sans Flex.

GitHub loads README pictures as images, and images cannot load web fonts. The README builder therefore converts all text to outlines, and puts the same words in each picture's description for screen readers.

## Shape and depth

- The scalloped circle is the signature shape. It is a circle with a thick dotted outline whose dots touch, so it needs no complicated path.
- The photo frame moves between a clover, a flower, a circle and a rounded square. It is a circle with two waves that grow and fade, drawn in 36 steps over 20 seconds. Jumping between four fixed shapes looked jerky.
- The photo is clipped by the same shape as its frame, so the two always fit. The photo itself stays still.
- Cards have a soft, tinted shadow and a thin light line along the top edge. In dark mode the line does most of the work, because shadows barely show.

## Movement

- Shapes turn slowly (24 to 60 seconds), icons pulse gently, and cards lift a little under the pointer.
- All of it stops for people who have asked their device for reduced motion.
- Controls must be easy to touch. The tab that brings back a hidden rail is 40 × 120 pixels on touch screens and moves away while the page scrolls.

## Behaviour that is easy to break

- The page must be readable without JavaScript. Sections are hidden for the fade-in only after the script has marked the page, and a timer shows everything if the script fails.
- The form sends to Google as plain text on purpose. With a JSON content type the browser first asks for permission, and Apps Script does not answer that.
- The README workflow, the `output` branch and the addresses in `README.md` depend on each other. Rename all of them or none.
- Text from `profile.json` is escaped before it goes into the page. Keep that when you add a field.
