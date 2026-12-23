"""The design system page at /design-system/. It is built from the same CSS and the same
component functions as the site, so every preview here is the real component."""

COLORS = [
    ("--paper", "#F5F2EC", "Page background"),
    ("--surface", "#FFFFFF", "Cards, swatches, screenshots on tint"),
    ("--tint", "#ECE5DA", "Every media frame and hero. The only tint"),
    ("--ink", "#24211D", "Headings, primary text, strong rules"),
    ("--soft", "#4A463F", "Body copy in prose and decisions"),
    ("--muted", "#6B655C", "Metadata, secondary text, labels"),
    ("--line", "#D9D3C8", "Dividers and borders"),
    ("--link-line", "#948A7D", "Link underlines at rest"),
    ("--clay", "#9A3B1C", "Interaction only: hover, focus, current page, disclosure icon, the mark"),
]

TYPE = [
    ("Display", "Case study H1", "Newsreader 400", "40 / 1.1", "-0.015em", "18ch", "31 / 1.15 below 1024",
     '<p style="font-family:var(--serif);font-size:40px;line-height:1.1;letter-spacing:-.015em;max-width:18ch">Nearly doubled scheduling completion</p>'),
    ("Name", "Home H1 and role", "Newsreader 500 / 400", "31 / 1.2", "-0.005em", "none", "Role drops to 25",
     '<div class="name" style="margin:0"><div class="n">David Pearl</div><div class="role">Staff Product Designer and UX&nbsp;Researcher</div></div>'),
    ("H2", "Case study sections", "Newsreader 500", "25 / 1.2", "0", "600px", "same",
     '<h2 style="font-size:25px;line-height:1.2">What I found</h2>'),
    ("Card title", "Case cards", "Newsreader 400", "25 / 1.2", "-0.005em", "none", "20 / 1.3 below 640",
     '<p style="font-family:var(--serif);font-size:25px;line-height:1.2;letter-spacing:-.005em">Replaced a printed card Veterans requested 180K times a year</p>'),
    ("H3", "Decisions, footer prompt", "Newsreader 500", "20 / 1.3", "0", "32ch", "same",
     '<h3 style="font-size:20px;line-height:1.3">Show real times first</h3>'),
    ("Lede", "Intro and case summary", "Newsreader 400", "20 / 1.45", "0", "34em", "same",
     '<p class="lede">I plan and moderate the usability studies, then design the flows that come out of them.</p>'),
    ("Section label", "Home and photo sections", "Inter 500, uppercase", "13 / 1.2", "0.06em", "none", "same",
     '<p class="sec-h">Case studies</p>'),
    ("Body", "All running text", "Inter 400", "16 / 1.6", "0", "600px", "same",
     '<p style="color:var(--soft);max-width:600px">None used the chatbot on their own. Only 2 even noticed it. What they did trust were facts they could check.</p>'),
    ("Metadata", "Card meta, context lines, stat captions, glance values", "Inter 400", "14 / 1.5", "0", "none", "same",
     '<p class="meta">VA Health scheduling, in beta</p>'),
    ("Eyebrow", "Decision numbers, years, captions, glance labels", "Inter 400", "13 / 1.4", "0.01em", "none", "same",
     '<p class="eyebrow">Decision 1</p>'),
    ("Stat", "Stat numbers", "Newsreader 400, tabular figures", "39 / 1", "-0.01em", "none", "31 below 1024",
     '<p style="font-family:var(--serif);font-size:39px;line-height:1;letter-spacing:-.01em;font-variant-numeric:lining-nums tabular-nums">26% → 48%</p>'),
]

SPACE = [("--s1", 4), ("--s2", 8), ("--s3", 12), ("--s4", 16), ("--s5", 24), ("--s6", 32), ("--s7", 48), ("--s8", 64), ("--s9", 96)]


def _lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted([_lum(a), _lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def page(head, nav, card, CASES, MORE, logo, foot, links):
    sw = "".join(
        f'<div class="swatch"><div class="chip" style="background:{hx}"></div><div class="info"><b>{tok}</b>'
        f'<span class="num">{hx}</span><span class="muted">{use}</span>'
        f'<span class="muted num">{contrast(hx, "#F5F2EC"):.1f}:1 on paper · {contrast(hx, "#FFFFFF"):.1f}:1 on white</span></div></div>'
        for tok, hx, use in COLORS)

    pairs = [("--ink", "#24211D", "--paper", "#F5F2EC"), ("--soft", "#4A463F", "--paper", "#F5F2EC"),
             ("--muted", "#6B655C", "--paper", "#F5F2EC"), ("--muted", "#6B655C", "--tint", "#ECE5DA"),
             ("--clay", "#9A3B1C", "--paper", "#F5F2EC"), ("--clay", "#9A3B1C", "--tint", "#ECE5DA"),
             ("--link-line", "#948A7D", "--paper", "#F5F2EC"), ("--overlay-muted", "#C9C1B4", "--overlay", "#141210")]
    def verdict(r, tok):
        if tok == "--link-line": return "Non-text, needs 3:1. Passes" if r >= 3 else "Fails"
        return "AA text" if r >= 4.5 else ("AA large text only" if r >= 3 else "Fails")
    ctab = "".join(f'<tr><td><code>{a}</code></td><td><code>{c}</code></td><td class="num">{contrast(b, d):.2f}:1</td><td>{verdict(contrast(b, d), a)}</td></tr>' for a, b, c, d in pairs)

    ty = "".join(
        f'<div class="type-row"><div class="meta"><b style="color:var(--ink);font-weight:500">{n}</b><br>{use}<br>{fam}<br>'
        f'<span class="num">{sz}</span> · tracking {tr}<br>max width {mw}<br>Small screens: {mob}</div><div>{demo}</div></div>'
        for n, use, fam, sz, tr, mw, mob, demo in TYPE)

    sp = "".join(f'<div class="scale-row"><span><code>{t}</code> {v}px</span><span style="width:{v * 3}px"></span></div>' for t, v in SPACE)

    c0 = CASES[0]
    decision_img = c0["decs"][0]
    first_more = MORE[0]
    more_demo = (f'<div class="more"><details><summary><span class="who">{logo(first_more[0])}<small>{first_more[1]}</small></span>'
                 f'<span class="tt"><b>{first_more[2]}</b><span>{first_more[3]}</span></span><i class="plus" aria-hidden="true"></i></summary>'
                 f'<div class="body"><p>{first_more[4][0]}</p><p class="payoff">{first_more[4][-1]}</p></div></details></div>')
    stats = '<div class="stats">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in c0["stats"]) + '</div>'
    w, h = 494, 735
    dec_img = (f'<div class="dec"><div class="txt"><span class="eyebrow">Decision 1</span><h3>{decision_img[0]}</h3><p>{decision_img[1]}</p></div>'
               f'<div class="frame"><img src="/assets/img/{decision_img[2]}.webp" alt="{decision_img[3]}" width="{w}" height="{h}" loading="lazy"></div></div>')
    last = c0["decs"][-1]
    dec_txt = f'<div class="dec dec--text"><div class="txt"><span class="eyebrow">Decision 5</span><h3>{last[0]}</h3><p>{last[1]}</p></div></div>'

    body = f'''<div class="layout"><div class="side case">{nav("")}
<div class="name" style="margin-top:72px"><h1>Design system</h1><div class="role">davidpearlux.com</div></div>
<div class="toc"><span class="eyebrow">On this page</span><a href="#principles">Principles</a><a href="#color">Color</a><a href="#type">Typography</a><a href="#space">Spacing</a><a href="#shape">Shape</a><a href="#layout">Layout</a><a href="#motion">Motion</a><a href="#components">Components</a><a href="#access">Accessibility</a><a href="#rules">Rules</a></div></div>
<main id="main" class="ds">
<header class="col-24"><span class="meta">Version 1.0, December 2026. Source: source/site.css and source/build.py</span>
<p class="lede">One warm paper surface, one serif for voice, one sans for facts, and one accent that only ever means &ldquo;you can act on this.&rdquo;</p>
<p style="max-width:600px;color:var(--soft)">Every value on the site comes from a token on this page. Every preview below is the real component, rendered with the live stylesheet, so this page and the site can&rsquo;t drift apart. This page is not linked from the site and is hidden from search engines.</p></header>

<section id="principles"><h2>Principles</h2>
<table><tr><th>Principle</th><th>What it means in practice</th></tr>
<tr><td>Quiet surface, loud evidence</td><td>The page stays calm so numbers, quotes and screens carry the weight. No gradients, no decorative illustration. Two shadows only, both tokens.</td></tr>
<tr><td>Serif speaks, sans informs</td><td>Newsreader for the things David says: names, titles, ledes, payoffs. Inter for facts: body, metadata, labels.</td></tr>
<tr><td>Clay means action</td><td>The accent appears only on things you can use: hover, focus, current page, the disclosure icon. Never on static text.</td></tr>
<tr><td>Crop with intent</td><td>Every screenshot is cut for its slot and ends at a natural break, or runs off a frame edge on purpose. Frames keep their aspect ratio at every width. Screenshots keep their own corners; nothing adds rounding to them.</td></tr>
</table></section>

<section id="color"><h2>Color</h2>
<p style="max-width:600px;color:var(--soft)">Nine tokens. Use them by name. Adding a color needs a reason that none of these can serve.</p>
<div class="swatches">{sw}</div>
<h3>Contrast pairs</h3>
<table><tr><th>Foreground</th><th>Background</th><th>Ratio</th><th>WCAG 2.2</th></tr>{ctab}</table>
<p class="meta">Overlay for the photo viewer: <code>--overlay</code> rgba(20,18,16,.94), text <code>--overlay-text</code> #F5F2EC, caption <code>--overlay-muted</code> #C9C1B4.</p></section>

<section id="type"><h2>Typography</h2>
<p style="max-width:600px;color:var(--soft)">Two families, two weights each: Newsreader 400 and 500, Inter 400 and 500. Sizes follow a 1.25 ratio from 16: 13, 14, 16, 20, 25, 31, 40. Headings use <code>text-wrap: balance</code>; paragraphs use <code>pretty</code>. Figures are lining everywhere and tabular in stats and years.</p>
<div>{ty}</div>
<table><tr><th>Spacing rule</th><th>Value</th></tr>
<tr><td>Between body paragraphs</td><td>16px</td></tr><tr><td>After a lede or summary</td><td>24px</td></tr>
<tr><td>Above a case study H2</td><td>64px (section gap)</td></tr><tr><td>Below a case study H2</td><td>16px</td></tr>
<tr><td>Body measure</td><td>600px, about 70 characters</td></tr></table></section>

<section id="space"><h2>Spacing</h2>
<p style="max-width:600px;color:var(--soft)">A 4px base. Nothing on the site sits between two steps.</p>
<div class="spec">{sp}</div>
<table><tr><th>Use</th><th>Token</th></tr>
<tr><td>Inside a card, between frame and title</td><td><code>--s5</code> 24</td></tr><tr><td>Card padding</td><td><code>--s4</code> 16, <code>--s2</code> 8 below 640</td></tr>
<tr><td>Frame padding</td><td><code>--s6</code> 32, <code>--s5</code> 24 below 640</td></tr><tr><td>Between home sections and case study sections</td><td><code>--s8</code> 64, <code>--s7</code> 48 below 1024</td></tr>
<tr><td>Between places on Photos</td><td><code>--s7</code> 48 rows, <code>--s5</code> 24 columns</td></tr><tr><td>Page padding</td><td><code>--s7</code> 48, <code>--s5</code> 24 below 1024</td></tr></table></section>

<section id="shape"><h2>Shape</h2>
<div class="radius-demo"><div style="border-radius:8px"><code>--r-sm</code>&nbsp;8</div><div style="background:var(--surface);box-shadow:var(--shadow-lift)"><code>--shadow-lift</code></div><div style="border-radius:16px;background:var(--surface)"><code>--r-lg</code>&nbsp;16</div><div style="border-radius:999px"><code>--r-pill</code></div></div>
<table><tr><th>Token</th><th>Value</th><th>Use</th></tr>
<tr><td><code>--r-sm</code></td><td>8px</td><td>The tint panels behind heroes, frames and home thumbnails. Never on the photo or screenshot itself</td></tr>
<tr><td><code>--r-lg</code></td><td>16px</td><td>Case cards</td></tr>
<tr><td><code>--r-pill</code></td><td>999px</td><td>Reserved. Nothing uses it today</td></tr>
<tr><td><code>--border</code></td><td>1px solid --line</td><td>All dividers</td></tr>
<tr><td><code>--border-strong</code></td><td>1px solid --ink</td><td>Stat tops and the next-case rule, where a line marks a conclusion</td></tr>
<tr><td><code>--frame-shadow</code></td><td>0 0 0 1px rgba(36,33,29,.08)</td><td>A hairline that edges screenshots on the tint in case studies</td></tr>
<tr><td><code>--shadow-lift</code></td><td>hairline plus 0 12px 32px rgba(36,33,29,.16)</td><td>Home thumbnails only: lifts the key artifact off the tint so the card reads first. Made from <code>--ink</code>, so it stays warm</td></tr>
<tr><td><code>--shadow-lift-shape</code></td><td>drop-shadow(0 12px 16px rgba(36,33,29,.2))</td><td>The same lift as a filter, for a shaped object such as the Status Card, so the shadow follows its own corners</td></tr>
<tr><td><code>--shadow-print</code></td><td>Material 3 level 3: key 0 1px 3px at 30%, ambient 0 4px 8px 3px at 15%, in ink</td><td>Prints lower in the photo pile, which also dim to 90% brightness</td></tr>
<tr><td><code>--shadow-print-top</code></td><td>Material 3 level 5: key 0 4px 4px at 30%, ambient 0 8px 12px 6px at 15%, in ink</td><td>The top print in the photo pile</td></tr></table></section>

<section id="layout"><h2>Layout</h2>
<table><tr><th>Token or rule</th><th>Value</th></tr>
<tr><td>Max page width</td><td><code>--w-max</code> 1440px</td></tr>
<tr><td>Sidebar</td><td><code>--w-side</code> clamp(280px, 24vw, 384px), sticky from 1024 up</td></tr>
<tr><td>Column gap</td><td><code>--gutter</code> clamp(48px, 5vw, 96px)</td></tr>
<tr><td>Text measure</td><td><code>--w-text</code> 600px</td></tr>
<tr><td>Case thumbnail</td><td>aspect-ratio 4/3 on <code>--tint</code>, the study&rsquo;s key artifact large with no added rounding. Screens run off the bottom edge; a physical object such as the Status Card sits centered at a slight angle</td></tr><tr><td>Decision frame</td><td>aspect-ratio 5/4</td></tr><tr><td>Case hero</td><td>Height set by the screens, 48px padding (24px below 640). Shows every screen whole</td></tr>
<tr><td>Place cover</td><td>4/3, 16/9 when featured</td></tr></table>
<table><tr><th>Width</th><th>What changes</th></tr>
<tr><td>1280 and up</td><td>Sidebar plus two-column case cards. With an odd number of cards, the first spans the row with its image beside the text</td></tr>
<tr><td>1024 to 1279</td><td>Sidebar stays. Cards go to one column with the image beside the text</td></tr>
<tr><td>640 to 1023</td><td>Sidebar moves to the top, nav sticks. Cards keep image beside text</td></tr>
<tr><td>Below 640</td><td>Cards stack. Hero shows two screens. Contact moves to the footer</td></tr></table></section>

<section id="motion"><h2>Motion</h2>
<table><tr><th>Token</th><th>Value</th><th>Use</th></tr>
<tr><td><code>--fast</code></td><td>200ms</td><td>Link and title color</td></tr>
<tr><td><code>--med</code></td><td>300ms</td><td>Disclosure open and close, page transitions, lightbox, a print leaving the pile</td></tr>
<tr><td><code>--slow</code></td><td>500ms</td><td>Card image lift, prints settling, ceramics lift and tag</td></tr>
<tr><td><code>--long</code></td><td>700ms</td><td>Case study sections rising in, image fade-in</td></tr>
<tr><td><code>--ease</code></td><td>cubic-bezier(.2,0,0,1)</td><td>Things that stay on screen and move or change (Material 3 standard)</td></tr>
<tr><td><code>--ease-enter</code></td><td>cubic-bezier(.05,.7,.1,1)</td><td>Things arriving: fast start, long gentle stop (Material 3 emphasized decelerate)</td></tr>
<tr><td><code>--ease-exit</code></td><td>cubic-bezier(.3,0,.8,.15)</td><td>Things leaving: quick and quiet (Material 3 emphasized accelerate)</td></tr></table>
<p class="meta">Exits run shorter than entrances. Big moves get more time than small ones. Stats count up over 1.6s, and staggered items start 120ms apart.</p>
<p class="meta">All motion sits inside <code>prefers-reduced-motion: no-preference</code>. With reduced motion, nothing moves and the photo stacks stay on their first image.</p></section>

<section id="components" class="col-24"><h2>Components</h2>

<h3>Navigation</h3><div class="spec on-paper">{nav("Work")}</div>
<p class="meta">Mark, then Work, Photos, Resume. Current page gets a 2px clay underline. Sticky with a bottom rule below 1024.</p>

<h3>Section label</h3><div class="spec on-paper"><p class="sec-h">Case studies</p></div>
<p class="meta">Inter 500, 13px, uppercase, 0.06em, muted. Labels a group; it should read quieter than what it labels.</p>

<h3>Case card</h3><div class="spec on-paper"><div style="max-width:452px">{card(c0)}</div></div>
<p class="meta">Surface, 16px radius, 16px padding. Thumbnail on the tint, then an H3 title and one metadata line. Hover lifts the artifact 6px and turns the title clay. Between 640 and 1279 the thumbnail sits beside the text.</p>

<h3>Stat row</h3><div class="spec on-paper">{stats}</div>
<p class="meta">Three across, one ink rule on top of each. The number is the claim; the caption says how it was counted.</p>

<h3>Decision, with image</h3><div class="spec on-paper">{dec_img}</div>
<h3>Decision, text only</h3><div class="spec on-paper">{dec_txt}</div>
<p class="meta">Use the text-only variant whenever a decision has no screen that shows it. Never leave an empty column.</p>

<h3>Disclosure row</h3><div class="spec on-paper">{more_demo}</div>
<p class="meta">Logo in a fixed 32px box, year below it, title and project, clay plus. Rows are at least 88px tall. The same plus is used for the mobile At a glance panel.</p>

<h3>Link list</h3><div class="spec on-paper">{links}</div>

<h3>Next case link</h3><div class="spec on-paper"><a class="next" href="#components"><span class="meta">Next case study</span><span class="serif">{CASES[1]["h1"]}</span></a></div>

<h3>Footer</h3><div class="spec on-paper">{foot()}</div>
<p class="meta">On every page. The only contact on small screens, where the sidebar links are hidden.</p></section>

<section id="access"><h2>Accessibility</h2>
<table><tr><th>Rule</th><th>How the site meets it</th></tr>
<tr><td>Text contrast, AA</td><td>Every text pair above passes 4.5:1. Muted text is never set below 14px on tint</td></tr>
<tr><td>Focus</td><td>2px clay outline, 3px offset, on every focusable element</td></tr>
<tr><td>Targets</td><td>24px minimum inline, 48px for nav, footer links, disclosure rows and photo viewer buttons</td></tr>
<tr><td>Headings</td><td>One H1 per page. Card titles are H3 under a section H2</td></tr>
<tr><td>Images</td><td>Photos and decision screenshots have alt text. Card and hero screenshots use empty alt, since the title beside them says the same thing. Every image has width and height</td></tr>
<tr><td>Motion</td><td>Respects reduced motion everywhere</td></tr>
<tr><td>Skip link</td><td>First focusable element on every page</td></tr></table></section>

<section id="rules"><h2>Rules</h2>
<table><tr><th>Do</th><th>Instead of</th></tr>
<tr><td>Cut a new crop for each slot and add it to <code>source/make_crops.py</code></td><td>Reusing one tall screenshot everywhere</td></tr>
<tr><td>Export screenshots at 2x the size they display</td><td>Letting the browser scale a small image up</td></tr>
<tr><td>Use a token</td><td>Typing a hex value or a pixel value into a rule</td></tr>
<tr><td>Add a component here before using it twice</td><td>One-off inline styles</td></tr>
<tr><td>Keep photos and screenshots square, unless the object itself is rounded, like the Veteran Status Card</td><td>Rounding an image in CSS, or keeping a phone frame&#39;s curved corners in a crop</td></tr>
<tr><td>Keep clay for interaction</td><td>Using it to decorate headings or labels</td></tr></table></section>
</main></div>'''
    return head("Design system | David Pearl", "The design tokens and components behind davidpearlux.com.") + body
