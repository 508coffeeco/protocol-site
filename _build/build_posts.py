"""New blog posts, built on the existing blog post shell.
Run from the repo root:  python3 _build/build_posts.py
"""
import json, re, html, os
SITE = "https://www.protocolcommercialcleaning.com"
DATE = "2026-12-25"
SHELL = open("blog/coworking-cleaning.html", encoding="utf-8").read()
PRE_HEAD = SHELL[:SHELL.index("</head>")]
BODY_PRE = SHELL[SHELL.index("</head>"):SHELL.index('<div class="article-hero">')]
FOOT = SHELL[SHELL.index("<footer>"):]
BACK = '<a href="/blog" class="back-link"><svg class="icn" style="width:14px;height:14px" viewBox="0 0 24 24"><polyline points="15 18 9 12 15 6"></polyline></svg> Back to Blog</a>'

POSTS = []
def post(**k): POSTS.append(k)

post(slug="med-spa-cleaning-checklist", img="https://images.unsplash.com/photo-1797322596063-102b35b3b36a?auto=format&fit=crop&w=1600&q=80", img_alt="Med spa treatment room with a treatment bed and sink",
 tag="Med Spas · Tampa Bay", card_tag="For Med Spa Owners", read="6 min read",
 title="Med Spa Cleaning Checklist: Nightly, Weekly and Monthly",
 meta_title="Med Spa Cleaning Checklist for Tampa Bay Spas | Protocol Facility Services",
 desc="A practical med spa cleaning checklist: what to clean nightly, weekly and monthly in treatment rooms, reception and restrooms, and what your cleaner shouldn't touch.",
 sub="Treatment rooms · Reception · Restrooms · Retail displays",
 body="""
<p>Med spa clients judge cleanliness in seconds. A smudged mirror, dust on a product shelf or a damp restroom counter can undo the experience your providers worked hard to create. This checklist is the one we use as a starting point for med spas across Tampa, St. Pete and Wesley Chapel. Every spa ends up with its own version after a walkthrough.</p>

<h2>Nightly: treatment rooms</h2>
<ul>
<li>Treatment bed surface, frame, base and controls disinfected; rolling stool wiped top to casters</li>
<li>Counters cleared, disinfected and dried; product bottles wiped and returned to their spots</li>
<li>Sinks, faucets and backsplashes cleaned and polished with no water spots</li>
<li>Mirrors and glass streak-free, checked at an angle in the room's own lighting</li>
<li>Door handles, light switches and cabinet pulls disinfected</li>
<li>Floors vacuumed and mopped edge to edge, including under the bed</li>
<li>General trash removed and liners replaced</li>
</ul>
<p>Use a disinfectant registered for the surfaces you're cleaning and follow the label's contact time. Wiping a disinfectant off before it has had time to work is one of the most common mistakes in any clinical space.</p>

<h2>Nightly: reception and restrooms</h2>
<ul>
<li>Front desk, check-in tablet, card reader and pens wiped</li>
<li>Entry glass and door push plates cleaned</li>
<li>Seating arms and side tables disinfected</li>
<li>Restroom toilets, sinks and fixtures disinfected; mirrors polished; dispensers refilled</li>
<li>Restroom floors mopped last, with restroom-only mops and cloths</li>
</ul>

<h2>Weekly</h2>
<ul>
<li>Retail shelves dusted shelf by shelf, with products lifted and wiped underneath</li>
<li>Baseboards and door frames wiped</li>
<li>Chair bases and table legs in reception</li>
<li>Staff break room fridge and microwave exteriors</li>
<li>Restroom grout and corners detailed. Tampa Bay humidity makes this a weekly job, not a monthly one</li>
</ul>

<h2>Monthly</h2>
<ul>
<li>Air vents, return grilles and light fixtures. Clients lying on a treatment bed look straight up at them</li>
<li>High ledges, picture frames and wall art</li>
<li>Interior windows and full glass partitions</li>
<li>Upholstered seating vacuumed</li>
</ul>

<h2>What your cleaning company should not handle</h2>
<p>Sharps containers and regulated medical waste stay with your licensed disposal vendor. Clinical devices, injectables and anything covered by your providers' own infection-control procedures stay with your team. A good cleaner cleans around them and says so in writing, so there's no confusion about who owns what.</p>

<h2>Make it a protocol, not a favor</h2>
<p>The difference between a spa that always looks ready and one that doesn't is rarely effort. It's whether the steps are written down and followed the same way every visit. Ask any cleaner you're considering for a written checklist for your rooms and a record of each visit.</p>
<p>See how we approach it on our <a href="/med-spa-cleaning">med spa cleaning page</a>, or <a href="/contact">book a free walkthrough</a>.</p>
""",
 faqs=[("How often should a med spa be cleaned?", "Treatment rooms, reception and restrooms should be cleaned every day the spa is open, with weekly and monthly detail tasks on a written schedule."),
       ("Do commercial cleaners handle sharps at a med spa?", "No. Sharps and regulated medical waste should stay with a licensed medical waste vendor. Commercial cleaners clean around those containers.")],
 related=[("/med-spa-cleaning", "Med Spa Cleaning"), ("/blog/humidity-mildew-commercial-restrooms", "Humidity, Mildew and Your Restrooms")])

post(slug="restaurant-front-of-house-inspection-ready", img="/images/commercial-restaurant.jpg", img_alt="Clean restaurant dining room with bar seating",
 tag="Restaurants · Florida", card_tag="For Restaurant Owners", read="6 min read",
 title="Keeping Your Restaurant's Front of House Inspection-Ready in Florida",
 meta_title="Restaurant Front of House Cleaning for Florida Inspections | Protocol Facility Services",
 desc="How Tampa Bay restaurants keep the dining room, bar, restrooms and entry inspection-ready every day, and what to hand off to an overnight cleaning crew.",
 sub="Dining rooms · Bars · Restrooms · Entries",
 body="""
<p>In Florida, most restaurants are inspected by the Division of Hotels and Restaurants within the Department of Business and Professional Regulation (DBPR). Restaurants it licenses get between one and four unannounced inspections a year, which means the only reliable way to be ready is to be ready every day. Kitchen food safety is your team's job. The front of house is where an overnight cleaning crew can take a lot off your closers' plates.</p>

<h2>The spots that slip first</h2>
<p>After years of working in restaurants and now cleaning them, these are the places we see fall behind most often:</p>
<ul>
<li><strong>Restroom floors and drains.</strong> A quick mop at close doesn't touch the buildup in grout and around floor drains.</li>
<li><strong>Under booths and banquettes.</strong> Crumbs and spills collect where nobody looks during service.</li>
<li><strong>Bar mats and the floor under them.</strong> If the mats aren't lifted, the floor underneath never gets cleaned.</li>
<li><strong>High-dust areas.</strong> Vents, light fixtures, ledges and the top of the back bar.</li>
<li><strong>Entry glass and the host stand.</strong> The first thing every guest and inspector sees.</li>
</ul>

<h2>A nightly front-of-house checklist</h2>
<ol>
<li>Restrooms first: fixtures, partitions, locks and flush handles disinfected; floors and drains scrubbed; dispensers refilled.</li>
<li>Dining room: tables, chairs and their legs, booths, high chairs, condiment stations and menus.</li>
<li>Bar: bar top and rail, mats lifted and cleaned, floor drains cleared, cooler doors and glass polished.</li>
<li>Entry and host stand: doors, windows, the stand and the waiting area.</li>
<li>Floors last, from the back of the room to the front door.</li>
</ol>

<h2>Write it down</h2>
<p>A written cleaning schedule does two things. It keeps the work consistent when staff changes, and it gives you something to point to if a question ever comes up. Keep the checklist where your opener can see it was completed.</p>

<h2>What to hand off, and what not to</h2>
<p>An overnight crew is a good fit for the dining room, bar, restrooms, entry and front-of-house floors. Kitchen hoods and grease traps are specialty services with their own certified vendors, and food-contact surfaces in the kitchen should follow your own food safety procedures.</p>
<p>See how a night works on our <a href="/restaurant-cleaning">restaurant cleaning page</a>, including a quick inspection-ready self-check.</p>
""",
 faqs=[("Who inspects restaurants in Florida?", "Most restaurants in Florida are inspected by the Division of Hotels and Restaurants within the Florida Department of Business and Professional Regulation (DBPR)."),
       ("Do restaurant cleaning companies clean kitchen hoods?", "Most front-of-house cleaning companies, including ours, don't. Hoods and grease traps are handled by certified specialty vendors.")],
 related=[("/restaurant-cleaning", "Restaurant Cleaning"), ("/commercial-cleaning-st-petersburg", "Commercial Cleaning in St. Pete")])

post(slug="dental-office-cleaning-checklist", img="https://images.unsplash.com/photo-1598256989800-fe5f95da9787?auto=format&fit=crop&w=1600&q=80", img_alt="Dental operatory with patient chair",
 tag="Dental Offices · Tampa Bay", card_tag="For Practice Managers", read="5 min read",
 title="Dental Office Cleaning: What Your Cleaner Handles and What Your Team Owns",
 meta_title="Dental Office Cleaning Checklist | Protocol Facility Services Tampa Bay",
 desc="A clear split between your dental team's infection control and your cleaning company's nightly checklist, plus what to ask before you hire a cleaner.",
 sub="Operatories · Waiting rooms · Front desk · Restrooms",
 body="""
<p>In a dental practice, two kinds of cleaning happen every day: clinical infection control between patients, done by your team, and environmental cleaning after hours, done by your cleaning company. Practices run into trouble when nobody has written down where one ends and the other begins.</p>

<h2>What your clinical team owns</h2>
<ul>
<li>Instruments and sterilization</li>
<li>Dental chairs, delivery units, lights and other clinical equipment between patients</li>
<li>Barriers and surface wipe-downs between appointments</li>
<li>Sharps and regulated medical waste, picked up by a licensed vendor</li>
</ul>

<h2>What your cleaning company should own</h2>
<ul>
<li>Operatory counters, sinks, cabinet pulls, light switches and door handles</li>
<li>Operatory floors, with mops and cloths used only in clinical rooms</li>
<li>Waiting room seating, side tables, check-in surfaces and entry glass</li>
<li>Front desk counters, card readers and shared phones</li>
<li>Restrooms, including fixtures, partitions, dispensers and floors</li>
<li>Staff break room, hallways and general trash</li>
</ul>

<h2>Five questions to ask a cleaning company</h2>
<ol>
<li>Do you use color-coded cloths so restroom cloths never touch an operatory?</li>
<li>Will you give us a written checklist for each zone?</li>
<li>Do you leave a record of each visit?</li>
<li>What do you not touch? (The answer should include clinical equipment and regulated waste.)</li>
<li>Who do I call at 7 AM if something was missed?</li>
</ol>

<h2>Put the split in writing</h2>
<p>The simplest fix is a one-page scope that lists what the cleaning company does in each zone and what stays with your team. It prevents gaps and stops two people from doing the same job.</p>
<p>See our zone-by-zone checklist on the <a href="/medical-dental-office-cleaning">medical and dental office cleaning page</a>.</p>
""",
 faqs=[("Should a cleaning company clean dental chairs?", "Dental chairs and other clinical equipment are usually cleaned by the dental team as part of infection control between patients. The cleaning company handles the room around them."),
       ("How often should a dental office be cleaned?", "Most dental offices need environmental cleaning every day they see patients, usually after hours.")],
 related=[("/medical-dental-office-cleaning", "Medical & Dental Office Cleaning"), ("/blog/medical-office-cleaning", "Medical Office Cleaning in Tampa")])

post(slug="switching-commercial-cleaning-companies", img="https://images.unsplash.com/photo-1781637590564-01c65dbf2039?auto=format&fit=crop&w=1600&q=80", img_alt="Cleaner vacuuming a commercial office",
 tag="Hiring a Cleaner · Tampa Bay", card_tag="For Business Owners", read="5 min read",
 title="How to Switch Commercial Cleaning Companies Without a Gap in Service",
 meta_title="How to Switch Commercial Cleaning Companies | Protocol Facility Services",
 desc="A step-by-step plan for Tampa Bay businesses changing cleaning companies: check your contract, set the scope, overlap the start date and avoid a dirty week.",
 sub="Contracts · Scope · Keys and alarms · First week",
 body="""
<p>Most businesses put up with a cleaner who isn't working out for months longer than they should, mostly because switching feels like a hassle. It doesn't have to be. Here's how to change companies without a single night where nobody shows up.</p>

<h2>1. Check your current agreement</h2>
<p>Look for the notice period (often 30 days), any auto-renewal date and what happens to supplies or equipment the company keeps on site. Write down the last day you're committed to.</p>

<h2>2. Write down what's actually going wrong</h2>
<p>Missed restrooms, a different person every week, no one answering the phone. This list becomes your scope for the next company, so the same problems don't follow you.</p>

<h2>3. Get walkthroughs before you give notice</h2>
<p>A good company will walk your space, give you a written checklist and a flat price before you commit. Ask each one how they handle a missed task and how fast they respond.</p>

<h2>4. Overlap the start date</h2>
<p>Schedule the new company's first clean for the day after your current service ends, or even a day before. Never leave a gap. If the new company offers a trial clean, schedule it during your notice period so you can compare.</p>

<h2>5. Hand off access properly</h2>
<p>Collect keys and fobs from the old company, change alarm codes if needed and give the new company access in writing. Ask how they store access details.</p>

<h2>6. Walk the space after the first week</h2>
<p>Do a quick walkthrough with the new company after the first few visits and adjust the checklist. Small changes early prevent big frustrations later.</p>
<p>Ready to compare? <a href="/contact">Book a free walkthrough</a>. New recurring accounts get a free trial clean, which makes the overlap easy.</p>
""",
 faqs=[("How much notice do I give my cleaning company?", "Check your agreement. Thirty days' written notice is common for month-to-month commercial cleaning."),
       ("Can I try a new cleaning company before switching?", "Many companies, including ours, offer a trial clean for new recurring accounts. Schedule it during your notice period.")],
 related=[("/blog/what-to-look-for-commercial-cleaning", "What to Look For in a Commercial Cleaner"), ("/blog/commercial-cleaning-cost-tampa", "Commercial Cleaning Cost in Tampa")])

post(slug="humidity-mildew-commercial-restrooms", img="/images/commercial-restroom.jpg", img_alt="Clean commercial restroom with stalls",
 tag="Restrooms · Tampa Bay", card_tag="For Facility Managers", read="5 min read",
 title="Humidity, Mildew and Your Commercial Restrooms: A Tampa Bay Guide",
 meta_title="Preventing Mildew in Commercial Restrooms in Tampa Bay | Protocol Facility Services",
 desc="Why Tampa Bay restrooms pick up mildew fast, where it starts, and the cleaning schedule that keeps grout, corners and vents clean through the humid months.",
 sub="Grout · Corners · Vents · Floors",
 body="""
<p>Tampa Bay humidity is hard on restrooms. Even in air-conditioned buildings, restrooms often have weaker airflow and more moisture than the rest of the space, and mildew shows up in the same places every time. Customers notice it long before a monthly deep clean gets to it.</p>

<h2>Where it starts</h2>
<ul>
<li>Grout lines along the base of walls and around floor drains</li>
<li>Caulk around sinks, toilets and urinals</li>
<li>Ceiling corners and exhaust fan grilles</li>
<li>Behind toilets and under sink counters, where mops miss</li>
</ul>

<h2>A schedule that keeps up</h2>
<ul>
<li><strong>Every visit:</strong> fixtures disinfected, floors mopped all the way to the walls and behind fixtures, surfaces dried, dispensers refilled.</li>
<li><strong>Weekly:</strong> grout and floor drains scrubbed, caulk lines detailed, partitions wiped top to bottom.</li>
<li><strong>Monthly:</strong> exhaust fan grilles and vents cleaned, ceiling corners checked, doors and frames washed.</li>
</ul>

<h2>Small changes that help</h2>
<ul>
<li>Make sure the restroom exhaust fan works and runs while the space is occupied.</li>
<li>Fix leaks and running toilets quickly. Standing water feeds mildew.</li>
<li>Dry surfaces after cleaning instead of leaving them wet overnight.</li>
</ul>

<h2>When to call in more help</h2>
<p>Surface mildew on grout and caulk is a cleaning job. Recurring growth on drywall, ceiling tiles or behind walls can point to a moisture problem that needs a building or HVAC professional, not just a cleaner.</p>
<p>Our checklists for every Tampa Bay account put extra time on restroom grout, corners and vents. <a href="/contact">Book a free walkthrough</a> to see yours.</p>
""",
 faqs=[("Why do Florida commercial restrooms get mildew so fast?", "High outdoor humidity, limited airflow in restrooms and surfaces left wet overnight give mildew ideal conditions, especially in grout and caulk."),
       ("How often should commercial restroom grout be scrubbed?", "In Tampa Bay, weekly grout and drain detailing on top of nightly cleaning keeps most restrooms ahead of mildew.")],
 related=[("/commercial-cleaning-tampa", "Commercial Cleaning in Tampa"), ("/blog/med-spa-cleaning-checklist", "Med Spa Cleaning Checklist")])

post(slug="commercial-cleaning-pasco-county", img="https://images.unsplash.com/photo-1577412647305-991150c7d163?auto=format&fit=crop&w=1600&q=80", img_alt="Open-plan commercial office",
 tag="Pasco County · Local Guide", card_tag="Local Guide", read="5 min read",
 title="Commercial Cleaning in Pasco County: Wesley Chapel, Lutz and Land O' Lakes",
 meta_title="Commercial Cleaning in Pasco County, FL | Wesley Chapel, Lutz, Land O' Lakes",
 desc="What growing Pasco County businesses in Wesley Chapel, Lutz and Land O' Lakes should look for in a commercial cleaning company, from new-build dust to plaza schedules.",
 sub="Wesley Chapel · Lutz · Land O' Lakes · New Tampa",
 body="""
<p>Pasco County is one of the fastest-growing parts of Tampa Bay. Along SR 54, SR 56 and Bruce B. Downs Blvd, new medical buildings, plazas and restaurants open every month. That growth creates specific cleaning needs that a generic office cleaner often misses.</p>

<h2>New construction needs a different first clean</h2>
<p>Fresh drywall dust settles for weeks after a build-out, and tile and grout haze doesn't come off with a regular mop. If your suite is new, start with a <a href="/blog/post-construction-cleaning">post-construction clean</a>, then move into recurring service.</p>

<h2>Medical is the fastest-growing tenant type</h2>
<p>With AdventHealth Wesley Chapel and BayCare Hospital Wesley Chapel nearby, medical and dental offices fill many new buildings. They need a cleaner who understands the line between clinical infection control and environmental cleaning. See our <a href="/medical-dental-office-cleaning">medical and dental office page</a>.</p>

<h2>Plazas mean shared spaces</h2>
<p>Many Pasco businesses share a plaza entry, corridor or restroom. Agree on exactly what's yours during the walkthrough and get it in writing so nothing is skipped or billed twice.</p>

<h2>What to ask any Pasco cleaning company</h2>
<ul>
<li>Do you regularly service Wesley Chapel, Lutz and Land O' Lakes, or are we at the edge of your route?</li>
<li>Will I get a written checklist and a record of each visit?</li>
<li>Do you work after hours around my schedule?</li>
<li>Who do I contact directly if something is missed?</li>
</ul>

<h2>Areas we serve in Pasco and North Tampa</h2>
<p><a href="/commercial-cleaning-wesley-chapel">Wesley Chapel</a>, <a href="/commercial-cleaning-lutz">Lutz</a>, <a href="/commercial-cleaning-land-o-lakes">Land O' Lakes</a> and <a href="/commercial-cleaning-new-tampa">New Tampa</a> are all in our regular service area. <a href="/contact">Book a free walkthrough</a> and new recurring accounts get a free trial clean.</p>
""",
 faqs=[("Do commercial cleaners serve Wesley Chapel and Land O' Lakes?", "Yes. Protocol Facility Services regularly serves Wesley Chapel, Lutz, Land O' Lakes and New Tampa."),
       ("Do I need a post-construction clean for a new suite?", "Usually, yes. Construction dust and grout haze need a deeper first clean before recurring service starts.")],
 related=[("/commercial-cleaning-wesley-chapel", "Commercial Cleaning in Wesley Chapel"), ("/commercial-cleaning-lutz", "Commercial Cleaning in Lutz")])


def build(p):
    url = f"{SITE}/blog/{p['slug']}"
    strip = lambda t: re.sub(r"<[^>]+>", "", t)
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "url": url,
         "datePublished": DATE, "dateModified": DATE, "image": p["img"] if p["img"].startswith("http") else SITE + p["img"],
         "author": {"@type": "Organization", "name": "Protocol Facility Services"},
         "publisher": {"@id": f"{SITE}/#business"}, "mainEntityOfPage": url},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in p["faqs"]]}]}
    head = PRE_HEAD
    head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(p['meta_title'])}</title>", head, count=1)
    for prop in ['name="description"', 'property="og:description"']:
        head = re.sub(r'(<meta ' + prop + r' content=")[^"]*', lambda m: m.group(1) + html.escape(p["desc"]), head, count=1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(p["meta_title"]), head, count=1)
    head = re.sub(r'(<meta property="og:type" content=")[^"]*', lambda m: m.group(1) + "article", head, count=1)
    og = p['img'] if p['img'].startswith('http') else SITE + p['img']
    head = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og, head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head, count=1)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head, count=1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + "</script>", head, count=1, flags=re.S)
    faq_html = "<h2>Common questions</h2>\n" + "\n".join(f"<h3>{html.escape(q)}</h3>\n<p>{a}</p>" for q, a in p["faqs"])
    related = "\n".join(
        f'      <a href="{h}" style="text-decoration:none;color:inherit">\n      <article class="post-card"><div class="p-body"><span class="p-tag">Related</span><h3>{html.escape(t)}</h3></div></article>\n      </a>'
        for h, t in p["related"])
    body = f"""<div class="article-hero">
  <img src="{p['img']}" alt="{html.escape(p['img_alt'])}" loading="eager">
</div>

<div class="article-wrap">
  {BACK}
  <span class="a-tag">{html.escape(p['tag'])}</span>
  <h1>{html.escape(p['title'])}</h1>
  <div class="a-meta">{html.escape(p['sub'])} · December 2026</div>
{p['body']}
{faq_html}

  <div class="article-cta">
    <h3>Get a free walkthrough</h3>
    <p>Tell us about your space and your schedule. We reply within 24 hours, walk your facility and send a flat per-visit price. New recurring accounts get a free trial clean.</p>
    <a class="btn primary" href="/contact">Request a Free Walkthrough</a>
  </div>
</div>

<section class="related-section">
  <div class="wrap">
    <span class="eyebrow">Keep Reading</span>
    <h2 style="margin-bottom:24px">Related</h2>
    <div class="related-grid">
{related}
    </div>
  </div>
</section>

"""
    open(f"blog/{p['slug']}.html", "w", encoding="utf-8").write(head + BODY_PRE + body + FOOT)
    print("wrote blog/" + p["slug"])


def card(p):
    return f"""      <a href="/blog/{p['slug']}" style="text-decoration:none;color:inherit;display:contents">
      <article class="post-card">
        <div class="p-img" style="overflow:hidden"><img src="{p['img']}" alt="{html.escape(p['img_alt'])}" style="width:100%;height:100%;object-fit:cover" loading="lazy"></div>
        <div class="p-body">
          <span class="p-tag">{html.escape(p['card_tag'])}</span>
          <h3>{html.escape(p['title'])}</h3>
          <p>{html.escape(p['desc'])}</p>
          <div class="meta">December 2026 · {p['read']}</div>
        </div>
      </article>
      </a>
"""


if __name__ == "__main__":
    for p in POSTS:
        build(p)
    # add cards to the top of the blog index (once)
    b = open("blog.html", encoding="utf-8").read()
    new = "".join(card(p) for p in POSTS if f'href="/blog/{p["slug"]}"' not in b)
    if new:
        i = b.index('<article class="post-card">')
        i = b.rindex("<a ", 0, i)
        b = b[:i] + new + "\n" + b[i:]
        open("blog.html", "w", encoding="utf-8").write(b)
        print("blog index updated")
