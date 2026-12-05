#!/usr/bin/env python3
# Builds index.html (EN) and portfolio.html (AR) for the premium redesign.
import html as H

FEAT = [("6-result-b95ae55c","lb-b95ae55c",972,570),
        ("7-result-4567471c","lb-4567471c",972,570),
        ("8-result-9feca288","lb-9feca288",720,410)]
STRONG = [("result-60d80199","lb-60d80199",733,555),
          ("result-f6e25c2c","lb-f6e25c2c",711,471),
          ("result-e97f657e","lb-e97f657e",749,396)]
MED = [("result-f5cc3ba2","lb-f5cc3ba2",675,396),("15-result-35957da7","lb-35957da7",675,403),
       ("16-result-af7cea85","lb-af7cea85",735,383),("17-result-ee0b8311","lb-ee0b8311",719,425),
       ("18-result-e5b6bb54","lb-e5b6bb54",691,387),("19-result-7d0037df","lb-7d0037df",675,378),
       ("20-result-ac3d7109","lb-ac3d7109",675,344),("22-result-593d971e","lb-593d971e",737,414)]
ECOM = [("23-result-2f7007df","lb-2f7007df",749,423),("result-2fadbcf4","lb-2fadbcf4",760,417),
        ("24-result-14ad5e6a","lb-14ad5e6a",705,411),("result-477e2cdf","lb-477e2cdf",679,371),
        ("26-result-1b5eeabc","lb-1b5eeabc",703,377),("result-60225853","lb-60225853",683,371),
        ("57-result-38b83418","lb-38b83418",1122,1286),("54-result-c50cac03","lb-c50cac03",1121,1194),
        ("58-result-b2860ac0","lb-b2860ac0",1121,1052),("59-result-8920b20a","lb-8920b20a",1121,970),
        ("55-result-c3ffd5d1","lb-c3ffd5d1",1121,1362)]
INST = [("result-c0e3265f","lb-c0e3265f",714,500),("27-result-56f96758","lb-56f96758",691,449)]
ENG = [("28-result-cbed757a","lb-cbed757a",699,459)]

REV_FULL = [("47-review-5091bb9d-om3","lbr-1",900,1786),("49-review-ae8458e3-om3","lbr-2",900,1894)]
REV_MSG = [("51-review-6aa9b289-om3","lbr-3",900,338),("45-review-50888f9b-om3","lbr-4",900,311),
           ("50-review-639c2d18-om3","lbr-5",900,421),("52-review-753b64ce-om3","lbr-6",804,560),
           ("46-review-655ac27c-om3","lbr-7",804,750),("53-review-8305abda-om3","lbr-8",1080,1348),
           ("56-review-fa9f7dc2-om3","lbr-9",1080,500)]

CAP_EN = {
 "lbr-1":'A client (a doctor) tells Omar two new patients booked that day. Later he writes: \u201c3 new cases came to me, thanks to God. I wanted to make you happy.\u201d',
 "lbr-2":'A client (a doctor) reports 5 bookings, including one veneers case. He says he has trusted Omar from day one, and ends by writing that Omar was right.',
 "lbr-3":'\u201cThank God, 6 births and 2 check-ups.\u201d',
 "lbr-4":'\u201cThanks to God we are sold out. We will ask you to pause the campaign until further notice.\u201d',
 "lbr-5":'\u201cThank God, 3 bookings since yesterday until today. Thank you.\u201d',
 "lbr-6":'\u201cGood news. Thank God the ads work got a result, and we increased net profit by 30%, thanks to your effort.\u201d (The message is cropped at the left edge.)',
 "lbr-7":'\u201cEverything went out to the shipping company. God willing it arrives and nobody sends anything back.\u201d',
 "lbr-8":'\u201cGood news, a new case came to me today from the last ad funding. Well done.\u201d',
 "lbr-9":'\u201cIt worked out, Omar. Thank you very much, and sorry for the trouble I caused you in the past period.\u201d',
}

WA_EN = "https://wa.me/201102418143?text=Hello%20Omar%2C%20I%27d%20like%20to%20discuss%20my%20business"
WA_AR = "https://wa.me/201102418143?text=%D8%A3%D9%87%D9%84%D8%A7%D9%8B%20%D8%B9%D9%85%D8%B1%D8%8C%20%D8%AD%D8%A7%D8%A8%D8%A8%20%D8%A3%D8%AA%D9%83%D9%84%D9%85%20%D9%85%D8%B9%D8%A7%D9%83%20%D8%B9%D9%86%20%D8%A7%D9%84%D8%AD%D9%85%D9%84%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A5%D8%B9%D9%84%D8%A7%D9%86%D9%8A%D8%A9%20%D9%84%D8%B4%D8%BA%D9%84%D9%8A"

WA_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.6 6.32A7.85 7.85 0 0 0 12.05 4c-4.34 0-7.87 '
 '3.53-7.87 7.87 0 1.39.36 2.73 1.05 3.92L4 20l4.34-1.14a7.86 7.86 0 0 0 3.71.95h.01c4.34 0 '
 '7.87-3.53 7.87-7.87a7.85 7.85 0 0 0-2.33-5.62zm-5.55 12.1h-.01a6.55 6.55 0 0 1-3.34-.92l-.24-.14-2.48.65.66-2.42-.16-.25a6.55 '
 '6.55 0 0 1-1-3.49c0-3.62 2.95-6.57 6.58-6.57a6.53 6.53 0 0 1 4.65 1.93 6.53 6.53 0 0 1 1.92 '
 '4.65c0 3.63-2.95 6.56-6.58 6.56zm3.6-4.92c-.2-.1-1.17-.58-1.35-.64-.18-.07-.31-.1-.44.1-.13.2-.5.64-.62.77-.11.13-.23.15-.42.05-.2-.1-.83-.31-1.58-.98-.58-.52-.98-1.16-1.09-1.35-.11-.2-.01-.3.09-.4.09-.09.2-.23.3-.35.1-.11.13-.2.2-.33.06-.13.03-.25-.02-.35-.05-.1-.44-1.06-.6-1.45-.16-.38-.32-.33-.44-.34-.11 0-.24-.01-.37-.01-.13 0-.34.05-.52.25-.18.2-.68.67-.68 1.62 0 .96.7 1.88.79 2.01.1.13 1.37 2.1 3.33 2.94.46.2.83.32 1.11.41.47.15.9.13 1.24.08.38-.06 1.17-.48 1.33-.94.16-.46.16-.86.11-.94-.05-.09-.18-.14-.38-.24z"/></svg>')

def tiles(items, alt, cls="tiles", tag=None):
    out = [f'<div class="{cls}">']
    for f, lb, w, h in items:
        t = f'<span class="tag">{tag}</span>' if tag else ''
        out.append(f'<a class="tile" href="#{lb}">{t}<div class="frame"><img src="images/{f}.jpg" alt="{alt}" loading="lazy" width="{w}" height="{h}"></div></a>')
    out.append('</div>')
    return "\n".join(out)

def rev_tiles(items, alt, cls="tiles", caps=None):
    out = [f'<div class="{cls}">']
    for f, lb, w, h in items:
        cap = ''
        if caps and lb in caps:
            cap = f'<span class="cap" lang="en" dir="ltr">{H.escape(caps[lb])}<em>Translated from Arabic</em></span>'
        out.append(f'<a class="tile" href="#{lb}"><div class="frame"><img src="images/{f}.jpg" alt="{alt}" loading="lazy" width="{w}" height="{h}"></div>{cap}</a>')
    out.append('</div>')
    return "\n".join(out)

def lightboxes(items, back):
    return "\n".join(
        f'<div class="lb" id="{lb}"><a class="lb-x" href="{back}" aria-label="Close">&times;</a><img src="images/{f}.jpg" alt=""></div>'
        for f, lb, w, h in items)

ALL_RES = FEAT + STRONG + MED + ECOM + INST + ENG
ALL_REV = REV_FULL + REV_MSG

HEAD_COMMON = '''<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="icons/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="icons/icon-32x32.png">
<link rel="manifest" href="manifest.json">
<meta name="theme-color" content="#0A0A0A">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/redesign.css">'''

SCRIPTS = '''<script src="js/analytics-config.js" defer></script>
<script>if ('serviceWorker' in navigator) {window.addEventListener('load', () => {navigator.serviceWorker.register('service-worker.js').catch(() => {});});}</script>'''

def wa_float(href, label):
    return f'<a href="{href}" target="_blank" rel="noopener noreferrer" class="wa-float" aria-label="{label}" data-track="Lead">{WA_SVG}</a>'

# ---------------- EN ----------------
en_results = f'''
<section id="results">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Results</span>
      <h2>Read straight from the ad accounts.</h2>
      <p>Twenty-eight campaigns with the strongest records, cropped straight out of the ad accounts. Nothing retyped, nothing restyled. Client and brand names are hidden for client confidentiality; the figures are untouched. I am happy to walk you through the live ad account on a call. Tap any card to enlarge it.</p>
    </div>
    <p class="cat">Top performers</p>
    {tiles(FEAT, "Result card", "tiles feat", tag="Top performer")}
    <p class="cat">More strong results</p>
    {tiles(STRONG, "Result card")}
    <p class="cat">Medical</p>
    {tiles(MED, "Result card")}
    <p class="cat">E-commerce</p>
    {tiles(ECOM, "Result card")}
    <p class="cat">Installments</p>
    {tiles(INST, "Result card")}
    <p class="cat">Engagement</p>
    {tiles(ENG, "Result card")}
  </div>
  {lightboxes(ALL_RES, "#results")}
</section>'''

en_reviews = f'''
<section id="reviews" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Client feedback</span>
      <h2>What clients have shared.</h2>
      <p>Real WhatsApp screenshots from clients, with names and photos hidden and the figures untouched. The chats are in Arabic, the clients' language, so each one has an English translation underneath. Tap any image to enlarge it.</p>
    </div>
    <p class="cat">Full conversations</p>
    {rev_tiles(REV_FULL, "WhatsApp chat in Arabic from a client, name and photo hidden. English translation shown below.", "tiles tall", CAP_EN)}
    <p class="cat">More messages</p>
    {rev_tiles(REV_MSG, "WhatsApp chat in Arabic from a client, name and photo hidden. English translation shown below.", "tiles", CAP_EN)}
  </div>
  {lightboxes(ALL_REV, "#reviews")}
</section>'''

en_web = '''
<section id="web" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Additional work</span>
      <h2>Selected web projects.</h2>
      <p>A separate look at landing pages and web experiences that support campaign journeys.</p>
    </div>
    <div class="web-grid">
      <article class="web-card"><a class="shot" href="projects.html#project-jannah"><img src="images/jannah-preview.jpg" alt="JANNAH Arabic fashion storefront homepage screenshot" loading="lazy"></a><div class="web-body"><small>E-commerce · Fashion storefront</small><h3>JANNAH</h3><p>A full Arabic-first storefront: two collections, product pages with sizes, cart and cash on delivery, live on its own domain.</p><div class="web-links"><a href="projects.html#project-jannah">View project →</a><a href="https://www.jannaheg.com/" target="_blank" rel="noopener noreferrer">Open live site ↗</a></div></div></article>
      <article class="web-card"><a class="shot" href="projects.html#project-ahmed"><img src="images/ahmed-thumb.jpg" alt="Ahmed Nassar medical landing page" loading="lazy"></a><div class="web-body"><small>Healthcare · Landing page</small><h3>Ahmed Nassar</h3><p>A medical landing page organized around service information and an appointment path.</p><div class="web-links"><a href="projects.html#project-ahmed">View project →</a></div></div></article>
      <article class="web-card"><a class="shot" href="projects.html#project-reda"><img src="images/reda-thumb.jpg" alt="Medical consultant Meta Ads landing page" loading="lazy"></a><div class="web-body"><small>Healthcare · Meta Ads</small><h3>Consultant</h3><p>A lead-focused page with booking options and documented Meta Pixel events.</p><div class="web-links"><a href="projects.html#project-reda">View project →</a></div></div></article>
      <article class="web-card"><a class="shot" href="projects.html#project-samar"><img src="images/dr-samar-almulla-thumb.jpg" alt="Samar Almulla Arabic right-to-left website" loading="lazy"></a><div class="web-body"><small>Wellbeing · Arabic website</small><h3>Samar Almulla</h3><p>An Arabic right-to-left experience with service information and booking options.</p><div class="web-links"><a href="projects.html#project-samar">View project →</a></div></div></article>
      <article class="web-card"><a class="shot" href="projects.html#project-clinicos"><img src="images/clinicos-preview.webp" alt="ClinicOS website homepage screenshot" loading="lazy"></a><div class="web-body"><small>Clinic operations platform</small><h3>ClinicOS</h3><p>A clinic operations platform designed for specialty-agnostic, multi-tenant and multi-location use.</p><div class="web-links"><a href="projects.html#project-clinicos">View project →</a><a href="https://clinicos-crm.vercel.app/" target="_blank" rel="noopener noreferrer">Open live site ↗</a></div></div></article>
      <article class="web-card"><a class="shot" href="projects.html#project-offerhub"><img src="images/offerhub-preview.webp" alt="OfferHub website landing page screenshot" loading="lazy"></a><div class="web-body"><small>Web platform</small><h3>OfferHub</h3><p>A web platform project included among my selected web work.</p><div class="web-links"><a href="projects.html#project-offerhub">View project →</a><a href="https://offerhub1.vercel.app/" target="_blank" rel="noopener noreferrer">Open live site ↗</a></div></div></article>
    </div>
  </div>
</section>'''

en_page = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
{HEAD_COMMON}
<title>Omar Magdy | Performance Marketer &amp; Media Buyer</title>
<meta name="description" content="Omar Magdy is a Performance Marketer and Media Buyer working across strategy, creative, funnels, media buying and optimization.">
<meta name="author" content="Omar Magdy">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="https://3omarmagdy.vercel.app/">
<link rel="alternate" hreflang="en" href="https://3omarmagdy.vercel.app/">
<link rel="alternate" hreflang="ar" href="https://3omarmagdy.vercel.app/portfolio.html">
<link rel="alternate" hreflang="x-default" href="https://3omarmagdy.vercel.app/">
<meta property="og:title" content="Omar Magdy — Performance Marketer &amp; Media Buyer">
<meta property="og:description" content="The strategy behind the numbers: performance marketing, media buying, creative and funnel strategy.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://3omarmagdy.vercel.app/">
<meta property="og:image" content="https://3omarmagdy.vercel.app/images/social-preview.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" as="image" href="images/omar-profile.webp" fetchpriority="high">
</head>
<body>
<nav class="nav" aria-label="Primary navigation">
  <div class="nav-in">
    <a class="brand" href="#top"><b>OM</b><span>Omar Magdy</span></a>
    <ul class="nav-links">
      <li><a href="#results">Results</a></li>
      <li><a href="#reviews">Reviews</a></li>
      <li><a href="#web">Web work</a></li>
      <li><a href="#about">About</a></li>
    </ul>
    <a class="lang" href="portfolio.html" hreflang="ar" lang="ar" aria-label="Switch to the Arabic page">العربية</a>
    <a class="nav-cta" href="#contact">Contact</a>
  </div>
</nav>

<main id="top">
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow">Performance Marketing · Media Buying</span>
      <h1>Omar Magdy<br><span class="gold">Performance Marketer &amp; Media Buyer</span></h1>
      <p class="lead">My work starts with the business, not the ad account. We get clear on the offer and the customer journey, choose what to test, then use real signals to decide what to change next.</p>
      <p class="cred">5+ years running Meta ads · managing 20,000+ EGP in ad spend per month</p>
      <div class="hero-cta">
        <a href="#results" class="btn btn-gold">See the results</a>
        <a href="{WA_EN}" target="_blank" rel="noopener noreferrer" class="btn btn-ghost" data-track="Lead">Talk through a goal</a>
      </div>
    </div>
    <div class="hero-photo">
      <img src="images/omar-profile.webp" alt="Omar Magdy, Performance Marketer and Media Buyer" fetchpriority="high">
    </div>
  </div>
</section>

<section class="stats" aria-label="Results read from live ad accounts">
  <div class="wrap">
    <div class="stats-grid">
      <div class="stat"><b>8,148</b><small>Conversations started</small><span>One monthly campaign · EGP 2.07 each (≈ US$0.04)</span></div>
      <div class="stat"><b>EGP 0.43</b><small>Cost per messaging conversation</small><span>Not a sale · Installments campaign · EGP 3,317 spend (≈ US$60)</span></div>
      <div class="stat"><b>1.3K</b><small>Purchases from the site</small><span>ASC campaign · EGP 86.90 per purchase (≈ US$1.58)</span></div>
      <div class="stat"><b>16.9M</b><small>Views on one brand page</small><span>Perfume brand · 48.3K new followers</span></div>
    </div>
    <p class="stats-foot">Read from live Meta Ads Manager screenshots — the full campaign screenshots are below. EGP is the Egyptian pound; US$ figures are approximate at about EGP 55 per US$1 (Central Bank of Egypt quotes, 29 Nov 2026).</p>
  </div>
</section>

{en_results}
{en_reviews}
{en_web}

<section id="about" style="padding-top:0">
  <div class="wrap about-grid">
    <div>
      <span class="eyebrow">About Omar</span>
      <h2>Ads are a channel.<br>The business is the context.</h2>
    </div>
    <div>
      <p>I’m Omar Magdy, a Performance Marketer and Media Buyer. Before I recommend a campaign, I want to understand what you sell, who it is for and what happens after someone responds.</p>
      <p>That conversation shapes the strategy, creative direction, funnel and media plan. If the offer or follow-up needs attention first, I’ll say so. The aim is to make the next decision clearer—not to spend for the sake of spending.</p>
      <a href="services.html" class="text-link">See how I can help →</a>
    </div>
  </div>
</section>

<section id="contact" style="padding-top:0">
  <div class="wrap">
    <div class="cta-box">
      <span class="eyebrow">Start a conversation</span>
      <h2>What are you trying to improve?</h2>
      <p>Tell me what you sell, what you’ve tried and where things feel stuck. We’ll start there and see what kind of help makes sense.</p>
      <a href="{WA_EN}" target="_blank" rel="noopener noreferrer" class="btn btn-gold" data-track="Lead">Message me on WhatsApp</a>
      <p style="margin:18px 0 0;font-size:.9rem"><a class="text-link" href="mailto:omarmarketing533@gmail.com" data-track="Lead">omarmarketing533@gmail.com</a></p>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <p>© 2026 Omar Magdy. All rights reserved.</p>
    <div class="foot-links">
      <a href="https://instagram.com/Omar.Growth.Hub" target="_blank" rel="noopener noreferrer">Instagram</a>
      <a href="https://facebook.com/Omar.Growth.Hub" target="_blank" rel="noopener noreferrer">Facebook</a>
      <a href="https://linkedin.com/in/omargrowthhub" target="_blank" rel="noopener noreferrer">LinkedIn</a>
      <a href="mailto:omarmarketing533@gmail.com">Email</a>
      <a href="portfolio.html" hreflang="ar">العربية</a>
    </div>
  </div>
</footer>
{SCRIPTS}
{wa_float(WA_EN, "Message Omar on WhatsApp")}
</body>
</html>
'''

# ---------------- AR ----------------
ar_results = f'''
<section id="top-results">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">أقوى النتائج</span>
      <h2>أقوى الحملات في نظرة واحدة</h2>
      <p>٢٨ حملة بأقوى الأرقام، مقصوصة من مدير الإعلانات نفسه. مفيش أرقام معاد كتابتها. أسماء العملاء والبراندات مخفية للحفاظ على سرية العملاء، والأرقام زي ما هي. وأقدر أفتح لك الحساب الإعلاني الحقيقي في مكالمة وأشرحه لك. اضغط على أي كارت لتكبيره.</p>
    </div>
    <p class="cat">أقوى الحملات</p>
    {tiles(FEAT, "كارت نتيجة", "tiles feat", tag="الأقوى")}
    <p class="cat">نتائج قوية تانية</p>
    {tiles(STRONG, "كارت نتيجة")}
    <p class="cat">طبي</p>
    {tiles(MED, "كارت نتيجة")}
    <p class="cat">تجارة إلكترونية</p>
    {tiles(ECOM, "كارت نتيجة")}
    <p class="cat">تقسيط</p>
    {tiles(INST, "كارت نتيجة")}
    <p class="cat">تفاعل</p>
    {tiles(ENG, "كارت نتيجة")}
  </div>
  {lightboxes(ALL_RES, "#top-results")}
</section>'''

ar_reviews = f'''
<section id="reviews" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">آراء العملاء</span>
      <h2>كلام العملاء زي ما هو.</h2>
      <p>سكرين شوتس حقيقية من واتساب، بأسماء العملاء وصورهم مخفية والأرقام زي ما هي. اضغط على أي صورة لتكبيرها.</p>
    </div>
    <p class="cat">محادثات كاملة</p>
    {rev_tiles(REV_FULL, "سكرين شوت واتساب من عميل، الاسم والصورة مخفيين", "tiles tall")}
    <p class="cat">رسائل تانية</p>
    {rev_tiles(REV_MSG, "سكرين شوت واتساب من عميل، الاسم والصورة مخفيين", "tiles")}
  </div>
  {lightboxes(ALL_REV, "#reviews")}
</section>'''

ar_page = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
{HEAD_COMMON}
<title>عمر مجدي | شغل الحملات والاستراتيجية</title>
<meta name="description" content="لقطات حقيقية من حسابات الإعلانات، آراء عملاء، وأمثلة استراتيجية — بورتفوليو عمر مجدي، ميديا باير.">
<link rel="canonical" href="https://3omarmagdy.vercel.app/portfolio.html">
<link rel="alternate" hreflang="en" href="https://3omarmagdy.vercel.app/">
<link rel="alternate" hreflang="ar" href="https://3omarmagdy.vercel.app/portfolio.html">
<meta property="og:title" content="عمر مجدي — شغل الحملات والاستراتيجية">
<meta property="og:type" content="website">
<meta property="og:url" content="https://3omarmagdy.vercel.app/portfolio.html">
<meta property="og:image" content="https://3omarmagdy.vercel.app/images/social-preview.jpg">
<link rel="preload" as="image" href="images/omar-profile.webp" fetchpriority="high">
</head>
<body>
<a href="#top-results" class="skip-link">تخطي إلى المحتوى</a>
<nav class="nav" aria-label="القائمة الرئيسية">
  <div class="nav-in">
    <a class="brand" href="#top"><b>OM</b><span>Omar Magdy</span></a>
    <ul class="nav-links">
      <li><a href="#top-results">النتائج</a></li>
      <li><a href="#reviews">آراء العملاء</a></li>
      <li><a href="#strategy-cases">دراسات الحالة</a></li>
      <li><a href="projects.html">مشاريع الويب</a></li>
    </ul>
    <a class="lang" href="index.html" hreflang="en" lang="en" dir="ltr" aria-label="Switch to the English page">English</a>
    <a class="nav-cta" href="{WA_AR}" target="_blank" rel="noopener" data-track="Lead">تواصل</a>
  </div>
</nav>

<main id="top">
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow">البورتفوليو</span>
      <h1>شغل الحملات <span class="gold">والاستراتيجية</span></h1>
      <p class="lead">لقطات حقيقية من حسابات الإعلانات، وآراء عملاء، وأمثلة استراتيجية. بفصل الخطط المقترحة عن الحملات اللي نتيجتها موثقة، عشان تشوف بالظبط كل مثال بيمثل إيه.</p>
      <p class="cred">٥+ سنين شغل على إعلانات ميتا · إدارة ميزانيات أكتر من ٢٠ ألف جنيه شهريًا</p>
      <div class="hero-cta">
        <a href="#top-results" class="btn btn-gold">شوف النتائج</a>
        <a href="{WA_AR}" target="_blank" rel="noopener noreferrer" class="btn btn-ghost" data-track="Lead">تواصل على واتساب</a>
      </div>
    </div>
    <div class="hero-photo">
      <img src="images/omar-profile.webp" alt="عمر مجدي، ميديا باير" fetchpriority="high">
    </div>
  </div>
</section>

<section class="stats" aria-label="نتائج من حسابات الإعلانات">
  <div class="wrap">
    <div class="stats-grid">
      <div class="stat"><b>8,148</b><small>محادثة بدأت</small><span>حملة شهر كامل · EGP 2.07 للمحادثة، حوالي 0.04 دولار</span></div>
      <div class="stat"><b>EGP 0.43</b><small>تكلفة محادثة الرسائل</small><span>تكلفة محادثة بدأت على Meta، مش عملية بيع · حملة تقسيط موبايلات · إنفاق EGP 3,317، حوالي 60 دولار</span></div>
      <div class="stat"><b>1.3K</b><small>مشتريات من الموقع</small><span>حملة ASC · EGP 86.90 للمشترى، حوالي 1.58 دولار</span></div>
      <div class="stat"><b>16.9M</b><small>مشاهدة لبراند واحد</small><span>براند عطور · 48.3K متابع جديد</span></div>
    </div>
    <p class="stats-foot">الأرقام دي مقروءة من لقطات Ads Manager حقيقية — اللقطات الكاملة تحت. الأرقام بالجنيه المصري، ومقابلها بالدولار تقريبي بسعر حوالي 55 جنيه للدولار (أسعار البنك المركزي المصري، 29 نوفمبر 2026).</p>
  </div>
</section>

{ar_results}
{ar_reviews}

<section id="strategy-cases" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">طريقة التفكير في الشغل</span>
      <h2>دراسات حالة استراتيجية</h2>
      <p>أمثلة التخطيط بتوضح القرارات والأسئلة اللي ورا الحملة. مش معروضة كأرقام نتائج.</p>
    </div>
    <div class="strat-grid">
      <article class="strat-card">
        <small>استراتيجية مقترحة · رعاية صحية</small>
        <h3>رحلة جذب مرضى لأسواق الخليج</h3>
        <p>إزاي البحث وتثقيف المريض وتخطيط الاستشارة وتأهيل العملاء المحتملين يشتغلوا مع بعض لما قرار العلاج يبقى أكبر من كليك على إعلان.</p>
        <a class="text-link" href="gulf-patient-acquisition-strategy.html">اقرأ دراسة الحالة ←</a>
      </article>
      <article class="strat-card">
        <small>استراتيجية مقترحة · نشاط محلي</small>
        <h3>تحويل جودة الطباعة لخطة نمو أوضح</h3>
        <p>خطة نمو وSWOT وكرياتيف مجتمعة: تركيز أول اختبارات، وإظهار جودة الإنتاج الحقيقية، والحكم على التقدم بالطلبات المؤهلة والتكرار.</p>
        <a class="text-link" href="print-growth-strategy.html">اقرأ دراسة الحالة ←</a>
      </article>
    </div>
  </div>
</section>

<section id="contact" style="padding-top:0">
  <div class="wrap">
    <div class="cta-box">
      <h2>هل تريد مناقشة حملتك؟</h2>
      <p>تواصل معي لمناقشة هدف عملك والسياق المتاح، وتحديد الخطوة المناسبة لأداء الحملة.</p>
      <a href="{WA_AR}" target="_blank" rel="noopener noreferrer" class="btn btn-gold" data-track="Lead">تواصل معي على واتساب</a>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <p>© 2026 Omar Magdy — Omar Growth Hub. جميع الحقوق محفوظة.</p>
    <div class="foot-links">
      <a href="{WA_AR}" target="_blank" rel="noopener noreferrer">واتساب</a>
      <a href="https://instagram.com/Omar.Growth.Hub" target="_blank" rel="noopener noreferrer">Instagram</a>
      <a href="https://facebook.com/Omar.Growth.Hub" target="_blank" rel="noopener noreferrer">Facebook</a>
      <a href="https://linkedin.com/in/omargrowthhub" target="_blank" rel="noopener noreferrer">LinkedIn</a>
      <a href="index.html" hreflang="en">English</a>
    </div>
  </div>
</footer>
{SCRIPTS}
{wa_float(WA_AR, "راسلني على واتساب")}
</body>
</html>
'''

with open("index.html","w",encoding="utf-8") as f: f.write(en_page)
with open("portfolio.html","w",encoding="utf-8") as f: f.write(ar_page)
print("written", len(en_page), len(ar_page))
