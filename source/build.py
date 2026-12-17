import os, json, shutil, html
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRCDIR=ROOT+"/source"; OUT=ROOT+"/site"
# wipe the built site but keep processed photos
for n in os.listdir(OUT) if os.path.isdir(OUT) else []:
    if n=="photos": 
        for m in os.listdir(OUT+"/photos"):
            if m!="img": p=OUT+"/photos/"+m; shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
        continue
    p=OUT+"/"+n; shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(OUT+"/assets",exist_ok=True)
shutil.copy(SRCDIR+"/site.css", OUT+"/assets/site.css")
shutil.copytree(SRCDIR+"/static/fonts", OUT+"/assets/fonts")
shutil.copytree(SRCDIR+"/static/img", OUT+"/assets/img")
shutil.copy(SRCDIR+"/static/resume.pdf", OUT+"/resume.pdf")
shutil.copy(SRCDIR+"/static/_redirects", OUT+"/_redirects")

FADE='<script>(function(){if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;document.querySelectorAll(".card img,.grid img,.dec img,.hero img").forEach(function(i){if(i.complete)return;i.classList.add("fade");i.addEventListener("load",function(){i.classList.add("in")},{once:true})})})();</script>'
GA='<script async src="https://www.googletagmanager.com/gtag/js?id=G-08FCHLLYYN"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-08FCHLLYYN");document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href^=\'mailto:\']");if(a)gtag("event","email_click",{link_text:a.textContent.trim(),page_path:location.pathname,transport_type:"beacon"});});</script>'
EMAIL="davidpearlux@gmail.com"; LI="https://www.linkedin.com/in/davidpearlux"
def head(title, desc):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="preload" href="/assets/fonts/newsreader-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">{GA}</head><body><a class="skip" href="#main">Skip to content</a>'''
def nav(cur):
    items=[("Work","/"),("Photos","/photos/"),("Resume","/resume.pdf")]
    return '<nav class="nav" aria-label="Main"><a href="/" aria-label="David Pearl, home"><span class="mark" aria-hidden="true"></span></a>'+"".join(f'<a href="{u}"{" aria-current=\"page\"" if n==cur else ""}>{n}</a>' for n,u in items)+'</nav>'
links=f'<p><a href="mailto:{EMAIL}">Email</a> / <a href="{LI}">LinkedIn</a> / <a href="/resume.pdf">Resume (PDF)</a></p>'

SITE="https://davidpearlux.com"
PERSON={"@context":"https://schema.org","@type":"Person","name":"David Pearl","alternateName":"David Pearl UX","url":SITE+"/","jobTitle":"Staff Product Designer","email":"mailto:davidpearlux@gmail.com","image":SITE+"/assets/og.jpg","address":{"@type":"PostalAddress","addressLocality":"Denver","addressRegion":"CO","addressCountry":"US"},"alumniOf":{"@type":"CollegeOrUniversity","name":"University of Washington"},"knowsAbout":["UX design","Product design","Usability research","Service design","Health services","Accessibility"],"sameAs":["https://www.linkedin.com/in/davidpearlux","https://github.com/DavidPearlUX"]}
PAGES=[]
def seo(path,s):
    url=SITE+path.replace("index.html","")
    PAGES.append(url)
    extra=f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="David Pearl, UX"><meta property="og:image" content="{SITE}/assets/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="David Pearl"><link rel="icon" href="/favicon.svg" type="image/svg+xml">'
    if path=="/index.html": extra+='<script type="application/ld+json">'+json.dumps(PERSON)+'</script>'
    return s.replace('<link rel="stylesheet"',extra+'<link rel="stylesheet"',1)
def write(path, s):
    s=seo(path,s) if path!="/404.html" else s.replace("<head>","<head><meta name=\"robots\" content=\"noindex\">")
    os.makedirs(os.path.dirname(OUT+path), exist_ok=True); open(OUT+path,"w").write(s+FADE+"</body></html>\n")

CASES=[
 dict(slug="provider-matching", card="provider-matching-1", tags=["VA.gov","Research","AI"], meta="VA Health scheduling, in beta",
  ctx="VA Health scheduling, for VA&#39;s Office of the CTO (OCTO), through Ad Hoc",
  h1="Nearly doubled scheduling completion for Veterans, from 26% to 48%",
  summary="Veterans with a referral could finally book care online, and most quit while choosing who to see. I tested the AI assistant meant to help, and found they didn&#39;t use it. So I rebuilt the flow around what they did use.",
  hero=["provider-matching-1","provider-matching-2"],
  stats=[("26% → 48%","Scheduling completion on the live best-match tool, in 5 months"),("1 tap","To reach review, instead of 3 on the VA.gov calendar"),("82","Typed messages tested for safety; each now gets a sensible answer")],
  glance=[("Role","Lead designer. Scheduling flow, usability study, assistant redesign, chatbot UI component"),("Team","PM, 3 engineers, content designer, VA product owners in OCTO"),("Research","14 Veterans in remote sessions, 6 simulated persona walkthroughs"),("Status","Live best-match tool; redesigned assistant in beta")],
  secs=[('Where it started', ['A new law pushed VA to let Veterans book care online. Only 26% who started scheduling finished.', 'The hard part was choosing who to see and when. Open times are uneven: one provider has 18 on a Tuesday, another has 3 in a month. On a small phone, a month calendar leaves about 40 px per day, and most days are gray.']), ('What I found', ['I tested the first AI version with 14 Veterans, including 2 screen reader users. All 14 booked without help.', 'None used the chatbot on their own. Only 2 even noticed it. What they did trust were facts they could check: 11 praised the &quot;last seen&quot; tag, and 7 asked for provider credentials.']), ('What it changed', ['The live tool now leads with best-match providers and real open times, so Veterans can book without the chatbot. The research also drove a full redesign of the assistant, built on a chatbot component I designed. It&#39;s in beta now.', 'In 5 months, completion nearly doubled, from 26% to 48%.'])],
  decs=[("Show real times first","None of the 14 Veterans used the chatbot on their own, and only 2 noticed it. So the first answer skips the chat and shows best-matched providers, each with their next 4 open times. One tap goes to review, and nothing is booked until Confirm.","provider-matching-1","Best-matched providers, each with their next 4 open times"),
   ("List only days with times","One provider had 18 times on a Tuesday and another had 3 in a month, and on a small phone a month calendar leaves about 40 px per day, mostly gray. &quot;View all dates&quot; skips the gray days and groups busy days into morning and afternoon. When a provider hasn&#39;t opened times, it says &quot;not open yet,&quot; which means something different from fully booked.","provider-matching-2","The date list, with morning and afternoon groups"),
   ("Show the reasoning","Several Veterans asked what &quot;best match&quot; meant, and 11 praised the &quot;last seen&quot; tag. Veterans trusted facts they could check, so &quot;Why these matches?&quot; explains the order, and cards show when a Veteran last visited a provider.","provider-matching-3","Why these matches? explains how providers are ranked"),
   ("Put safety ahead of scheduling","I tested 82 typed messages. About 47 failed or answered the wrong question at first. After the fixes, each one gets a sensible answer. Messages in crisis go to the Veterans Crisis Line, and medical emergencies go to 911.","provider-matching-4","The emergency reply: 911 and the nearest emergency room first, then a way back to scheduling"),
   ("Build accessibility in","Layouts hold at 320 px wide and 200% text. Focus stays where people expect it, each reply announces once, and buttons name their provider for screen readers. Automated axe scans ran at every step.",None,None)],
  next=["Test with 6 to 8 Veterans on their own phones, including screen reader, large-text, and older users. Compare the date list with the traditional calendar in task-based testing, and test with VoiceOver and TalkBack."]),
 dict(slug="onboarding", card="onboarding-1", tags=["VA.gov","Onboarding"], meta="VA.gov onboarding, launched 2026",
  ctx="VA.gov onboarding, through Ad Hoc. Live since August 2026",
  h1="Cut the steps to a first benefit application by 75% for new Veterans",
  summary="New Veterans signed in to VA.gov and got no guidance on what to do next. I took over two years of stalled work, tested two directions with 16 Veterans, and launched the one they chose.",
  hero=["onboarding-1","onboarding-2"],
  stats=[("75%","Fewer steps to a first benefit application, counted in the design"),("14 of 16","Veterans chose the application-focused version"),("7 of 8","Found eligibility within 15 seconds after I switched the linked pages")],
  glance=[("Role","Lead designer and the only researcher, from February 2024"),("Team","Sign-in, content, and information architecture teams"),("Research","16 Veterans, 8 on phones. I wrote the plan and guide and moderated every session"),("Status","Live since August 2026")],
  secs=[('Where it started', ['A Veteran signing in to VA.gov for the first time got no guidance at all. Many found the site overwhelming.', 'The fix had been stuck for two years when I took it on.']), ('What I found', ['I tested two welcome screens with 16 Veterans. One offered benefits to apply for. The other offered tools like My VA.', '14 of 16 chose benefits, even the ones who said they were just browsing. 8 of 16 weren&#39;t sure what My VA was.', 'Halfway through, a second problem surfaced. The pages behind the welcome screen buried eligibility, and 6 of the first 8 couldn&#39;t find it quickly. I switched to simpler pages mid-study. In the last 8 sessions, 7 found it within 15 seconds.']), ('What it changed', ['The welcome screen now asks one question: &quot;What would you like to do first?&quot; It shows once, with a way back and no product tour. It launched in August 2026.', 'The path to a first benefit application is 75% shorter, counted step by step in the design.'])],
  decs=[("Lead with applications, not tools","New Veterans came for benefits, so the first choice offers benefits.","onboarding-1","The welcome modal: three benefits to start with"),
   ("Fix where the door leads","When the linked pages buried eligibility, I changed the pages mid-study instead of waiting for the next round.","onboarding-2","Where the disability choice leads: How to file a VA disability claim"),
   ("Show it once, with a way back","Veterans wanted help at the start and control after it. The modal offers Not right now, and says where to find it again under Get help on My VA.","onboarding-3","Where the education choice leads: Get GI Bill and other education benefits")],
  next=["Measure the modal in live use: application starts, satisfaction, and whether real Veterans see the 75% fewer steps. The study set targets of a 15% lift in application starts and a 5-point gain in satisfaction."]),
 dict(slug="status-card", card="status-card-2", tags=["VA app","Wallet"], meta="Veteran Status Card, 2024 to 2025",
  ctx="Veteran Status Card, VA.gov and the VA app, through Ad Hoc. September 2024 to July 2025",
  h1="Replaced 180K printed cards a year with one digital card",
  summary="Veterans had to request a printed status card that looked unofficial at the counter. I led VA.gov&#39;s first joint mobile and web launch to put one official card in the VA app, on the web, and in their phone&#39;s wallet.",
  hero=["status-card-2","status-card-3"],
  stats=[("180K","Printed card requests removed each year"),("100K+","Veterans with the card by Veterans Day"),("3 places","VA app, VA.gov, and Apple and Google Wallet")],
  glance=[("Role","Lead designer. Research, testing, and wallet card design"),("Team","VA.gov mobile app and web teams, in their first joint launch"),("Research","100+ business discount policies, legal requirements, 9 Veterans on the app and mobile web"),("Status","Live. Passed VA&#39;s Midpoint Review with full accessibility compliance")],
  secs=[('Where it started', ['Veterans requested 180K printed status cards a year. What arrived was a plain printout with no official look, and Veterans felt stressed using it.', 'Businesses check the card to give Veteran discounts. A digital version had to hold up at a checkout counter.']), ('What I found', ['I started with the rules: the legal requirements, 100+ business discount policies, and how retailers and ID.me verify Veterans. Then I tested with 9 Veterans.', 'The plan was an app-only card. Research showed Veterans needed it outside the app too.']), ('What it changed', ['The card launched in the VA app, on VA.gov, and in Apple and Google Wallet. It was the first product VA.gov&#39;s mobile and web teams ever launched together.', '20,000 Veterans added it in the first month. By Veterans Day, more than 100K had it.'])],
  decs=[("Design for the checkout counter","I grounded the card in 100+ business discount policies and how retailers verify Veterans. The old printout, shown here, had no official look.","status-card-1","Before: the old printable card, a plain box with no official look"),
   ("Follow each wallet&#39;s rules","Businesses check the card to give Veteran discounts, so the wallet versions show the VA seal, service period, and disability rating, laid out to Apple and Google Wallet guidelines.","status-card-3","The card in the add-to-wallet view"),
   ("One card, three places","When research showed Veterans needed the card outside the app, we brought it to the web instead of keeping it app-only.","status-card-2","The digital Veteran Status Card on VA.gov")],
  next=["Measure the card in real use. Track how often Veterans add it to Wallet and keep it there. Run a short intercept survey with Veterans after they use it, and ask a few retail partners whether staff accept it without a second check. Test it with screen reader and low-vision users at a real counter, where lighting and time pressure change what works."]),
 dict(slug="uw-childcare-finder", card="uw_home2", tags=["Applications","Research"], meta="UW Childcare Finder, 2022",
  ctx="UW Childcare Finder, for the University of Washington and Haggard Childcare Resources. 2022",
  h1="Cut non-critical support calls by 45% for UW&#39;s childcare centers",
  summary="Parents couldn&#39;t tell UW&#39;s childcare centers apart, and the application confused them, so they called staff instead. Our team rebuilt the finder around what makes each school different.",
  hero=["uw_steps2"], wide=True,
  stats=[("45%","Fewer non-critical support calls"),("127 → 170","Complete applications, year over year"),("3","Schools added that were missing from the finder")],
  glance=[("Role","UX strategist on a team of 5, also leading research and design"),("Client","University of Washington and Haggard Childcare Resources"),("Research","Review of 4 competing childcare sites, director and staff interviews, site visits, 30 parent surveys, card sorting with 12 parents, support call review"),("Timeline","10 weeks, spring 2022")],
  secs=[('Where it started', ['Haggard Childcare Resources runs 4 schools for the University of Washington. Its finder made them look like corporate daycares, and three schools were missing entirely. Parents had to print the application and mail it with a check.', 'So staff answered the same questions, call after call.']), ('What I found', ['I interviewed the director and staff, visited the schools, surveyed 30 parents, and ran card sorting with 12.', 'Each school had a real personality, from downtown community programs to lakeside outdoor play. The site showed none of it. The application had to stay complex, but the site dumped it all at once.']), ('What it changed', ['Each school got its own profile, and the application became 3 guided steps.', 'Non-critical support calls dropped 45%. Complete applications rose from 127 to 170.'])],
  decs=[("Give each school its own profile","Interviews and site visits showed each school had a personality the old site never showed, from downtown community programs to lakeside outdoor play. Profiles share one format for the essentials and leave room for what makes each school different.","uw_home2","The home page: what makes these schools different"),
   ("Turn the application into steps","The application has to stay complex because of university rules. I kept the rules and broke them into a 3-step walkthrough with help at the hard steps.","uw_steps2","The 3-step guide to applying to a UW Children&#39;s Center"),
   ("Let parents&#39; sorting shape the menu","Card sorting with 12 parents set the new structure, and the navigation now puts decision-critical facts first.",None,None)],
  next=["Watch parents use the finder in a moderated session to see where they still pick up the phone. Then tag support calls by topic for a few months, so each new call points to a page to fix."]),
]
MORE=[('VA', '2024', 'School officials spend most of their day in one tool, and the page buried it', 'Resources for Schools, VA.gov', ['Every school that accepts the GI Bill has a School Certifying Official, and they all work from the same VA page. Changing it meant getting all of them, and VA, to agree. I ran a focus group with about 14 officials, then tested a redesign with 6 more.', 'One line reframed the project: &ldquo;75% of my job is spent here.&rdquo; They meant the Enrollment Manager, and it was buried under everything else.', 'So I recommended rebuilding the page around it. It launched as the team&#39;s biggest release so far.'], None), ('VA', '2024', 'Every editor mixed up alt text and image descriptions', 'VA.gov CMS image uploader', ['VA medical center editors found adding photos slow and confusing. I watched 8 of them upload images, then tested a new uploader.', 'All 8 stumbled on the same thing. They couldn&#39;t tell an image description from alt text, so the words a screen reader speaks were a guess.', 'I recommended cutting the extra field so alt text gets written on purpose. Editors strongly preferred the new version, and it became the CMS image upload update.'], None), ('CDC', '2023', 'Made COVID-19 shots less scary for kids with intellectual disabilities', 'COVID-19 social stories, for CDC and RTI', ['People with intellectual and developmental disabilities are 3 times as likely to die from COVID-19, and most health materials aren&#39;t made for them. We tested ours with kids with IDD and their caregivers, which takes patience and a lot of care.', 'Testing showed what works: one main character, one action per story, and nothing extra. So the child helps write it. They draw who comes with them, circle how they get there, and color their own bandaid.', 'By the time they reach the clinic, they&#39;ve already been there once. What we learned became a guide for anyone making health materials for people with IDD.'], ('cdc', 'A page from the COVID-19 shot story with a box for kids to write or draw who goes with them')), ('HHS', '2023', 'Tabs beat a sidebar: people found 48% more health topics', 'MyHealthfinder', ['MyHealthfinder gives people personal preventive health advice across 100+ topics in English and Spanish. People struggled to find topics, and an upcoming campaign needed it to work for Black and Hispanic women.', 'My first prototype used a sidebar, the way the old site did. Card sorting showed people grouped topics differently than we had, and 78% of testers chose tabs instead. So I changed course, and split each topic into &ldquo;The Basics&rdquo; and &ldquo;Take Action.&rdquo;', 'After launch, people found 48% more topics in 40% less time. It won the 2023 ClearMark Award for Best Digital Product.'], None), ('University of Washington', '2023', 'Designed vision therapy that toddlers will actually do', 'Visioneers capstone', ['Toddlers with amblyopia need vision therapy every day, at home. Getting a 2-year-old to do anything daily is hard.', 'Interviews with therapists, a parent survey, and research on kids&#39; habits shaped one goal: make it feel like play.', 'So it became a puzzle. It works with the red-green glasses kids already wear, with over 256 ways to play and an app for parents to log progress.'], ('visioneers', 'Puzzle pieces in red and green for vision therapy')), ('HHS', '2022', 'People wanted a few quick questions, not a long form', 'Move Your Way', ['Move Your Way plans a week of exercise, but it asked for everything up front. On phones, most people quit.', 'Testers wanted one question at a time.', 'So the form became a few quick steps. Mobile completion more than doubled, from 34% to 72%.'], None), ('VA', '2022', 'Veterans came to hear from other Veterans, not to follow a guided path', 'AboutFace, National Center for PTSD', ['AboutFace lets Veterans hear from other Veterans living with PTSD. The old home page showed two white male Veterans and didn&#39;t say who the site was for. I led the home page design and the research for the whole site.', 'Testing with 12 Veterans made one thing clear: other Veterans&#39; faces and stories were the draw, more than any guided path. Women Veterans told us they didn&#39;t see themselves at all. So the home page put Veteran videos up front, with each person&#39;s name and branch, and showed a wider range of Veterans.', 'Engagement nearly doubled, from 32% to 60% of visitors.'], ('aboutface', 'AboutFace home page with Veterans&#39; photos and stories')), ('NimbleRx', '2022', 'All 6 people misread the same two words: &ldquo;pharmacy card&rdquo;', 'Student project, University of Washington', ['In grad school, our team of 4 tested NimbleRx&#39;s prescription delivery flow with 6 people.', 'All 6 stopped at the same two words: &ldquo;pharmacy card.&rdquo; Guesses ranged from a loyalty card to something to show their doctor.', 'Two words were breaking the whole flow. We recommended plainer language and a step tracker. NimbleRx now serves independent pharmacies across the US.'], None), ('EWG', '2021 to 2022', 'Cut scientists&#39; document review time by 80%', 'Internal review tools, Environmental Working Group', ['EWG scientists check every ingredient in every product that applies for the EWG Verified mark. Their tools made it slow.', 'I interviewed the scientists and reviewers, then redesigned both sides: a step-by-step submission for companies, and a review screen that flags what needs a scientist&#39;s eye.', 'Review time dropped 80%.'], ('ewg', 'EWG Verified ingredient disclosure form')), ('MITRE', '2020', 'A family of five faced 70 forms in two weeks. We made it one link.', 'Sara Alert', ['Sara Alert let people exposed to COVID-19 report symptoms to their health department every day for two weeks. Each person in a home got their own link, so a family of five faced 70 forms. The messages were robotic, and the form was English-only with tiny checkboxes. I led the design over 10 weeks.', 'The daily text became one link for the whole household, with first names instead of codes. Working with an illustrator, we turned symptoms into picture cards, refined with feedback from 35 people who don&#39;t speak English. My household flow assumed people would pick symptoms first, like choosing airline seats. Testing showed they picked family members first, so I flipped it.', 'One message, one link, and a form you can use without reading English.'], ('sara', 'Illustrated symptom cards from the Sara Alert check-in'))]
ALT={c["card"]:c["h1"] for c in CASES}
# HOME
cards="".join(f'''<a class="card" href="/work/{c["slug"]}/"><div class="frame"><img src="/assets/img/{c["card"]}.webp" alt="" loading="lazy"{' style="width:80%"' if c.get("wide") else ""}></div><div class="body"><span class="t">{c["h1"]}</span><span class="small muted">{c["meta"]}</span><div class="tags">{"".join(f"<span>{t}</span>" for t in c["tags"])}</div></div></a>''' for c in CASES)
LOGO={'CDC': 'cdc', 'HHS': 'hhs', 'MITRE': 'mitre', 'VA': 'va', 'Ad Hoc': 'adhoc', 'EWG': 'ewg', 'NimbleRx': 'nimblerx', 'University of Washington': 'uw'}
more='<div class="more">'+"".join(f'<details><summary><span class="who"><img class="lg-{LOGO[c]}" src="/assets/img/logos/{LOGO[c]}.webp" alt="{c}" loading="lazy"><small>{y}</small></span><span class="tt"><b>{h}</b><span>{pj}</span></span><i aria-hidden="true"></i></summary><div class="body">'+"".join(f"<p>{x}</p>" for x in ps[:-1])+f'<p class="payoff">{ps[-1]}</p>'+(f'<img class="shot" src="/assets/img/more/{im[0]}.webp" alt="{im[1]}" loading="lazy">' if im else '')+'</div></details>' for c,y,h,pj,ps,im in MORE)+'</div>'
home=head("David Pearl, UX and Product Designer","Staff product designer. Nine years designing health services for the government, from usability studies to the flows that come out of them.")+f'''<div class="layout"><div class="side">{nav("Work")}
<div class="name"><h1>David Pearl</h1><div>Staff Product Designer</div></div>
<p class="lede">I&#39;ve spent nine years designing health services for the government. I plan and moderate the usability studies, then design the flows that come out of them.</p>
<p style="max-width:36ch">Right now I design how Veterans book medical appointments for the Department of Veterans Affairs.</p>
<p style="max-width:36ch;color:var(--soft)">Colorado designer with a camera, a pottery wheel, and a long list of places to go.</p>{links}
<div class="loc small muted">Denver, Colorado</div></div>
<main id="main"><section style="display:flex;flex-direction:column;gap:24px"><h2 class="sec-h">Case studies</h2><div class="cards">{cards}</div></section>
<section style="display:flex;flex-direction:column;gap:16px"><h2 class="sec-h">More work</h2>{more}</section></main></div>'''
write("/index.html", home)

# CASES
def pic(n,alt,cls=""): return f'<img src="/assets/img/{n}.webp" alt="{alt}" loading="lazy">'
for i,c in enumerate(CASES):
    nx=CASES[(i+1)%len(CASES)]
    ids=["start","found","changed"]
    gl='<dl class="glance">'+"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in c["glance"])+"</dl>"
    toc='<div class="toc"><span class="small muted">On this page</span>'+"".join(f'<a href="#{ids[k]}">{s[0]}</a>' for k,s in enumerate(c["secs"]))+'<a href="#decisions">Key decisions</a><a href="#next">What I&#39;d do next</a></div>'
    hero='<div class="hero">'+"".join(f'<img src="/assets/img/{h}.webp" alt="">' for h in c["hero"])+'</div>'
    st='<div class="stats">'+"".join(f'<div><b>{a}</b><span class="small muted">{b}</span></div>' for a,b in c["stats"])+'</div>'
    secs="".join(f'<section class="prose" id="{ids[k]}"><h2>{h}</h2>'+"".join(f"<p>{p}</p>" for p in ps)+'</section>' for k,(h,ps) in enumerate(c["secs"]))
    decs="".join(f'<div class="dec"><div style="display:flex;flex-direction:column;gap:8px"><span class="small muted">Decision {n+1}</span><h3>{a}</h3><p>{b}</p></div>'+(f'<div class="pic"><img src="/assets/img/{im}.webp" alt="{alt}" loading="lazy"></div>' if im else '<div></div>')+'</div>' for n,(a,b,im,alt) in enumerate(c["decs"]))
    nxt="".join(f"<p>{p}</p>" for p in c["next"])
    page=head(c["h1"].replace("&#39;","'")+" | David Pearl", c["summary"])+f'''<div class="layout"><div class="side case">{nav("Work")}
<a href="/" class="small muted" style="margin-top:72px">All case studies</a>{gl}{toc}</div>
<main id="main" class="cs"><header><span class="small muted">{c["ctx"]}</span><h1>{c["h1"]}</h1><p class="summary">{c["summary"]}</p>{hero}{st}
<details class="mobile-glance"><summary>At a glance</summary>{gl}</details></header>
{secs}<section class="decisions" id="decisions"><h2>Key decisions</h2>{decs}</section>
<section class="prose" id="next"><h2>What I&#39;d do next</h2>{nxt}</section>
<a class="next" href="/work/{nx["slug"]}/"><span class="small muted">Next case study</span><span class="serif">{nx["h1"]}</span></a></main></div>'''
    write(f"/work/{c['slug']}/index.html", page)

# PHOTOS
data={"photos":json.load(open(SRCDIR+"/photos.json"))}
ALB=json.load(open(SRCDIR+"/albums.json"))
RECS={a["slug"]:a.get("recs",[]) for a in ALB}
MAPAREA={a["slug"]:a.get("mapArea",a["name"]) for a in ALB}
PLACES=[(a["slug"],a["name"],a["country"],a["year"],a["cover"]) for a in ALB]
aside_ph=lambda cur: f'''<div class="side">{nav("Photos")}<div class="name"><h1>Photos</h1><div>David Pearl</div></div>
<p class="lede">Pictures from the places I travel.</p>
<p class="small muted" style="max-width:36ch">Shot on a Sony a6000 with a Sigma 30mm lens, or an iPhone 15 Pro with the Camera app by Not Boring Software.</p>
<nav class="albums" aria-label="Places">'''+"".join(f'<a href="/photos/{s}/"{" aria-current=\"page\"" if s==cur else ""}><span>{n}</span><span class="muted">{y}</span></a>' for s,n,c,y,_ in PLACES)+f'</nav>{links}<div class="loc small muted">Denver, Colorado</div></div>'
STACKJS='<script>(function(){if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;document.querySelectorAll("[data-stack]").forEach(function(st){var im=st.querySelectorAll("img"),i=0,t=null;if(im.length<2)return;function go(n){im[i].classList.remove("on");i=n%im.length;im[i].classList.add("on")}function start(){if(t)return;go(i+1);t=setInterval(function(){go(i+1)},2400)}function stop(){clearInterval(t);t=null;go(0)}var a=st.closest("a");if(matchMedia("(hover: hover)").matches){a.addEventListener("pointerenter",start);a.addEventListener("pointerleave",stop);a.addEventListener("focus",start);a.addEventListener("blur",stop)}else{var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){io.disconnect();var n=0;var r=setInterval(function(){go(i+1);if(++n>=im.length){clearInterval(r)}},2400)}},{threshold:.6});io.observe(st)}})})();</script>'

import urllib.parse
def recs_html(s,n):
    out='<aside class="recs" aria-labelledby="recs-h"><h3 id="recs-h">My picks</h3>'
    for g in RECS[s]:
        out+=f'<div><h4>{g["label"]}</h4><ul>'+"".join(f'<li><a href="https://www.google.com/maps/search/?api=1&amp;query={urllib.parse.quote((i.split("|")[1] if "|" in i else i+", "+n))}" rel="noopener">{html.escape(i.split("|")[0])}</a></li>' for i in g["items"])+'</ul></div>'
    return out+'<p class="small muted">Links open in Google Maps.</p></aside>'
def stack(s,cv):
    ps=[p for p in data["photos"] if p["album"]==s]
    picks=[cv]+[p["thumb"].split("/")[-1].replace("-thumb.webp","") for p in ps if cv not in p["thumb"]][1:9:2][:3]
    return '<div class="stack" data-stack>'+"".join(f'<img src="/photos/img/{s}/{n}-thumb.webp" alt="" loading="lazy"{" class=\"on\"" if k==0 else ""}>' for k,n in enumerate(picks))+'</div>'
idx="".join(f'<a class="place" href="/photos/{s}/">{stack(s,cv)}<div><div class="serif">{n}</div><div class="serif sub">{c}</div><div class="small muted">{y}. {sum(1 for p in data["photos"] if p["album"]==s)} photos</div></div></a>' for s,n,c,y,cv in PLACES)
write("/photos/index.html", head("Photos | David Pearl","Pictures from the places David Pearl travels.")+f'<div class="layout">{aside_ph(None)}<main id="main"><section style="display:flex;flex-direction:column;gap:24px"><h2 class="sec-h">Places</h2><div class="places">{idx}</div></section></main></div>'+STACKJS)
JS='''<script>(function(){var b=[].slice.call(document.querySelectorAll(".grid button")),box=document.querySelector(".box"),img=box.querySelector("img"),cap=box.querySelector(".c"),i=0,last;
function show(n){i=(n+b.length)%b.length;img.style.opacity=0;var s=b[i].dataset.full;var pre=new Image();pre.onload=function(){img.src=s;img.style.opacity=1};pre.src=s;img.alt=b[i].querySelector("img").alt;cap.textContent=(i+1)+" of "+b.length}
function open(n){last=document.activeElement;show(n);box.hidden=false;box.querySelector(".x").focus();document.body.style.overflow="hidden"}
function close(){box.hidden=true;document.body.style.overflow="";if(last)last.focus()}
b.forEach(function(x,n){x.addEventListener("click",function(){open(n)})});
box.querySelector(".x").onclick=close;box.querySelector(".p").onclick=function(){show(i-1)};box.querySelector(".n").onclick=function(){show(i+1)};
box.addEventListener("click",function(e){if(e.target===box)close()});
document.addEventListener("keydown",function(e){if(box.hidden)return;if(e.key==="Escape")close();if(e.key==="ArrowLeft")show(i-1);if(e.key==="ArrowRight")show(i+1);
if(e.key==="Tab"){var f=[].slice.call(box.querySelectorAll("button"));var a=f.indexOf(document.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}});
var sx=null;box.addEventListener("touchstart",function(e){sx=e.touches[0].clientX},{passive:true});box.addEventListener("touchend",function(e){if(sx===null)return;var d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40)show(i+(d<0?1:-1));sx=null});})();</script>'''
for s,n,c,y,_ in PLACES:
    ps=[p for p in data["photos"] if p["album"]==s]
    grid="".join(f'<button type="button" data-full="/photos/{p["full"]}" aria-label="Open photo {k+1} of {len(ps)}"><img src="/photos/{p["thumb"]}" alt="" width="{p["w"]}" height="{p["h"]}" loading="lazy"></button>' for k,p in enumerate(ps))
    pg=head(f"{n} | Photos | David Pearl",f"Photos from {n}, {c}, {y}.")+f'''<div class="layout">{aside_ph(s)}<main id="main"><section style="display:flex;flex-direction:column;gap:24px">
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap"><div><h2 class="serif" style="font-size:31px;line-height:1.15">{n}</h2><div class="serif sub" style="font-size:31px;line-height:1.15">{c}</div><span class="small muted">{y}. {len(ps)} photos</span></div><a class="small" href="/photos/">All places</a></div>
{'<div class="album">' if RECS.get(s) else ''}<div class="grid">{grid}</div>{recs_html(s,MAPAREA[s]) if RECS.get(s) else ''}{'</div>' if RECS.get(s) else ''}</section></main></div>
<div class="box" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><img src="" alt=""><button class="x" type="button">Close</button><button class="p" type="button" aria-label="Previous photo">←</button><button class="n" type="button" aria-label="Next photo">→</button><div class="c" aria-live="polite"></div></div>{JS}'''
    write(f"/photos/{s}/index.html", pg)
write("/404.html", head("Page not found | David Pearl","Page not found")+f'<div class="layout"><div class="side">{nav("")}</div><main id="main"><h1 style="font-size:31px">This page moved or doesn&#39;t exist</h1><p>Go to <a href="/">case studies</a> or <a href="/photos/">photos</a>.</p></main></div>')
print("built")

open(OUT+"/robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: https://davidpearlux.com/sitemap.xml\n")
open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc></url>" for u in PAGES)+'<url><loc>https://davidpearlux.com/resume.pdf</loc></url></urlset>\n')
open(OUT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M16 3c7 0 13 5 13 12.5S23.5 29 16 29 3 24 3 16.5 9 3 16 3z" fill="#9A3B1C"/></svg>')
im=Image.open(OUT+"/photos/img/mexico-city/img-e2803.webp").convert("RGB");w,h=im.size;t=int(w*630/1200);im.crop((0,(h-t)//2,w,(h-t)//2+t)).resize((1200,630)).save(OUT+"/assets/og.jpg",quality=85)
print("seo files written")
