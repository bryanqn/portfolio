# bqn portfolio: notes for Claude Code

Bryan Q. Nguyen's design portfolio. Read this before changing anything.

## What this is
- **One self-contained page:** `index.html` holds all the HTML, CSS and JS. Photos and two MP4s live in `images/` (named by id, e.g. `images/5c05c64f….webp`). Published with GitHub Pages from this repo.
- **Owner:** Bryan Q. Nguyen, Stanford junior. Design major (physical design + manufacturing, sustainability), physics minor. From Georgia. bqn@stanford.edu, linkedin.com/in/bryan-q-nguyen/.
- **Voice:** playful, lowercase, "silly but useful." Motto: "Making fun stuff is awesome." Short text, no fluff. Write project text in Bryan's first person.
- **Source of truth:** this repo's `index.html`. The claude.ai artifact (https://claude.ai/artifact/Lv2PsG3BGrDfC2YYD2Te6g) is Bryan's preview copy, updated from the repo. Older notes live in the "bqn portfolio: context for continuing work" doc (https://claude.ai/artifact/MVvz6WUzDTWVnkjzax6fVq).

## How to work
- **Preview locally:** `python3 -m http.server 8000`, then open http://localhost:8000/#tree. Tell Bryan the URL so he can look in his own browser.
- **Check before committing:** `python3 tools/check.py`. It serves the site, opens every project at desktop and phone sizes, and fails on broken images, JS errors, or overlapping fruit. Needs `pip install playwright pillow` and `python3 -m playwright install chromium` once.
- **Previews for choices:** when Bryan is choosing between options, build them as separate pages in `previews/` (gitignored, so they never publish) and leave `index.html` untouched until he picks. Serve them from the same local server.
- **Big changes:** suggest ideas and ask before large structural changes. Small fixes, just do them.
- **Screens:** desktop first, but every size must work. Check at 1440×900, 1280×800, 1024×768, 1920×1080 and a 390×844 phone.
- **Domain:** `CNAME` holds `bryanqnguyen.com` and points the domain at GitHub Pages. Never delete or rename it.
- **Showing Bryan changes:** after editing, update the preview artifact so he can see it on claude.ai. The artifact loads images from its own asset store at `/_blob/<id>`, not `images/`, so build its copy with `sed -E 's#images/([0-9a-f]{32})\.(webp|mp4|png|jpg)#/_blob/\1#g' index.html > previews/artifact/portfolio.html` and publish that file to the artifact's URL. All 213 current images are already in its store. A new image from `add_image.py` has a different name, so it also has to be uploaded to the artifact as an asset and referenced by the URL the upload returns. Uploaded so far (map these before the general sed): `images/5b76dc82c6cb4120a030e48413a9242b.webp` → `/_blob/b20c2bd00698f82f710ec1baff736da4` (Walker Bottle v1 prototype photo).
- **Committing and publishing:** don't commit after every change. Commit only when Bryan asks, with a short message, and push only when he asks. Pushing updates bryanqnguyen.com.
- **Motion and accessibility:** respect `prefers-reduced-motion`, keep keyboard focus rings, and give every image real alt text.

## Adding content
- **Photos:** `python3 tools/add_image.py ~/Downloads/photo.jpg [more…]`. It resizes to 1600px on the long side, saves WebP, strips EXIF (including location), names the file from the original, and prints `{src:"images/…", w:…, h:…, alt:"", caption:""}` to paste. Always keep `w`/`h` so space is reserved, write real alt text, and keep captions lowercase.
- **Videos:** Bryan keeps videos on Google Drive. In a section use `{drive:"<file id>", w, h, alt, caption}`, with the id from the share link. The file must be shared "anyone with the link can view." A project's main video can be YouTube: `video:{id, title, thumb:{src,w,h,alt}}` (the thumb shows in the tree's hover preview). Local MP4 `{vid, poster?, w, h, alt, caption, loop?}` only if asked. **Don't compress his videos unless he asks.**
- **Figma:** without a Figma MCP connection, ask Bryan to export frames as PNG (Export panel → PNG) and use `add_image.py`.
- **Decks and PDFs:** if Bryan gives a .pptx or PDF, pull images from it, render slides for annotated charts, and crop to the content.

## Data format
Projects live in the `PROJECTS` array in the page's script, one object per project:
```
{ id, title, category: "physical"|"uiux"|"science"|"art", date: "YYYY-MM", end?, when, role, team?, tools?, summary,
  hidden?, hero?: {src,w,h,alt}, video?: {id,title,thumb?}, link?: {href,label},
  sections: [{ h, t: string | string[] | null, img?: [image | video entries], grid?, bleed?, stats?, sub?: {h, t?, img, grid?} }] }
```
- **Categories:** `uiux` is labeled "Digital." `science` is "Sciences." Art projects (`category:"art"`) aren't on the tree; they all live inside one dragonfruit on the sapling that opens the art page (#art).
- **Hidden projects:** `hidden:true` keeps a project in the data but off the site (the Water Propulsion Rocket is hidden).
- **Empty sections:** a section with `t:null` and no images doesn't render. Never show "insert text here" placeholders.
- **Images in sections:** 1 photo shows singly; 2 form an equal-height pair; 3+ become a carousel. `grid:true` lays them in rows of two (big, matched heights); `grid:3`/`grid:4` makes a compact strip. `sub:{h, img, grid}` adds a small subheading with its own photos inside a section, with no tab. `bleed:true` shows an edge-to-edge band. `stats:[{n, show, label}]` shows big numbers that count up.
- **Featured:** the `FEATURED` array (five: the Starlie, Fruiting Body, the Walker Bottle, Circles for corners.inc, WebPets with Framer). `PICK_LABEL` sets their short names on the tiles.
- **Fruit:** `SPECIES` maps project id to its fruit drawing (a `case` in `species()`). `STEM` maps each species to its stem tip `[x,y]` in the fruit's -60..60 viewBox. It's where the string attaches and where the fruit swings from. Avant Garden swings from the top of its hub instead.

## Visual rules
- **Base:** light mode only, `#FFFBF2` background, Jost everywhere, lowercase headings.
- **Colors:** titles green `#0E6B2E`; accents orange-red `#E84A00`; Bryan's name `#F58A1A`; leaves `#119636`/`#1E6B3A`; bark `#4B3129`/`#36221C`; ground `#0C7A34`; featured gold `#F2B705`. Sections: physical `#F2711C`, digital `#7DB63A`, sciences `#6E3FA3`, art `#D2345F`.
- **Raised objects:** pills, tags, tiles, cards and buttons share a 2.5px outline and a hard brown offset shadow (3px 4px). This is the house style; don't swap it for soft shadows.
- **Outlines:** interactive objects (fruit, buttons, tags) get an outline in a darker shade of their color. Scenery (tree, leaves, grass, twigs) is flat and two-tone, with no outlines.
- **Photos:** square corners, hard brown shadow, centered, captions centered and lowercase, tap to open the lightbox. No background removal.
- **Leaves:** the tree's angular two-tone shard (light top half, dark bottom half).
- **Fruit icons:** each project's fruit is drawn from the real product, bold and low-detail so it reads at 28px:
  - sunset stand: its sun with a wave edge over a flat-bottomed wave band
  - Starlie: rounded star from above
  - Fruiting Body: brown bag with an orange flap
  - Avant Garden: C-stand on an orange slice, with cream-outlined coils
  - Walker Bottle: logo shoe with leaves for eyes
  - Crab Rave: automaton box with a crab
  - ammonia research: the electrochemical cell
  - Musical Laser Optics: a red beam with a dashed tail runs straight to the lens's middle (light pink and unoutlined inside the glass), bends there, crosses at a focal point past the lens, and ends in a curved wavefront. A music note grows from the rim with the leaf hanging off its tail. Short curved shine, not a long sliver.
  - Compassionate Design: a puffy heart with soft buzz lines. Each side leaves its lobe along the lobe's own curve, so the outline has no bump at the shoulders.
  - WebPets: hologram kiwi
  - art: a dragonfruit
- **Fruit don'ts:** no halos (Bryan dislikes them). To make a fruit stand out from the bark, fix the icon itself.
- **Featured fruit:** a thin gold outline and soft glow, with no shadow.
- **Fruit shadows:** soft, nearly black with only a hint of the section color, following the exact silhouette. `bakeShadows()` blurs each silhouette once into a PNG and places it behind the fruit. They show on every device, with or without the depth effect. **Never use a live CSS drop-shadow or blur filter on the fruit** (16 live blurs made scrolling lag), and no gradient-ellipse shadows (Bryan found them ugly).
- **Depth effect (desktop only):** branches, leaves and fruit drift a few px against the cursor, and fruit tilt slightly. Grass and year lines stay still. It stops when the cursor rests and eases still while a project window or another page is open. A "moving tree" switch in the bottom right of the tree page (desktop only, hidden over the footer) turns it on or off and remembers the choice. It starts off for reduced motion, never runs on touch, and turns itself off on slow computers (only after the page and intro have loaded, never once a visitor has switched it on by hand).
- **Hover:** the fruit lifts and grows about 7% from its stem while it starts to swing. The tag shows the project's main photo (loaded on first hover, hidden on phones). Only the fruit catches the hover, never the tag.

## Site structure
- **Pages:** the tree (`#tree`, `#top`, or empty), every project (`#work`), about me (`#about`), art (`#art`, reached from the dragonfruit; the "every project" tab stays lit). A project opens as a dialog over the current page (`#<project id>`).
- **Header:** sun logo (on the tree page it glides to the top and regrows the tree), and right-aligned tabs "the tree · every project · about me" ("tree · projects · about" on phones). Each tab has a leaf that ripens into a small fruit on the current page.
- **Tree page:**
  - Bryan's name, his email in leaf green, and "designing fun, useful things for people and the planet!"
  - The filter: index tabs, in a sticky left column on desktop off a dark vertical rule. Order: all, featured, physical, digital, sciences, each with a count. The selected tab fills with its section color and pulls out. On phones the tabs wrap into rows hanging from the rule. Flat section dots, no glossy balls. Filtered-out fruit turn grey (Bryan prefers this). The grey filter goes on the fruit's SVG, not the `.fruit` link, so it never stacks on a featured fruit's gold-outline filter (stacked filters drew fruit in the wrong place).
  - The tree itself is flat, angular and two-tone. Fruit are ordered newest at the top, with dashed year lines and a top line labeled 2027. The tree takes about 2.25 screens on a 1440×900 laptop; too short looks busy.
  - Tapping a branch shakes the tree. Opening a fruit takes a bite (a wide mouth with three bulky rounded scallops, no fine tooth detail; Bryan found plain overlapping circles didn't read as a bite. It's placed on each fruit's own right edge so about half of it lands on the fruit, missing the stem and leaf; the shadow fades meanwhile), then the fruit flies into the produce scale in the project window. Phones: the first tap peeks, the second opens.
  - First visit: a rising camera climbs the growing tree while "bqn" sprouts from three seeds. Any input skips it.
- **Every project:** a gold "featured projects" card (five tiles), then three columns by section plus an art column with "open the dragonfruit." Featured rows get a square yellow highlight.
- **About me:** a bio, a Q&A on a bark rail, and an interactive orange slice (six wedges) with hanging prints. Bryan plans to revamp it.
- **Project window:** a top bar with the fruit, section tabs, a reading-progress branch and an X. The header has the title, summary and facts, with the produce scale on the right; the main photo or video sits below. Sections run down a bark rail with leaf markers. Bottom: "back to the tree" and "see every project." The X, Escape, clicking outside, or Back all return you exactly where you were.
- **Footer:** green band, a fruit crate ("let's squeeze in a chat"), email with copy, and page links.
- **Favicon:** the bqn sun, drawn as an inline SVG in the page.

## Writing project pages
- Every project opens with **"The need"**: the brief, mission or goal, stated plainly.
- Then show the design thinking process loosely (needfinding, synthesis, ideation, prototyping and iteration, testing; testing matters less).
- Credit teammates in `team`. Say what Bryan personally made.
- Flag anything inferred rather than given, so Bryan can confirm it.

## Projects (newest first)
| Project | Section | When | Notes |
|---|---|---|---|
| Sunset Phone Stand (ME102) | physical | Sep to Dec 2026 | full |
| Fruiting Body messenger bag (Simone) | physical | Aug 2026 | full, featured |
| Orange Leather Tape Measure (0914 atelier, Seoul) | physical | Aug 2026 | full |
| The Starlie handbag (Simone, Tory Burch team) | physical | Jun 2026 | full, featured |
| Avant Garden (interactive tree) | physical | Jun 2026 | full |
| Musical Laser Optics (Physics 81L) | sciences | May 2026 | full |
| WebPets with Framer (Stanford Designathon) | digital | Apr 2026 | full, featured |
| The Walker Bottle website | digital | Mar 2026 | full; replace the "Preorder box" brand image with the "06. The Logo" sheet when Bryan exports it |
| Compassionate Design for Accessibility | digital | Sep to Dec 2025 | full (Shoulder Soldier app, D.I.N. watch, Buzz v2) |
| Electrochemical Ammonia Removal Research (SESUR) | sciences | Jun to Aug 2025 | full |
| Circles for corners.inc (Stanford Designathon) | digital | May 2025 | full, featured; concept film and unlock clip are local MP4s |
| How to pretend to be a doctor (Visual Thinking, DESIGN 11) | digital | May 2025 | full |
| Crab Rave Automaton (Visual Thinking, DESIGN 11) | physical | Apr 2025 | full; videos from Drive |
| The Walker Bottle | physical | Spring 2025 to now | full; featured; v2 funded by the d.school Turbocharge Prototyping Fund; YouTube main video |
| Water Propulsion Rocket | sciences | Nov 2025 | hidden until written |
| Art pieces: Hot Boi Chili Oil film, Sustainable Stanford reels, T-shirt designs, Digital art, VFX | art | 2024 to 2026 | inside the dragonfruit; only the chili oil film has content so far |

DESIGN 11 is also called Visual Thinking; write "Visual Thinking (DESIGN 11)."

## Rejected: don't bring these back
- **Visual:** polka dots, a yellow background, dark mode, the bird, the worm, carved initials, star stickers on fruit, falling leaves, pink accents, a cloud-shaped X, halos behind fruit, gradient-ellipse fruit shadows, glossy legend balls.
- **Layout and features:** a resume link, older/newer project buttons, a single shared growth mask, the hamburger/cloud menu, a crate frame and shipping label around hero images, right-aligned side-by-side photo layouts, background-removed cutouts, rounded photo corners, the "into" subtext on the orange slice.

## Open threads
- Revamp the about me page.
- Walker Bottle v2: add what Bryan is testing and has learned so far.
- Avant Garden: a "what I learned" section, if Bryan writes one.
- Art pieces still need content.
- The Water Propulsion Rocket page, when Bryan is ready to unhide it.
