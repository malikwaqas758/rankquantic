#!/usr/bin/env python3
"""RankQuantic static site generator v2. Plain HTML/CSS/JS, no dependencies.
Design: modern agency pattern research (WebFX / NP Digital style mega menu,
hero-led layout, bento cards, marquee, stats, accordion FAQ, mega footer).
Google Stitch needs a Google sign-in, so it could not be run from here;
patterns were adopted from agency research instead. See README.md.
"""
import json, os, html, shutil
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,"dist")
os.makedirs(OUT,exist_ok=True)
BASE="https://rankquantic.com"
def esc(s): return html.escape(s,quote=True)

MEGA_SERVICES="""
<div class="mega" role="menu" aria-label="Services menu"><div class="mega-grid">
<div><h4>Grow on Google</h4>
<a class="mega-link" href="/services.html#local-seo"><span class="mega-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/></svg></span><span><strong>Local SEO</strong><span>Service and location pages that match what nearby customers search.</span></span></a>
<a class="mega-link" href="/services.html#gbp"><span class="mega-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/></svg></span><span><strong>Google Business Profile</strong><span>Win the map pack, where most local calls come from.</span></span></a>
<a class="mega-link" href="/services.html#web-design"><span class="mega-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5" width="16" height="11" rx="2"/><path d="M2 20h20"/></svg></span><span><strong>Website Design</strong><span>Fast, mobile-first websites built to turn visitors into enquiries.</span></span></a>
</div>
<div><h4>Start here</h4><div class="mega-list">
<a href="/contact.html#audit">Free visibility audit<small>Website, Google profile and competitor check</small></a>
<a href="/pricing.html">Pricing<small>Clear starting prices, exact quote after audit</small></a>
<a href="/work.html">Portfolio<small>Live websites we designed and built</small></a>
<a href="/about.html">Why RankQuantic<small>Honest work, reported clearly</small></a>
</div></div>
<div class="mega-feature"><h4>Not sure where you stand?</h4>
<p>Get the free audit first. We show exactly why competitors are getting your calls, and what to fix first.</p>
<a href="/contact.html#audit">Claim my free audit &#8594;</a></div>
</div></div>"""

MEGA_PORTFOLIO="""
<div class="mega" role="menu" aria-label="Portfolio menu"><div class="mega-grid">
<div><h4>Construction and estimating</h4><div class="mega-list">
<a href="/work.html#estimating">F&amp;K Estimatings<small>Design, SEO structure, quote funnel, CRM</small></a>
<a href="/work.html#estimating">Estimacraft<small>Brand site, state and city pages, content system</small></a>
<a href="/work.html#estimating">BuildMetricUSA and ConstructQuant<small>Service websites with quote funnels</small></a>
</div></div>
<div><h4>Education and local</h4><div class="mega-list">
<a href="/work.html#education">The Quran Education<small>Course pages, enrolment funnel, LMS</small></a>
<a href="/work.html#local">Kinghall<small>Local retail site, Singapore</small></a>
<a href="/work.html#local">PackWorksCo and Skintastic<small>Packaging enquiries and clinic content</small></a>
</div></div>
<div class="mega-feature"><h4>Judge the work yourself</h4>
<p>Every project is live right now. No stock screenshots, no invented case studies.</p>
<a href="/work.html">View full portfolio &#8594;</a></div>
</div></div>"""

DRAWER="""
<div class="drawer-overlay"></div>
<aside class="drawer" aria-label="Mobile menu">
<div class="drawer-head"><a class="logo" href="/"><span class="logo-mark">RQ</span><span class="logo-text">Rank<em>Quantic</em></span></a>
<button class="drawer-close" aria-label="Close menu">&#10005;</button></div>
<nav class="drawer-nav">
<button class="drawer-toggle" aria-expanded="false" aria-controls="sub-services">Services <span class="chev">&#9662;</span></button>
<div class="drawer-sub" id="sub-services">
<a href="/services.html#local-seo">Local SEO<small>Show up when nearby customers search</small></a>
<a href="/services.html#gbp">Google Business Profile<small>Win the map pack</small></a>
<a href="/services.html#web-design">Website Design<small>Websites that turn visitors into enquiries</small></a>
<a href="/contact.html#audit">Free visibility audit<small>Start here, no obligation</small></a>
</div>
<a href="/pricing.html">Pricing</a>
<button class="drawer-toggle" aria-expanded="false" aria-controls="sub-portfolio">Portfolio <span class="chev">&#9662;</span></button>
<div class="drawer-sub" id="sub-portfolio">
<a href="/work.html">All work<small>Live websites we built and manage</small></a>
<a href="/work.html#estimating">Construction and estimating</a>
<a href="/work.html#education">Education</a>
<a href="/work.html#local">Local businesses</a>
</div>
<a href="/about.html">About</a>
<a href="/contact.html">Contact</a>
</nav>
<div class="drawer-foot"><a class="btn" href="/contact.html#audit">Get my free audit</a>
<p>or email <a href="mailto:hello@rankquantic.com">hello@rankquantic.com</a></p></div>
</aside>"""

def layout(title,meta,path,body,faqs=None):
    assert len(title)<=60,(title,len(title)); assert len(meta)<=160,(meta,len(meta))
    schemas=[{"@context":"https://schema.org","@type":"ProfessionalService","name":"RankQuantic","url":BASE,"email":"hello@rankquantic.com","description":"Local SEO, Google Business Profile and website design for local businesses in the US, UK and Australia.","areaServed":["US","GB","AU"],"serviceType":["Local SEO","Website Design","Google Business Profile Optimization"]}]
    if faqs: schemas.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(meta)}">
<link rel="canonical" href="{BASE}{path}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(meta)}"><meta property="og:type" content="website"><meta property="og:url" content="{BASE}{path}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700;800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps(schemas)}</script></head>
<body>
<div class="topbar">Free website and Google visibility audit for local businesses - <a href="/contact.html#audit">claim yours</a></div>
<header class="site-header"><div class="wrap nav-wrap">
<a class="logo" href="/" aria-label="RankQuantic home"><span class="logo-mark">RQ</span><span class="logo-text">Rank<em>Quantic</em></span></a>
<nav class="main-nav" aria-label="Main">
<div class="nav-item has-mega" data-mega="services"><button class="nav-link" aria-expanded="false" aria-haspopup="true">Services <span class="chev">&#9662;</span></button>{MEGA_SERVICES}</div>
<div class="nav-item"><a class="nav-link" href="/pricing.html">Pricing</a></div>
<div class="nav-item has-mega" data-mega="portfolio"><button class="nav-link" aria-expanded="false" aria-haspopup="true">Portfolio <span class="chev">&#9662;</span></button>{MEGA_PORTFOLIO}</div>
<div class="nav-item"><a class="nav-link" href="/about.html">About</a></div>
<div class="nav-item"><a class="nav-link" href="/contact.html">Contact</a></div>
<a class="btn btn-small header-cta" href="/contact.html#audit">Free Audit</a>
</nav>
<button class="menu-btn" aria-label="Open menu" aria-expanded="false"><span></span></button>
</div></header>
{DRAWER}
<main>{body}</main>
<footer><div class="wrap footer-grid">
<div><a class="logo light" href="/"><span class="logo-mark">RQ</span><span class="logo-text">Rank<em>Quantic</em></span></a>
<p>Local SEO and websites that turn Google searches into phone calls. Serving local businesses across the US, UK and Australia.</p>
<p><a href="mailto:hello@rankquantic.com" style="display:inline;padding:0">hello@rankquantic.com</a></p></div>
<div><h3>Services</h3><a href="/services.html#local-seo">Local SEO</a><a href="/services.html#gbp">Google Business Profile</a><a href="/services.html#web-design">Website Design</a><a href="/contact.html#audit">Free visibility audit</a><a href="/pricing.html">Pricing</a></div>
<div><h3>Portfolio</h3><a href="/work.html">All live work</a><a href="/work.html#estimating">Construction and estimating</a><a href="/work.html#education">Education</a><a href="/work.html#local">Local businesses</a></div>
<div><h3>Company</h3><a href="/about.html">About</a><a href="/contact.html">Contact</a><a href="/contact.html#audit">Get my free audit</a><a href="/pricing.html">Pricing</a></div>
</div><div class="wrap footer-bottom"><span>&copy; 2026 RankQuantic. All rights reserved.</span><span>No ranking guarantees. Honest work, reported clearly.</span></div></footer>
<a class="sticky-cta" href="/contact.html#audit">Get my free audit</a>
<script src="/main.js" defer></script></body></html>"""

def faq_html(faqs):
    items="".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faqs)
    return f'<section class="section"><div class="wrap narrow"><p class="eyebrow reveal">Questions</p><h2 class="reveal">Before you ask, here are the honest answers</h2><div class="faq reveal">{items}</div></div></section>'

def cta(title="Find out exactly why competitors are getting your calls",text="Get a free website and Google visibility audit. We check your site, your Google profile and the competitors above you, then send a plain-English list of what to fix first. No obligation, no pressure call."):
    return f'<section class="cta-band"><div class="wrap cta-inner"><div class="reveal"><h2>{title}</h2><p>{text}</p></div><a class="btn btn-light reveal" href="/contact.html#audit">Claim my free audit</a></div></section>'

def work_card(tag,name,desc,url=None,visual="",vclass=""):
    browser=f'<div class="work-browser"><i></i><i></i><i></i><span>{esc(url.replace("https://","")) if url else "live website"}</span></div>'
    vis=f'<div class="work-visual {vclass}">{esc(visual or name)}</div>'
    link=f'<a href="{url}" rel="noopener">Visit {esc(url.replace("https://",""))} &#8594;</a>' if url else ""
    return f'<article class="work-card reveal">{browser}{vis}<div class="work-body"><p class="tag">{esc(tag)}</p><h3>{esc(name)}</h3><p>{esc(desc)}</p>{link}</div></article>'

HOME_FAQS=[
("How much does local SEO cost?","Most local businesses start between $499 and $1,499 per month depending on competition and how much needs fixing. Your audit comes first, so you see exactly what you are paying for before you commit."),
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
<p class="lead">When someone nearby searches for what you do, Google shows three businesses first. If you are not one of them, that customer never knows you exist. We fix your website and your Google presence so the phone rings for you instead.</p>
<div class="hero-actions"><a class="btn" href="/contact.html#audit">Get my free audit</a><a class="btn btn-ghost" href="/work.html">See our work</a></div>
<ul class="hero-points"><li>Free audit, no obligation</li><li>Pricing agreed before work</li><li>Plain-English monthly reporting</li></ul>
</div>
<div class="glass-card reveal in">
<p class="card-title">Where you need to be: the Google map pack</p>
<p>Most local calls go to the first three businesses Google shows. Your free audit checks where you stand today.</p>
<div class="serp-mock" aria-hidden="true">
<div class="serp-search">&#128269; dentist near me</div>
<div class="serp-row"><span class="pos">1</span> Competitor A <span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span></div>
<div class="serp-row"><span class="pos">2</span> Competitor B <span class="stars">&#9733;&#9733;&#9733;&#9733;&#9734;</span></div>
<div class="serp-row you"><span class="pos">3</span> Your business, after the fix <span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span></div>
<p class="serp-note">Illustration of the map pack, not a ranking promise.</p>
</div>
<ul class="check-list">
<li><div><strong>Google Maps position</strong><span>Where you show for your money services</span></div></li>
<li><div><strong>Website speed and mobile</strong><span>Why visitors leave before calling</span></div></li>
<li><div><strong>Competitor gap</strong><span>What the businesses above you do right</span></div></li>
<li><div><strong>Fix-first list</strong><span>The changes that matter, in priority order</span></div></li>
</ul>
<a href="/contact.html#audit">Start with the free audit &#8594;</a>
</div>
</div></section>

<div class="marquee-band"><p class="marquee-label">Live websites we designed, built and manage</p>
<div class="marquee" aria-label="Portfolio sites">{marquee_items}{marquee_items}</div></div>

<section class="section"><div class="wrap">
<div class="stats">
<div class="stat reveal"><b><span data-count="9">0</span></b><span>live portfolio websites</span></div>
<div class="stat reveal d1"><b><span data-count="3">0</span></b><span>countries served: US, UK, AU</span></div>
<div class="stat reveal d2"><b><span data-count="3">0</span></b><span>core services, done properly</span></div>
<div class="stat reveal d3"><b><span data-count="1">0</span><em> free</em></b><span>audit before any pitch</span></div>
</div>
</div></section>

<section class="section alt"><div class="wrap">
<p class="eyebrow reveal">Sound familiar?</p><h2 class="reveal">Good business. Invisible on Google.</h2>
<div class="grid3">
<article class="pain reveal"><div class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></div><h3>Referrals dried up</h3><p>Word of mouth used to fill the diary. Now customers Google first, and the businesses they find get the job.</p></article>
<article class="pain reveal d1"><div class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18.5h2"/></svg></div><h3>Your website does not convert</h3><p>It looks dated, loads slowly on phones, and visitors leave without calling. Traffic without calls is money wasted.</p></article>
<article class="pain reveal d2"><div class="ico"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/></svg></div><h3>You paid for SEO before</h3><p>Monthly reports full of graphs, no extra calls, no clear answers. You deserve to know exactly what was done and why.</p></article>
</div></div></section>

<section class="section"><div class="wrap">
<p class="eyebrow reveal">What we do</p><h2 class="reveal">Three things, done properly</h2>
<p class="section-lead reveal">No bloated packages. The free audit shows which of these matters most for your business, and we start there.</p>
<div class="grid3">
<article class="service-card reveal"><span class="num">01</span><h3>Local SEO</h3><p>Service and location pages built around what customers actually search, technical fixes, and content that answers buying questions.</p><a href="/services.html#local-seo">Local SEO details &#8594;</a></article>
<article class="service-card reveal d1"><span class="num">02</span><h3>Google Business Profile</h3><p>Categories, services, photos, posts and review strategy, so you compete for the map pack where most calls come from.</p><a href="/services.html#gbp">Profile optimisation &#8594;</a></article>
<article class="service-card reveal d2"><span class="num">03</span><h3>Websites that convert</h3><p>Fast, mobile-first websites with clear services, proof and one-tap calling. Built to turn searches into enquiries, not just look pretty.</p><a href="/services.html#web-design">Website design &#8594;</a></article>
</div></div></section>

<section class="section alt"><div class="wrap">
<p class="eyebrow reveal">How it works</p><h2 class="reveal">Audit. Fix. Rank. Report.</h2>
<div class="steps">
<div class="reveal"><span>1</span><h3>Free audit</h3><p>We find what is holding you back and what competitors do better.</p></div>
<div class="reveal d1"><span>2</span><h3>Fix the foundations</h3><p>Website, Google profile and tracking set up correctly first.</p></div>
<div class="reveal d2"><span>3</span><h3>Build visibility</h3><p>Pages, content and local signals that move you up the map and search results.</p></div>
<div class="reveal d3"><span>4</span><h3>Report honestly</h3><p>Monthly numbers you can understand: visibility, calls and enquiries.</p></div>
</div></div></section>

<section class="section"><div class="wrap">
<p class="eyebrow reveal">Portfolio</p><h2 class="reveal">Live websites we designed, built and grow</h2>
<p class="section-lead reveal">Real businesses, real websites, live right now. Click through and judge the work yourself - no stock screenshots, no invented case studies.</p>
<div class="grid2" style="margin-top:44px">
{work_card("Construction services - US","F&K Estimatings","Design, development, SEO structure and a quote funnel across hundreds of trade and location pages, with a CRM for enquiries.","https://fandkestimatings.us","F&K Estimatings")}
{work_card("Construction services - US","Estimacraft","Brand website with service, state and city pages, quote forms on every page and a daily content system.","https://estimacraft.com","Estimacraft","v2")}
{work_card("Online education","The Quran Education","Course and location pages, enrolment funnel and learning platform for students in multiple countries.","https://thequraneducation.com","The Quran Education","v3")}
{work_card("Local retail - Singapore","Kinghall","Local business website with product and promotion pages, built for neighbourhood search visibility.","https://kinghall.com","Kinghall","v4")}
</div>
<p style="margin-top:34px" class="reveal"><a class="btn btn-outline" href="/work.html">View full portfolio</a></p>
</div></section>

<section class="section alt"><div class="wrap split">
<div class="reveal"><p class="eyebrow">Why RankQuantic</p><h2>You talk to the person doing the work</h2>
<p>No account-manager telephone game. The person who audits your site is the person who fixes it, and you can ask direct questions and get direct answers.</p>
<ul class="ticks"><li>Plain-English reporting, every month</li><li>No long lock-in contracts to start</li><li>No invented numbers, ever</li><li>Pricing agreed before work begins</li></ul></div>
<div class="proof-card reveal d1"><h3>Websites we build and manage</h3>
<p>Real, live websites across construction, education and local services:</p>
<ul><li><a href="https://fandkestimatings.us" rel="noopener">fandkestimatings.us <span>&#8599;</span></a></li>
<li><a href="https://estimacraft.com" rel="noopener">estimacraft.com <span>&#8599;</span></a></li>
<li><a href="https://thequraneducation.com" rel="noopener">thequraneducation.com <span>&#8599;</span></a></li>
<li><a href="https://kinghall.com" rel="noopener">kinghall.com <span>&#8599;</span></a></li></ul>
<a href="/work.html">See the full portfolio &#8594;</a></div>
</div></section>
{faq_html(HOME_FAQS)}
{cta()}
"""

SERVICES_FAQS=[("Can I start with just one service?","Yes. Many clients start with the Google Business Profile or a website fix, see the reporting quality, then expand. The audit shows the highest-impact starting point."),
("Do you write the content?","Yes. Service pages, location pages and FAQs are written for your customers first and search engines second, and you approve them before anything goes live."),
("Will I own my website?","Yes. Your domain, your website, your Google profile. If you ever leave, everything stays with you.")]
services_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Services</p><h1>Everything a local business needs to get found and get called</h1><p class="lead">Start where the audit says it matters most. No bloated packages, no services you do not need.</p><a class="btn" href="/contact.html#audit">Get my free audit</a></div></section>
<section class="section" id="local-seo"><div class="wrap split"><div class="reveal"><p class="eyebrow">Local SEO</p><h2>Show up when nearby customers search</h2><p>Most local searches end in a call to one of the first businesses shown. We build the pages and signals that put you in that group for your highest-value services.</p></div>
<ul class="ticks card-list reveal d1"><li>Keyword and competitor research for your area</li><li>Service and location pages that match buying intent</li><li>Technical fixes: speed, structure, indexing</li><li>Internal linking and content that answers real questions</li><li>Monthly visibility and enquiry reporting</li></ul></div></section>
<section class="section alt" id="gbp"><div class="wrap split"><div class="reveal"><p class="eyebrow">Google Business Profile</p><h2>Win the map pack, where the calls are</h2><p>For most local businesses the map results produce more calls than the website. We set your profile up to compete properly.</p></div>
<ul class="ticks card-list reveal d1"><li>Correct categories, services and service areas</li><li>Photos, posts and Q&amp;A that build trust</li><li>Review generation process that stays within Google rules</li><li>Spam and duplicate listing cleanup guidance</li></ul></div></section>
<section class="section" id="web-design"><div class="wrap split"><div class="reveal"><p class="eyebrow">Website design and development</p><h2>A website that turns visitors into enquiries</h2><p>Fast on phones, clear about what you do, and built so calling you is the easiest next step. Every page has a job.</p></div>
<ul class="ticks card-list reveal d1"><li>Mobile-first, fast-loading design</li><li>Service pages written to convert</li><li>Click-to-call, quote forms and booking links</li><li>SEO foundations built in from day one</li><li>You own the domain and the site</li></ul></div></section>
{faq_html(SERVICES_FAQS)}{cta()}
"""

PRICING_FAQS=[("Are these fixed prices?","They are starting points. Your exact quote depends on competition, locations and how much fixing is needed, and it is agreed in writing before work starts. No surprise invoices."),
("Is there a contract?","We recommend an initial 3-month term for SEO because results take time, then rolling monthly. Website projects are fixed-scope with milestones."),
("What if I only need a website?","That is fine. Website-only projects start from $1,499 depending on pages and features. The audit still comes free so the site is built on the right foundations.")]
pricing_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Pricing</p><h1>Clear starting prices. Exact quote after your free audit.</h1><p class="lead">You should know the ballpark before we ever talk. Final pricing depends on your market, and it is agreed before work begins.</p></div></section>
<section class="section"><div class="wrap">
<div style="text-align:center" class="reveal"><div class="price-toggle" role="group" aria-label="Pricing type">
<button class="active" data-mode="all" aria-pressed="true">All</button>
<button data-mode="monthly" aria-pressed="false">Monthly SEO</button>
<button data-mode="oneoff" aria-pressed="false">One-off website</button>
</div></div>
<div class="price-grid">
<article class="price-card reveal" data-type="monthly"><h3>Local Launch</h3><p class="price">from $499<span>/month</span></p><p>For single-location businesses getting their foundations right.</p><ul class="ticks"><li>Google Business Profile optimisation</li><li>Website technical fixes</li><li>Core service page improvements</li><li>Monthly report</li></ul><a class="btn btn-outline" href="/contact.html#audit">Start with free audit</a></article>
<article class="price-card featured reveal d1" data-type="monthly"><p class="badge">Most popular</p><h3>Local Growth</h3><p class="price">from $999<span>/month</span></p><p>For businesses ready to compete for the map pack and page one.</p><ul class="ticks"><li>Everything in Local Launch</li><li>Service and location page build-out</li><li>Review and content system</li><li>Competitor tracking</li><li>Monthly strategy call</li></ul><a class="btn" href="/contact.html#audit">Start with free audit</a></article>
<article class="price-card reveal d2" data-type="oneoff"><h3>Website Project</h3><p class="price">from $1,499<span> one-off</span></p><p>A fast, mobile-first website built to convert, SEO-ready from day one.</p><ul class="ticks"><li>Design, copy structure and build</li><li>Quote and contact forms</li><li>Google profile alignment</li><li>Launch checks and training</li></ul><a class="btn btn-outline" href="/contact.html">Request a quote</a></article>
</div>
<p class="note reveal">Multi-location and competitive markets are quoted individually, typically from $1,499/month. Prices in USD; UK and AU clients quoted in local currency on request.</p>
</div></section>
{faq_html(PRICING_FAQS)}{cta("Not sure which package fits? The audit will tell you","The free audit shows what is broken, what competitors are doing, and the smallest sensible starting point. Then you decide with real information.")}
"""

work_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Portfolio</p><h1>Real websites, designed, built and grown by us</h1><p class="lead">No stock screenshots and no invented case studies. These are live websites we built or manage across construction, education, retail and local services. Click through and judge the work yourself.</p><a class="btn" href="/contact.html#audit">Get my free audit</a></div></section>
<section class="section" id="estimating"><div class="wrap">
<p class="eyebrow reveal">Construction and estimating brands</p><h2 class="reveal">Websites built to win quote requests</h2>
<div class="grid2" style="margin-top:44px">
{work_card("Design - Development - SEO - CRM","F&K Estimatings","A large US estimating services website: trade and location page structure, pricing and samples pages, quote funnel on every service, and a CRM to handle enquiries. Ongoing SEO, content and design work.","https://fandkestimatings.us","F&K Estimatings")}
{work_card("Design - Development - SEO - Content","Estimacraft","A construction estimating brand built from launch: service, state and Texas city pages, quote forms throughout, pricing pages and a daily social and content system.","https://estimacraft.com","Estimacraft","v2")}
{work_card("Design - Development - SEO","BuildMetricUSA","Estimating services website with service and location structure, quote forms and ongoing search visibility work.",None,"BuildMetricUSA","v3")}
{work_card("Design - Development - SEO","ConstructQuant","Quantity takeoff brand website with service tables, FAQs and a conversion-focused layout.",None,"ConstructQuant","v4")}
</div></div></section>
<section class="section alt" id="education"><div class="wrap">
<p class="eyebrow reveal">Education</p><h2 class="reveal">Course pages and enrolment funnels</h2>
<div class="grid2" style="margin-top:44px">
{work_card("Design - Development - SEO - LMS","The Quran Education","Online education provider serving multiple countries: course and location pages, enrolment funnel and a learning platform for students and teachers.","https://thequraneducation.com","The Quran Education","v3")}
{work_card("Design - Development - SEO","Quran Nest","Online classes website with course pricing, free trial funnel and search pages for parents looking for teachers.",None,"Quran Nest","v2")}
</div></div></section>
<section class="section" id="local"><div class="wrap">
<p class="eyebrow reveal">Local businesses and e-commerce</p><h2 class="reveal">Websites for neighbourhood customers</h2>
<div class="grid2" style="margin-top:44px">
{work_card("Design - Development - SEO","Kinghall","Singapore local retail website: product and promotion pages, seasonal campaigns and neighbourhood search visibility work.","https://kinghall.com","Kinghall","v4")}
{work_card("Design - Development - Forms","PackWorksCo","Custom packaging website with product pages and direct enquiry forms wired to the business inbox.","https://packworksco.com","PackWorksCo")}
{work_card("Content - SEO","Skintastic","Aesthetic clinic content system: a daily blog programme written around the searches local patients actually make.","https://skintastic.com.pk","Skintastic","v2")}
<article class="work-card reveal"><div class="work-browser"><i></i><i></i><i></i><span>yourbusiness.com</span></div><div class="work-visual" style="background:linear-gradient(140deg,#e85a0c,#ff8a3d)">Next project: yours</div><div class="work-body"><p class="tag">Your business here</p><h3>Start with the free audit</h3><p>We will show you exactly what your website and Google presence need, then build it properly.</p><a href="/contact.html#audit">Claim my free audit &#8594;</a></div></article>
</div>
<div class="honest-box reveal"><h3>Why no big result numbers here?</h3><p>Because agencies invent them constantly, and you cannot verify them. We would rather show you live work, audit your market honestly, and report your own numbers monthly once we start.</p></div>
</div></section>
{cta()}
"""

about_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">About</p><h1>A small agency that answers straight</h1><p class="lead">RankQuantic exists for one reason: local businesses lose customers every day to competitors who are simply easier to find on Google. We fix that.</p></div></section>
<section class="section"><div class="wrap narrow prose">
<h2 class="reveal">How we work</h2>
<p class="reveal">We build and manage websites and search presence for service businesses, from construction firms with hundreds of pages to local clinics and trades. That mix taught us what actually moves the phone: correct foundations, pages that match what customers search, a Google profile that competes, and reporting that shows enquiries, not vanity graphs.</p>
<h2 class="reveal">What we will not do</h2>
<ul class="ticks reveal"><li>Promise rankings nobody can guarantee</li><li>Lock you into long contracts before proving value</li><li>Hide behind jargon in monthly reports</li><li>Invent testimonials, reviews or result numbers</li></ul>
<h2 class="reveal">What you can expect</h2>
<ul class="ticks reveal"><li>A free audit before any pitch</li><li>Pricing agreed in writing before work starts</li><li>Direct access to the person doing the work</li><li>Monthly reporting on visibility, calls and enquiries</li></ul>
</div></section>{cta()}
"""

contact_body=f"""
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow light">Contact</p><h1>Get your free website and Google visibility audit</h1><p class="lead">Tell us about your business. We will check your website, your Google profile and the competitors above you, then send a plain-English fix list.</p></div></section>
<section class="section" id="audit"><div class="wrap split">
<form class="contact-form reveal" id="audit-form" novalidate>
<label>Your name<input name="name" required autocomplete="name" placeholder="Jane Smith"></label>
<label>Business name<input name="business" required placeholder="Smith Dental"></label>
<label>Website (if you have one)<input name="website" type="url" placeholder="https://yourbusiness.com"></label>
<label>Email<input name="email" type="email" required autocomplete="email" placeholder="you@business.com"></label>
<label>City and main service<input name="service" placeholder="Austin - emergency plumbing"></label>
<label>What is your biggest problem right now?<textarea name="message" rows="4" placeholder="Competitors show above us on Google Maps and calls have dropped..."></textarea></label>
<button class="btn" type="submit">Send my free audit request</button>
<p class="micro" id="form-note">Prefer email? Write to <a href="mailto:hello@rankquantic.com">hello@rankquantic.com</a>. We reply within one business day.</p>
</form>
<div class="reveal d1"><h2>What happens next</h2>
<div class="steps vertical">
<div><span>1</span><h3>We audit</h3><p>Website, Google profile, competitors and visibility for your main services.</p></div>
<div><span>2</span><h3>You get the fix list</h3><p>Plain English, in priority order, with honest pricing if you want us to do it.</p></div>
<div><span>3</span><h3>You decide</h3><p>Use the list yourself, hire us, or do nothing. No pressure either way.</p></div>
</div></div>
</div></section>
"""

PAGES=[
("index.html","Local SEO and Websites That Get Calls | RankQuantic","RankQuantic helps local businesses win Google Maps and search with local SEO, Google profile optimisation and websites built to convert. Free audit.","/",home_body,HOME_FAQS),
("services.html","Local SEO, Web Design and GBP Services | RankQuantic","Local SEO, Google Business Profile optimisation and conversion-focused websites for local businesses in the US, UK and Australia. Start with a free audit.","/services.html",services_body,SERVICES_FAQS),
("pricing.html","Local SEO and Website Pricing | RankQuantic","Transparent starting prices: local SEO from $499/month, websites from $1,499. Exact quote after your free website and Google visibility audit.","/pricing.html",pricing_body,PRICING_FAQS),
("work.html","Portfolio: Live Websites We Built | RankQuantic","See live websites built and managed by RankQuantic across construction, education and local services. No invented case studies, just real work.","/work.html",work_body,None),
("about.html","About RankQuantic: Honest Local SEO Agency","RankQuantic is a small local SEO and web design agency. Free audit first, pricing in writing, no ranking guarantees and no invented numbers.","/about.html",about_body,None),
("contact.html","Free Website and Google Audit | RankQuantic","Request a free website and Google visibility audit. We check your site, Google profile and competitors, then send a plain-English fix list.","/contact.html",contact_body,None),
]
for fname,title,meta,path,body,faqs in PAGES:
    with open(os.path.join(OUT,fname),"w") as fh: fh.write(layout(title,meta,path,body,faqs))
for asset in ("styles.css","main.js"):
    shutil.copyfile(os.path.join(ROOT,asset),os.path.join(OUT,asset))
urls="\n".join(f"  <url><loc>{BASE}{p}</loc></url>" for _,_,_,p,_,_ in PAGES)
open(os.path.join(OUT,"sitemap.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT,"favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#081631"/><text x="32" y="42" font-family="Arial" font-size="26" font-weight="800" fill="#ff8a3d" text-anchor="middle">RQ</text></svg>')
print(f"Built {len(PAGES)} pages into dist/")
for fname,title,meta,path,_,_ in PAGES: print(fname,"title",len(title),"meta",len(meta))
