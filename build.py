#!/usr/bin/env python3
"""Builds the RankQuantic site into dist/. Plain HTML, CSS and JS.
Run: python3 build.py
"""
import json, os, html, shutil
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,"dist")
os.makedirs(OUT,exist_ok=True)
BASE="https://rankquantic.com"
SOCIAL=[("LinkedIn","https://www.linkedin.com/company/rankquantic/"),("Instagram","https://www.instagram.com/rankquantic/"),("Facebook","https://www.facebook.com/profile.php?id=61598052516046"),("YouTube","https://www.youtube.com/@rankquantic")]
INDEXNOW_KEY="23cf1d2f3fbf7804fcfa36ace79d2583"
def esc(s): return html.escape(s,quote=True)

MEGA_SERVICES="""
<div class="mega" role="menu" aria-label="Services menu"><div class="mega-grid">
<div><h4>Grow on Google</h4>
<a class="mega-link" href="/services/local-seo"><span class="mega-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/></svg></span><span><strong>Local SEO</strong><span>Service and location pages that match what nearby customers search.</span></span></a>
<a class="mega-link" href="/services/google-business-profile"><span class="mega-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/></svg></span><span><strong>Google Business Profile</strong><span>The map results are where most local calls start.</span></span></a>
<a class="mega-link" href="/services/website-design"><span class="mega-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5" width="16" height="11" rx="2"/><path d="M2 20h20"/></svg></span><span><strong>Website Design</strong><span>Quick to load on a phone, clear about prices and services, easy to call from.</span></span></a>
</div>
<div><h4>Start here</h4><div class="mega-list">
<a href="/services/free-audit">Free visibility audit<small>Website, Google profile and competitor check</small></a>
<a href="/pricing">Pricing<small>Clear starting prices, exact quote after audit</small></a>
<a href="/work">Portfolio<small>Live websites we designed and built</small></a>
<a href="/about">Why RankQuantic<small>Who we are and how we work</small></a>
</div></div>
<div class="mega-feature"><h4>Not sure where you stand?</h4>
<p>Get the free audit first. We show exactly why competitors are getting your calls, and what to fix first.</p>
<a href="/services/free-audit">Claim my free audit &#8594;</a></div>
</div></div>"""

MEGA_PORTFOLIO="""
<div class="mega" role="menu" aria-label="Portfolio menu"><div class="mega-grid">
<div><h4>Construction and estimating</h4><div class="mega-list">
<a href="/work/fandk-estimatings">F&amp;K Estimatings<small>Design, SEO structure, quote funnel, CRM</small></a>
<a href="/work/estimacraft">Estimacraft<small>Brand site, state and city pages, content system</small></a>
<a href="/work/buildmetricusa">BuildMetricUSA<small>Service website with quote funnel</small></a>
<a href="/work/constructquant">ConstructQuant<small>Quantity takeoff brand website</small></a>
</div></div>
<div><h4>Education and local</h4><div class="mega-list">
<a href="/work/the-quran-education">The Quran Education<small>Course pages, enrolment funnel, LMS</small></a>
<a href="/work/kinghall">Kinghall<small>Interior design and renovation, Singapore</small></a>
<a href="/work/packworksco">PackWorksCo<small>Packaging enquiry website</small></a>
<a href="/work/skintastic">Skintastic<small>Clinic content system</small></a>
</div></div>
<div class="mega-feature"><h4>Judge the work yourself</h4>
<p>Everything listed here is live. Open any of them and look around.</p>
<a href="/work">View full portfolio &#8594;</a></div>
</div></div>"""

DRAWER="""
<div class="drawer-overlay"></div>
<aside class="drawer" aria-label="Mobile menu">
<div class="drawer-head"><a class="logo" href="/"><span class="logo-mark">RQ</span><span class="logo-text">Rank<em>Quantic</em></span></a>
<button class="drawer-close" aria-label="Close menu">&#10005;</button></div>
<nav class="drawer-nav">
<button class="drawer-toggle" aria-expanded="false" aria-controls="sub-services">Services <span class="chev">&#9662;</span></button>
<div class="drawer-sub" id="sub-services">
<a href="/services/local-seo">Local SEO<small>Show up when nearby customers search</small></a>
<a href="/services/google-business-profile">Google Business Profile<small>Win the map pack</small></a>
<a href="/services/website-design">Website Design<small>Websites that turn visitors into enquiries</small></a>
<a href="/services/free-audit">Free visibility audit<small>Start here, no obligation</small></a>
</div>
<a href="/pricing">Pricing</a>
<button class="drawer-toggle" aria-expanded="false" aria-controls="sub-portfolio">Portfolio <span class="chev">&#9662;</span></button>
<div class="drawer-sub" id="sub-portfolio">
<a href="/work">All work<small>Live websites we built and manage</small></a>
<a href="/work/fandk-estimatings">F&amp;K Estimatings</a>
<a href="/work/estimacraft">Estimacraft</a>
<a href="/work/the-quran-education">The Quran Education</a>
<a href="/work/kinghall">Kinghall</a>
<a href="/work/packworksco">PackWorksCo</a>
</div>
<a href="/about">About</a>
<a href="/contact">Contact</a>
</nav>
<div class="drawer-foot"><a class="btn" href="/services/free-audit">Get my free audit</a>
<p>Call <a href="tel:+19142408396">+1 (914) 240-8396</a> or <a href="https://wa.me/19142408396">WhatsApp</a><br>or email <a href="mailto:info@rankquantic.com">info@rankquantic.com</a></p></div>
</aside>"""

def layout(title,meta,path,body,faqs=None):
    assert len(title)<=60,(title,len(title)); assert len(meta)<=160,(meta,len(meta))
    schemas=[{"@context":"https://schema.org","@type":"ProfessionalService","name":"RankQuantic","url":BASE,"email":"info@rankquantic.com","telephone":"+1-914-240-8396","description":"Local SEO, Google Business Profile and website design for local businesses in the US, UK and Australia.","areaServed":["US","GB","AU"],"serviceType":["Local SEO","Website Design","Google Business Profile Optimization"],"sameAs":[u for _,u in SOCIAL]}]
    if faqs: schemas.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
    social_links="".join(f'<a href="{u}" rel="noopener">{n}</a>' for n,u in SOCIAL)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(meta)}">
<link rel="canonical" href="{BASE}{path}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(meta)}"><meta property="og:type" content="website"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}/images/hero.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(meta)}"><meta name="twitter:image" content="{BASE}/images/hero.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700;800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps(schemas)}</script></head>
<body>
<div class="topbar">Free website and Google visibility audit for local businesses - <a href="/services/free-audit">claim yours</a></div>
<header class="site-header"><div class="wrap nav-wrap">
<a class="logo" href="/" aria-label="RankQuantic home"><span class="logo-mark">RQ</span><span class="logo-text">Rank<em>Quantic</em></span></a>
<nav class="main-nav" aria-label="Main">
<div class="nav-item has-mega" data-mega="services"><button class="nav-link" aria-expanded="false" aria-haspopup="true">Services <span class="chev">&#9662;</span></button>{MEGA_SERVICES}</div>
<div class="nav-item"><a class="nav-link" href="/pricing">Pricing</a></div>
<div class="nav-item has-mega" data-mega="portfolio"><button class="nav-link" aria-expanded="false" aria-haspopup="true">Portfolio <span class="chev">&#9662;</span></button>{MEGA_PORTFOLIO}</div>
<div class="nav-item"><a class="nav-link" href="/about">About</a></div>
<div class="nav-item"><a class="nav-link" href="/contact">Contact</a></div>
<a class="btn btn-small header-cta" href="/services/free-audit">Free Audit</a>
</nav>
<button class="menu-btn" aria-label="Open menu" aria-expanded="false"><span></span></button>
</div></header>
{DRAWER}
<main>{body}</main>
<footer><div class="wrap footer-grid">
<div><a class="logo light" href="/"><span class="logo-mark">RQ</span><span class="logo-text">Rank<em>Quantic</em></span></a>
<p>Local SEO and websites that turn Google searches into phone calls. Serving local businesses across the US, UK and Australia.</p>
<p><a href="tel:+19142408396" class="footer-mail">+1 (914) 240-8396</a><br><a href="mailto:info@rankquantic.com" class="footer-mail">info@rankquantic.com</a></p></div>
<div><h3>Services</h3><a href="/services/local-seo">Local SEO</a><a href="/services/google-business-profile">Google Business Profile</a><a href="/services/website-design">Website Design</a><a href="/services/free-audit">Free visibility audit</a><a href="/pricing">Pricing</a></div>
<div><h3>Portfolio</h3><a href="/work">All live work</a><a href="/work/fandk-estimatings">F&amp;K Estimatings</a><a href="/work/estimacraft">Estimacraft</a><a href="/work/the-quran-education">The Quran Education</a><a href="/work/kinghall">Kinghall</a><a href="/work/packworksco">PackWorksCo</a></div>
<div><h3>Company</h3><a href="/about">About</a><a href="/contact">Contact</a><a href="/services/free-audit">Get my free audit</a><a href="/pricing">Pricing</a><h3>Follow us</h3>{social_links}</div>
</div><div class="wrap footer-bottom"><span>&copy; 2026 RankQuantic. All rights reserved.</span><span>No ranking guarantees. Who we are and how we work.</span></div></footer>
<a class="sticky-cta" href="/services/free-audit">Get my free audit</a>
<script src="/main.js" defer></script></body></html>"""

def faq_html(faqs):
    items="".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faqs)
    return f'<section class="section"><div class="wrap narrow"><p class="eyebrow reveal">Questions</p><h2 class="reveal">Before you ask, here are the honest answers</h2><div class="faq reveal">{items}</div></div></section>'

def cta(href="/services/free-audit",title="Find out exactly why competitors are getting your calls",text="Get a free website and Google visibility audit. We check your site, your Google profile and the competitors above you, then send you the list of what we would fix first, in order. Read it, use it yourself if you like. Nobody will chase you."):
    return f'<section class="cta-band"><div class="wrap cta-inner"><div class="reveal"><h2>{title}</h2><p>{text}</p></div><a class="btn btn-light reveal" href="{href}">Claim my free audit</a></div></section>'

PROJECT_SLUGS={"F&K Estimatings":"fandk-estimatings","Estimacraft":"estimacraft","BuildMetricUSA":"buildmetricusa","ConstructQuant":"constructquant","The Quran Education":"the-quran-education","Kinghall":"kinghall","PackWorksCo":"packworksco","Skintastic":"skintastic"}
IMAGE_SLUGS=dict(PROJECT_SLUGS,**{"Quran Nest":"quran-nest"})
def work_card(tag,name,desc,url=None,visual="",vclass=""):
    browser=f'<div class="work-browser"><i></i><i></i><i></i><span>{esc(url.replace("https://","")) if url else "live website"}</span></div>'
    islug=IMAGE_SLUGS.get(name)
    vis=(f'<img class="work-shot" src="/images/work-{islug}.jpg" alt="Screenshot of the {esc(name)} website homepage" width="1000" height="750" loading="lazy">'
         if islug else f'<div class="work-visual {vclass}">{esc(visual or name)}</div>')
    link=f'<a href="{url}" rel="noopener">Visit {esc(url.replace("https://",""))} &#8594;</a>' if url else ""
    slug=PROJECT_SLUGS.get(name)
    detail=f'<a href="/work/{slug}">View project details &#8594;</a>' if slug else ""
    links=f'<p class="card-links">{detail}{link}</p>' if (detail or link) else ""
    return f'<article class="work-card reveal">{browser}{vis}<div class="work-body"><p class="tag">{esc(tag)}</p><h3>{esc(name)}</h3><p>{esc(desc)}</p>{links}</div></article>'

HOME_FAQS=[
("How much does local SEO cost?","Most local businesses start between $399 and $999 per month depending on competition and how much needs fixing. Your audit comes first, so you see exactly what you are paying for before you commit."),
("How fast will I see results?","Google Business Profile and website fixes can show movement in weeks. Competitive rankings usually take a few months of steady work. Anyone promising page one in days is not being straight with you."),
("Do you guarantee rankings?","No, and you should be careful with anyone who does. Google decides rankings. We guarantee the work, the reporting and clear communication, and we show you the numbers every month."),
("I already have a website. Do I need a new one?","Not always. If your site is fast, mobile-friendly and built to convert, we keep it and fix what is broken. The free audit tells you honestly which route makes sense."),
("What do I get in the free audit?","A check of your website speed and mobile experience, your Google Business Profile, your visibility for your main services, and the competitors ranking above you, with a prioritised fix list.")]

MARQUEE=["F&amp;K Estimatings","Estimacraft","The Quran Education","Kinghall","BuildMetricUSA","ConstructQuant","Quran Nest","PackWorksCo","Skintastic"]
marquee_items="".join(f"<span>{n}</span>" for n in MARQUEE)

home_body=f"""
<section class="hero"><div class="wrap hero-grid">
<div>
<span class="hero-badge"><i></i> Local SEO + websites for local businesses</span>
<h1>Your competitors are getting the <span class="grad">calls that should be yours.</span></h1>
<p class="lead">Search for your own service in your own town. Three businesses show up on the map before anything else, and they split most of the calls between them. Our job is to get you into that group, and make sure your website does not waste the click when it comes.</p>
<div class="hero-actions"><a class="btn" href="/services/free-audit">Get my free audit</a><a class="btn btn-ghost" href="/work">See our work</a></div>
<ul class="hero-points"><li>Free audit, no obligation</li><li>Pricing agreed before work</li><li>Monthly report you can actually read</li></ul>
<figure class="hero-photo reveal in"><img src="/images/hero.jpg" alt="Small business owner serving a customer at the counter of a local shop" width="1200" height="800" loading="eager" fetchpriority="high"><figcaption>Real local businesses live on being found first and contacted easily.</figcaption></figure>
</div>
<div class="glass-card reveal in">
<p class="card-title">Where you need to be: the Google map pack</p>
<p>This is the bit of Google that matters for a local business. The audit starts by checking where you sit in it today, for the services that make you money.</p>
<div class="serp-mock" aria-hidden="true">
<div class="serp-search">&#128269; dentist near me</div>
<div class="serp-row"><span class="pos">1</span> Competitor A <span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span></div>
<div class="serp-row"><span class="pos">2</span> Competitor B <span class="stars">&#9733;&#9733;&#9733;&#9733;&#9734;</span></div>
<div class="serp-row you"><span class="pos">3</span> Your business, after the fix <span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span></div>
<p class="serp-note">Illustration of the map pack, not a ranking promise.</p>
</div>
<ul class="check-list">
<li><div><strong>Google Maps position</strong><span>Your position for each main service, town by town</span></div></li>
<li><div><strong>Website speed and mobile</strong><span>Load time on a phone, and whether the call button is easy to find</span></div></li>
<li><div><strong>Competitor gap</strong><span>Reviews, categories, pages - what the top three have that you do not</span></div></li>
<li><div><strong>Fix-first list</strong><span>What to fix first, second and third, and what can wait</span></div></li>
</ul>
<a href="/services/free-audit">Start with the free audit &#8594;</a>
</div>
</div></section>

<div class="marquee-band"><p class="marquee-label">Live websites we designed, built and manage</p>
<div class="marquee" aria-label="Portfolio sites">{marquee_items}{marquee_items}</div></div>

<section class="section"><div class="wrap">
<div class="stats">
<div class="stat reveal"><b><span data-count="9">0</span></b><span>live portfolio websites</span></div>
<div class="stat reveal d1"><b><span data-count="3">0</span></b><span>countries served: US, UK, AU</span></div>
<div class="stat reveal d2"><b><span data-count="3">0</span></b><span>services. We would rather do three well than sell you ten</span></div>
<div class="stat reveal d3"><b><span data-count="0">0</span></b><span>ranking guarantees sold. Google decides that, not us</span></div>
</div>
</div></section>

<section class="section alt"><div class="wrap">
<p class="eyebrow reveal">Sound familiar?</p><h2 class="reveal">Good business. Invisible on Google.</h2>
<div class="grid3">
<article class="pain reveal"><div class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></div><h3>Referrals dried up</h3><p>Referrals still help, but most people check Google before they call anyone now - even when a friend gave them your name. If what they find looks thin, they keep scrolling.</p></article>
<article class="pain reveal d1"><div class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18.5h2"/></svg></div><h3>Your website does not convert</h3><p>Maybe it was fine five years ago. On a phone it takes ages to load, the number is buried at the bottom, and half the visitors never get that far.</p></article>
<article class="pain reveal d2"><div class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/></svg></div><h3>You paid for SEO before</h3><p>A PDF full of graphs every month, and the phone no busier than before. When you asked what had actually been done, the answer was always vague.</p></article>
</div></div></section>

<section class="section"><div class="wrap">
<p class="eyebrow reveal">What we do</p><h2 class="reveal">Three services. That is the whole list.</h2>
<p class="section-lead reveal">We do not sell bundles padded out with things you do not need. The audit shows where your problem actually is, and we start with that one.</p>
<div class="grid3">
<article class="service-card reveal"><img class="card-img" src="/images/local-seo.jpg" alt="Open sign in the window of a local shop" width="1200" height="800" loading="lazy"><span class="num">01</span><h3>Local SEO</h3><p>Pages for each service and each town you cover, written around the searches that end in a phone call. Plus the unglamorous fixes - indexing, speed, broken links - that quietly hold sites back.</p><a href="/services/local-seo">Local SEO details &#8594;</a></article>
<article class="service-card reveal d1"><img class="card-img" src="/images/google-business-profile.jpg" alt="Inside a local retail shop with products on display" width="1200" height="800" loading="lazy"><span class="num">02</span><h3>Google Business Profile</h3><p>Right categories, services filled in properly, real photos, and a steady way of asking happy customers for reviews. Small things, but together they decide who shows on the map.</p><a href="/services/google-business-profile">Profile optimisation &#8594;</a></article>
<article class="service-card reveal d2"><img class="card-img" src="/images/website-design.jpg" alt="Website design workspace with code and layout on screen" width="1200" height="800" loading="lazy"><span class="num">03</span><h3>Websites that convert</h3><p>A site that loads fast, says what you do and what it costs, and puts the call button where a thumb can reach it. Pretty is fine. Usable pays better.</p><a href="/services/website-design">Website design &#8594;</a></article>
</div></div></section>

<section class="section alt"><div class="wrap">
<p class="eyebrow reveal">How it works</p><h2 class="reveal">How working with us goes</h2>
<div class="steps">
<div class="reveal"><span>1</span><h3>Free audit</h3><p>We look at your site, your Google profile and the three businesses above you. You get the findings either way.</p></div>
<div class="reveal d1"><span>2</span><h3>Fix the foundations</h3><p>Before chasing rankings, we sort the basics: profile, site speed, call tracking, pages that match your services.</p></div>
<div class="reveal d2"><span>3</span><h3>Build visibility</h3><p>New service and location pages, reviews coming in steadily, links from places that make sense for your trade.</p></div>
<div class="reveal d3"><span>4</span><h3>Report honestly</h3><p>Once a month: where you rank, how many calls and enquiries came in, and what we did. Short enough to read with a coffee.</p></div>
</div></div></section>

<section class="section"><div class="wrap">
<p class="eyebrow reveal">Portfolio</p><h2 class="reveal">Live websites we designed, built and grow</h2>
<p class="section-lead reveal">These are sites we built or look after, and every one of them is live today. Click through. If the work does not convince you, the sales pitch should not either.</p>
<div class="grid2 grid-gap-top">
{work_card("Construction services - US","F&K Estimatings","Design, development, SEO structure and a quote funnel across hundreds of trade and location pages, with a CRM for enquiries.","https://fandkestimatings.us","F&K Estimatings")}
{work_card("Construction services - US","Estimacraft","Brand website with service, state and city pages, quote forms on every page and a daily content system.","https://estimacraft.com","Estimacraft","v2")}
{work_card("Online education","The Quran Education","Course and location pages, enrolment funnel and learning platform for students in multiple countries.","https://thequraneducation.com","The Quran Education","v3")}
{work_card("Interior design and renovation - Singapore","Kinghall","Interior design and renovation website with services, projects and consultation booking, built for Singapore search visibility.","https://kinghalldesign.com","Kinghall","v4")}
</div>
<p class="reveal btn-row"><a class="btn btn-outline" href="/work">View full portfolio</a></p>
</div></section>

<section class="section alt"><div class="wrap split">
<div class="reveal"><p class="eyebrow">Why RankQuantic</p><h2>You talk to the person doing the work</h2>
<p>There is no account manager passing messages back and forth. Whoever audits your site does the work on it, so when you ask why something was done a certain way, you get the real reason.</p>
<ul class="ticks"><li>A short monthly report, written for humans</li><li>No long lock-in contracts to start</li><li>Numbers we can show you the source of</li><li>Pricing agreed before work begins</li></ul></div>
<div class="proof-card reveal d1"><h3>Websites we build and manage</h3>
<p>Real, live websites across construction, education and local services:</p>
<ul><li><a href="https://fandkestimatings.us" rel="noopener">fandkestimatings.us <span>&#8599;</span></a></li>
<li><a href="https://estimacraft.com" rel="noopener">estimacraft.com <span>&#8599;</span></a></li>
<li><a href="https://thequraneducation.com" rel="noopener">thequraneducation.com <span>&#8599;</span></a></li>
<li><a href="https://kinghalldesign.com" rel="noopener">kinghalldesign.com <span>&#8599;</span></a></li></ul>
<a href="/work">See the full portfolio &#8594;</a></div>
</div></section>
{faq_html(HOME_FAQS)}
{cta()}
"""

SERVICES_FAQS=[("Can I start with just one service?","Yes. Many clients start with the Google Business Profile or a website fix, see the reporting quality, then expand. The audit shows the highest-impact starting point."),
("Do you write the content?","Yes. Service pages, location pages and FAQs are written for your customers first and search engines second, and you approve them before anything goes live."),
("Will I own my website?","Yes. Your domain, your website, your Google profile. If you ever leave, everything stays with you.")]
services_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Services</p><h1>Everything a local business needs to get found and get called</h1><p class="lead">Most clients start with one of these, not all three. The audit tells us which one is costing you work right now.</p><a class="btn" href="/services/free-audit">Get my free audit</a></div></section>
<section class="section" id="local-seo"><div class="wrap split"><div class="reveal"><p class="eyebrow">Local SEO</p><h2>Show up when nearby customers search</h2><p>Think about how you find a plumber or a dentist. You look at the first few results, check the reviews, and call one. Local SEO is about being in that shortlist for the jobs worth having.</p><figure class="section-photo"><img src="/images/local-seo.jpg" alt="Open sign in the window of a local shop" width="1200" height="800" loading="lazy"></figure></div>
<ul class="ticks card-list reveal d1"><li>Keyword and competitor research for your area</li><li>Service and location pages that match buying intent</li><li>Technical fixes: speed, structure, indexing</li><li>Internal linking and content that answers real questions</li><li>Monthly visibility and enquiry reporting</li></ul></div><p class="reveal btn-row"><a class="btn btn-outline" href="/services/local-seo">Local SEO in detail</a></p></section>
<section class="section alt" id="gbp"><div class="wrap split"><div class="reveal"><p class="eyebrow">Google Business Profile</p><h2>Win the map pack, where the calls are</h2><p>For a lot of trades and clinics, the Google profile brings in more calls than the website does. It is also the part most businesses set up once and never touch again.</p><figure class="section-photo"><img src="/images/google-business-profile.jpg" alt="Inside a local retail shop with products on display" width="1200" height="800" loading="lazy"></figure></div>
<ul class="ticks card-list reveal d1"><li>Correct categories, services and service areas</li><li>Photos, posts and Q&amp;A that build trust</li><li>Review generation process that stays within Google rules</li><li>Spam and duplicate listing cleanup guidance</li></ul></div><p class="reveal btn-row"><a class="btn btn-outline" href="/services/google-business-profile">Google Business Profile in detail</a></p></section>
<section class="section" id="web-design"><div class="wrap split"><div class="reveal"><p class="eyebrow">Website design and development</p><h2>A website that turns visitors into enquiries</h2><p>Your website has about five seconds to convince someone they have found the right business. We build pages that use those seconds well: service, area, price guidance, proof, call button.</p><figure class="section-photo"><img src="/images/website-design.jpg" alt="Website design workspace with code and layout on screen" width="1200" height="800" loading="lazy"></figure></div>
<ul class="ticks card-list reveal d1"><li>Mobile-first, fast-loading design</li><li>Service pages written to convert</li><li>Click-to-call, quote forms and booking links</li><li>SEO foundations built in from day one</li><li>You own the domain and the site</li></ul></div><p class="reveal btn-row"><a class="btn btn-outline" href="/services/website-design">Website design in detail</a></p></section>
<section class="section alt"><div class="wrap split"><div class="reveal"><p class="eyebrow">Free audit</p><h2>Start with the free audit</h2><p>Not sure which service you need? The free audit checks your website, your Google profile and the competitors above you, then gives you a prioritised fix list. No obligation, and the findings are yours either way.</p><figure class="section-photo"><img src="/images/free-audit.jpg" alt="Laptop showing website analytics and visibility charts" width="1200" height="800" loading="lazy"></figure></div>
<ul class="ticks card-list reveal d1"><li>Website speed and mobile check</li><li>Google Business Profile review</li><li>Competitor gap analysis</li><li>Prioritised fix-first list</li></ul></div><p class="reveal btn-row"><a class="btn" href="/services/free-audit">What the free audit includes</a></p></section>
{faq_html(SERVICES_FAQS)}{cta()}
"""

PRICING_FAQS=[("Are these fixed prices?","They are starting points. Your exact quote depends on competition, locations and how much fixing is needed, and it is agreed in writing before work starts. No surprise invoices."),
("Is there a contract?","We recommend an initial 3-month term for SEO because results take time, then rolling monthly. Website projects are fixed-scope with milestones."),
("What if I only need a website?","That is fine. Website-only projects start from $1,499 depending on pages and features. The audit still comes free so the site is built on the right foundations.")]
pricing_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Pricing</p><h1>Clear starting prices. Exact quote after your free audit.</h1><p class="lead">Nobody likes getting on a call just to find out a price. So here are the starting points. Your market decides the final number, and we agree it in writing before anything starts.</p></div></section>
<section class="section"><div class="wrap">
<figure class="wide-photo reveal"><img src="/images/pricing.jpg" alt="Business owner and client shaking hands over a laptop in an office" width="1200" height="800" loading="lazy"></figure>
<div class="reveal center"><div class="price-toggle" role="group" aria-label="Pricing type">
<button class="active" data-mode="all" aria-pressed="true">All</button>
<button data-mode="monthly" aria-pressed="false">Monthly SEO</button>
<button data-mode="oneoff" aria-pressed="false">One-off website</button>
</div></div>
<div class="price-grid">
<article class="price-card reveal" data-type="monthly"><h3>Local Launch</h3><p class="price">from $399<span>/month</span></p><p>For single-location businesses getting their foundations right.</p><ul class="ticks"><li>Google Business Profile optimisation</li><li>Website technical fixes</li><li>Core service page improvements</li><li>Monthly report</li></ul><a class="btn btn-outline" href="/services/free-audit">Start with free audit</a></article>
<article class="price-card featured reveal d1" data-type="monthly"><p class="badge">Most popular</p><h3>Local Growth</h3><p class="price">from $799<span>/month</span></p><p>For businesses ready to compete for the map pack and page one.</p><ul class="ticks"><li>Everything in Local Launch</li><li>Service and location page build-out</li><li>Review and content system</li><li>Competitor tracking</li><li>Monthly strategy call</li></ul><a class="btn" href="/services/free-audit">Start with free audit</a></article>
<article class="price-card reveal d2" data-type="oneoff"><h3>Website Project</h3><p class="price">from $1,499<span> one-off</span></p><p>A fast, mobile-first website built to convert, SEO-ready from day one.</p><ul class="ticks"><li>Design, copy structure and build</li><li>Quote and contact forms</li><li>Google profile alignment</li><li>Launch checks and training</li></ul><a class="btn btn-outline" href="/contact">Request a quote</a></article>
</div>
<p class="note reveal">Multi-location and competitive markets are quoted individually, typically from $1,299/month. Prices in USD; UK and AU clients quoted in local currency on request.</p>
</div></section>
{faq_html(PRICING_FAQS)}{cta("/services/free-audit","Not sure which package fits? The audit will tell you","The free audit shows what is broken, what competitors are doing, and the smallest sensible starting point. Then you decide with real information.")}
"""

work_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Portfolio</p><h1>Real websites, designed, built and grown by us</h1><p class="lead">Everything below is live. Construction firms, an education provider, a Singapore retailer, a clinic. Open a few and see how they load, how they read, how easy they are to contact.</p><a class="btn" href="/services/free-audit">Get my free audit</a></div></section>
<section class="section" id="estimating"><div class="wrap">
<p class="eyebrow reveal">Construction and estimating brands</p><h2 class="reveal">Websites built to win quote requests</h2>
<div class="grid2 grid-gap-top">
{work_card("Design - Development - SEO - CRM","F&K Estimatings","A large US estimating services website: trade and location page structure, pricing and samples pages, quote funnel on every service, and a CRM to handle enquiries. Ongoing SEO, content and design work.","https://fandkestimatings.us","F&K Estimatings")}
{work_card("Design - Development - SEO - Content","Estimacraft","A construction estimating brand built from launch: service, state and Texas city pages, quote forms throughout, pricing pages and a daily social and content system.","https://estimacraft.com","Estimacraft","v2")}
{work_card("Design - Development - SEO","BuildMetricUSA","Estimating services website with service and location structure, quote forms and ongoing search visibility work.","https://buildmetricusa.com","BuildMetricUSA","v3")}
{work_card("Design - Development - SEO","ConstructQuant","Quantity takeoff brand website with service tables, FAQs and a conversion-focused layout.","https://constructquant.com","ConstructQuant","v4")}
</div></div></section>
<section class="section alt" id="education"><div class="wrap">
<p class="eyebrow reveal">Education</p><h2 class="reveal">Course pages and enrolment funnels</h2>
<div class="grid2 grid-gap-top">
{work_card("Design - Development - SEO - LMS","The Quran Education","Online education provider serving multiple countries: course and location pages, enrolment funnel and a learning platform for students and teachers.","https://thequraneducation.com","The Quran Education","v3")}
{work_card("Design - Development - SEO","Quran Nest","Online classes website with course pricing, free trial funnel and search pages for parents looking for teachers.","https://thequrannest.com","Quran Nest","v2")}
</div></div></section>
<section class="section" id="local"><div class="wrap">
<p class="eyebrow reveal">Local businesses and e-commerce</p><h2 class="reveal">Websites for neighbourhood customers</h2>
<div class="grid2 grid-gap-top">
{work_card("Design - Development - SEO","Kinghall","Singapore interior design and renovation website: services, projects, seasonal promotions and local search visibility work.","https://kinghalldesign.com","Kinghall","v4")}
{work_card("Design - Development - Forms","PackWorksCo","Custom packaging website with product pages and direct enquiry forms wired to the business inbox.","https://packworksco.com","PackWorksCo")}
{work_card("Content - SEO","Skintastic","Aesthetic clinic content system: a daily blog programme written around the searches local patients actually make.","https://skintastic.com.pk","Skintastic","v2")}
<article class="work-card reveal"><div class="work-browser"><i></i><i></i><i></i><span>yourbusiness.com</span></div><div class="work-visual v-cta">Next project: yours</div><div class="work-body"><p class="tag">Your business here</p><h3>Start with the free audit</h3><p>We will show you exactly what your website and Google presence need, then build it with you.</p><a href="/services/free-audit">Claim my free audit &#8594;</a></div></article>
</div>
<div class="honest-box reveal"><h3>Why no big result numbers here?</h3><p>You have seen those pages: 412% more traffic, 8x more leads, no dates, no source. We cannot prove numbers like that for someone else's business, so we do not print them. What we will do is report your numbers, from your own accounts, every month.</p></div>
</div></section>
{cta()}
"""

about_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">About</p><h1>A small agency that answers straight</h1><p class="lead">RankQuantic exists for one reason: local businesses lose customers every day to competitors who are simply easier to find on Google. We fix that.</p></div></section>
<section class="section"><div class="wrap narrow prose">
<figure class="wide-photo reveal"><img src="/images/about.jpg" alt="People working together at laptops around a table in a workspace" width="1200" height="800" loading="lazy"></figure>
<h2 class="reveal">How we work</h2>
<p class="reveal">Most of our week is spent inside Search Console, Google Business Profiles and half-finished websites. The portfolio runs from estimating firms with hundreds of pages to a single-location clinic, and the lesson repeats itself: the businesses that get calls are not always the best at the job. They are the easiest to find, and the easiest to contact once found.</p>
<h2 class="reveal">What we will not do</h2>
<ul class="ticks reveal"><li>Promise rankings nobody can guarantee</li><li>Lock you into long contracts before proving value</li><li>Send reports designed to look busy instead of say something</li><li>Print testimonials or results we cannot back up</li></ul>
<h2 class="reveal">What you can expect</h2>
<ul class="ticks reveal"><li>A free audit before any pitch</li><li>Pricing agreed in writing before work starts</li><li>Direct access to the person doing the work</li><li>Monthly reporting on visibility, calls and enquiries</li></ul>
</div></section>{cta()}
"""

contact_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Contact</p><h1>Get your free website and Google visibility audit</h1><p class="lead">A few details is all we need. We will look at your website, your Google profile and whoever is ranking above you, then send back what we found.</p></div></section>
<section class="section" id="audit"><div class="wrap split">
<form class="contact-form reveal" id="audit-form" action="https://formsubmit.co/info@rankquantic.com" method="POST">
<input type="hidden" name="_subject" value="Free audit request - RankQuantic">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<label>Your name<input name="name" required autocomplete="name" placeholder="Jane Smith"></label>
<label>Business name<input name="business" required placeholder="Smith Dental"></label>
<label>Website (if you have one)<input name="website" type="url" placeholder="https://yourbusiness.com"></label>
<label>Email<input name="email" type="email" required autocomplete="email" placeholder="you@business.com"></label>
<label>City and main service<input name="service" placeholder="Austin - emergency plumbing"></label>
<label>What is your biggest problem right now?<textarea name="message" rows="4" placeholder="Competitors show above us on Google Maps and calls have dropped..."></textarea></label>
<button class="btn" type="submit">Send my free audit request</button>
<p class="micro" id="form-note">Prefer to talk? Call <a href="tel:+19142408396">+1 (914) 240-8396</a> or <a href="https://wa.me/19142408396">WhatsApp</a>, or email <a href="mailto:info@rankquantic.com">info@rankquantic.com</a>. We reply within one business day.</p>
</form>
<div class="reveal d1"><figure class="section-photo"><img src="/images/contact.jpg" alt="Shop owner helping a customer at a local business counter" width="1200" height="800" loading="lazy"></figure><h2>What happens next</h2>
<div class="steps vertical">
<div><span>1</span><h3>We audit</h3><p>Website, Google profile, competitors and visibility for your main services.</p></div>
<div><span>2</span><h3>You get the fix list</h3><p>In order of impact, with a price next to anything you might want us to handle.</p></div>
<div><span>3</span><h3>You decide</h3><p>Fix it yourself, ask us to do it, or file it away for later. All three are fine.</p></div>
</div></div>
</div></section>
"""


def crumb(parent_label,parent_href,label):
    return f'<p class="crumb"><a href="/">Home</a> / <a href="{parent_href}">{parent_label}</a> / <span>{label}</span></p>'

def service_body(eyebrow,h1,lead,who,problems,included,process,reporting,price_note,faqs,related,image=None,image_alt=""):
    prob="".join(f'<article class="pain reveal"><h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for t,d in problems)
    inc="".join(f"<li>{esc(i)}</li>" for i in included)
    steps="".join(f'<div class="reveal"><span>{n}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for n,(t,d) in enumerate(process,1))
    rel="".join(f'<article class="service-card reveal"><h3>{esc(t)}</h3><p>{esc(d)}</p><a href="{h}">{esc(t)} details &#8594;</a></article>' for t,d,h in related)
    return f"""
<section class="page-hero"><div class="wrap narrow">{crumb("Services","/services",eyebrow)}<p class="eyebrow light">{esc(eyebrow)}</p><h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p><div class="hero-actions"><a class="btn" href="/contact">Get my free audit</a><a class="btn btn-ghost" href="/pricing">See pricing</a></div></div></section>
<section class="section"><div class="wrap"><figure class="wide-photo reveal"><img src="/images/{image}.jpg" alt="{esc(image_alt)}" width="1200" height="800" loading="lazy"></figure></div></section>
<section class="section"><div class="wrap split"><div class="reveal"><p class="eyebrow">Who this is for</p><h2>Built for businesses that live on local calls</h2><p>{esc(who)}</p></div>
<div class="proof-card reveal d1"><h3>What you get every month</h3><p>{esc(reporting)}</p><p><a href="/pricing">Pricing starts on the pricing page &#8594;</a></p><p>{esc(price_note)}</p></div></div></section>
<section class="section alt"><div class="wrap"><p class="eyebrow reveal">The problems</p><h2 class="reveal">What this fixes</h2><div class="grid3">{prob}</div></div></section>
<section class="section"><div class="wrap split"><div class="reveal"><p class="eyebrow">Exactly what is included</p><h2>No padded bundles, no mystery work</h2><p>Every item below is real work we do and report on. If your audit shows you do not need part of it, we say so and start smaller.</p></div>
<ul class="ticks card-list reveal d1">{inc}</ul></div></section>
<section class="section alt"><div class="wrap"><p class="eyebrow reveal">Process</p><h2 class="reveal">How it runs, step by step</h2><div class="steps">{steps}</div></div></section>
{faq_html(faqs)}
<section class="section alt"><div class="wrap"><p class="eyebrow reveal">Related services</p><h2 class="reveal">Often combined with</h2><div class="grid3">{rel}</div></div></section>
{cta()}
"""

LOCAL_SEO_FAQS=[
("How long does local SEO take to work?","Profile and website fixes can move things in weeks. Competitive service and location rankings usually need a few months of steady work. We report positions monthly so you can see movement, not just hear about it."),
("Do I need a page for every town I cover?","Only for towns you genuinely serve and want work from. Thin pages for places you never visit do not help. We build proper pages for your real service areas, written around what customers there search."),
("What do you need from me?","Access to your website and Google profile, your service list and areas, and approval on pages before they go live. Most clients spend under an hour a month on it."),
("Will local SEO work if my website is old?","It can, but a slow or confusing site wastes the visibility you earn. The free audit tells you honestly whether fixes are enough or a rebuild makes more sense."),
("Do you guarantee page one?","No. Google decides rankings and anyone guaranteeing them is guessing with your money. We guarantee the work, the reporting and straight answers.")]
local_seo_body=service_body(
"Local SEO","Local SEO that puts you in front of nearby customers ready to call",
"When someone nearby searches for what you do, three businesses on the map and a handful of websites split almost all the calls. Local SEO is the work that gets you into that shortlist, for the services and towns that actually make you money.",
"Single-location and multi-location businesses that depend on nearby customers: dentists, clinics, law firms, plumbers, HVAC companies, real estate offices, med spas and trades. If your customers search with a town name or tap the map results, this is for you. It also fits businesses whose referrals have slowed because even referred customers now check Google first.",
[("Invisible for your main services","You rank for your business name but not for the searches that bring new customers, like your service plus your town."),
("Competitors with weaker work, better visibility","Businesses you would beat on quality are above you because their pages, categories and reviews are set up properly."),
("Pages that do not match searches","One generic services page cannot match ten different searches. Customers and Google both need a clear page per service."),
("A site Google struggles to read","Slow pages, broken links, indexing problems and thin content quietly hold the whole site back.")],
["Keyword and competitor research for your services and towns",
"Service pages written around buying-intent searches",
"Location pages for the towns you genuinely serve",
"Technical fixes: speed, structure, internal linking, indexing",
"Title, heading and content optimisation on existing pages",
"Google Business Profile alignment with your website",
"Review generation process that stays within Google rules",
"Content that answers the questions customers ask before calling",
"Competitor tracking for the businesses above you",
"Monthly report: positions, calls, enquiries and work done"],
[("Free audit","We check your site, profile and competitors, and show you the gap in plain English."),
("Fix the foundations","Technical problems, profile basics and your core service pages come first."),
("Build out pages","New service and location pages go live in priority order, approved by you."),
("Report and refine","Monthly numbers, what changed, and what we do next. No graph-filled PDFs.")],
"A short monthly report: where you rank for each main service and town, calls and enquiries tracked, reviews gained, pages published and fixes completed. Written so you can read it with a coffee.",
"Local SEO sits inside Local Launch from $399/month and Local Growth from $799/month. Multi-location and competitive markets are quoted individually, typically from $1,299/month. Exact quote after the free audit, agreed in writing before work starts.",
LOCAL_SEO_FAQS,
[("Google Business Profile","The map listing that brings most local calls, set up and managed properly.","/services/google-business-profile"),
("Website Design","A fast, clear website so the visibility you earn turns into enquiries.","/services/website-design"),
("Free Audit","See exactly where you stand before spending anything.","/services/free-audit")],
image="local-seo",image_alt="Open sign in the window of a local shop")

GBP_FAQS=[
("I already have a Google profile. Why optimise it?","Most profiles are set up once and never touched: wrong primary category, missing services, old photos, no posts. Those details decide who shows in the map pack, so small fixes often move calls quickly."),
("Can you get me more reviews?","We set up a simple, honest process for asking happy customers at the right moment, with a direct review link. We do not buy reviews or break Google rules; fake reviews get profiles suspended."),
("What if a competitor has fake reviews or a fake listing?","We show you how to report spam listings and policy violations to Google with evidence. Google decides the outcome, but properly reported spam does get removed."),
("Do I keep control of my profile?","Yes. The profile stays in your Google account and you remain the owner. We work as a manager and hand everything back if you leave."),
("How is this different from local SEO?","Your profile controls the map results; your website controls the normal search results and what happens after the click. They work best together, and many clients start with the profile because it is the fastest win.")]
gbp_body=service_body(
"Google Business Profile","Google Business Profile optimisation that wins the map pack",
"For most local businesses the map results are where the calls start. Your Google Business Profile decides whether you appear there, what customers see, and whether they tap call or scroll to a competitor.",
"Any business customers find on Google Maps: clinics, dentists, trades, restaurants, law firms, salons and local services. Especially businesses with a good reputation offline but a thin, outdated or incomplete profile online, and businesses losing calls to competitors with more reviews and better photos.",
[("Wrong or missing categories","Your primary category is one of the strongest map ranking signals. Many businesses pick a vague one and never add their real services."),
("Few reviews, or old ones","Customers compare review counts and ratings at a glance. A steady flow of recent reviews beats a burst from two years ago."),
("Empty profile, no trust","No photos, no services, no posts and unanswered questions make a real business look closed or careless."),
("Duplicate and spam listings","Old addresses, duplicates and competitor spam split your visibility and confuse customers.")],
["Primary and secondary category selection done properly",
"Services and service areas filled in completely",
"Business description written for customers, not keyword stuffing",
"Real photo plan: exterior, interior, team and work",
"Opening hours, attributes and contact details verified",
"Review request process with direct link and message templates",
"Review reply guidance so every review gets answered",
"Posts for offers, updates and seasonal services",
"Q and A seeded with the questions customers actually ask",
"Duplicate listing and spam reporting guidance",
"Monthly report: profile views, calls, direction requests and reviews"],
[("Profile audit","We compare your profile against the top three in your map pack and list every gap."),
("Fix and complete","Categories, services, photos, hours and description corrected in one pass."),
("Reviews system","Your team gets a simple routine for asking every happy customer."),
("Monthly upkeep","Posts, Q and A, review replies and a monthly numbers report.")],
"A monthly summary of profile views, calls, direction requests, website clicks and new reviews, plus what we changed and what competitors did. Sourced from your own Google profile insights.",
"Profile optimisation is included in Local Launch from $399/month, and it is also the first fix in most Local Growth plans from $799/month. Exact quote after the free audit.",
GBP_FAQS,
[("Local SEO","Service and location pages that match what nearby customers search.","/services/local-seo"),
("Website Design","Send profile visitors to a website that turns them into enquiries.","/services/website-design"),
("Free Audit","See how your profile compares with the top three today.","/services/free-audit")],
image="google-business-profile",image_alt="Inside a local retail shop with products on display")

WEB_FAQS=[
("How much does a website cost?","Website projects start from $1,499 one-off, depending on pages and features. The exact price is agreed in writing after the free audit, with milestones, so there are no surprise invoices."),
("How long does a website take?","A typical local business site takes a few weeks once content and photos are ready. We agree a timeline before starting and show you progress as pages are built."),
("Do I own my website and domain?","Yes. Your domain, your website, your content. If you ever leave, everything stays with you. We do not hold sites hostage."),
("Can you redesign my existing site instead?","Yes. If the foundations are sound we improve what exists; if the site is slow, dated or hard to update, a rebuild is usually cheaper than endless patching. The audit tells you which."),
("Will the site be ready for SEO?","Yes. Service and location page structure, titles, headings, internal links, speed and mobile layout are built in from day one, not bolted on later.")]
web_body=service_body(
"Website Design","Websites built to turn visitors into calls and enquiries",
"A pretty website that loads slowly and hides the phone number is an expensive brochure. We build fast, clear websites where a visitor understands what you do, where you work, roughly what it costs, and how to contact you, within seconds.",
"Local businesses with no website, an outdated website, or a site that gets visits but no enquiries. Also businesses launching a new brand or service line who need pages built around searches from the start, not redesigned a year later.",
[("Slow on a phone","Most local searches happen on mobile. If your site takes ages to load, visitors leave before they see your number."),
("Unclear offer","Visitors cannot tell what you do, which areas you cover or what anything costs, so they go back to Google."),
("Hard to contact","The call button is buried, the form asks twenty questions, or there is no form at all."),
("Invisible structure","One page trying to rank for everything ranks for nothing. Services and towns need their own proper pages.")],
["Mobile-first design that loads fast on real phones",
"Homepage that states service, area and next step clearly",
"Service pages written to convert, one per main service",
"Location pages for the towns you serve",
"Click-to-call buttons and short enquiry forms",
"Pricing guidance pages where it helps customers decide",
"FAQ sections answering real pre-call questions",
"SEO foundations: titles, headings, internal links, sitemap",
"Google Business Profile alignment and map embeds",
"Contact forms wired straight to your inbox",
"Launch checks: speed, mobile, forms, links and indexing",
"Training so you can update basics yourself"],
[("Free audit and plan","We look at your current site and competitors, then agree pages and price in writing."),
("Design and copy","Structure and wording first, approved by you before build."),
("Build and review","Pages built and shared for your feedback as they are ready."),
("Launch and measure","Checks, indexing, analytics and a handover walkthrough.")],
"After launch you get a simple summary of enquiries and calls from the site, and if you are on a monthly plan it folds into your monthly report. You always see the same numbers we see.",
"Website projects start from $1,499 one-off. Monthly SEO plans from $399/month can be added after launch if you want ongoing growth. Exact quote after the free audit.",
WEB_FAQS,
[("Local SEO","Grow visibility for the new site, service by service and town by town.","/services/local-seo"),
("Google Business Profile","Match your map listing to the new website so both pull together.","/services/google-business-profile"),
("Free Audit","Find out whether you need a rebuild or just fixes.","/services/free-audit")],
image="website-design",image_alt="Website design workspace with code and layout on screen")

AUDIT_FAQS=[
("Is the audit really free?","Yes. No card, no obligation. We do it because it shows both of us whether we can actually help before anyone commits to anything."),
("What do you need from me?","Your business name, town, main services and website if you have one. The form on the contact page takes two minutes."),
("How long does it take?","We reply within one business day with the findings or a time to walk through them. Complex multi-location audits can take a little longer, and we will tell you."),
("Will you chase me afterwards?","No. You get the fix list and one follow-up at most. Fix it yourself, hire someone else, or hire us. The findings are yours either way."),
("What if I have no website?","Then the audit focuses on your Google profile, your competitors and what a first website should include to start winning calls.")]
audit_body=f"""
<section class="page-hero"><div class="wrap narrow">{crumb("Services","/services","Free Audit")}<p class="eyebrow light">Free Audit</p><h1>The free website and Google visibility audit, explained</h1><p class="lead">Before any pitch, we look at your website, your Google Business Profile and the competitors ranking above you, then send you a prioritised list of what to fix first. Free, no obligation, findings yours to keep.</p><div class="hero-actions"><a class="btn" href="/contact">Claim my free audit</a><a class="btn btn-ghost" href="/pricing">See pricing</a></div></div></section>
<section class="section"><div class="wrap"><figure class="wide-photo reveal"><img src="/images/free-audit.jpg" alt="Laptop showing website analytics and visibility charts" width="1200" height="800" loading="lazy"></figure></div></section>
<section class="section"><div class="wrap"><p class="eyebrow reveal">What we check</p><h2 class="reveal">Exactly what gets checked</h2><div class="grid3">
<article class="pain reveal"><h3>Your Google map position</h3><p>Where you appear for each main service in your town, and who the top three are.</p></article>
<article class="pain reveal"><h3>Your Google Business Profile</h3><p>Categories, services, photos, reviews, posts and completeness against competitors.</p></article>
<article class="pain reveal"><h3>Your website on a phone</h3><p>Load speed, mobile layout, and how easy it is to call or enquire.</p></article>
<article class="pain reveal"><h3>Service and location pages</h3><p>Whether your pages match the searches customers actually make.</p></article>
<article class="pain reveal"><h3>The competitor gap</h3><p>Reviews, categories, pages and content the businesses above you have that you do not.</p></article>
<article class="pain reveal"><h3>Technical basics</h3><p>Indexing, broken links, titles and the quiet problems that hold sites back.</p></article>
</div></div></section>
<section class="section alt"><div class="wrap split"><div class="reveal"><p class="eyebrow">What you receive</p><h2>A fix list you can actually use</h2><p>Not a 40-page automated PDF. A short, plain-English list in priority order: what is costing you calls now, what to fix first, second and third, and what can wait. Where a fix has a price with us, the price is next to it.</p></div>
<ul class="ticks card-list reveal d1"><li>Your current visibility for your main services</li><li>The competitor gap, shown side by side</li><li>Prioritised fix-first list</li><li>Honest view: fixes, rebuild, or leave it alone</li><li>Exact quote if you want us to do the work</li></ul></div></section>
<section class="section"><div class="wrap"><p class="eyebrow reveal">Process</p><h2 class="reveal">How it works</h2><div class="steps">
<div class="reveal"><span>1</span><h3>You send the form</h3><p>Two minutes on the <a href="/contact">contact page</a>: business, town, main service, website if you have one.</p></div>
<div class="reveal"><span>2</span><h3>We audit</h3><p>Website, profile and competitors checked by a person, not just a tool.</p></div>
<div class="reveal"><span>3</span><h3>You get the findings</h3><p>Within one business day, with the fix list in order of impact.</p></div>
<div class="reveal"><span>4</span><h3>You decide</h3><p>Fix it yourself, ask us to do it, or file it away. Nobody will chase you.</p></div>
</div></div></section>
{faq_html(AUDIT_FAQS)}
{cta("/contact","Claim your free audit","Two minutes on the contact form and we will show you exactly why competitors are getting your calls, and what to fix first.")}
"""

PROJECTS=[
("fandk-estimatings","F&K Estimatings","Construction estimating services - US","https://fandkestimatings.us",
 "F&K Estimatings provides construction estimating and quantity takeoff services to contractors across the United States. Contractors send drawings and get back priced estimates, so the website has one job: turn searches for estimating services into quote requests.",
 "We designed and built the website and look after it ongoing: design, development, SEO structure, content and a CRM for handling enquiries. The site carries hundreds of trade and location pages, each built around a specific search a contractor makes when they need an estimate.",
 ["Trade and location page structure across the US","Pricing and sample estimate pages","Quote request funnel on every service page","Enquiry CRM so no lead gets lost","Ongoing SEO, content and design improvements","Fast, mobile-first pages with clear calls to action"],
 [("Local SEO","/services/local-seo"),("Website Design","/services/website-design")]),
("estimacraft","Estimacraft","Construction estimating brand - US","https://estimacraft.com",
 "Estimacraft is a construction estimating brand serving contractors across the United States, with services by trade and coverage by state and city. It was built from launch, so brand, website and content system all started together.",
 "We built the brand website from scratch and manage its growth: service pages, state pages and Texas city pages, quote forms throughout, pricing pages, and a daily social and content system that keeps the brand visible.",
 ["Brand website designed and built from launch","Service, state and city page structure","Quote forms on every page","Pricing pages that answer cost questions upfront","Daily social and content system","Ongoing SEO and page improvements"],
 [("Website Design","/services/website-design"),("Local SEO","/services/local-seo")]),
("buildmetricusa","BuildMetricUSA","Estimating services - US","https://buildmetricusa.com",
 "BuildMetricUSA is an estimating services website for US contractors, built around service and location searches with a clear quote funnel.",
 "We designed and developed the website and handle ongoing search visibility work: service and location structure, quote forms, and page improvements based on what contractors search for.",
 ["Service and location page structure","Quote request forms throughout","Conversion-focused service pages","Ongoing search visibility work","Mobile-first, fast-loading build"],
 [("Local SEO","/services/local-seo"),("Website Design","/services/website-design")]),
("constructquant","ConstructQuant","Quantity takeoff services","https://constructquant.com",
 "ConstructQuant is a quantity takeoff brand for construction professionals who need accurate material quantities from drawings.",
 "We designed and developed the brand website with service tables, FAQs and a conversion-focused layout, so visitors can compare services and request a quote without friction.",
 ["Brand website design and development","Service tables that make comparison easy","FAQ sections answering pre-quote questions","Conversion-focused layout and calls to action","SEO-ready page structure"],
 [("Website Design","/services/website-design"),("Local SEO","/services/local-seo")]),
("the-quran-education","The Quran Education","Online education - multiple countries","https://thequraneducation.com",
 "The Quran Education provides online Quran classes to students in multiple countries, including the UK and US. Parents search by course and location, compare options, and enrol for a free trial.",
 "We built and manage the website and enrolment funnel: course and location pages, pricing and packages pages, a free trial funnel, and a learning platform for students and teachers.",
 ["Course and location page structure","Enrolment and free trial funnel","Learning management platform for students and teachers","Pricing and packages pages","Ongoing SEO for course and location searches"],
 [("Local SEO","/services/local-seo"),("Website Design","/services/website-design")]),
("kinghall","Kinghall","Interior design and renovation - Singapore","https://kinghalldesign.com",
 "King Hall Design is an interior design and renovation company in Singapore. Homeowners research renovation packages and past projects on Google before booking a consultation, so the website focuses on services, projects, promotions and being found in local search.",
 "We designed and developed the website and support its local visibility: service and project pages, seasonal promotion campaigns, and Singapore search optimisation.",
 ["Interior design and renovation website design and development","Service, project and renovation package pages","Seasonal promotion campaign pages","Singapore local search visibility work","Mobile-first layout with consultation booking"],
 [("Google Business Profile","/services/google-business-profile"),("Local SEO","/services/local-seo")]),
("packworksco","PackWorksCo","Custom packaging","https://packworksco.com",
 "PackWorksCo sells custom packaging to businesses. Buyers compare box types and finishes, then send an enquiry with sizes and quantities, so the website is built around product pages and a direct enquiry route.",
 "We designed and developed the website with product pages and enquiry forms wired straight to the business inbox, so every quote request lands where the team already works.",
 ["Custom packaging product pages","Enquiry forms wired to the business inbox","Clear calls to action on every product","Mobile-first, fast-loading build","SEO-ready structure for packaging searches"],
 [("Website Design","/services/website-design"),("Local SEO","/services/local-seo")]),
("skintastic","Skintastic","Aesthetic clinic - content and SEO","https://skintastic.com.pk",
 "Skintastic is an aesthetic clinic. Patients research treatments on Google before booking, so the clinic needs content that answers treatment questions and shows up for local searches.",
 "We run the clinic content system: a daily blog programme written around the searches local patients actually make, structured to support the clinic service pages and local visibility.",
 ["Daily blog programme around patient searches","Treatment guides written for patients first","Content structured to support service pages","Local search visibility focus","Monthly content planning and reporting"],
 [("Local SEO","/services/local-seo"),("Google Business Profile","/services/google-business-profile")]),
]

def project_body(slug,name,tag,url,about,built,features,services):
    feats="".join(f"<li>{esc(f)}</li>" for f in features)
    serv="".join(f'<article class="service-card reveal"><h3>{esc(t)}</h3><p>See exactly what this service includes, the process and the reporting.</p><a href="{h}">{esc(t)} details &#8594;</a></article>' for t,h in services)
    others="".join(f'<a href="/work/{s}">{esc(n)}</a>' for s,n,_,_,_,_,_,_ in PROJECTS if s!=slug)
    visit=f'<a class="btn btn-ghost" href="{url}" rel="noopener">Visit {esc(url.replace("https://",""))}</a>' if url else ""
    return f"""
<section class="page-hero"><div class="wrap narrow">{crumb("Portfolio","/work",name)}<p class="eyebrow light">{esc(tag)}</p><h1>{esc(name)}</h1><p class="lead">{esc(about)}</p><div class="hero-actions"><a class="btn" href="/contact">Get my free audit</a>{visit}</div></div></section>
<section class="section"><div class="wrap"><figure class="project-shot reveal"><div class="work-browser"><i></i><i></i><i></i><span>{esc(url.replace("https://",""))}</span></div><img src="/images/work-{slug}.jpg" alt="Screenshot of the {esc(name)} website homepage" width="1000" height="750" loading="lazy"><figcaption>The live {esc(name)} homepage at {esc(url.replace("https://",""))}.</figcaption></figure></div></section>
<section class="section"><div class="wrap split"><div class="reveal"><p class="eyebrow">What we built and manage</p><h2>The work, in detail</h2><p>{esc(built)}</p><p>Like every project here, this one is live. Open it, check how it loads on your phone, and see how easy it is to contact the business. That is the standard we build to.</p></div>
<ul class="ticks card-list reveal d1">{feats}</ul></div></section>
<section class="section alt"><div class="wrap"><p class="eyebrow reveal">Services used</p><h2 class="reveal">Want the same for your business?</h2><div class="grid3">{serv}
<article class="service-card reveal"><h3>Free Audit</h3><p>Start where every project starts: a free check of your site, profile and competitors.</p><a href="/services/free-audit">Free audit details &#8594;</a></article></div>
<div class="honest-box reveal"><h3>More live work</h3><p class="more-work">{others}</p><p><a href="/work">View the full portfolio &#8594;</a></p></div>
</div></section>
{cta()}
"""

DETAIL_PAGES=[
("services/local-seo/index.html","Local SEO Services for Local Businesses | RankQuantic","Local SEO that puts your business in front of nearby customers: service and location pages, technical fixes, reviews and monthly reporting. Free audit first.","/services/local-seo",local_seo_body,LOCAL_SEO_FAQS),
("services/google-business-profile/index.html","Google Business Profile Optimisation | RankQuantic","Win the Google map pack: categories, services, photos, reviews and monthly profile reporting, done properly and within Google rules. Free audit first.","/services/google-business-profile",gbp_body,GBP_FAQS),
("services/website-design/index.html","Website Design for Local Businesses | RankQuantic","Fast, mobile-first websites built to turn visitors into calls: service pages, quote forms, click-to-call and SEO foundations from day one. From $1,499.","/services/website-design",web_body,WEB_FAQS),
("services/free-audit/index.html","Free Website and Google Visibility Audit | RankQuantic","A free audit of your website, Google profile and competitors, with a prioritised fix list in plain English. No obligation, findings yours to keep.","/services/free-audit",audit_body,AUDIT_FAQS),
]
for slug,name,tag,url,about,built,features,services in PROJECTS:
    DETAIL_PAGES.append((f"work/{slug}/index.html",f"{name} - Portfolio | RankQuantic",
      f"{name}: {tag}. What the business does, what RankQuantic built and manages, and the live website to judge for yourself."[:155],
      f"/work/{slug}",project_body(slug,name,tag,url,about,built,features,services),None))

PAGES=[
("index.html","Local SEO and Websites That Get Calls | RankQuantic","RankQuantic helps local businesses win Google Maps and search with local SEO, Google profile optimisation and websites built to convert. Free audit.","/",home_body,HOME_FAQS),
("services.html","Local SEO, Web Design and GBP Services | RankQuantic","Local SEO, Google Business Profile optimisation and conversion-focused websites for local businesses in the US, UK and Australia. Start with a free audit.","/services",services_body,SERVICES_FAQS),
("pricing.html","Local SEO and Website Pricing | RankQuantic","Transparent starting prices: local SEO from $399/month, websites from $1,499. Exact quote after your free website and Google visibility audit.","/pricing",pricing_body,PRICING_FAQS),
("work.html","Portfolio: Live Websites We Built | RankQuantic","See live websites built and managed by RankQuantic across construction, education and local services. No invented case studies, just real work.","/work",work_body,None),
("about.html","About RankQuantic: Honest Local SEO Agency","RankQuantic is a small local SEO and web design agency. Free audit first, pricing in writing, no ranking guarantees and no invented numbers.","/about",about_body,None),
("contact.html","Free Website and Google Audit | RankQuantic","Request a free website and Google visibility audit. We check your site, Google profile and competitors, then send a plain-English fix list.","/contact",contact_body,None),
]+DETAIL_PAGES
for fname,title,meta,path,body,faqs in PAGES:
    dest=os.path.join(OUT,fname); os.makedirs(os.path.dirname(dest),exist_ok=True)
    with open(dest,"w") as fh: fh.write(layout(title,meta,path,body,faqs))
for asset in ("styles.css","main.js"):
    shutil.copyfile(os.path.join(ROOT,asset),os.path.join(OUT,asset))
img_src=os.path.join(ROOT,"images"); img_dst=os.path.join(OUT,"images")
os.makedirs(img_dst,exist_ok=True)
for fn in sorted(os.listdir(img_src)):
    if fn.lower().endswith((".jpg",".jpeg",".png",".webp",".svg")):
        shutil.copyfile(os.path.join(img_src,fn),os.path.join(img_dst,fn))
urls="\n".join(f"  <url><loc>{BASE}{p}</loc></url>" for _,_,_,p,_,_ in PAGES)
open(os.path.join(OUT,"sitemap.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT,f"{INDEXNOW_KEY}.txt"),"w").write(INDEXNOW_KEY)
open(os.path.join(OUT,"favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#081631"/><text x="32" y="42" font-family="Arial" font-size="26" font-weight="800" fill="#ff8a3d" text-anchor="middle">RQ</text></svg>')
print(f"Built {len(PAGES)} pages into dist/")
for fname,title,meta,path,_,_ in PAGES: print(fname,"title",len(title),"meta",len(meta))
