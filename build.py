#!/usr/bin/env python3
"""Build static HTML pages for CIPS website."""
import os, json

ROOT = os.path.dirname(os.path.abspath(__file__))
import time
ASSET_V = str(int(time.time()))

NAV = [
    ('index.html', 'Home'),
    ('about.html', 'About'),
    ('programs.html', 'Programs'),
    ('activities.html', 'Activities'),
    ('gallery.html', 'Gallery'),
    ('placements.html', 'Placements'),
    ('faculty.html', 'Faculty'),
    ('committees.html', 'Committees'),
    ('contact.html', 'Contact'),
]

SITE_URL = 'https://juliet-wind.exe.xyz'  # TODO: replace with your custom domain when ready
SITE_NAME = 'Chaudhary Institute of Pharmaceutical Science'
OG_IMAGE = SITE_URL + '/images/logo/cips-logo.png'

DESCRIPTIONS = {
    'index.html': 'Chaudhary Institute of Pharmaceutical Science (CIPS), Lakhimpur Kheri — D.Pharm & B.Pharm college affiliated to AKTU Lucknow and BTE U.P., with strong placements, modern labs and experienced faculty.',
    'about.html': 'About CIPS — vision, mission, affiliations (AKTU Lucknow, BTE U.P.), leadership and campus overview of Chaudhary Institute of Pharmaceutical Science, Lakhimpur Kheri.',
    'programs.html': 'Pharmacy programs at CIPS — Bachelor of Pharmacy (B.Pharm, AKTU) and Diploma in Pharmacy (D.Pharm, BTE U.P.) with curriculum, eligibility and career outcomes.',
    'activities.html': 'Student activities at CIPS — national seminars, health & eye camps, industrial visits, cultural events and outreach programs in Lakhimpur Kheri.',
    'gallery.html': 'Photo gallery of Chaudhary Institute of Pharmaceutical Science campus, laboratories, classrooms, events and student life.',
    'placements.html': 'CIPS placements — 2024-25 placed students across Hetero Labs, Martin Brown, Star Filtration, Captab, Geeva, GMH, AXA and other leading pharma recruiters.',
    'faculty.html': 'Meet the CIPS faculty — 24 qualified educators including Ph.D., M.Pharm and B.Pharm specialists across Pharmaceutics, Pharmacology, Pharmaceutical Chemistry and Pharmacognosy.',
    'committees.html': 'Statutory committees at CIPS — Anti-Ragging Cell, SC/ST Establishment Committee and Gender Sensitization Cell with mandates and member contact details.',
    'contact.html': 'Contact CIPS, Vill. & Post Sherpur, Dhaurahra, Lakhimpur Kheri, U.P. — phone, email, campus location map and admission enquiry form.',
}

def header(active, title, description=None):
    nav_items = ''.join(
        f'<li><a href="{href}"{" class=\"active\"" if href==active else ""}>{label}</a></li>'
        for href, label in NAV
    )
    desc = description or DESCRIPTIONS.get(active, 'Chaudhary Institute of Pharmaceutical Science (CIPS) — Pharmacy education, training and placements in Lakhimpur Kheri, U.P.')
    page_title = f'{title} | {SITE_NAME}' if active != 'index.html' else f'{SITE_NAME} | D.Pharm & B.Pharm College, Lakhimpur Kheri'
    canonical = f'{SITE_URL}/{active}'
    jsonld = ''
    if active == 'index.html':
        ld = {
            '@context': 'https://schema.org',
            '@type': 'CollegeOrUniversity',
            'name': SITE_NAME,
            'alternateName': 'CIPS',
            'url': SITE_URL + '/',
            'logo': OG_IMAGE,
            'image': OG_IMAGE,
            'description': DESCRIPTIONS['index.html'],
            'telephone': ['+91-7080863309','+91-9450445967','+91-9415422392'],
            'email': 'jitendraayu@gmail.com',
            'address': {
                '@type': 'PostalAddress',
                'streetAddress': 'Vill. & Post – Sherpur, Dhaurahra',
                'addressLocality': 'Lakhimpur Kheri',
                'addressRegion': 'Uttar Pradesh',
                'addressCountry': 'IN'
            },
            'sameAs': [],
            'department': [
                {'@type':'EducationalOrganization','name':'Bachelor of Pharmacy (B.Pharm)','description':'4-year degree affiliated to Dr. A.P.J. Abdul Kalam Technical University (AKTU), Lucknow.'},
                {'@type':'EducationalOrganization','name':'Diploma in Pharmacy (D.Pharm)','description':'2-year diploma affiliated to Board of Technical Education, U.P.'}
            ]
        }
        jsonld = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow">
<meta name="author" content="{SITE_NAME}">
<meta name="keywords" content="CIPS, Chaudhary Institute of Pharmaceutical Science, pharmacy college Lakhimpur Kheri, D.Pharm, B.Pharm, AKTU pharmacy college, BTE U.P., pharmacy admission 2025">
<meta name="theme-color" content="#a01818">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{page_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:alt" content="CIPS logo">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{page_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMAGE}">
<link rel="stylesheet" href="css/style.css?v={ASSET_V}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="icons/favicon-16x16.png">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="icons/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
{jsonld}
<script>(function(){{try{{var t=localStorage.getItem('cips-theme');if(t==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}}})();</script>
</head>
<body>
<div class="topstrip">
  <div class="container topstrip-inner">
    <div class="phones">
      <span class="ico">☎</span>
      <a href="tel:+917080863309">+91 7080863309</a><span class="sep">|</span>
      <a href="tel:+919450445967">+91 9450445967</a><span class="sep">|</span>
      <a href="tel:+919415422392">+91 9415422392</a>
    </div>
    <div class="quick-actions">
      <a href="about.html#alumni">Alumni</a>
      <a href="about.html#affiliations">Affiliations</a>
      <a href="contact.html" class="hot">Admissions Open</a>
      <a href="contact.html">Pre-Registration</a>
      <button type="button" class="ts-btn lang-toggle notranslate" id="langToggle" translate="no" aria-label="Switch language" title="Switch language"><span class="lt-en">EN</span> / <span class="lt-hi">हि</span></button>
      <button type="button" class="ts-btn theme-toggle" id="themeToggle" aria-label="Toggle dark mode" title="Toggle dark mode"><span class="sun">☀️</span><span class="moon">🌙</span></button>
    </div>
    <div id="google_translate_element" style="display:none"></div>
  </div>
</div>
<div class="brandbar">
  <div class="container brandbar-inner">
    <a href="index.html" class="brand">
      <div class="brand-crest">
        <img src="images/logo/cips-logo.png" alt="CIPS Logo">
      </div>
      <div class="brand-text">
        <h1>CHAUDHARY INSTITUTE</h1>
        <p>OF PHARMACEUTICAL SCIENCE, LAKHIMPUR&nbsp;KHERI</p>
        <span class="tag">Affiliated to AKTU Lucknow &amp; BTE U.P.</span>
      </div>
    </a>
    <div class="brand-mark">
      <img src="images/logo/cips-logo.png" alt="CIPS">
    </div>
  </div>
</div>
<header class="mainnav">
  <div class="container nav-wrap">
    <nav>
      <button class="menu-toggle" aria-label="Menu">☰</button>
      <ul>{nav_items}</ul>
    </nav>
    <a href="contact.html" class="nav-apply">Apply Now →</a>
  </div>
</header>
"""

FOOTER = """
<footer>
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col">
        <h4>Chaudhary Institute of Pharmaceutical Science</h4>
        <p style="font-size:.9rem;line-height:1.6">A leading pharmacy institute committed to nurturing competent pharmacists through quality education, hands-on training, and industry exposure.</p>
        <div class="socials">
          <a href="#" aria-label="Facebook">f</a>
          <a href="#" aria-label="Instagram">📷</a>
          <a href="#" aria-label="YouTube">▶</a>
          <a href="#" aria-label="LinkedIn">in</a>
        </div>
      </div>
      <div class="footer-col">
        <h4>Quick Links</h4>
        <ul>
          <li><a href="about.html">About Us</a></li>
          <li><a href="programs.html">Programs</a></li>
          <li><a href="activities.html">Activities</a></li>
          <li><a href="gallery.html">Gallery</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Resources</h4>
        <ul>
          <li><a href="placements.html">Placements</a></li>
          <li><a href="#">Admissions</a></li>
          <li><a href="#">Faculty</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Contact</h4>
        <ul>
          <li>📍 Vill. &amp; Post – Sherpur, Dhaurahra, Lakhimpur&nbsp;Kheri, U.P.</li>
          <li>📞 +91 7080863309</li>
          <li>📞 +91 9450445967</li>
          <li>📞 +91 9415422392</li>
          <li>✉ jitendraayu@gmail.com</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">© <span id="year"></span> Chaudhary Institute of Pharmaceutical Science. All rights reserved.</div>
  </div>
</footer>
<div class="side-widget">
  <a href="contact.html" class="sw-contact" aria-label="Contact Us">→ Contact Us</a>
  <a href="tel:+917080863309" class="sw-phone" aria-label="Call">☎</a>
  <a href="https://wa.me/917080863309" class="sw-wa" target="_blank" rel="noopener" aria-label="WhatsApp">💬</a>
  <a href="#top" class="sw-top" aria-label="Back to top">↑</a>
</div>
<script src="js/main.js?v=__V__"></script>
<script>function googleTranslateElementInit(){new google.translate.TranslateElement({pageLanguage:'en',includedLanguages:'en,hi',autoDisplay:false,layout:google.translate.TranslateElement.InlineLayout.SIMPLE},'google_translate_element');}</script>
<script src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit" defer></script>
</body>
</html>
"""

def write(name, body):
    with open(os.path.join(ROOT, name), 'w') as f:
        f.write((body + FOOTER).replace('__V__', ASSET_V))

# -------------- Image inventories ----------------
GALLERY_IMGS = sorted(os.listdir(os.path.join(ROOT, 'images/gallery')))
ACTIVITY_IMGS = sorted(os.listdir(os.path.join(ROOT, 'images/activities')))
PLACEMENT_IMGS = sorted(os.listdir(os.path.join(ROOT, 'images/activities')))

# Mapping of Activity Report images (image1..image45 in order of appearance)
# Based on docx parsing:
ACTIVITIES = [
    {'year':'2021-22','name':'Health Camp','date':'23 Oct 2021','students':66,
     'desc':'Organized general health check-up for all students of CIPS campus. Students learned about BP, Diabetic & Blood test measurements under the guidance of Dr. Arvind Dixit (MBBS), Dr. Arvind Verma (BAMS) and Dr. Sumaila Ali (Gynaecologist). Covishield vaccination drive also conducted.',
     'imgs':[1,2,3,4,5,6]},
    {'year':'2021-22','name':'Diwali Festival & Cultural Activity','date':'2 Nov 2021','students':66,
     'desc':'Rangoli event organized by all students under the guidance of respected teachers at CIPS campus.',
     'imgs':[7,8,9,10]},
    {'year':'2021-22','name':'Industrial Visit – Ikon Pharmacham','date':'23 May 2022','students':66,
     'desc':'Industrial visit to Ikon Pharmacham. Students learned about machinery used in production and manufacturing — Tablet, Ointment, Oral Liquid manufacturing, QA, QC, Packing area & Water system unit.',
     'imgs':[11,12,13,14]},
    {'year':'2019-20','name':"Fresher's Cultural Activity & Programme",'date':'27 Nov 2019','students':75,
     'desc':"Organized Fresher's party for newly admitted students at Chaudhary Institute of Pharmaceutical Science.",
     'imgs':[15,16,17,18,19]},
    {'year':'2021-22','name':'Cultural Activity Programme','date':'14 Nov 2021','students':66,
     'desc':"Organized Fresher's party for newly admitted students.",
     'imgs':[20,21,22,23]},
    {'year':'2021-22','name':'Model Presentation & Plantation','date':'6 Dec 2021','students':66,
     'desc':'Students organized model presentation and plantation drive at CIPS campus.',
     'imgs':[24,25,26,27,28]},
    {'year':'2020-21','name':'Eye Camp','date':'8 Dec 2020','students':66,
     'desc':'Eye Camp organized by Sitapur Eye Hospital at CIPS. All students participated under the guidance of eye specialists.',
     'imgs':[29,30,31,32]},
    {'year':'2019-20','name':'Pharmacist Day – Cultural Programme','date':'25 Sept 2019','students':75,
     'desc':'Cultural activity and program celebrated at college campus.',
     'imgs':[33,34,35,36]},
    {'year':'2023-24','name':'Campus Placement Drive','date':'29 July 2023','students':50,
     'desc':'On-campus placement drive at college campus with multiple recruiters.',
     'imgs':[37,38,39,40]},
    {'year':'2023-24','name':'National Seminar','date':'12-13 May 2023','students':195,
     'desc':'National Seminar organized at college campus with participation from 195 students.',
     'imgs':[41,42,43,44,45]},
]

PLACEMENTS = [
    ('AMAN VERMA','HETERO LABS Pvt. Ltd. (HIMACHAL PRADESH)','Quality Control','hetero','image1.jpeg'),
    ('SHIV VINAY','HETERO LABS Pvt. Ltd. (HIMACHAL PRADESH)','Quality Control','hetero','image2.jpeg'),
    ('NITESH KUMAR PANDEY','HETERO LABS Pvt. Ltd. (HIMACHAL PRADESH)','Quality Control','hetero','image3.jpeg'),
    ('NITESH KUMAR','HETERO LABS Pvt. Ltd. (HIMACHAL PRADESH)','Quality Control','hetero','image4.jpeg'),
    ('ASHISH KUMAR VERMA','HETERO LABS Pvt. Ltd. (HIMACHAL PRADESH)','Quality Control','hetero','image5.jpeg'),
    ('HARIOM TRIVEDI','MARTIN BROWN BIOSCIENCE','Production','martin','image6.jpeg'),
    ('ASHUTOSH KUMAR','MARTIN BROWN BIOSCIENCE','Q.A. Department','martin','image7.jpeg'),
    ('EJAJ AHMAD','MARTIN BROWN BIOSCIENCE','Quality Control','martin','image8.jpeg'),
    ('ABHISHEK SHUKLA','MARTIN BROWN BIOSCIENCE','Liquid Preparation','martin','image9.jpeg'),
    ('VIJAY KUMAR MAURYA','MARTIN BROWN BIOSCIENCE','Liquid Preparation','martin','image10.jpeg'),
    ('AKSHAT DIXIT','STAR FILTRATION','Q.C.','star','image11.jpeg'),
    ('DURGESH KUMAR','STAR FILTRATION','Q.C.','star','image12.jpeg'),
    ('PRACHI VERMA','CIPS','Lecturer','cips',None),
    ('ANJALI MISHRA','CIPS','Lecturer','cips','image13.jpeg'),
    ('SHIVAM VERMA','CIPS','Lecturer','cips','image14.jpeg'),
    ('VIKAS AWASTHI','CIPS','Lecturer','cips','image15.jpeg'),
    ('VIDHI NIGAM','CIPS','Lecturer','cips','image16.jpeg'),
    ('SNEHA VERMA','CIPS','Lab Technician','cips',None),
    ('PRINCE MISHRA','DR. BR. AMBEDKAR PHARMACY COLLEGE','Lecturer','ambedkar','image17.jpeg'),
    ('SHIVAM PANDEY','DR. BR. AMBEDKAR PHARMACY COLLEGE','Lecturer','ambedkar','image18.jpeg'),
    ('PREMKANT','DR. BR. AMBEDKAR PHARMACY COLLEGE','Lecturer','ambedkar','image19.jpeg'),
    ('ISHANI JAISAWASL','HINDUSTAN POLY FAB','Q.C. Department','hpf',None),
    ('SHAGUN SHUKLA','CAPTAB BIOTECH','Q.A. Department','captab','image20.jpeg'),
    ('JYOTI VERMA','GEEVA LAB PVT. LTD.','Q.A. Department','geeva','image21.jpeg'),
    ('MR. RAJNEESH','HINDUSTAN POLY FAB','Q.A. Department','hpf','image22.jpeg'),
    ('VIKAS KUMAR','HINDUSTAN POLY FAB','Q.A. Department','hpf','image23.jpeg'),
    ('GULSHAN KUMAR','GMH ORGANIC','Q.A. Department','gmh','image24.jpeg'),
    ('ANIKET VERMA','AXA PARENTERAL','Production','axa','image25.jpeg'),
]

# ===================== INDEX =====================
SLIDES = [
    {
        'img': 'images/activities/image2.jpeg',
        'kicker': '🎓 Admissions Open — 2025-26 Batch',
        'title_a': 'Shape Your Future in',
        'title_b': 'Pharmaceutical Science',
        'desc': 'Industry-aligned D.Pharm & B.Pharm programs. Modern labs, expert faculty and a placement record across leading pharma companies.',
        'cta1': ('Apply Now', 'contact.html'),
        'cta2': ('Explore Programs', 'programs.html'),
    },
    {
        'img': 'images/placements/image1.jpeg',
        'kicker': '💼 Placements 2024-25',
        'title_a': '28+ Students Placed in',
        'title_b': 'Top Pharma Companies',
        'desc': 'Hetero Labs, Martin Brown, GMH Organic, AXA Parenteral, Captab Biotec and more — our placement cell turns careers into reality.',
        'cta1': ('View Placements', 'placements.html'),
        'cta2': ('Recruiters', 'placements.html#companies'),
    },
    {
        'img': 'images/activities/image10.jpeg',
        'kicker': '🔬 Modern Laboratories',
        'title_a': 'Hands-On Training,',
        'title_b': 'Real-World Skills',
        'desc': 'Well-equipped pharmaceutics, pharmacology, chemistry and instrumental analysis labs — designed to build job-ready pharmacists.',
        'cta1': ('Our Programs', 'programs.html'),
        'cta2': ('Campus Gallery', 'gallery.html'),
    },
    {
        'img': 'images/activities/image20.jpeg',
        'kicker': '🏥 Beyond the Classroom',
        'title_a': 'Health Camps, Seminars &',
        'title_b': 'Industrial Visits',
        'desc': 'A vibrant campus life with national seminars, free health & eye camps, industrial tours and student festivals throughout the year.',
        'cta1': ('Campus Activities', 'activities.html'),
        'cta2': ('About CIPS', 'about.html'),
    },
]

def slide_html(s, i):
    cta1l, cta1h = s['cta1']
    cta2l, cta2h = s['cta2']
    return f'''<div class="slide{ ' active' if i==0 else '' }" data-slide="{i}">
      <div class="slide-bg" style="background-image:url('{s['img']}')"></div>
      <div class="slide-overlay"></div>
      <div class="container slide-content">
        <div class="slide-kicker"><span class="pulse"></span>{s['kicker']}</div>
        <h2 class="slide-title">{s['title_a']}<br><span class="grad">{s['title_b']}</span></h2>
        <p class="slide-desc">{s['desc']}</p>
        <div class="slide-cta">
          <a href="{cta1h}" class="btn">{cta1l} →</a>
          <a href="{cta2h}" class="btn ghost">{cta2l}</a>
        </div>
      </div>
    </div>'''

slides_markup = '\n'.join(slide_html(s,i) for i,s in enumerate(SLIDES))
dots_markup = ''.join(f'<button class="dot{ " active" if i==0 else "" }" data-go="{i}" aria-label="Slide {i+1}"></button>' for i in range(len(SLIDES)))

index_html = header('index.html','Home') + f"""
<section class="hero-slider" id="heroSlider">
  <div class="slides">
    {slides_markup}
  </div>
  <button class="slider-nav prev" aria-label="Previous">‹</button>
  <button class="slider-nav next" aria-label="Next">›</button>
  <div class="slider-dots">{dots_markup}</div>
  <div class="slider-progress"><span></span></div>
  <div class="hero-floats">
    <div class="float-stat fs-1"><div class="ic">★</div><div><strong>28+</strong><br><span>Placed 2024-25</span></div></div>
    <div class="float-stat fs-2"><div class="ic">🎓</div><div><strong>500+</strong><br><span>Alumni Network</span></div></div>
    <div class="float-stat fs-3"><div class="ic">🏢</div><div><strong>15+</strong><br><span>Industry Partners</span></div></div>
  </div>
  <a href="#why-cips" class="scroll-cue" aria-label="Scroll down"><span></span></a>
</section>

<section id="why-cips" class="achievements">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">🏆 Our Achievements</span>
      <h2>CIPS by the <span class="grad">Numbers</span></h2>
      <p>A decade of pharmacy education excellence — graduates, placements and partnerships that speak for themselves.</p>
    </div>
    <div class="ach-grid" data-reveal>
      <div class="ach"><h3 data-count="500" data-suffix="+">0</h3><p>Students Trained</p></div>
      <div class="ach"><h3 data-count="28" data-suffix="+">0</h3><p>Placed in 2024-25</p></div>
      <div class="ach"><h3 data-count="15" data-suffix="+">0</h3><p>Industry Partners</p></div>
      <div class="ach"><h3 data-count="10" data-suffix="+">0</h3><p>Years of Excellence</p></div>
      <div class="ach"><h3 data-count="45" data-suffix="+">0</h3><p>Faculty &amp; Staff</p></div>
      <div class="ach"><h3 data-count="12" data-suffix="+">0</h3><p>Modern Labs</p></div>
      <div class="ach"><h3>D &amp; B</h3><p>Pharm Programs</p></div>
      <div class="ach"><h3>AKTU</h3><p>&amp; BTE Affiliated</p></div>
      <div class="ach highlight"><h3>Rs.5K–Rs.50K</h3><p>Merit Scholarships</p></div>
    </div>
  </div>
</section>

<section class="pillars">
  <div class="container">
    <div class="section-head light" data-reveal>
      <h2>Pillars of <span class="yellow">Excellence</span></h2>
      <div class="divider"><span></span></div>
      <p>The values and capabilities that define a CIPS pharmacist.</p>
    </div>
    <div class="pillar-grid" data-reveal>
      <div class="pl"><div class="ic">🎓</div><span>Academic Excellence</span></div>
      <div class="pl"><div class="ic">🔬</div><span>Research &amp; Innovation</span></div>
      <div class="pl"><div class="ic">🏛️</div><span>State-of-the-Art Labs</span></div>
      <div class="pl"><div class="ic">🏢</div><span>Modern Infrastructure</span></div>
      <div class="pl"><div class="ic">💊</div><span>Pharma Industry Tie-Ups</span></div>
      <div class="pl"><div class="ic">🤝</div><span>Holistic Development</span></div>
      <div class="pl"><div class="ic">🏥</div><span>Community Health Camps</span></div>
      <div class="pl"><div class="ic">🌐</div><span>Digital Campus</span></div>
      <div class="pl"><div class="ic">💼</div><span>Career Counselling</span></div>
      <div class="pl"><div class="ic">🎤</div><span>Seminars &amp; Workshops</span></div>
      <div class="pl"><div class="ic">📚</div><span>Industrial Training</span></div>
      <div class="pl"><div class="ic">👥</div><span>Strong Alumni Network</span></div>
    </div>
  </div>
</section>

<section class="why-cips-bento">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">✨ Why CIPS</span>
      <h2>A smarter path to a <span class="grad">pharmacy career</span></h2>
      <p>Five strengths that define our learning experience and graduate outcomes.</p>
    </div>
    <div class="bento" data-reveal>
      <div class="b b1 dark"><div class="icon">🎓</div><h3>Industry-Aligned Curriculum</h3><p>Programs co-designed with pharma industry requirements covering pharmaceutics, pharmacology, chemistry, analysis and clinical practice.</p><span class="arrow">↗</span></div>
      <div class="b b2"><div class="icon">🔬</div><h3>Modern Laboratories</h3><p>Well-equipped labs for hands-on training in dispensing, formulation, instrumental analysis and microbiology.</p><span class="arrow">↗</span></div>
      <div class="b b3"><div class="icon">🏭</div><h3>Industrial Visits</h3><p>Regular factory tours — Ikon Pharmacham, Hetero Labs and more.</p><span class="arrow">↗</span></div>
      <div class="b b4"><div class="icon">💼</div><h3>Placement Cell</h3><p>Active placement drives with 28+ students placed in 2024-25.</p><span class="arrow">↗</span></div>
      <div class="b b5"><div class="icon">🏥</div><h3>Outreach Camps</h3><p>Health, eye &amp; awareness camps for community service.</p><span class="arrow">↗</span></div>
    </div>
  </div>
</section>

<section class="place-banner">
  <div class="pb-bg"></div>
  <div class="container pb-inner" data-reveal>
    <div class="pb-head">
      <span class="kicker light">💼 Placement Highlights 2024-25</span>
      <h2>Where Our <span class="yellow">Pharmacists Work</span></h2>
    </div>
    <div class="pb-stats">
      <div class="pbs"><strong>28<sup>+</sup></strong><span>Students Placed</span></div>
      <div class="pbs"><strong>15<sup>+</sup></strong><span>Recruiting Companies</span></div>
      <div class="pbs"><strong>₹4.2L</strong><span>Avg. Salary</span></div>
      <div class="pbs"><strong>100%</strong><span>Placement Assistance</span></div>
    </div>
    <a href="placements.html" class="btn">View All Placements →</a>
  </div>
</section>

<section class="recruiters">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">🤝 Our Recruiters</span>
      <h2>Trusted by <span class="grad">Leading Pharma Companies</span></h2>
      <div class="divider dark"><span></span></div>
    </div>
    <div class="rec-grid" data-reveal>
      <div class="rec">Hetero Labs</div>
      <div class="rec">Martin &amp; Brown</div>
      <div class="rec">GMH Organic</div>
      <div class="rec">AXA Parenteral</div>
      <div class="rec">Captab Biotec</div>
      <div class="rec">Geeva Pharma</div>
      <div class="rec">Star Filtration</div>
      <div class="rec">Hindustan Poly Fab</div>
      <div class="rec">Ikon Pharmacham</div>
      <div class="rec">Glenmark</div>
      <div class="rec">Sun Pharma</div>
      <div class="rec">Cipla</div>
    </div>
  </div>
</section>

<section style="background:#fff">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">💬 Leadership</span>
      <h2>From the <span class="grad">Principal's Desk</span></h2>
    </div>
    <div class="two-col" data-reveal>
      <div class="img-wrap"><img src="images/principal/dr-anupam-chaudhary.png" alt="Dr. Anupam Chaudhary" style="background:linear-gradient(135deg,#e8efec,#f7f9f8);padding:1.5rem"></div>
      <div>
        <span class="kicker" style="background:rgba(245,184,0,.15);color:#b18500">Principal / Dean</span>
        <h3 style="margin-top:.75rem">Dr. Anupam Chaudhary</h3>
        <p style="font-size:1.05rem;color:#3f4e48">"At CIPS, we are committed to nurturing the next generation of pharmacy professionals. Our holistic approach combines rigorous academics, practical training and industrial exposure to ensure our graduates are ready to contribute meaningfully to healthcare and the pharmaceutical industry."</p>
        <ul class="detail-list">
          <li><strong>Qualification</strong> M.Pharm, Ph.D. (Pharm. Chem.)</li>
          <li><strong>Contact</strong> +91 8887691082</li>
          <li><strong>Email</strong> anudotsharma@gmail.com</li>
        </ul>
        <a href="about.html" class="btn dark" style="margin-top:1.5rem">Read More →</a>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">📅 Events</span>
      <h2>Latest <span class="grad">Activities</span></h2>
      <p>Glimpses of seminars, industrial visits, cultural events and outreach programs.</p>
    </div>
    <div class="cards" data-reveal>
"""
# Pick top 3 activities
highlights = [ACTIVITIES[9], ACTIVITIES[0], ACTIVITIES[8]]  # National Seminar, Health Camp, Placement
for a in highlights:
    img = f"images/activities/image{a['imgs'][0]}.jpeg"
    index_html += f"""      <div class="card">
        <div class="card-img"><img src="{img}" alt="{a['name']}" loading="lazy"><span class="chip">AY {a['year']}</span></div>
        <div class="card-body">
          <div class="card-meta"><span>📅 {a['date']}</span><span>👥 {a['students']} students</span></div>
          <h3>{a['name']}</h3>
          <p>{a['desc'][:120]}{'...' if len(a['desc'])>120 else ''}</p>
        </div>
      </div>
"""
index_html += """    </div>
    <div style="text-align:center;margin-top:2.5rem"><a href="activities.html" class="btn dark">View All Activities →</a></div>
  </div>
</section>

<section style="background:#fff">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">📸 Campus</span>
      <h2>Life at <span class="grad">CIPS</span></h2>
      <p>Plantation drives, seminars, cultural events, yoga day, industrial visits and more.</p>
    </div>
    <div class="gallery-grid" data-reveal>
"""
for img in GALLERY_IMGS[:12]:
    index_html += f'      <div class="gitem"><img src="images/gallery/{img}" alt="Gallery" loading="lazy"></div>\n'
index_html += """    </div>
    <div style="text-align:center;margin-top:2.5rem"><a href="gallery.html" class="btn dark">View Full Gallery →</a></div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">🚀 Take the next step</span>
      <h2>Ready to <span class="grad">join CIPS?</span></h2>
      <p>Admissions are open for the 2025-26 batch. Get in touch with us today.</p>
    </div>
    <div style="text-align:center" data-reveal>
      <a href="contact.html" class="btn">Contact Admissions →</a>
      <a href="programs.html" class="btn ghost" style="background:rgba(10,77,60,.08);color:var(--primary);border-color:transparent;margin-left:.5rem">View Programs</a>
    </div>
  </div>
</section>
"""
write('index.html', index_html)

# ===================== ABOUT =====================
about_html = header('about.html','About Us') + """
<section class="page-hero">
  <div class="container">
    <h1>About CIPS</h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → About Us</div>
  </div>
</section>

<section>
  <div class="container">
    <div class="two-col">
      <img src="images/gallery/image10.jpeg" alt="CIPS Campus">
      <div>
        <h3>Our Institution</h3>
        <p>Chaudhary Institute of Pharmaceutical Science (CIPS) is a dedicated pharmacy education institute committed to developing highly skilled and ethical pharmacy professionals. With modern infrastructure, experienced faculty and strong industry connections, we provide an environment where students grow into confident, competent practitioners.</p>
        <p>Our curriculum blends classroom learning with extensive laboratory work, industrial visits, seminars and outreach programs such as health camps, eye camps and community awareness drives.</p>
        <ul class="detail-list">
          <li><strong>Programs:</strong> D.Pharm & B.Pharm</li>
          <li><strong>B.Pharm Affiliation:</strong> Dr. A.P.J. Abdul Kalam Technical University, Lucknow (AKTU)</li>
          <li><strong>D.Pharm Affiliation:</strong> Board of Technical Education, Lucknow U.P.</li>
          <li><strong>Focus:</strong> Industry-ready pharmacy graduates</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section id="affiliations" style="background:#fff;scroll-margin-top:120px">
  <div class="container">
    <div class="section-head" data-reveal><h2>Affiliated Universities</h2><p>Our programs are affiliated with reputed regulatory bodies and universities.</p></div>
    <div class="cards">
      <div class="card">
        <div class="card-img" style="background:linear-gradient(135deg,var(--primary),var(--primary-dark));display:flex;align-items:center;justify-content:center;color:#fff;font-size:2.5rem;font-weight:800;letter-spacing:2px">AKTU</div>
        <div class="card-body">
          <div class="card-meta"><span>🎓 Bachelor of Pharmacy (B.Pharm)</span></div>
          <h3>Dr. A.P.J. Abdul Kalam Technical University</h3>
          <p style="margin-bottom:.5rem">Lucknow, Uttar Pradesh</p>
          <ul class="detail-list" style="margin-top:.5rem">
            <li><strong>Phone:</strong> <a href="tel:+915222771786">0522-2771786</a></li>
            <li><strong>Email:</strong> <a href="mailto:registrar@aktu.ac.in">registrar@aktu.ac.in</a></li>
          </ul>
        </div>
      </div>
      <div class="card">
        <div class="card-img" style="background:linear-gradient(135deg,var(--accent),#a07a0d);display:flex;align-items:center;justify-content:center;color:#fff;font-size:2.5rem;font-weight:800;letter-spacing:2px">BTE</div>
        <div class="card-body">
          <div class="card-meta"><span>🎓 Diploma in Pharmacy (D.Pharm)</span></div>
          <h3>Board of Technical Education</h3>
          <p style="margin-bottom:.5rem">Lucknow, Uttar Pradesh</p>
          <ul class="detail-list" style="margin-top:.5rem">
            <li><strong>Phone:</strong> <a href="tel:+915222630243">0522-2630243</a></li>
            <li><strong>Email:</strong> <a href="mailto:secretarybte@gmail.com">secretarybte@gmail.com</a></li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal style="margin-top:0"><h2>Vision & Mission</h2></div>
    <div class="programs">
      <div class="program"><div class="icon">🎯</div><h3>Our Vision</h3><p>To be a leading pharmacy institute that produces competent, ethical and innovative pharmacy professionals contributing to society and the global healthcare industry.</p></div>
      <div class="program"><div class="icon">🚀</div><h3>Our Mission</h3><p>Deliver quality education combining rigorous academics, modern laboratory practice, industry exposure and value-based learning to build career-ready graduates.</p></div>
      <div class="program"><div class="icon">💎</div><h3>Our Values</h3><p>Integrity, Excellence, Innovation, Compassion, and Service — guiding every aspect of our work and student development.</p></div>
    </div>
  </div>
</section>

<section style="background:#fff">
  <div class="container">
    <div class="section-head" data-reveal><h2>Principal / Dean</h2></div>
    <div class="two-col">
      <img src="images/principal/dr-anupam-chaudhary.png" alt="Dr. Anupam Chaudhary" style="background:linear-gradient(135deg,#e8efec,#f7f9f8);padding:1rem">
      <div>
        <h3>Dr. Anupam Chaudhary</h3>
        <p style="color:var(--accent);font-weight:600;margin-top:-.5rem">Principal / Dean — CIPS</p>
        <p>Dr. Anupam Chaudhary brings decades of academic and research expertise in pharmaceutical chemistry. Under his leadership, CIPS has grown into a vibrant learning community committed to student success.</p>
        <p>"Education at CIPS is not just about textbooks — it's about preparing pharmacists who can think critically, work ethically, and serve communities with skill and care."</p>
        <ul class="detail-list">
          <li><strong>Name:</strong> Dr. Anupam Chaudhary</li>
          <li><strong>Qualification:</strong> M.Pharm, Ph.D. (Pharm. Chem.)</li>
          <li><strong>Contact No:</strong> +91 8887691082</li>
          <li><strong>Email:</strong> <a href="mailto:anudotsharma@gmail.com">anudotsharma@gmail.com</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""
write('about.html', about_html)

# ===================== PROGRAMS =====================
programs_html = header('programs.html','Programs') + """
<section class="page-hero">
  <div class="container">
    <h1>Academic Programs</h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → Programs</div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal><h2>Our Programs</h2><p>Comprehensive pharmacy programs designed for academic depth and industry readiness.</p></div>
    <div class="cards">
      <div class="card">
        <div class="card-img" style="background:linear-gradient(135deg,var(--primary),var(--accent));display:flex;align-items:center;justify-content:center;color:#fff;font-size:3rem">💊</div>
        <div class="card-body">
          <div class="card-meta"><span>⏱ 2 Years</span><span>📚 Diploma</span></div>
          <h3>Diploma in Pharmacy (D.Pharm)</h3>
          <p>A foundation diploma program covering pharmaceutics, pharmacology, pharmaceutical chemistry, and hospital & community pharmacy. Graduates are eligible to register as pharmacists.</p>
        </div>
      </div>
      <div class="card">
        <div class="card-img" style="background:linear-gradient(135deg,var(--accent),var(--primary));display:flex;align-items:center;justify-content:center;color:#fff;font-size:3rem">🧪</div>
        <div class="card-body">
          <div class="card-meta"><span>⏱ 4 Years</span><span>📚 Bachelor's</span></div>
          <h3>Bachelor of Pharmacy (B.Pharm)</h3>
          <p>An in-depth undergraduate program in pharmaceutical sciences with strong emphasis on research, drug development, manufacturing and quality control.</p>
        </div>
      </div>
      <div class="card">
        <div class="card-img" style="background:linear-gradient(135deg,#a01818,#c81e1e);display:flex;align-items:center;justify-content:center;color:#fff;font-size:3rem">🔬</div>
        <div class="card-body">
          <div class="card-meta"><span>⏱ Workshops</span><span>📚 Skill Programs</span></div>
          <h3>Industrial Training</h3>
          <p>Regular industrial visits and hands-on training programs with leading pharmaceutical companies including HETERO LABS, Martin Brown, and others.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section style="background:#fff">
  <div class="container">
    <div class="section-head" data-reveal><h2>What You'll Learn</h2></div>
    <div class="programs">
      <div class="program"><div class="icon">⚗️</div><h3>Pharmaceutics</h3><p>Formulation, dosage forms, and the science of making medicines safe and effective.</p></div>
      <div class="program"><div class="icon">🧬</div><h3>Pharmacology</h3><p>Drug action, metabolism, therapeutic applications and adverse drug reactions.</p></div>
      <div class="program"><div class="icon">⚗️</div><h3>Pharm. Chemistry</h3><p>Synthesis, analysis and quality control of active pharmaceutical ingredients.</p></div>
      <div class="program"><div class="icon">🏥</div><h3>Hospital & Clinical Pharmacy</h3><p>Patient care, prescription handling and pharmaceutical services in healthcare settings.</p></div>
      <div class="program"><div class="icon">📊</div><h3>Pharm. Analysis & QC</h3><p>Instrumental analysis, validation and quality assurance methods.</p></div>
      <div class="program"><div class="icon">🌿</div><h3>Pharmacognosy</h3><p>Natural products, herbal drugs and standardization of medicinal plants.</p></div>
    </div>
  </div>
</section>
"""
write('programs.html', programs_html)

# ===================== ACTIVITIES =====================
act_html = header('activities.html','Activities') + """
<section class="page-hero">
  <div class="container">
    <h1>Activities & Events</h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → Activities</div>
  </div>
</section>

<section>
  <div class="container">
"""
for a in ACTIVITIES:
    photos = ''.join(
        f'<img src="images/activities/image{n}.jpeg" alt="{a["name"]}" loading="lazy">'
        for n in a['imgs']
    )
    act_html += f"""    <div class="activity">
      <div class="activity-head">
        <h3>{a['name']}</h3>
        <span class="tag">AY {a['year']}</span>
      </div>
      <div class="activity-body">
        <div class="activity-meta"><span>📅 <strong>Date:</strong> {a['date']}</span><span>👥 <strong>Students:</strong> {a['students']}</span></div>
        <p>{a['desc']}</p>
        <div class="activity-photos">{photos}</div>
      </div>
    </div>
"""
act_html += "  </div>\n</section>\n"
write('activities.html', act_html)

# ===================== GALLERY =====================
gal_html = header('gallery.html','Gallery') + """
<section class="page-hero">
  <div class="container">
    <h1>Campus Gallery</h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → Gallery</div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal><h2>Campus Moments</h2><p>Plantation drives, seminars, cultural events, yoga day, industrial visits and more.</p></div>
    <div class="gallery-grid">
"""
for img in GALLERY_IMGS:
    gal_html += f'      <div class="gitem"><img src="images/gallery/{img}" alt="CIPS Gallery" loading="lazy"></div>\n'
gal_html += "    </div>\n  </div>\n</section>\n"
write('gallery.html', gal_html)

# ===================== PLACEMENTS =====================
cats = sorted({p[3] for p in PLACEMENTS})
cat_names = {
    'hetero':'Hetero Labs', 'martin':'Martin Brown', 'star':'Star Filtration',
    'cips':'CIPS', 'ambedkar':'Dr. BR Ambedkar', 'hpf':'Hindustan Poly Fab',
    'captab':'Captab Biotech', 'geeva':'Geeva Lab', 'gmh':'GMH Organic', 'axa':'AXA Parenteral'
}
chips = '<button class="chip active" data-filter="all">All Placements</button>' + ''.join(
    f'<button class="chip" data-filter="{c}">{cat_names.get(c,c)}</button>' for c in cats
)
plc_html = header('placements.html','Placements') + f"""
<section class="page-hero">
  <div class="container">
    <h1>Placements <span style="background:linear-gradient(90deg,var(--accent),var(--accent-2));-webkit-background-clip:text;background-clip:text;color:transparent">2024-25</span></h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → Placements</div>
  </div>
</section>

<section class="ribbon">
  <div class="container">
    <div class="stats-grid">
      <div class="stat"><h3 data-count="28" data-suffix="+">0</h3><p>Students Placed</p></div>
      <div class="stat"><h3 data-count="10" data-suffix="+">0</h3><p>Recruiting Companies</p></div>
      <div class="stat"><h3 data-count="5" data-suffix="">0</h3><p>Departments</p></div>
      <div class="stat"><h3 data-count="100" data-suffix="%">0</h3><p>Placement Support</p></div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal><h2>Our Placed Students (2024-25)</h2><p>Filter by recruiting company to see all our successful placements.</p></div>
    <div class="filters">{chips}</div>
    <div class="placement-grid">
"""
for name, company, dept, cat, img in PLACEMENTS:
    initials = ''.join(w[0] for w in name.split()[:2]).upper()
    if img:
        ph = f'<img src="images/placements/{img}" alt="{name}" loading="lazy">'
    else:
        ph = initials
    plc_html += f"""      <div class="placement-card" data-cat="{cat}">
        <div class="ph">{ph}</div>
        <div class="info"><h4>{name}</h4><span class="dept">{dept}</span><div class="company">{company}</div></div>
      </div>
"""
plc_html += "    </div>\n  </div>\n</section>\n"
write('placements.html', plc_html)

# ===================== CONTACT =====================
con_html = header('contact.html','Contact') + """
<section class="page-hero">
  <div class="container">
    <h1>Get in <span style="background:linear-gradient(90deg,var(--accent),var(--accent-2));-webkit-background-clip:text;background-clip:text;color:transparent">Touch</span></h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → Contact</div>
  </div>
</section>

<section>
  <div class="container">
    <div class="contact-grid">
      <div class="contact-info">
        <h3>Contact Information</h3>
        <div class="item"><div class="icon">📞</div><div><h4>College Phone Numbers</h4><p><a href="tel:+917080863309">+91 7080863309</a><br><a href="tel:+919450445967">+91 9450445967</a><br><a href="tel:+919415422392">+91 9415422392</a></p></div></div>
        <div class="item"><div class="icon">✉</div><div><h4>College Email</h4><p><a href="mailto:jitendraayu@gmail.com">jitendraayu@gmail.com</a></p></div></div>
        <div class="item"><div class="icon">👤</div><div><h4>Principal / Dean</h4><p>Dr. Anupam Chaudhary<br>M.Pharm, Ph.D. (Pharm. Chem.)<br><a href="tel:+918887691082">+91 8887691082</a> &middot; <a href="mailto:anudotsharma@gmail.com">anudotsharma@gmail.com</a></p></div></div>
        <div class="item"><div class="icon">📍</div><div><h4>Address</h4><p>Chaudhary Institute of Pharmaceutical Science<br>Vill. &amp; Post – Sherpur, Dhaurahra,<br>Lakhimpur Kheri, Uttar Pradesh</p></div></div>
        <div class="item"><div class="icon">⏰</div><div><h4>Office Hours</h4><p>Mon – Sat: 9:00 AM – 5:00 PM</p></div></div>
      </div>
      <form class="contact-form" onsubmit="event.preventDefault();alert('Thank you! We will get back to you soon.');this.reset();">
        <h3>Send Us a Message</h3>
        <div class="form-group"><label>Your Name</label><input required placeholder="Full name"></div>
        <div class="form-group"><label>Email Address</label><input type="email" required placeholder="you@example.com"></div>
        <div class="form-group"><label>Phone</label><input type="tel" placeholder="+91 ..."></div>
        <div class="form-group"><label>Subject</label><select><option>Admission Enquiry</option><option>Placement Information</option><option>General Enquiry</option><option>Feedback</option></select></div>
        <div class="form-group"><label>Message</label><textarea required placeholder="Your message..."></textarea></div>
        <button type="submit" class="btn" style="width:100%">Send Message</button>
      </form>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">🗺️ Find Us</span>
      <h2>Campus <span class="grad">Location</span></h2>
      <p>Vill. &amp; Post – Sherpur, Dhaurahra, Lakhimpur Kheri, Uttar Pradesh.</p>
    </div>
    <div class="map-wrap" data-reveal>
      <iframe src="https://www.google.com/maps?q=Sherpur+Dhaurahra+Lakhimpur+Kheri&output=embed" loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade" title="CIPS Campus Location"></iframe>
    </div>
  </div>
</section>
"""
write('contact.html', con_html)

# ===================== COMMITTEES =====================
COMMITTEES = [
    {
        'slug':'anti-ragging',
        'name':'Anti-Ragging Cell',
        'icon':'⚖️',
        'mandate':'In compliance with UGC Regulations (2009) and the Supreme Court directives, the Anti-Ragging Cell at CIPS works to prevent, monitor and act against any form of ragging on campus or in hostels. The Cell receives complaints, investigates incidents and recommends action. Ragging in any form is a punishable offence and will not be tolerated at CIPS.',
        'members':[
            ('Mrs. Anupam Chaudhary','Chairman','9451793528'),
            ('Mrs. Akansha Chaudhary','Member','8887822012'),
            ('Mrs. Poonam','Member','9554006797'),
            ('Mrs. Shailly','Member','9140406999'),
            ('Miss Apoorva Chaudhary','Member','9519171717'),
        ],
    },
    {
        'slug':'sc-st',
        'name':'SC / ST Establishment Committee',
        'icon':'🤝',
        'mandate':'Constituted to safeguard the interests of students and staff belonging to Scheduled Caste and Scheduled Tribe communities. The Committee monitors implementation of reservation policies, addresses grievances, and ensures a discrimination-free environment in admissions, examinations, hostel allotment and campus life.',
        'members':[
            ('Mr. Indresh Chaudhary','Chairman','9519171717'),
            ('Mr. Akancha Chaudhary','Member','8887822012'),
            ('Mrs. Poonam','Member','9554006797'),
            ('Mrs. Shailly','Member','9140406999'),
            ('Miss Apoorva Chaudhary','Member','9519171717'),
        ],
    },
    {
        'slug':'gender',
        'name':'Gender Sensitization Cell',
        'icon':'🌸',
        'mandate':'The Cell works to create a safe and respectful campus for students and staff of all genders. It conducts awareness sessions, handles complaints of harassment confidentially, and recommends preventive and corrective measures in line with the Sexual Harassment of Women at Workplace (Prevention, Prohibition and Redressal) Act, 2013.',
        'members':[
            ('Mrs. Anupam Chaudhary','Chairman','9451793528'),
            ('Mrs. Akansha Chaudhary','Member','8887822012'),
            ('Mrs. Poonam','Member','9554006797'),
            ('Mrs. Shailly','Member','9140406999'),
            ('Miss Apoorva Chaudhary','Member','9519171717'),
        ],
    },
]

com_html = header('committees.html','Committees') + """
<section class="page-hero">
  <div class="container">
    <h1>Statutory <span style="background:linear-gradient(90deg,var(--accent),var(--accent-2));-webkit-background-clip:text;background-clip:text;color:transparent">Committees</span></h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → Committees</div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">📜 Governance & Compliance</span>
      <h2>Committees & <span class="grad">Cells</span></h2>
      <p>CIPS maintains the statutory committees mandated by UGC, AICTE and the Government of India to ensure a safe, fair and respectful learning environment for every student and staff member.</p>
    </div>

    <div class="committee-nav">
"""
for c in COMMITTEES:
    com_html += f'      <a href="#{c["slug"]}" class="cnav"><span class="ic">{c["icon"]}</span> {c["name"]}</a>\n'
com_html += "    </div>\n"

for c in COMMITTEES:
    rows = ''.join(
        f'<tr><td>{i+1}.</td><td><strong>{m[0]}</strong></td><td>{m[1]}</td><td><a href="tel:+91{m[2]}">+91 {m[2]}</a></td></tr>'
        for i,m in enumerate(c['members'])
    )
    com_html += f"""
    <article class="committee" id="{c['slug']}" data-reveal>
      <header class="committee-head">
        <span class="ic">{c['icon']}</span>
        <div><h3>{c['name']}</h3><p>Chaudhary Institute of Pharmaceutical Science</p></div>
      </header>
      <div class="committee-body">
        <h4>Mandate</h4>
        <p>{c['mandate']}</p>
        <h4>Members</h4>
        <div class="table-wrap">
          <table class="committee-table">
            <thead><tr><th>S.No.</th><th>Name</th><th>Position</th><th>Contact</th></tr></thead>
            <tbody>{rows}</tbody>
          </table>
        </div>
      </div>
    </article>
"""

com_html += """
    <div class="committee-help" data-reveal>
      <div>
        <h3>Need to file a complaint or raise a concern?</h3>
        <p>Reach out to the Chairman of the relevant committee, or contact the Principal's office. All complaints are treated with strict confidentiality.</p>
      </div>
      <a class="btn" href="contact.html">Contact Office →</a>
    </div>
  </div>
</section>
"""
write('committees.html', com_html)

print('Built',[n for n,_ in NAV])


FACULTY = [
    ('Dr. Jitendra Kumar Chaudhary', 'Ph.D.', '16.5', 'jitendra-kumar-chaudhary.png', 'Chairman'),
    ('Dr. Anupam Sharma', 'Ph.D.', '16.5', 'anupam-sharma.jpg', 'Principal / Dean'),
    ('Mrs. Sakshi Trivedi', 'M. Pharm.', '04', 'sakshi-trivedi.jpg', 'Assistant Professor'),
    ('Mr. Dharmvir Verma', 'M. Pharm.', '04', 'dharmvir-verma.jpg', 'Assistant Professor'),
    ('Mr. Ashutosh Verma', 'M. Pharm.', '04', 'ashutosh-verma.jpg', 'Assistant Professor'),
    ('Mr. Ayush Birla', 'M. Pharm.', '04', 'ayush-birla.jpg', 'Assistant Professor'),
    ('Mrs. Ruchi Singh', 'M. Pharm.', '08', 'ruchi-singh.jpg', 'Assistant Professor'),
    ('Mr. Anurag Shukla', 'M. Pharm.', '03', 'anurag-shukla.jpg', 'Assistant Professor'),
    ('Mr. Gaurav Pathak', 'M. Pharm.', '04', 'gaurav-pathak.jpg', 'Assistant Professor'),
    ('Mrs. Aditi Ray', 'M. Pharm.', '04', 'aditi-ray.jpg', 'Assistant Professor'),
    ('Mrs. Reetu Malik', 'M. Pharm.', '07', 'reetu-malik.jpg', 'Assistant Professor'),
    ('Mrs. Neeti Mishra', 'M. Pharm.', '10', 'neeti-mishra.jpg', 'Assistant Professor'),
    ('Mrs. Soumya Verma', 'M. Pharm.', '05', 'soumya-verma.jpg', 'Assistant Professor'),
    ('Mr. Shubham Verma', 'B. Pharm.', '03', 'shubham-verma.png', 'Lecturer'),
    ('Mr. Shubham Dixit', 'B. Pharm.', '03', 'shubham-dixit.jpg', 'Lecturer'),
    ('Mr. Rahul Kumar', 'B. Pharm.', '05', 'rahul-kumar.jpg', 'Lecturer'),
    ('Mr. Shivam Verma', 'B. Pharm.', '01', 'shivam-verma.jpg', 'Lecturer'),
    ('Mr. Vikas Awasthi', 'B. Pharm.', '01', 'vikas-awasthi.jpg', 'Lecturer'),
    ('Mr. Vikas Saxena', 'B. Pharm.', '01', 'vikas-saxena.jpg', 'Lecturer'),
    ('Mrs. Nitoo Yadav', 'B. Pharm.', '04', 'nitoo-yadav.jpg', 'Lecturer'),
    ('Miss. Purnima Nim', 'B. Pharm.', '02', 'purnima-nim.jpg', 'Lecturer'),
    ('Miss. Prachi Verma', 'B. Pharm.', '01', 'prachi-verma.jpg', 'Lecturer'),
    ('Miss. Vidhi Nigam', 'B. Pharm.', '01', 'vidhi-nigam.jpg', 'Lecturer'),
    ('Mrs. Reshma Parveen', 'B. Pharm.', '04', 'reshma-parveen.jpg', 'Lecturer'),
]

def _fac_group(label, items):
    cards = ''
    for name, qual, exp, photo, role in items:
        cards += f'''      <article class="fac-card" data-reveal>
        <div class="fac-photo"><img src="images/faculty/{photo}" alt="{name}" loading="lazy"></div>
        <div class="fac-info">
          <h3>{name}</h3>
          <p class="fac-role">{role}</p>
          <div class="fac-meta"><span>🎓 {qual}</span><span>📅 {exp} yrs exp.</span></div>
        </div>
      </article>
'''
    return f'''  <div class="fac-group" data-reveal>
    <div class="fac-group-head"><h2>{label}</h2><span class="fac-count">{len(items)} {'member' if len(items)==1 else 'members'}</span></div>
    <div class="fac-grid">
{cards}    </div>
  </div>
'''

leadership = [f for f in FACULTY if f[4] in ('Chairman','Principal / Dean')]
asst_prof = [f for f in FACULTY if f[4]=='Assistant Professor']
lecturers = [f for f in FACULTY if f[4]=='Lecturer']

fac_html = header('faculty.html','Faculty') + f'''
<section class="page-hero">
  <div class="container">
    <h1>Our <span style="background:linear-gradient(90deg,var(--accent),var(--accent-2));-webkit-background-clip:text;background-clip:text;color:transparent">Faculty</span></h1>
    <div class="breadcrumb"><a href="index.html">Home</a> → Faculty</div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="kicker">👩‍🏫 Meet the Team</span>
      <h2>Faculty <span class="grad">Directory</span></h2>
      <p>A dedicated team of {len(FACULTY)} qualified educators and researchers committed to excellence in pharmaceutical education.</p>
    </div>
    <div class="fac-stats" data-reveal>
      <div><strong>{len(FACULTY)}</strong><span>Total Faculty</span></div>
      <div><strong>{len([f for f in FACULTY if f[1]=="Ph.D."])}</strong><span>Ph.D. Holders</span></div>
      <div><strong>{len([f for f in FACULTY if f[1]=="M. Pharm."])}</strong><span>M. Pharm.</span></div>
      <div><strong>{sum(float(f[2]) for f in FACULTY):.0f}+</strong><span>Combined Years</span></div>
    </div>

{_fac_group('Leadership', leadership)}
{_fac_group('Assistant Professors', asst_prof)}
{_fac_group('Lecturers', lecturers)}
  </div>
</section>
'''

write('faculty.html', fac_html)


# ===================== SEO: sitemap.xml + robots.txt =====================
import datetime
today = datetime.date.today().isoformat()
urlset = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for href, _ in NAV:
    priority = '1.0' if href == 'index.html' else '0.8'
    changefreq = 'weekly' if href == 'index.html' else 'monthly'
    urlset.append(f'  <url><loc>{SITE_URL}/{href}</loc><lastmod>{today}</lastmod>'
                  f'<changefreq>{changefreq}</changefreq><priority>{priority}</priority></url>')
urlset.append('</urlset>')
with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(urlset))

robots = f"""User-agent: *
Allow: /
Disallow: /images/faculty/
Disallow: /images/placements/

Sitemap: {SITE_URL}/sitemap.xml
"""
with open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8') as f:
    f.write(robots)

print('Wrote sitemap.xml and robots.txt')
