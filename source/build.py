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
  summary="Veterans with a referral could book care online, but most quit while choosing who to see and when. I tested the first AI assistant, then led its redesign around real open times.",
  hero=["provider-matching-1","provider-matching-2"],
  stats=[("26% → 48%","Scheduling completion on the live best-match tool, in 5 months"),("1 tap","To reach review, instead of 3 on the VA.gov calendar"),("82","Typed messages tested for safety; each now gets a sensible answer")],
  glance=[("Role","Lead designer. Scheduling flow, usability study, assistant redesign, chatbot UI component"),("Team","PM, 3 engineers, content designer, VA product owners in OCTO"),("Research","14 Veterans in remote sessions, 6 simulated persona walkthroughs"),("Status","Live best-match tool; redesigned assistant in beta")],
  secs=[("Where it started",["The Cleland-Dole Act pushed VA to let Veterans schedule care online, with a goal of care within 20 days. The hard part is choosing who to see and when. Only 26% of Veterans who started scheduling finished.","Open times are sparse and uneven. One provider has 18 times on a Tuesday, and another has 3 in a month. A month calendar on an iPhone SE leaves about 40 px per day, and most days are gray. Many Veterans use large text, zoom, or a screen reader."]),
   ("What I found",["I tested the first AI version with 14 Veterans in hour-long remote sessions, including 2 screen reader users. All 14 booked without help. None used the chatbot on their own, and only 2 noticed it.","Trust split three ways: 5 were comfortable with AI scheduling, 6 accepted it with reservations, and 3 were uncomfortable. Veterans trusted plain facts they could check. 11 praised the &quot;last seen&quot; tag, and 7 asked for provider credentials."]),
   ("What it changed",["The live tool now leads with best-match providers and uses autosuggest and pre-fill, so Veterans can book without the chatbot. Over 5 months, completion rose from 26% to 48%.","The research also supported a full redesign of the assistant. The old chatbot was a widget on the page. The new one is a full-page experience built on a chatbot UI component I designed, and it is in beta now."])],
  decs=[("Show real times first","None of the 14 Veterans used the chatbot on their own, and only 2 noticed it. So the first answer skips the chat and shows best-matched providers, each with their next 4 open times. One tap goes to review, and nothing is booked until Confirm.","provider-matching-1","Best-matched providers, each with their next 4 open times"),
   ("List only days with times","One provider had 18 times on a Tuesday and another had 3 in a month, and on a small phone a month calendar leaves about 40 px per day, mostly gray. &quot;View all dates&quot; skips the gray days and groups busy days into morning and afternoon. When a provider hasn&#39;t opened times, it says &quot;not open yet,&quot; which means something different from fully booked.","provider-matching-2","The date list, with morning and afternoon groups"),
   ("Show the reasoning","Several Veterans asked what &quot;best match&quot; meant, and 11 praised the &quot;last seen&quot; tag. Veterans trusted facts they could check, so &quot;Why these matches?&quot; explains the order, and cards show when a Veteran last visited a provider.","provider-matching-3","Why these matches? explains how providers are ranked"),
   ("Put safety ahead of scheduling","I tested 82 typed messages. About 47 failed or answered the wrong question at first. After the fixes, each one gets a sensible answer. Messages in crisis go to the Veterans Crisis Line, and medical emergencies go to 911.","provider-matching-4","The emergency reply: 911 and the nearest emergency room first, then a way back to scheduling"),
   ("Build accessibility in","Layouts hold at 320 px wide and 200% text. Focus stays where people expect it, each reply announces once, and buttons name their provider for screen readers. Automated axe scans ran at every step.",None,None)],
  next=["Test with 6 to 8 Veterans on their own phones, including screen reader, large-text, and older users. Compare the date list with the traditional calendar in task-based testing, and test with VoiceOver and TalkBack."]),
 dict(slug="onboarding", card="onboarding-1", tags=["VA.gov","Onboarding"], meta="VA.gov onboarding, launched 2026",
  ctx="VA.gov onboarding, through Ad Hoc. Live since August 2026",
  h1="Cut the steps to a first benefit application by 75% for new Veterans",
  summary="New Veterans signed in to VA.gov and got no guidance on what to do next. I took over two years of stalled work, tested two directions with 16 Veterans, and took the winner to launch.",
  hero=["onboarding-1","onboarding-2"],
  stats=[("75%","Fewer steps to a first benefit application, counted in the design"),("14 of 16","Veterans chose the application-focused version"),("7 of 8","Found eligibility within 15 seconds after I switched the linked pages")],
  glance=[("Role","Lead designer and the only researcher, from February 2024"),("Team","Sign-in, content, and information architecture teams"),("Research","16 Veterans, 8 on phones. I wrote the plan and guide and moderated every session"),("Status","Live since August 2026")],
  secs=[("Where it started",["A Veteran who signed in to VA.gov for the first time got no guidance on what to do next. Many found the site overwhelming. The onboarding work had been in progress for two years when I took it on, and I led it through three Design Intent reviews and several redesigns."]),
   ("What I found",["In fall 2025 I tested two versions of a first sign-in modal with 16 Veterans. One offered applications: health care, disability, and education. The other offered tools: My VA, My HealtheVet, and Discover Your Benefits.","14 of 16 chose the application-focused version, including Veterans who said they were just browsing. The tools version confused half of them, and 8 of 16 were unsure what My VA was.","Halfway through, a second problem showed up. Every Veteran in the first 8 sessions felt overwhelmed by the dense benefit pages the modal linked to, and 6 of 8 could not find eligibility quickly. I switched the links to simpler &quot;About&quot; and &quot;How to&quot; pages. In the last 8 sessions, 7 of 8 found eligibility within 15 seconds."]),
   ("What it changed",["I recommended the application-focused modal, asking &quot;What would you like to do first?&quot; It shows once, on first sign-in, with a way back and no product tour. It launched in August 2026, and it cuts the path to a first benefit application by 75%."])],
  decs=[("Lead with applications, not tools","New Veterans came for benefits, so the first choice offers benefits.","onboarding-1","The welcome modal: three benefits to start with"),
   ("Fix where the door leads","When the linked pages buried eligibility, I changed the pages mid-study instead of waiting for the next round.","onboarding-2","Where the disability choice leads: How to file a VA disability claim"),
   ("Show it once, with a way back","Veterans wanted help at the start and control after it. The modal offers Not right now, and says where to find it again under Get help on My VA.","onboarding-3","Where the education choice leads: Get GI Bill and other education benefits")],
  next=["Measure the modal in live use: application starts, satisfaction, and whether real Veterans see the 75% fewer steps. The study set targets of a 15% lift in application starts and a 5-point gain in satisfaction."]),
 dict(slug="status-card", card="status-card-2", tags=["VA app","Wallet"], meta="Veteran Status Card, 2024 to 2025",
  ctx="Veteran Status Card, VA.gov and the VA app, through Ad Hoc. September 2024 to July 2025",
  h1="Replaced 180K printed cards a year with one digital card",
  summary="Veterans had to request a printed status card that looked unofficial and stressed them out at the counter. I led VA.gov&#39;s first joint mobile and web launch to put one card in the VA app, on the web, and in Apple and Google Wallet.",
  hero=["status-card-2","status-card-3"],
  stats=[("180K","Printed card requests removed each year"),("100K+","Veterans with the card by Veterans Day"),("3 places","VA app, VA.gov, and Apple and Google Wallet")],
  glance=[("Role","Lead designer. Research, testing, and wallet card design"),("Team","VA.gov mobile app and web teams, in their first joint launch"),("Research","100+ business discount policies, legal requirements, 9 Veterans on the app and mobile web"),("Status","Live. Passed VA&#39;s Midpoint Review with full accessibility compliance")],
  secs=[("Where it started",["Veterans had to request a printed status card from VA, 180K requests a year. What arrived was a plain printout with no official look, and Veterans felt stressed using it. Businesses check the card to give Veteran discounts, so a digital version had to look official and work at a checkout counter."]),
   ("What I found",["I started with the rules. I researched the legal requirements for the card, analyzed 100+ business discount policies, and studied how retailers and ID.me verify Veterans. Then I tested with 9 Veterans on the app and mobile web.","Research showed Veterans needed the card outside the mobile app, so the work grew to cover the web too."]),
   ("What it changed",["The card launched in the VA app, on the web, and in Apple and Google Wallet. It was the first time VA.gov&#39;s mobile and web teams launched a product together. 20,000 Veterans adopted it in the first month and more than 100K by Veterans Day, out of 9M+ who are eligible.","At the 50% rollout, the new page drew 6,776 views in a single day, with 868 clicks to print the card."])],
  decs=[("Design for the checkout counter","I grounded the card in 100+ business discount policies and how retailers verify Veterans. The old printout, shown here, had no official look.","status-card-1","Before: the old printable card, a plain box with no official look"),
   ("Follow each wallet&#39;s rules","Businesses check the card to give Veteran discounts, so the wallet versions show the VA seal, service period, and disability rating, laid out to Apple and Google Wallet guidelines.","status-card-3","The card in the add-to-wallet view"),
   ("One card, three places","When research showed Veterans needed the card outside the app, we brought it to the web instead of keeping it app-only.","status-card-2","The digital Veteran Status Card on VA.gov")],
  next=["Measure the card in real use. Track how often Veterans add it to Wallet and keep it there. Run a short intercept survey with Veterans after they use it, and ask a few retail partners whether staff accept it without a second check. Test it with screen reader and low-vision users at a real counter, where lighting and time pressure change what works."]),
 dict(slug="uw-childcare-finder", card="uw_home2", tags=["Applications","Research"], meta="UW Childcare Finder, 2022",
  ctx="UW Childcare Finder, for the University of Washington and Haggard Childcare Resources. 2022",
  h1="Cut non-critical support calls by 45% for UW&#39;s childcare centers",
  summary="Parents couldn&#39;t tell UW&#39;s Montessori-influenced centers apart, and the application confused them, so they called staff instead. I redesigned the finder around each school&#39;s identity and a clear path to apply.",
  hero=["uw_steps2"], wide=True,
  stats=[("45%","Fewer non-critical support calls"),("127 → 170","Complete applications, year over year"),("3","Schools added that were missing from the finder")],
  glance=[("Role","UX strategist on a team of 5, also leading research and design"),("Client","University of Washington and Haggard Childcare Resources"),("Research","Review of 4 competing childcare sites, director and staff interviews, site visits, 30 parent surveys, card sorting with 12 parents, support call review"),("Timeline","10 weeks, spring 2022")],
  secs=[("Where it started",["Haggard Childcare Resources runs 10 schools, 4 of them for the University of Washington. Its finder made those centers look like corporate daycares, and three schools were missing entirely. Parents had to print the application and mail it in with a check.","Staff answered the same waitlist questions on call after call. Haggard also needed the site to help hire teachers who shared its Montessori approach, to keep class sizes small."]),
   ("What I found",["I interviewed the program director and staff from each school, visited the schools, surveyed 30 current and prospective parents, ran card sorting with 12 parents, and reviewed common support calls.","Each school had a distinct personality that the site never showed. The application had to stay complex because of university rules, but the site presented it all at once."]),
   ("What it changed",["Non-critical support calls dropped 45%. Complete applications rose 34% year over year, from 127 to 170. All schools are now listed, including the three that were missing."])],
  decs=[("Give each school its own profile","Interviews and site visits showed each school had a personality the old site never showed, from downtown community programs to lakeside outdoor play. Profiles share one format for the essentials and leave room for what makes each school different.","uw_home2","The home page: what makes these schools different"),
   ("Turn the application into steps","The application has to stay complex because of university rules. I kept the rules and broke them into a 3-step walkthrough with help at the hard steps.","uw_steps2","The 3-step guide to applying to a UW Children&#39;s Center"),
   ("Let parents&#39; sorting shape the menu","Card sorting with 12 parents set the new structure, and the navigation now puts decision-critical facts first.",None,None)],
  next=["Watch parents use the finder in a moderated session to see where they still pick up the phone. Then tag support calls by topic for a few months, so each new call points to a page to fix."]),
]
MORE=[('VA', '2024', 'School officials spend most of their day in one tool, and the page buried it', 'Resources for Schools, VA.gov', ['School Certifying Officials make sure Veterans get their education benefits, and they rely on one VA page to do it. I asked about 14 of them what they use, then tested a prototype with 6 more.', 'The real problem was hiding in one quote. &ldquo;75% of my job is spent here,&rdquo; an official said about the Enrollment Manager. The tool that filled their day was buried under everything else. So I recommended building the page around it, and bringing back the links they still reached for.', 'It launched as the team&#39;s biggest release so far.'], None), ('VA', '2024', 'Every editor mixed up alt text and image descriptions', 'VA.gov CMS image uploader', ['Every VA medical center has editors who keep its pages current, and adding photos was slow and confusing. I watched 8 editors upload images, then had them try a new uploader.', 'The real problem was one extra field. None of the 8 could tell an image description from alt text, so the text that screen readers rely on was a guess. &ldquo;I think naturally I just put a description in,&rdquo; one said.', 'Cut the extra field, and the one that&#39;s left does its job: Veterans who use screen readers hear what&#39;s in the photo. Editors strongly preferred the new version, and it became the CMS image upload update.'], None), ('CDC', '2023', 'Turned a child&#39;s COVID shot into a story they can draw in', 'COVID-19 stories for kids, with RTI', ['A shot is scary when you&#39;re small and don&#39;t know what&#39;s coming. CDC wanted kids to walk in knowing each step, from the car ride to the bandaid.', 'So we made the child the author. They draw who comes with them, circle how they get there, and color in their own bandaid, while a parent reads along.', 'By the time they reach the clinic, they&#39;ve already been there once, in their own story. It comes in English and Spanish, with accessible versions.'], ('cdc', 'A page from the COVID-19 shot story with a box for kids to write or draw who goes with them')), ('HHS', '2023', 'Tabs beat a sidebar: people found 48% more health topics', 'MyHealthfinder', ['MyHealthfinder covers 100+ health topics in English and Spanish, but people had trouble finding them in a long sidebar.', 'The content was strong. The real problem was how it was grouped. Card sorting showed how people group health topics in their heads, and 78% of testers chose tabs over the sidebar.', 'After launch, people found 48% more topics in 40% less time. Then it won the 2023 ClearMark Award for Best Digital Product.'], None), ('University of Washington', '2023', 'Designed vision therapy that toddlers will actually do', 'Visioneers capstone', ['Toddlers with amblyopia need vision therapy every day, and parents run it at home. Getting a 2-year-old to do anything daily is hard.', 'We talked to vision therapists, surveyed parents, and read up on how kids build habits. The answer was to stop making it feel like therapy.', 'We turned it into a puzzle. It works with the red-green glasses kids already wear, has over 256 ways to play so it stays new, and comes with an app for parents to log each session.'], ('visioneers', 'Puzzle pieces in red and green for vision therapy')), ('HHS', '2022', 'People wanted a few quick questions, not a long form', 'Move Your Way', ['Move Your Way helps people plan their weekly exercise, but its planner asked for everything at once. On phones, most people didn&#39;t finish.', 'In testing, people said they&#39;d rather answer one question at a time. So the form became a short conversation, a few quick steps that build the plan as you go. We also tested it with 16 pregnant and postpartum users and expanded it for them.', 'Mobile completion more than doubled, from 34% to 72%, and bounces dropped 47%.'], None), ('VA', '2022', 'Veterans came to hear from other Veterans, not to follow a guided path', 'AboutFace, National Center for PTSD', ['AboutFace is where Veterans hear other Veterans talk about living with PTSD. Testing it meant asking people about something painful, so each session went at their pace, cameras off when they wanted.', 'The real draw was other Veterans. Their faces and stories pulled people in more than any guided path we built. Women Veterans also told us they didn&#39;t see themselves on the home page.', 'So the site stepped back and let Veterans do the talking. Engagement nearly doubled, from 32% to 60% of visitors.'], ('aboutface', 'AboutFace home page with Veterans&#39; photos and stories')), ('NimbleRx', '2022', 'All 6 people misread the same two words: &ldquo;pharmacy card&rdquo;', 'Student project, University of Washington', ['NimbleRx delivers prescriptions from local pharmacies. In grad school, a team of 4 of us tested its sign-up and ordering flow with 6 people.', 'All 6 stopped at the same two words, &ldquo;pharmacy card.&rdquo; They guessed loyalty card, insurance card, even something to show their doctor. A few thought they had ordered medicine when they had only started a transfer.', 'Two words were breaking the whole flow. We recommended plainer language and a visible step tracker. NimbleRx now serves independent pharmacies across the US.'], None), ('EWG', '2021 to 2022', 'Cut scientists&#39; document review time by 80%', 'Internal review tools, Environmental Working Group', ['EWG scientists check every product that applies for the EWG Verified mark, ingredient by ingredient. Their tools made that slow.', 'I redesigned both sides: a step-by-step submission for companies, and a review screen that flags the ingredients that need a scientist&#39;s eye.', 'Document review time dropped 80%.'], ('ewg', 'EWG Verified ingredient disclosure form')), ('MITRE', '2020', 'Asked about emergencies before symptoms', 'Sara Alert', ['In 2020, people in COVID quarantine had to check in with their health department every day for 14 days. For some, that check-in could be an emergency.', 'So the first question asks if anyone needs help right away, and sends them to 911 before any symptom list.', 'Everyone else gets a quick tap-through in English or Spanish, with a countdown to their last day.'], ('sara', 'Illustrated symptom choices from the Sara Alert daily check-in'))]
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
