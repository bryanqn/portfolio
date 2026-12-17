# bqn portfolio: notes for Claude Code

Bryan Q. Nguyen's design portfolio. Read this before changing anything.

## What this is
- **One self-contained page:** `index.html` holds all the HTML, CSS and JS. Photos and two MP4s live in `images/` (named by id, e.g. `images/5c05c64f….webp`). Published with GitHub Pages from this repo. Jost is self-hosted in `fonts/` (variable woff2, preloaded) so a first visit draws in it from the first frame; don't switch back to the Google Fonts link. `404.html` is a small standalone page (a bare twig and a fallen orange, "back to the tree"); GitHub Pages serves it for any missing address, so its paths start at the root.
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
- **Showing Bryan changes:** after editing, update the preview artifact so he can see it on claude.ai. The artifact loads images from its own asset store at `/_blob/<id>`, not `images/`, so build its copy with `sed -E 's#images/([0-9a-f]{32})\.(webp|mp4|png|jpg)#/_blob/\1#g' index.html > previews/artifact/portfolio.html` and publish that file to the artifact's URL. All 213 current images are already in its store. A new image from `add_image.py` has a different name, so it also has to be uploaded to the artifact as an asset and referenced by the URL the upload returns. Uploaded so far (map these before the general sed): `images/5b76dc82c6cb4120a030e48413a9242b.webp` → `/_blob/b20c2bd00698f82f710ec1baff736da4` (Walker Bottle v1 prototype photo); `images/7c489a8da3f1fdc0e20627dcd950fb83.webp` → `/_blob/17b0e60c4fe68a10133753d12a23be48` (Circles hero, middle screen cropped tight). Fonts (also map these): `fonts/jost-latin.woff2` → `/_blob/d3092ae11d086355ed9ee9394d0ae03c`, `fonts/jost-latin-ext.woff2` → `/_blob/3cc6cdbc0f6b59c58ec2b5a55f496a26`, `fonts/jost-italic-latin.woff2` → `/_blob/d9da01a794de906659c833aa60be3994`. The share card and PNG icons aren't in the artifact; that's fine, it doesn't use them.
- **Committing and publishing:** don't commit after every change. Commit only when Bryan asks, with a short message, and push only when he asks. Pushing updates bryanqnguyen.com.
- **Motion and accessibility:** respect `prefers-reduced-motion`, keep keyboard focus rings, and give every image real alt text.

## Adding content
- **Photos:** `python3 tools/add_image.py ~/Downloads/photo.jpg [more…]`. It resizes to 1600px on the long side, saves WebP, strips EXIF (including location), names the file from the original, and prints `{src:"images/…", w:…, h:…, alt:"", caption:""}` to paste. Always keep `w`/`h` so space is reserved, write real alt text, and keep captions lowercase. Headings and captions are lowercased by CSS, but units, acronyms and note names keep their case through `KEEP_CASE` / `escKC()` (mg/L, sEMG, NMES, CAD, 3D, F3, Hz, D-ring, C-stand, "E minor"); add new ones there. Use curly apostrophes (’) in all text.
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
  - sunset stand: its sun with a wave edge over a flat-bottomed wave band. It's drawn small and scaled up 1.35×, so its line widths are divided by that scale to match the other fruit's outlines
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
- **Depth effect (desktop only):** branches, leaves and fruit drift a few px against the cursor, and fruit tilt slightly. Grass and year lines stay still. It stops when the cursor rests and eases still while a project window or another page is open. A "moving tree" switch in the bottom right of the tree page (desktop only, hidden over the footer and while a project window is open) turns it on or off and remembers the choice. It starts off for reduced motion, never runs on touch, and turns itself off on slow computers (only after the page and intro have loaded, never once a visitor has switched it on by hand).
- **Hover:** the fruit lifts softly and grows about 5% from its stem. The swing is physics: the cursor's motion pushes it, and it settles on its own after you leave (no looping sway, no snap back). After a 90ms beat the string drops and the tag swings down into place; once a tag is showing, the next fruit's tag appears right away. The tag is a plain cream card with no colored edge, and shows the project's main photo (preloaded quietly after the page settles, hidden on phones). Only the fruit catches the hover, never the tag. Bryan chose this over the old springy pop and endless sway.

## Site structure
- **Pages:** the tree (`#tree`, `#top`, or empty), every project (`#work`), about me (`#about`), art (`#art`, reached from the dragonfruit; the "every project" tab stays lit). A project opens as a dialog over the current page (`#<project id>`).
- **Header:** sun logo (on the tree page it glides to the top and regrows the tree), and right-aligned tabs "the tree · every project · about me" ("tree · projects · about" on phones). Each tab has a leaf that ripens into a small fruit on the current page.
- **Tree page:**
  - Bryan's name, his email in leaf green, and "designing fun, useful things for people and the planet!"
  - The filter: a plain notebook card headed "filter here" (no dot grid: Bryan found it hard to read), in a sticky left column on desktop. Order: all, featured, physical, digital, sciences. The rows show no number (the ribbon shows the count on desktop). Each row has a small solid bud that ripens into a full-size fruit in its section color when picked (no dashed circles); featured is gold and hollow (just an outline). One ribbon hangs from the card's top edge, its length measured by the section's count, showing the count. Hovering a row only previews: a hatched ghost ribbon at that row's length and color, while the real ribbon fades back. Clicking drops the real ribbon to its new length with an overshoot and a little swing, so the click feels physical. On phones it's one slim sticky row with no heading, ribbon or counts: each small fruit sits above its label so all five fit, and the "pick a fruit" hint sits above the bar instead of inside it. Rows that aren't picked go slightly grey (label, count and bud) and come back on hover. Flat section colors, no glossy balls. Filtered-out fruit turn grey (Bryan prefers this). The grey filter goes on the fruit's SVG, not the `.fruit` link, so it never stacks on a featured fruit's gold-outline filter (stacked filters drew fruit in the wrong place).
  - The tree itself is flat, angular and two-tone. Fruit are ordered newest at the top, with dashed year lines and a top line labeled 2027. The tree takes about 2.25 screens on a 1440×900 laptop; too short looks busy.
  - Tapping a branch shakes the tree. Opening a fruit takes a bite (a wide mouth with three bulky rounded scallops, no fine tooth detail; Bryan found plain overlapping circles didn't read as a bite. It's placed on each fruit's own right edge so about half of it lands on the fruit, missing the stem and leaf; the shadow fades meanwhile. Featured fruit keep their gold outline around the bite; plain fruit get an outline along the bite edge in their own outline color, only a touch darker (Bryan found a much darker edge too heavy), so the bite looks drawn on purpose), then the fruit is tossed into the produce scale in the project window: it rises, then falls with speed (it starts only after the window's first frame, so it never stutters). The pan starts at rest and dips to absorb it while the fruit squashes slightly, then both settle; flying back to the tree uses the same toss. While the fruit flies in, the title is there at once (no animation), and the summary, each fact, the link and the main photo fade down into place, top to bottom. Phones: a finger works like the cursor. Resting on a fruit shows its tag, the stand-in for hover; dragging swings each fruit the finger passes over, pushed away from the side it comes from (faster drags push harder, sideways drags push it along), and shows that fruit's tag, even while the page scrolls (it listens to touch events, which keep firing during a scroll); the tag lingers about 0.6s after the finger lifts (Bryan dropped the old scroll-based tags, where the fruit nearest the middle of the screen showed its tag). One tap opens (Bryan dropped the old peek-then-open double tap); the tag flashes up during the bite so you see what you picked.
  - First visit: a rising camera climbs the growing tree while "bqn" sprouts from three seeds. Any input skips it.
- **Every project:** the title "every project" and "an alternative view of the tree" sit at the top. Below them the page runs as two matching chapters between brown rules (all the same thickness; Bryan disliked mismatched ones), each with a thick chevron bar down the left (notched in at the top, pointed at the bottom) and a plain green heading: "featured projects" with a gold bar (no tagline: Bryan found "short on time? start with these." too AI-sounding), then "all projects" with "by section, newest first" beside it and a brown bar (Bryan found a bar in the four section colors clashing). Featured has five tiles, each led by the project's main photo with its fruit hanging off the photo's bottom edge (no gold outline on these fruit, but the same soft baked shadow as the tree's fruit, via `bakeShadows()`); hovering a tile grows its fruit about 20%; small thumbnails in rows on phones. All projects is three balanced columns: physical, digital, and sciences with art stacked under it, split by a brown rule (art is one row, "view some of my art :)", with no piece count; the dragonfruit is described as "some of my art :)" everywhere: its tree tag, the art page subtitle and this row). Featured rows have no yellow fill: their small fruit gets a gold outline, as on the tree, and the year reads "featured · 2026" in gold. A closing rule, then "or go climb the tree →" on the right. The background is flat cream (no gradient). The page stays light on graphics so it's quick to scan; no illustrated extras (the fun belongs to the tree).
- **About me:** a bio, a Q&A on a bark rail, and an interactive orange slice (six wedges) with hanging prints. Bryan plans to revamp it.
- **Project window:** a top bar with the fruit, section tabs, a reading-progress branch and an X. The header has the title, summary and facts, with the produce scale on the right; the main photo or video sits below. Sections run down a bark rail with leaf markers. Bottom: "back to the tree" and "see every project." Only when the window was opened from the every project page, a "next project" card sits above those buttons, following what comes next on that page: from a featured tile it goes to the next featured tile, then into the section lists (by section, newest first), wrapping back to the top; it swaps the window in place, so closing still returns to every project. The X, Escape, clicking outside, or Back all return you exactly where you were.
- **Footer:** green band, a fruit crate ("let's squeeze in a chat"), email with copy, and page links.
- **Favicon and share card:** the bqn sun, drawn as an inline SVG in the page, plus `images/favicon-32.png` and `images/apple-touch-icon.png` (the sun on cream) for Safari and iPhones. A shared link shows `images/og-card.png` (1200×630: the sun, Bryan's name and tagline on the left, and the real tree from the site on the right, rebuilt for the card with fruit packed a little closer vertically so some share a height, filling the right side from the top of the card down to grass that runs the whole width, with more leaves drawn the way they grow (angled off the branch at widely mixed angles, mostly alternating sides, sometimes in pairs, some sagging, in mixed sizes and three close greens; not all large, and not all pointing up), no dragonfruit or sapling, and the slanted trunk base sunk into the grass band so there is no gap; Bryan wanted the tree, not fruit on a branch). It's rendered from `tools/og-card.html` with headless Chrome; re-render it if the name, tagline or fruit change.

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
| The Avant Garden (interactive tree) | physical | Jun 2026 | full; tree built with Tristan Zhu; event team Kevin Chen, Zachary Guo, Hannah Fung, Kyle Tianshi |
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
- **Layout and features:** AI-sounding taglines like "short on time? start with these.", the yellow rounded box around featured projects (felt flat), the featured clothesline, the featured wooden shelf and hanging sign, the index-tab filter, a resume link, older/newer project buttons everywhere (the "next project" card only from every project is the exception Bryan asked for), a single shared growth mask, the hamburger/cloud menu, a crate frame and shipping label around hero images, right-aligned side-by-side photo layouts, background-removed cutouts, rounded photo corners, the "into" subtext on the orange slice.

## Open threads
- Revamp the about me page.
- Walker Bottle v2: add what Bryan is testing and has learned so far.
- Avant Garden: a "what I learned" section, if Bryan writes one.
- Art pieces still need content.
- The Water Propulsion Rocket page, when Bryan is ready to unhide it.
