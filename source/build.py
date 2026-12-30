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
MOTION='<div class="progress" aria-hidden="true"></div><script>(function(){var bar=document.querySelector(".progress"),tk=0;function prog(){tk=0;var h=document.documentElement,m=h.scrollHeight-innerHeight;bar.style.scale=(m>0?Math.min(1,scrollY/m):0)+" 1"}addEventListener("scroll",function(){if(!tk){tk=1;requestAnimationFrame(prog)}},{passive:true});addEventListener("resize",prog);prog();if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;var vh=innerHeight,io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);e.target.classList.add("in");if(e.target.matches(".stats div"))count(e.target.querySelector("b"))})},{rootMargin:"0px 0px -10% 0px"});document.querySelectorAll(".cs .hero,.cs .stats div,.cs .prose,.cs .dec,.cs .next").forEach(function(el,k){if(el.getBoundingClientRect().top<vh*.9)return;el.classList.add("rv");if(el.matches(".stats div"))el.style.transitionDelay=([].indexOf.call(el.parentNode.children,el)*120)+"ms";io.observe(el)});function count(b){var f=b.textContent,nums=f.match(/\\d+/g);if(!nums)return;b.setAttribute("aria-label",f);var t0=null;function step(t){t0=t0||t;var k=Math.min(1,(t-t0)/1600),e=1-Math.pow(1-k,3),i=0;b.textContent=f.replace(/\\d+/g,function(n){return Math.round(+nums[i++]*e)});if(k<1)requestAnimationFrame(step);else b.textContent=f}requestAnimationFrame(step)}})();</script>'
GA='<script async src="https://www.googletagmanager.com/gtag/js?id=G-08FCHLLYYN"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-08FCHLLYYN");document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href^=\'mailto:\']");if(a)gtag("event","email_click",{link_text:a.textContent.trim(),page_path:location.pathname,transport_type:"beacon"});});</script>'
EMAIL="davidpearlux@gmail.com"; LI="https://www.linkedin.com/in/davidpearlux"
def head(title, desc):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="preload" href="/assets/fonts/newsreader-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">{GA}</head><body><a class="skip" href="#main">Skip to content</a>'''
PH="Offline"
CERAMICS=False  # turn on once the pots are photographed
MARK="M28.16 10.86C29.41 13.87 28.53 18.83 26.90 21.92C25.27 25.01 21.61 28.76 18.38 29.39C15.14 30.02 9.88 28.01 7.47 25.68C5.06 23.35 3.80 18.84 3.91 15.41C4.03 11.98 5.59 7.05 8.17 5.13C10.75 3.20 16.07 2.91 19.40 3.87C22.73 4.82 26.91 7.85 28.16 10.86Z"
def nav(cur):
    items=[("Work","/"),(PH,"/photos/"),("Resume","/resume.pdf")]
    return '<nav class="nav" aria-label="Main"><a href="/" aria-label="David Pearl, home"><svg class="mark" viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path d="'+MARK+'"/></svg></a>'+"".join(f'<a href="{u}"{" aria-current=\"page\"" if n==cur else ""}>{n}</a>' for n,u in items)+'</nav>'
links=f'<p class="links"><a href="mailto:{EMAIL}">Email</a><span aria-hidden="true">/</span><a href="{LI}">LinkedIn</a><span aria-hidden="true">/</span><a href="/resume.pdf">Resume (PDF)</a></p>'
ASIDE="Denver designer with a camera, a pottery wheel, and a long list of places to go."
def foot():
    return f'<footer class="foot"><p class="serif">Get in touch</p>{links}<p class="aside">{ASIDE}</p><p class="meta">Denver, Colorado</p></footer>'
_SIZES={}
def size(path):
    if path not in _SIZES: _SIZES[path]=Image.open(path).size
    return _SIZES[path]
def img(name, alt="", cls="", lazy=True):
    """Case study image with width and height so the frame never jumps while it loads."""
    w,h=size(f"{SRCDIR}/static/img/{name}.webp")
    return f'<img src="/assets/img/{name}.webp" alt="{alt}" width="{w}" height="{h}"'+(f' class="{cls}"' if cls else "")+(' loading="lazy"' if lazy else "")+'>'

SITE="https://davidpearlux.com"
PERSON={"@context":"https://schema.org","@type":"Person","name":"David Pearl","alternateName":"David Pearl UX","url":SITE+"/","jobTitle":"Staff Product Designer","email":"mailto:davidpearlux@gmail.com","image":SITE+"/assets/og.jpg","address":{"@type":"PostalAddress","addressLocality":"Denver","addressRegion":"CO","addressCountry":"US"},"alumniOf":{"@type":"CollegeOrUniversity","name":"University of Washington"},"knowsAbout":["UX design","Product design","Usability research","Service design","Health services","Accessibility"],"sameAs":["https://www.linkedin.com/in/davidpearlux","https://github.com/DavidPearlUX"]}
PAGES=[]
def seo(path,s):
    url=SITE+path.replace("index.html","")
    PAGES.append(url)
    extra=f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="David Pearl"><meta property="og:image" content="{SITE}/assets/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="David Pearl"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
    if path=="/index.html": extra+='<script type="application/ld+json">'+json.dumps(PERSON)+'</script>'
    return s.replace('<link rel="stylesheet"',extra+'<link rel="stylesheet"',1)
def write(path, s):
    if path in ("/404.html","/design-system/index.html"): s=s.replace("<head>","<head><meta name=\"robots\" content=\"noindex\">")
    else: s=seo(path,s)
    os.makedirs(os.path.dirname(OUT+path), exist_ok=True); open(OUT+path,"w").write(s+FADE+"</body></html>\n")

CASES=[
 dict(slug="provider-matching", card="cut/card-provider-matching", meta="VA Health scheduling, in beta",
  ctx="VA Health scheduling, for VA&#39;s Office of the CTO (OCTO), through Ad Hoc",
  h1="Nearly doubled scheduling completion for Veterans, from 26% to 48%",
  summary="Veterans with a referral could finally book care online, and most quit while choosing who to see. I tested the AI assistant meant to help, and found they didn&#39;t use it. So I rebuilt the flow around what they did use.",
  hero=["pm-calendar-before","pm-best-matches"], hero_fit=True, hero_pair=["Before: a month calendar, where most days are gray","After: best-matched providers come first, each with real open times"],
  stats=[("26% → 48%","Scheduling completion on the live best-match tool over 5 months, measured in GA4"),("1 tap","To reach review, instead of 3 on the VA.gov calendar"),("82","Typed messages tested for safety; each now gets a sensible answer")],
  glance=[("Question","Can Veterans choose a provider and time without help, and does the AI assistant help them?"),("Role","Lead designer and researcher. Scheduling flow, usability study, assistant redesign, chatbot UI component"),("Team","PM, 3 engineers, content designer, VA product owners in OCTO"),("Research","Moderated remote usability testing with 14 Veterans, 2 using screen readers. 6 simulated persona walkthroughs. A structured safety test of 82 typed messages"),("Status","Live best-match tool; redesigned assistant in beta")],
  secs=[('Where it started', ['A new law pushed VA to let Veterans book care online. Only 26% who started scheduling finished.', 'The hard part was choosing who to see and when. Open times are uneven: one provider has 18 on a Tuesday, another has 3 in a month. On a small phone, a month calendar leaves about 40 px per day, and most days are gray.']), ('What I found', ['I tested the first AI version with 14 Veterans, including 2 screen reader users. All 14 booked without help.', 'None used the chatbot on their own. Only 2 even noticed it. What they did trust were facts they could check: 11 praised the &quot;last seen&quot; tag, and 7 asked for provider credentials.']), ('What it changed', ['The tool has two parts. Best-match is a live service that ranks providers for each Veteran. The assistant is a chatbot on top of it for questions. I designed the provider selection screens and the chatbot UI component. The live tool now leads with best-match providers and real open times, with autosuggest and pre-fill, so Veterans can book without the chatbot. The research also drove a full redesign of the assistant, built on a chatbot component I designed. It&#39;s in beta now.', 'In 5 months, completion nearly doubled, from 26% to 48%. The team also shipped autosuggest, pre-fill and travel pay in that time. My work covered the provider selection screens, the best-match layout and the research behind them.'])],
  decs=[("Show real times first","None of the 14 Veterans used the chatbot on their own, and only 2 noticed it. So the first answer skips the chat and shows best-matched providers, each with their next 4 open times. One tap goes to review, and nothing is booked until Confirm.","cut/dec-pm-closest","Best-matched providers, each with their next 4 open times"),
   ("List only days with times","One provider had 18 times on a Tuesday and another had 3 in a month, and on a small phone a month calendar leaves about 40 px per day, mostly gray. &quot;View all dates&quot; skips the gray days and groups busy days into morning and afternoon. When a provider hasn&#39;t opened times, it says &quot;not open yet,&quot; which means something different from fully booked.","cut/dec-pm-dates","The date list, with morning and afternoon groups"),
   ("Show the reasoning","Several Veterans asked what &quot;best match&quot; meant, and 11 praised the &quot;last seen&quot; tag. Veterans trusted facts they could check, so &quot;Why these matches?&quot; explains the order, and cards show when a Veteran last visited a provider.","cut/dec-pm-why","Why these matches? explains how providers are ranked"),
   ("Put safety ahead of scheduling","I tested 82 typed messages. About 47 failed or answered the wrong question at first. After the fixes, each one gets a sensible answer. Messages in crisis go to the Veterans Crisis Line, and medical emergencies go to 911.","cut/dec-pm-safety","The emergency reply: 911 and the nearest emergency room first, then a way back to scheduling"),
   ("Build accessibility in","Layouts hold at 320 px wide and 200% text. Focus stays where people expect it, each reply announces once, and buttons name their provider for screen readers. Automated axe scans ran at every step.",None,None)],
  wrong=["The first AI version assumed Veterans would chat to book. None of the 14 used the chatbot on their own, and only 2 noticed it. The structured safety test went worse: about 47 of 82 typed messages failed or answered the wrong question at first.","Next time I&#39;d test the entry point before the full study, with a quick first-click test of whether people even see the chat. I&#39;d also run the message set as a safety test before any Veteran sees the assistant."],
  trade=["The date list drops the month calendar Veterans know. The VA Design System team had invested in that calendar, so there was early hesitation. Once testing showed the date list was more accessible and easier to use, they approved it.","Leading with best-match providers moved the AI assistant out of the main path. The balance was to keep chat available without making it the way in. Quick action buttons answer common questions, and autosuggest replaces a blank text box, which builds trust."],
  next=["Test with 6 to 8 Veterans on their own phones, including screen reader, large-text, and older users. Compare the date list with the traditional calendar in task-based testing, and test with VoiceOver and TalkBack."]),
 dict(slug="status-card", card="cut/card-status-card", meta="Veteran Status Card, 2024 to 2025",
  ctx="Veteran Status Card, VA.gov and the VA app, through Ad Hoc. September 2024 to July 2025",
  h1="Gave 100K+ Veterans an official status card by Veterans Day",
  summary="Veterans had to request a printed status card that looked unofficial at the counter. I led VA.gov&#39;s first joint mobile and web launch to put one official card in the VA app, on the web, and in their phone&#39;s wallet.",
  hero=["status-card-hero"], hero_flat=True, hero_alt="The Veteran Status Card, with the DoD ID number blurred",
  stats=[("100K+","Veterans with the card by Veterans Day"),("180K","Printed card requests a year before the digital card"),("3 places","VA app, VA.gov, and Apple and Google Wallet")],
  glance=[("Question","What must a digital card show to hold up at a checkout counter?"),("Role","Lead designer and researcher. Research, testing, and wallet card design"),("Team","VA.gov mobile app and web teams, in their first joint launch"),("Research","Review of legal requirements and 100+ business discount policies. Analysis of how retailers and ID.me verify Veterans. Usability testing with 9 Veterans on the app and mobile web"),("Status","Live. Passed VA&#39;s Midpoint Review with full accessibility compliance"),("Screens","ID numbers blurred")],
  secs=[('Where it started', ['Veterans requested 180K printed status cards a year. What arrived was a plain printout with no official look, and Veterans felt stressed using it.', 'Businesses check the card to give Veteran discounts. A digital version had to hold up at a checkout counter.']), ('What I found', ['I started with the rules: the legal requirements, 100+ business discount policies, and how retailers and ID.me verify Veterans. Then I tested with 9 Veterans.', 'The plan was an app-only card. Research showed Veterans needed it outside the app too.']), ('What it changed', ['The card launched in the VA app, on VA.gov, and in Apple and Google Wallet. It was the first product VA.gov&#39;s mobile and web teams ever launched together.', '20,000 Veterans added it in the first month. By Veterans Day, more than 100K had it.'])],
  decs=[("Design for the checkout counter","I grounded the card in 100+ business discount policies and how retailers verify Veterans. The old printout, shown here, had no official look.","cut/dec-status-card-1","Before: the old printable card, a plain box with no official look"),
   ("Follow each wallet&#39;s rules","Businesses check the card to give Veteran discounts, so the wallet versions show the VA seal, service period, and disability rating, laid out to Apple and Google Wallet guidelines.","cut/dec-status-card-2","The card in the add-to-wallet view"),
   ("One card, three places","When research showed Veterans needed the card outside the app, we brought it to the web instead of keeping it app-only.","cut/dec-status-card-3w","The digital Veteran Status Card on VA.gov")],
  wrong=["The plan was an app-only card, and research showed Veterans needed it outside the app too. Bringing it to the web taught the team to design for affinity, not parity. The card didn&#39;t need to look identical on VA.gov and in the app, but the same concepts had to mean the same thing in both. It was the first project to start closing the gap between VA.gov and the app.","Next time I&#39;d run field observation with Veterans at real stores to see how the card holds up at the counter, or a diary study if we had the budget."],
  trade=["Wallet guidelines limit what a card can show, so every field had to earn its place. Disability rating split Veterans: for some it&#39;s a point of pride, for others it&#39;s private. So Veterans choose whether to show it. The card also shares less than the old printout, which included date of birth."],
  next=["Measure the card in real use. Track how often Veterans add it to Wallet and keep it there. Run a short intercept survey with Veterans after they use it, and ask a few retail partners whether staff accept it without a second check. Test it with screen reader and low-vision users at a real counter, where lighting and time pressure change what works."]),
 dict(slug="onboarding", card="cut/card-onboarding", meta="VA.gov onboarding, launched 2026",
  ctx="VA.gov onboarding, through Ad Hoc. Live since August 2026",
  h1="Designed a path to a first benefit application with 75% fewer steps",
  summary="New Veterans signed in to VA.gov and got no guidance on what to do next. I took over two years of stalled work, tested two directions with 16 Veterans, and launched the one they chose.",
  hero=["onboarding-before","onboarding-after"], hero_pair=["Before: a new Veteran lands on My VA with no guidance on what to do next","After: the welcome modal points to the benefits most people start with"],
  stats=[("75%","Fewer steps to a first benefit application, counted in the design"),("14 of 16","Veterans chose the application-focused version"),("7 of 8","Found eligibility within 15 seconds after I switched the linked pages")],
  glance=[("Question","What do new Veterans want to do first after signing in?"),("Role","Lead designer and the only researcher, from February 2024"),("Team","Sign-in, content, and information architecture teams"),("Research","Concept testing of two welcome screens with 16 Veterans, 8 on phones, using RITE to change the design mid-study. I wrote the plan and guide and moderated every session"),("Status","Live since August 2026")],
  secs=[('Where it started', ['A Veteran signing in to VA.gov for the first time got no guidance at all. Many found the site overwhelming.', 'The fix had been stuck for two years when I took it on. I set up a research process so decisions could rest on what Veterans did, then took the design through three Design Intent reviews and several rebuilds, and got sign-off across VA&#39;s review layers.']), ('What I found', ['I tested two welcome screens with 16 Veterans. One offered benefits to apply for. The other offered tools like My VA.', '14 of 16 chose benefits, even the ones who said they were just browsing. 8 of 16 weren&#39;t sure what My VA was.', 'Halfway through, a second problem surfaced. The pages behind the welcome screen buried eligibility, and 6 of the first 8 couldn&#39;t find it quickly. I switched to simpler pages mid-study. In the last 8 sessions, 7 found it within 15 seconds.']), ('What it changed', ['The welcome screen now asks one question: &quot;What would you like to do first?&quot; It shows once, with a way back and no product tour. It launched in August 2026.', 'Counted step by step, the path to a first benefit application is 75% shorter. Live data on application starts comes next.'])],
  decs=[("Lead with applications, not tools","New Veterans came for benefits, not tools. Research showed that disability compensation, health care and education bring most Veterans to open a VA.gov account, so the modal leads with those.","cut/dec-onboarding-1","The welcome modal: three benefits to start with"),
   ("Fix where the door leads","The links used to send Veterans to each benefit&#39;s landing page, which buried eligibility. Using RITE, I changed them mid-study instead of waiting for the next round. Now each benefit links to the page a Veteran can act on: its eligibility page or How to file.","cut/dec-onboarding-2","Where the disability choice leads: How to file a VA disability claim"),
   ("Show it once, with a way back","Veterans wanted help at the start and control after it. The modal offers Not right now, and says where to find it again under Get help on My VA.","cut/dec-onboarding-3","Where the education choice leads: Get GI Bill and other education benefits")],
  wrong=["The modal first sent Veterans to each benefit&#39;s landing page. In the first 8 sessions, 6 couldn&#39;t find eligibility quickly. Using RITE (rapid iterative testing and evaluation), I switched the links mid-study to the eligibility or How to file page for each benefit. In the last 8 sessions, 7 found eligibility within 15 seconds."],
  trade=["The modal shows once, with a way back, instead of a product tour. Many Veterans already know VA.gov through a spouse or parent and don&#39;t need the guidance. So the modal closes in one tap and can be reopened from Get help on My VA."],
  next=["Measure the modal in live use: application starts, satisfaction, and whether real Veterans see the 75% fewer steps. The study set targets of a 15% lift in application starts and a 5-point gain in satisfaction."]),
 dict(slug="uw-childcare-finder", card="cut/card-uw", meta="UW Childcare Finder, 2022",
  ctx="UW Childcare Finder, for the University of Washington and Haggard Childcare Resources. 2022",
  h1="Rebuilt UW&#39;s childcare finder so parents could tell the centers apart",
  summary="Parents couldn&#39;t tell UW&#39;s childcare centers apart, and the application confused them, so they called staff instead. Our team rebuilt the finder around what makes each school different.",
  hero=["uw-before","uw-after"], hero_pair=["Before: the original Haggard site","After: the new home page leads with what makes these schools different"],
  stats=[("3","Schools added that were missing from the finder"),("3 steps","For an application parents once printed and mailed with a check"),("12","Parents in card sorting, which set the new menu")],
  glance=[("Role","UX strategist on a team of 5, also leading research and design"),("Client","University of Washington and Haggard Childcare Resources"),("Research","Review of 4 competing childcare sites, director and staff interviews, site visits, 30 parent surveys, card sorting with 12 parents, support call review"),("Timeline","10 weeks, spring 2022")],
  secs=[('Where it started', ['Haggard Childcare Resources runs 4 schools for the University of Washington. Its finder made them look like corporate daycares, and three schools were missing entirely. Parents had to print the application and mail it with a check.', 'So staff answered the same questions, call after call.']), ('What I found', ['I interviewed the director and staff, visited the schools, surveyed 30 parents, and ran card sorting with 12.', 'Each school had a real personality, from downtown community programs to lakeside outdoor play. The site showed none of it. The application had to stay complex, but the site dumped it all at once.']), ('What it changed', ['Each school got its own profile, and the application became 3 guided steps.', 'The goal was fewer routine calls to staff and more complete applications.'])],
  decs=[("Give each school its own profile","Interviews and site visits showed each school had a personality the old site never showed, from downtown community programs to lakeside outdoor play. Profiles share one format for the essentials and leave room for what makes each school different.","uw-radford","Radford Court&#39;s page: its own photo and name, then the same essentials every school gets, director, address, hours and Apply Now"),
   ("Turn the application into steps","The application has to stay complex because of university rules. I kept the rules and broke them into a 3-step walkthrough with help at the hard steps.","uw-steps","The 3-step guide to applying to a UW Children&#39;s Center: who can enroll, the wait pool application, and where to send it"),
   ("Let parents&#39; sorting shape the menu","Card sorting with 12 parents set the new structure, and the navigation now puts decision-critical facts first.","uw-ia","Information architecture before and after: the original site&#39;s nested menus beside four top-level sections")],
  next=["Watch parents use the finder in a moderated session to see where they still pick up the phone. Then tag support calls by topic for a few months, so each new call points to a page to fix."])
]
MORE=[('VA', '2024', 'School officials spend most of their day in one tool, and the page buried it', 'Resources for Schools, VA.gov', ['Every school that accepts the GI Bill has a School Certifying Official, and they all work from the same VA page. Changing it meant getting all of them, and VA, to agree. I ran a focus group with about 14 officials, then tested a redesign with 6 more.', 'One line reframed the project: &ldquo;75% of my job is spent here.&rdquo; They meant the Enrollment Manager, and it was buried under everything else.', 'So I recommended rebuilding the page around it. It launched as the team&#39;s biggest release so far.'], None), ('VA', '2024', 'Every editor mixed up alt text and image descriptions', 'VA.gov CMS image uploader', ['VA medical center editors found adding photos slow and confusing. I watched 8 of them upload images, then tested a new uploader.', 'All 8 stumbled on the same thing. They couldn&#39;t tell an image description from alt text, so the words a screen reader speaks were a guess.', 'I recommended cutting the extra field so alt text gets written on purpose. Editors strongly preferred the new version, and it became the CMS image upload update.'], None), ('CDC', '2023', 'Made COVID-19 shots less scary for kids with intellectual disabilities', 'COVID-19 social stories, for CDC and RTI', ['People with intellectual and developmental disabilities are 3 times as likely to die from COVID-19, and most health materials aren&#39;t made for them. We tested ours with kids with IDD and their caregivers, which takes patience and a lot of care.', 'Testing showed what works: one main character, one action per story, and nothing extra. So the child helps write it. They draw who comes with them, circle how they get there, and color their own bandaid.', 'By the time they reach the clinic, they&#39;ve already been there once. What we learned became a guide for anyone making health materials for people with IDD.'], ('cdc', 'A page from the COVID-19 shot story with a box for kids to write or draw who goes with them')), ('HHS', '2023', 'Tabs beat a sidebar: people found 48% more health topics', 'MyHealthfinder', ['MyHealthfinder gives people personal preventive health advice across 100+ topics in English and Spanish. The old site sent everyone through an assessment before they could read anything, and people struggled to find topics. HHS&#39;s Take Good Care campaign was about to send Black and Hispanic women ages 45 to 54 there. I led UX, working with the lead visual designer.', 'My first prototype used a sidebar, the way the old site did. Card sorting showed people grouped topics differently than we had, and 78% of testers chose tabs instead. So I changed course, and split each topic into &ldquo;The Basics&rdquo; and &ldquo;Take Action.&rdquo;', 'After launch, people found 48% more topics in 40% less time. It won a 2023 ClearMark Award in the Best Before &amp; After, Digital category.'], None), ('University of Washington', '2023', 'Designed vision therapy that toddlers will actually do', 'Visioneers capstone', ['Toddlers with amblyopia need vision therapy every day, at home. Getting a 2-year-old to do anything daily is hard.', 'Interviews with therapists, a parent survey, and research on kids&#39; habits shaped one goal: make it feel like play.', 'So it became a puzzle. It works with the red-green glasses kids already wear, with over 256 ways to play and an app for parents to log progress.'], ('visioneers', 'Puzzle pieces in red and green for vision therapy')), ('University of Washington', '2022', 'Rebuilt UW&#39;s childcare finder so parents could tell the centers apart', 'UW Childcare Finder, for Haggard Childcare Resources', ['Haggard Childcare Resources runs 4 schools for the University of Washington. Its finder made them look like corporate daycares, left three schools out, and made parents mail a printed application with a check.', 'Our team of 5 interviewed staff, visited the schools, surveyed 30 parents, and ran card sorting with 12. Each school had a real personality the site never showed.', 'Each school got its own profile, and the application became 3 guided steps. <a href="/work/uw-childcare-finder/">Read the full case study</a>'], ('uw', 'The new UW Childcare Finder home page, leading with what makes each school different')), ('HHS', '2022', 'People wanted a few quick questions, not a long form', 'Move Your Way', ['Move Your Way plans a week of exercise, but it asked for everything up front. On phones, most people quit.', 'Testers wanted one question at a time.', 'So the form became a few quick steps. Mobile completion more than doubled, from 34% to 72%.'], None), ('VA', '2022', 'Veterans came to hear from other Veterans, not to follow a guided path', 'AboutFace, National Center for PTSD', ['AboutFace lets Veterans hear from other Veterans living with PTSD. The old home page showed two white male Veterans and didn&#39;t say who the site was for. I led the home page design and the research for the whole site.', 'Testing with 12 Veterans made one thing clear: other Veterans&#39; faces and stories were the draw, more than any guided path. Women Veterans told us they didn&#39;t see themselves at all. So the home page put Veteran videos up front, with each person&#39;s name and branch, and showed a wider range of Veterans.', 'Engagement nearly doubled, from 32% to 60% of visitors.'], ('aboutface', 'AboutFace home page with Veterans&#39; photos and stories')), ('NimbleRx', '2022', 'All 6 people misread the same two words: &ldquo;pharmacy card&rdquo;', 'Student project, University of Washington', ['In grad school, our team of 4 tested NimbleRx&#39;s prescription delivery flow with 6 people.', 'All 6 stopped at the same two words: &ldquo;pharmacy card.&rdquo; Guesses ranged from a loyalty card to something to show their doctor.', 'Two words were breaking the whole flow. We recommended plainer language and a step tracker. NimbleRx now serves independent pharmacies across the US.'], None), ('EWG', '2021 to 2022', 'Cut scientists&#39; document review time by 80%', 'Internal review tools, Environmental Working Group', ['EWG scientists check every ingredient in every product that applies for the EWG Verified mark. Their tools made it slow.', 'I interviewed the scientists and reviewers, then redesigned both sides: a step-by-step submission for companies, and a review screen that flags what needs a scientist&#39;s eye.', 'Review time dropped 80%.'], ('ewg', 'EWG Verified ingredient disclosure form')), ('NIH', '2020', 'Used VR to show people what vision loss looks like', 'See What I See, for the National Eye Institute', ['Describing vision loss is hard. See What I See is a virtual reality app from the National Eye Institute that shows everyday scenes through age-related macular degeneration (AMD), cataracts, diabetic retinopathy and glaucoma. VR was new territory for health education then.', 'I did the UX research. I tested the app and its VR experience with users, including blind people.', 'It launched in the App Store and Google Play. People without eye disease, caregivers included, can now see what someone with AMD may see.'], ('nei', 'A grocery aisle with normal vision beside the same aisle with AMD, where the center of the view is blurred')), ('MITRE', '2020', 'A family of five faced 70 forms in two weeks. We made it one link.', 'Sara Alert', ['Sara Alert let people exposed to COVID-19 report symptoms to their health department every day for two weeks. Each person in a home got their own link, so a family of five faced 70 forms. The messages were robotic, and the form was English-only with tiny checkboxes. I led the design over 10 weeks.', 'The daily text became one link for the whole household, with first names instead of codes. Working with an illustrator, we turned symptoms into picture cards, refined with feedback from 35 people who don&#39;t speak English. My household flow assumed people would pick symptoms first, like choosing airline seats. Testing showed they picked family members first, so I flipped it.', 'One message, one link, and a form you can use without reading English.'], ('sara', 'Illustrated symptom cards from the Sara Alert check-in'))]
# HOME
# Each case study shows its key artifact large on the tint, with no added rounding
THUMBS={"provider-matching":"phone","status-card":"object","onboarding":"modal","uw-childcare-finder":"desktop"}
def card(c):
    kind=THUMBS[c["slug"]]
    return f'<a class="card" href="/work/{c["slug"]}/"><div class="thumb t-{kind}">{img("thumb/"+c["slug"].replace("uw-childcare-finder","uw"))}</div><div class="body"><h3>{c["h1"]}</h3><span class="meta">{c["meta"]}</span></div></a>'
HOME=[c for c in CASES if c["slug"]!="uw-childcare-finder"]
cards="".join(card(c) for c in HOME)
LOGO={'NIH': 'nih', 'CDC': 'cdc', 'HHS': 'hhs', 'MITRE': 'mitre', 'VA': 'va', 'Ad Hoc': 'adhoc', 'EWG': 'ewg', 'NimbleRx': 'nimblerx', 'University of Washington': 'uw'}
def logo(c):
    w,h=size(f"{SRCDIR}/static/img/logos/{LOGO[c]}.webp")
    return f'<span class="logo"><img class="lg-{LOGO[c]}" src="/assets/img/logos/{LOGO[c]}.webp" alt="{c}" width="{w}" height="{h}" loading="lazy"></span>'
def shot(im):
    w,h=size(f"{SRCDIR}/static/img/more/{im[0]}.webp")
    return f'<img class="shot" src="/assets/img/more/{im[0]}.webp" alt="{im[1]}" width="{w}" height="{h}" loading="lazy">'
more='<div class="more">'+"".join(f'<details><summary><span class="who">{logo(c)}<small>{y}</small></span><span class="tt"><b>{h}</b><span>{pj}</span></span><i class="plus" aria-hidden="true"></i></summary><div class="body">'+"".join(f"<p>{x}</p>" for x in ps[:-1])+f'<p class="payoff">{ps[-1]}</p>'+(shot(im) if im else '')+'</div></details>' for c,y,h,pj,ps,im in MORE)+'</div>'
TITLE="David Pearl, Staff Product Designer and UX Researcher"
home=head(TITLE,"Staff product designer. Nine years designing health services for the government, from usability studies to the flows that come out of them.")+f'''<div class="layout"><div class="side">{nav("Work")}
<div class="name"><h1>David Pearl</h1><div class="role">Staff Product Designer and UX&nbsp;Researcher</div></div>
<p class="lede">I&#39;ve spent nine years researching and designing health services for the government. I plan and run the studies, then turn what people do into decisions teams ship.</p>
<p class="intro">Right now I lead research and design for how Veterans book medical appointments with the Department of Veterans Affairs, including an AI scheduling assistant.</p>
<p class="intro aside">{ASIDE}</p>{links}
<div class="loc meta">Denver, Colorado</div></div>
<main id="main"><section class="col-24"><h2 class="sec-h">Case studies</h2><div class="cards">{cards}</div></section>
<section class="team"><h2 class="sec-h">Beyond my projects</h2><p><strong>I mentor 4 designers</strong> and run weekly design critiques with my team and VA product owners. Designers I mentor have run their first moderated studies on their own, presented research findings to VA product owners, and grown into bigger roles. I demo our work to them every week, and present to VA&#39;s Office of the CTO leadership.</p><p><strong>I also build AI-assisted workflows</strong> for design and research. A research and design round that took 2 months now takes 2 weeks, and an agentic workflow that gathers our health product metrics gives the team back about a week each month.</p><p>Along the way <strong>I added an interstitial modal pattern</strong> to VA&#39;s design system, and designed the chatbot UI component the new scheduling assistant runs on.</p></section>
<section class="col-16"><h2 class="sec-h">More work</h2>{more}</section>{foot()}</main></div>'''
write("/index.html", home)

# CASES
for i,c in enumerate(CASES):
    nx=HOME[(HOME.index(c)+1)%len(HOME)] if c in HOME else HOME[0]
    ids=["start","found","changed"]
    gl='<dl class="glance">'+"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in c["glance"])+"</dl>"
    toc='<div class="toc"><span class="eyebrow">On this page</span>'+"".join(f'<a href="#{ids[k]}">{s[0]}</a>' for k,s in enumerate(c["secs"]))+'<a href="#decisions">Key decisions</a>'+('<a href="#tradeoffs">Tradeoffs</a>' if c.get("trade") else '')+('<a href="#wrong">What went wrong</a>' if c.get("wrong") else '')+'<a href="#next">What I&#39;d do next</a></div>'
    single=len(c["hero"])==1
    cls="hero"+(" single" if single else "")+(" wide" if c.get("hero_wide") else "")+(" flat" if c.get("hero_flat") else "")
    pics="".join(img(h,c.get("hero_alt",""),lazy=False) for h in c["hero"])
    if c.get("hero_pair"):
        cls+=" pair"+(" fit" if c.get("hero_fit") else "")
        pics="".join(f'<figure>{img(h,cap,lazy=False)}<figcaption class="meta">{cap}</figcaption></figure>' for h,cap in zip(c["hero"],c["hero_pair"]))
    hero=f'<figure class="{cls}" style="--n:{len(c["hero"])}">'+(f'<a href="/assets/img/{c["hero"][0]}.webp" target="_blank" rel="noopener">{pics}</a><figcaption class="meta"><a href="/assets/img/{c["hero"][0]}.webp" target="_blank" rel="noopener">Open the flow full size</a></figcaption>' if c.get("hero_link") else pics)+'</figure>'
    st='<div class="stats">'+"".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in c["stats"])+'</div>'
    secs="".join(f'<section class="prose" id="{ids[k]}"><h2>{h}</h2>'+"".join(f"<p>{p}</p>" for p in ps)+'</section>' for k,(h,ps) in enumerate(c["secs"]))
    def dec(n,a,b,im,alt):
        t=f'<div class="txt"><span class="eyebrow">Decision {n+1}</span><h3>{a}</h3><p>{b}</p></div>'
        if not im: return f'<div class="dec dec--text">{t}</div>'
        wide=' class="wide"' if im.startswith("uw_") else ''
        return f'<div class="dec">{t}<div class="frame">{img(im,alt,"wide" if im.startswith(("uw_","uw-about","uw-ia","uw-radford","uw-steps")) or im.endswith("3w") else "")}</div></div>'
    decs="".join(dec(n,*d) for n,d in enumerate(c["decs"]))
    nxt="".join(f"<p>{p}</p>" for p in c["next"])
    extra="".join(f'<section class="prose" id="{k}"><h2>{t}</h2>'+"".join(f"<p>{p}</p>" for p in c[k2])+'</section>' for k,t,k2 in (("tradeoffs","Tradeoffs","trade"),("wrong","What went wrong","wrong")) if c.get(k2))
    page=head(c["h1"].replace("&#39;","'")+" | David Pearl", c["summary"])+f'''<div class="layout"><div class="side case">{nav("Work")}
<a href="/" class="back">All case studies</a>{gl}{toc}</div>
<main id="main" class="cs"><header><span class="meta">{c["ctx"]}</span><h1>{c["h1"]}</h1><p class="summary">{c["summary"]}</p>{hero}{st}
<details class="mobile-glance"><summary>At a glance<i class="plus" aria-hidden="true"></i></summary>{gl}</details></header>
{secs}<section class="decisions" id="decisions"><h2>Key decisions</h2>{decs}</section>
{extra}<section class="prose" id="next"><h2>What I&#39;d do next</h2>{nxt}</section>
<a class="next" href="/work/{nx["slug"]}/"><span class="meta">Next case study</span><span class="serif">{nx["h1"]}</span></a>{foot()}</main></div>'''+MOTION
    write(f"/work/{c['slug']}/index.html", page)

# PHOTOS
data={"photos":json.load(open(SRCDIR+"/photos.json"))}
ALB=json.load(open(SRCDIR+"/albums.json"))
RECS={a["slug"]:a.get("recs",[]) for a in ALB}
MAPAREA={a["slug"]:a.get("mapArea",a["name"]) for a in ALB}
PLACES=[(a["slug"],a["name"],a["country"],a["year"],a["cover"]) for a in ALB]
POTS=[("vase","M30 0h20v10c0 6 18 14 18 40 0 30-10 50-28 50S12 80 12 50c0-26 18-34 18-40z"),
("bud","M34 0h12v18c14 8 22 22 22 42 0 26-12 40-28 40S12 86 12 60c0-20 8-34 22-42z"),
("mug","M10 10h52v80c0 6-4 10-10 10H20c-6 0-10-4-10-10zM62 30h8c8 0 12 6 12 16s-4 16-12 16h-8v-8h8c3 0 4-3 4-8s-1-8-4-8h-8z"),
("bowl","M0 30h100c0 40-22 60-50 60S0 70 0 30z"),
("jar","M24 0h32v12c10 4 16 14 16 30v40c0 12-8 18-18 18H26c-10 0-18-6-18-18V42c0-16 6-26 16-30z"),
("cup","M14 20h52l-6 70c0 6-4 10-10 10H30c-6 0-10-4-10-10z")]
def pot(k,n,d):
    w=100 if n=="bowl" else 84 if n=="mug" else 80
    return f'''<li class="pot"><button type="button" aria-describedby="tag{k}"><svg viewBox="0 0 {w} 100" width="{w*1.4:.0f}" height="140" aria-hidden="true"><path d="{d}"/></svg><span class="sr">Placeholder piece {k+1}</span></button><div class="tag" id="tag{k}" role="tooltip"><span class="eyebrow">pot-0{k+1}</span><span class="serif">Piece name</span><span class="meta">Clay and glaze, from your notes</span></div></li>'''
SHELF='<ul class="shelf">'+"".join(pot(k,n,d) for k,(n,d) in enumerate(POTS))+'</ul>'
TOGGLEJS='<script>(function(){var bs=[].slice.call(document.querySelectorAll(".seg button"));function show(id,push){bs.forEach(function(b){var on=b.dataset.p===id;b.setAttribute("aria-pressed",on);document.getElementById(b.dataset.p).hidden=!on});if(push)history.replaceState(null,"","#"+id)}bs.forEach(function(b){b.addEventListener("click",function(){show(b.dataset.p,1)})});if(location.hash==="#ceramics")show("ceramics");document.querySelectorAll(".pot button").forEach(function(b){b.addEventListener("click",function(){var li=b.parentNode,on=li.classList.toggle("open");document.querySelectorAll(".pot.open").forEach(function(o){if(o!==li)o.classList.remove("open")})})})})();</script>'

PILE=False  # photo pile hidden; set True to bring it back
def pile():
    import random
    P={p["full"].split("/")[-1][:-5]:p for p in data["photos"]}
    rnd=random.Random(7);out=[]
    for e in json.load(open(SRCDIR+"/pile.json")):
        p=P[e["photo"]];r=rnd.uniform(-5,5)
        q=lambda v:html.escape(v,quote=True)
        out.append(f'<figure class="print {"pt" if p["h"]>p["w"] else "ls"}" style="--r:{r:.1f}deg" data-title="{q(e["title"])}" data-line="{q(e["line"])}" data-where="{q(e["where"])}" data-when="{q(e["when"])}" data-camera="{q(e["camera"])}" data-settings="{q(e["settings"])}" data-album="/photos/{e["album"]}/"><img data-src="/photos/{p["full"]}" alt="{q(p["alt"])}" width="{p["w"]}" height="{p["h"]}" draggable="false"></figure>')
    n=len(out)
    return f'''<section class="pile-wrap" aria-label="Photo pile"><div class="pile" tabindex="0" role="group" aria-roledescription="photo pile" aria-label="Photos, use arrow keys to flip">{"".join(out)}</div>
<div class="pile-cap" aria-live="polite"><span class="eyebrow num pile-count"><button type="button" data-prev aria-label="Previous photo">&larr;</button><span><span data-i>01</span> / {n:02d}</span><button type="button" data-next aria-label="Next photo">&rarr;</button></span><span class="serif" data-title></span><ul class="exif"><li data-where></li><li data-when></li><li data-settings></li><li data-camera></li></ul><a href="#" data-album>Open the album</a>
</div></section>'''
PILEJS='''<script>(function(){var pile=document.querySelector(".pile");if(!pile)return;var ps=[].slice.call(pile.querySelectorAll(".print")),n=ps.length,i=0,busy=0,rm=matchMedia("(prefers-reduced-motion: reduce)").matches,cap=document.querySelector(".pile-cap"),SH=4;
function rnd(a,b){return a+Math.random()*(b-a)}function roll(f){var s=Math.random()<.5?-1:1;f._o=[rnd(-22,22),rnd(-16,16)];f.style.setProperty("--r",(s*rnd(.6,6.5)).toFixed(1)+"deg")}function off(f){if(!f._o)roll(f);return f._o}function load(f){var im=f.querySelector("img");if(im.dataset.src){im.src=im.dataset.src;im.removeAttribute("data-src")}}
function lay(){for(var k=0;k<n;k++){var f=ps[(i+k)%n],d=k;f.style.zIndex=n-k;f.classList.toggle("v",d<SH);f.classList.toggle("top",d===0);f.setAttribute("aria-hidden",d!==0);if(d<SH+1)load(f);var o=off(f),sc=d===0?.35:1;f.style.translate="calc(-50% + "+(o[0]*sc)+"px) calc(-50% + "+(o[1]*sc)+"px)";f.style.opacity=d<SH?1:0}
var t=ps[i];cap.classList.add("swap");setTimeout(function(){cap.querySelector("[data-i]").textContent=String(i+1).padStart(2,"0");["title","where","when","camera","settings"].forEach(function(k){var el=cap.querySelector("[data-"+k+"]");el.textContent=t.dataset[k];el.hidden=!t.dataset[k]});cap.querySelector("[data-album]").href=t.dataset.album;cap.classList.remove("swap")},rm?0:150)}
function go(dir,dx){if(busy)return;var t=ps[i];if(rm){i=(i+(dir>0?1:n-1))%n;lay();return}busy=1;
if(dir>0){t.classList.remove("settle");t.classList.add("out");t.style.translate="calc(-50% + "+(dx<0?-1:1)*120+"%) -50%";t.style.rotate=(dx<0?-14:14)+"deg";t.style.opacity=0;setTimeout(function(){t.classList.remove("out");t.style.rotate="";i=(i+1)%n;ps.forEach(function(f){f.classList.remove("settle")});var last=t;roll(last);last.style.translate="calc(-50% + "+last._o[0]+"px) calc(-50% + "+last._o[1]+"px)";requestAnimationFrame(function(){requestAnimationFrame(function(){ps.forEach(function(f){f.classList.add("settle")});lay();setTimeout(function(){busy=0},500)})})},300)}
else{var b=ps[(i+n-1)%n];b.classList.remove("settle");b.style.zIndex=n+1;b.classList.add("v");load(b);b.style.translate="calc(-50% - 120%) -50%";b.style.rotate="-14deg";b.style.opacity=0;requestAnimationFrame(function(){requestAnimationFrame(function(){ps.forEach(function(f){f.classList.add("settle")});b.style.rotate="";i=(i+n-1)%n;lay();setTimeout(function(){busy=0},500)})})}}
document.querySelector("[data-next]").addEventListener("click",function(){go(1,1)});document.querySelector("[data-prev]").addEventListener("click",function(){go(-1)});
pile.addEventListener("keydown",function(e){if(e.key==="ArrowRight"){e.preventDefault();go(1,1)}if(e.key==="ArrowLeft"){e.preventDefault();go(-1)}});
var x0=null,dx=0,top_;pile.addEventListener("pointerdown",function(e){top_=ps[i];if(busy||!e.target.closest(".print.top"))return;x0=e.clientX;dx=0;top_.classList.remove("settle");top_.classList.add("drag");pile.setPointerCapture(e.pointerId)});
pile.addEventListener("pointermove",function(e){if(x0===null)return;dx=e.clientX-x0;top_.style.translate="calc(-50% + "+dx+"px) -50%";top_.style.rotate="calc(var(--r) + "+(dx/24)+"deg)"});
function end(){if(x0===null)return;x0=null;top_.classList.remove("drag");if(Math.abs(dx)>90){go(1,dx)}else if(Math.abs(dx)<4){go(1,1)}else{top_.classList.add("settle");top_.style.rotate="";lay()}}
pile.addEventListener("pointerup",end);pile.addEventListener("pointercancel",end);
lay();if(!rm){ps.slice(0,SH).forEach(function(f,k){f.style.opacity=0;f.style.translate="calc(-50% + 0px) calc(-50% + 40px)"});requestAnimationFrame(function(){requestAnimationFrame(function(){ps.forEach(function(f){f.classList.add("settle")});ps.slice(0,SH).forEach(function(f,k){f.style.transitionDelay=(k*90)+"ms"});lay();setTimeout(function(){ps.forEach(function(f){f.style.transitionDelay=""})},900)})})}})();</script>'''
def aside_ph(cur):
    name=f'<div class="name"><h1>{PH}</h1><div class="role">David Pearl</div></div>' if cur is None else f'<div class="name"><div class="n">{PH}</div><div class="role">David Pearl</div></div>'
    albums='' if cur is None else '<nav class="albums" aria-label="Places">'+"".join(f'<a href="/photos/{s}/"{" aria-current=\"page\"" if s==cur else ""}><span>{n+(", "+c if sum(1 for P in PLACES if P[1]==n)>1 else "")}</span><span class="muted num">{y}</span></a>' for s,n,c,y,_ in PLACES)+'</nav>'
    return f'''<div class="side">{nav(PH)}{name}
<p class="lede">Pictures from the places I travel{", and the pots I make" if CERAMICS else ""}.</p>
<p class="meta intro">Shot on a Sony a6000 with a Sigma 30mm lens, or an iPhone 15 Pro.</p>
{albums}{links}<div class="loc meta">Denver, Colorado</div></div>'''
STACKJS='<script>(function(){if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;document.querySelectorAll("[data-stack]").forEach(function(st){var im=st.querySelectorAll("img"),i=0,t=null;if(im.length<2)return;function go(n){im[i].classList.remove("on");i=n%im.length;im[i].classList.add("on")}function start(){if(t)return;go(i+1);t=setInterval(function(){go(i+1)},2400)}function stop(){clearInterval(t);t=null;go(0)}var a=st.closest("a");if(matchMedia("(hover: hover)").matches){a.addEventListener("pointerenter",start);a.addEventListener("pointerleave",stop);a.addEventListener("focus",start);a.addEventListener("blur",stop)}else{var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){io.disconnect();var n=0;var r=setInterval(function(){go(i+1);if(++n>=im.length){clearInterval(r)}},2400)}},{threshold:.6});io.observe(st)}})})();</script>'

import urllib.parse
def recs_html(s,n):
    out='<aside class="recs" aria-labelledby="recs-h"><h2 id="recs-h">My picks</h2>'
    for g in RECS[s]:
        out+=f'<div><h3>{g["label"]}</h3><ul>'+"".join(f'<li><a href="https://www.google.com/maps/search/?api=1&amp;query={urllib.parse.quote((i.split("|")[1] if "|" in i else i+", "+n))}" rel="noopener">{html.escape(i.split("|")[0])}</a></li>' for i in g["items"])+'</ul></div>'
    return out+'<p class="meta">Links open in Google Maps.</p></aside>'
def cover(s,n):
    """4:3 cover at 1600x1200, cut from the full photo so place cards stay sharp on 2x screens."""
    out=f"{OUT}/photos/img/{s}/{n}-cover.webp"
    if not os.path.exists(out):
        im=Image.open(f"{OUT}/photos/img/{s}/{n}.webp").convert("RGB"); w,h=im.size
        if w/h>4/3: nw=int(h*4/3); box=((w-nw)//2,0,(w-nw)//2+nw,h)
        else: nh=int(w*3/4); top=int((h-nh)*0.4); box=(0,top,w,top+nh)
        im.crop(box).resize((1600,1200),Image.LANCZOS).save(out,quality=82,method=6)
    return f"{n}-cover.webp"
def stack(s,cv):
    ps=[p for p in data["photos"] if p["album"]==s]
    picks=[cv]+[p["thumb"].split("/")[-1].replace("-thumb.webp","") for p in ps if cv not in p["thumb"]][1:9:2][:3]
    return '<div class="stack" data-stack>'+"".join(f'<img src="/photos/img/{s}/{cover(s,n)}" alt="" width="1600" height="1200" loading="lazy"{" class=\"on\"" if k==0 else ""}>' for k,n in enumerate(picks))+'</div>'
idx="".join(f'<a class="place{" feature" if k==0 and len(PLACES)%2 else ""}" href="/photos/{s}/">{stack(s,cv)}<div><h3 class="serif">{n}</h3><div class="serif sub">{c}</div><div class="meta">{y}. {sum(1 for p in data["photos"] if p["album"]==s)} photos</div></div></a>' for k,(s,n,c,y,cv) in enumerate(PLACES))
SEG='<div class="seg" role="group" aria-label="Show"><button type="button" data-p="photos" aria-pressed="true">Photos</button><button type="button" data-p="ceramics" aria-pressed="false">Ceramics</button></div>' if CERAMICS else ''
CER=f'<section class="col-24" id="ceramics" hidden><div class="cer-h"><h2 class="sec-h">Ceramics</h2><p class="meta">Placeholders until the real pieces are photographed.</p></div>{SHELF}</section>' if CERAMICS else ''
write("/photos/index.html", head("Offline | David Pearl","Photos from the places David Pearl travels.")+f'<div class="layout">{aside_ph(None)}<main id="main">{SEG}<div id="photos">{pile() if PILE else ""}<section class="col-24"><h2 class="sec-h">Albums</h2><div class="places">{idx}</div></section></div>{CER}{foot()}</main></div>'+STACKJS+(TOGGLEJS if CERAMICS else "")+(PILEJS if PILE else ""))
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
    grid="".join(f'<button type="button" data-full="/photos/{p["full"]}" aria-label="Open photo {k+1} of {len(ps)}"><img src="/photos/{p["thumb"]}" alt="{html.escape(p.get("alt",""))}" width="{p["w"]}" height="{p["h"]}" loading="lazy"></button>' for k,p in enumerate(ps))
    pg=head(f"{n} | Offline | David Pearl",f"Photos from {n}, {c}, {y}.")+f'''<div class="layout">{aside_ph(s)}<main id="main"><section class="col-24">
<div class="album-h"><div><h1>{n}</h1><div class="sub">{c}</div><span class="meta">{y}. {len(ps)} photos</span></div><a class="meta" href="/photos/">All places</a></div>
{'<div class="album">' if RECS.get(s) else ''}<div class="grid">{grid}</div>{recs_html(s,MAPAREA[s]) if RECS.get(s) else ''}{'</div>' if RECS.get(s) else ''}</section>{foot()}</main></div>
<div class="box" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><img src="" alt=""><button class="x" type="button">Close</button><button class="p" type="button" aria-label="Previous photo">←</button><button class="n" type="button" aria-label="Next photo">→</button><div class="c" aria-live="polite"></div></div>{JS}'''
    write(f"/photos/{s}/index.html", pg)
write("/404.html", head("Page not found | David Pearl","Page not found")+f'<div class="layout"><div class="side">{nav("")}</div><main id="main"><h1 class="serif" style="font-size:var(--fs-31)">This page moved or doesn&#39;t exist</h1><p>Go to <a href="/">case studies</a> or <a href="/photos/">Offline</a>.</p></main></div>')
import design_system
write("/design-system/index.html", design_system.page(head, nav, card, CASES, MORE, logo, foot, links))
print("built")

open(OUT+"/robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: https://davidpearlux.com/sitemap.xml\n")
open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc></url>" for u in PAGES)+'<url><loc>https://davidpearlux.com/resume.pdf</loc></url></urlset>\n')
open(OUT+"/favicon.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="{MARK}" fill="#9A3B1C"/></svg>')
for fn in ("favicon.ico","apple-touch-icon.png"):
    shutil.copy(SRCDIR+"/static/"+fn,OUT+"/"+fn)
im=Image.open(OUT+"/photos/img/mexico-city/img-e2803.webp").convert("RGB");w,h=im.size;t=int(w*630/1200);im.crop((0,(h-t)//2,w,(h-t)//2+t)).resize((1200,630)).save(OUT+"/assets/og.jpg",quality=85)
print("seo files written")

# Cache busting: tag every /assets/ link with a short hash of the file, so a changed file always loads fresh
import hashlib,glob as _g,re as _re
_hc={}
def _ver(m):
    p=m.group(2)
    if p not in _hc:
        fp=OUT+p
        _hc[p]=hashlib.md5(open(fp,"rb").read()).hexdigest()[:8] if os.path.isfile(fp) else None
    return m.group(1)+p+(("?v="+_hc[p]) if _hc[p] else "")+m.group(3)
for _f in _g.glob(OUT+"/**/*.html",recursive=True):
    _t=open(_f).read()
    _n=_re.sub(r'((?:src|href)=")(/(?:assets/[^"?#]+|favicon\.(?:svg|ico)|apple-touch-icon\.png|resume\.pdf))(")',_ver,_t)
    _n=_re.sub(r'(url\()(/assets/[^)?#]+)(\))',_ver,_n)
    if _n!=_t: open(_f,"w").write(_n)
