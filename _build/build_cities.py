"""Standalone local landing pages for each city Protocol serves.
Run from the repo root:  python3 _build/build_cities.py
Rebuilds the existing Tampa / St. Pete / Clearwater URLs too.
"""
import sys, os, json, html, re
sys.path.insert(0, os.path.dirname(__file__))
from industry_shared import split_template, SITE, PHONE, TEL, PHONE_ICON, SCOPE_CSS, SCOPE_JS, FAQ_CSS, scope_section, faq

HEAD, PRE, FOOT = split_template()

# name, slug, county, lede, areas [(name, blurb, businesses)], local note (title, body), faqs, nearby slugs, hero image
CITIES = [
 dict(name="Tampa", slug="commercial-cleaning-tampa", alt="Open-plan commercial office", county="Hillsborough County",
  title="Commercial cleaning in Tampa.",
  lede="After-hours cleaning for Tampa med spas, medical and dental offices, restaurants and professional offices. A written protocol for your space, trained crews, and a direct line to the owner.",
  areas=[
   ("Westshore", "Kennedy Blvd, Westshore Blvd and the office towers around International Plaza.", "Professional suites, medical offices, corporate offices"),
   ("Downtown & Channelside", "Downtown, Water Street and the Channel District.", "Small offices, coworking spaces, street-level businesses"),
   ("Hyde Park & SoHo", "Howard Ave, Swann Ave and the Hyde Park Village area.", "Med spas, salons, boutiques, restaurants"),
   ("Ybor & Seminole Heights", "7th Ave, Florida Ave and the Heights.", "Restaurants, breweries, studios, venues"),
   ("Carrollwood & Westchase", "Dale Mabry, Gunn Hwy, Linebaugh and Sheldon Rd.", "Dental, chiropractic and professional offices"),
   ("South Tampa", "MacDill Ave, Bay to Bay and Gandy Blvd.", "Medical offices, fitness studios, restaurants")],
  note=("Built for Tampa's busiest corridors", "Most Tampa clients can't have a crew on site during business hours, especially in Westshore and Downtown. We clean after close or before open, and the schedule goes into your written protocol so it never shifts on you."),
  faqs=[("Which parts of Tampa do you serve?", "All of Tampa, including Westshore, Downtown, Channelside, Hyde Park, SoHo, Ybor City, Seminole Heights, South Tampa, Carrollwood, Westchase and New Tampa."),
        ("How much does commercial cleaning cost in Tampa?", "It depends on square footage, how often you need service and what's included. After a free walkthrough we send a flat per-visit price with no hidden fees. Our <a href=\"/blog/commercial-cleaning-cost-tampa\">cost guide</a> covers typical ranges.")],
  nearby=["commercial-cleaning-new-tampa", "commercial-cleaning-brandon", "commercial-cleaning-st-petersburg", "commercial-cleaning-lutz"],
  img="https://images.unsplash.com/photo-1577412647305-991150c7d163?auto=format&fit=crop&w=1600&q=80"),

 dict(name="St. Petersburg", short="St. Pete", slug="commercial-cleaning-st-petersburg", alt="Restaurant dining room ready for service", county="Pinellas County",
  title="Commercial cleaning in St. Pete.",
  lede="After-hours cleaning for St. Petersburg med spas, medical and dental offices, restaurants and offices, from Downtown to the Gateway. Same written protocol every visit, and the owner's number in your phone.",
  areas=[
   ("Downtown St. Pete", "Central Ave, Beach Drive and the waterfront.", "Restaurants, med spas, offices, boutiques"),
   ("Edge & Warehouse Arts District", "Grand Central, the Edge District and the Warehouse Arts District.", "Breweries, studios, salons, creative offices"),
   ("Gateway & Carillon", "Roosevelt Blvd, Carillon Pkwy and the I-275 office parks.", "Corporate offices, medical buildings, call centers"),
   ("Tyrone & 66th St", "Tyrone Blvd and the 66th St N corridor.", "Dental offices, gyms, retail, restaurants"),
   ("Old Northeast & 4th St N", "4th St N and the neighborhoods around it.", "Medical and professional offices, cafés"),
   ("The beaches", "St. Pete Beach, Treasure Island and Madeira Beach.", "Restaurants, retail, condo common areas")],
  note=("Salt air and sand, handled", "Near the water, entry glass hazes over fast and sand tracks in with every guest. St. Pete protocols put extra time on entry glass, mats and floors, so the room still looks finished by afternoon."),
  faqs=[("Which parts of St. Pete do you serve?", "All of St. Petersburg, including Downtown, the Edge District, Grand Central, the Warehouse Arts District, Old Northeast, Tyrone, the Gateway and Carillon, plus St. Pete Beach and Treasure Island."),
        ("Do you clean restaurants and bars downtown?", "Yes. We come in after your last closer leaves and finish before your opener arrives. See how a night works on our <a href=\"/restaurant-cleaning\">restaurant cleaning page</a>.")],
  nearby=["commercial-cleaning-clearwater", "commercial-cleaning-largo", "commercial-cleaning-tampa"],
  img="/images/commercial-restaurant.jpg"),

 dict(name="Clearwater", slug="commercial-cleaning-clearwater", alt="Clean commercial restroom", county="Pinellas County",
  title="Commercial cleaning in Clearwater.",
  lede="After-hours cleaning for Clearwater medical offices, med spas, restaurants and professional offices, from Downtown to Countryside. A written protocol, trained crews, and the owner reachable directly.",
  areas=[
   ("Downtown Clearwater", "Cleveland St and the blocks around it.", "Offices, restaurants, salons"),
   ("Clearwater Beach", "Mandalay Ave and the beach business strip.", "Restaurants, retail, condo common areas"),
   ("US-19 corridor", "US-19 from Gulf-to-Bay north to Countryside.", "Medical plazas, dental offices, gyms, retail"),
   ("Countryside", "The Countryside area and Enterprise Rd.", "Medical and professional offices, retail"),
   ("Gulf-to-Bay Blvd", "Gulf-to-Bay from Downtown east toward the bay.", "Restaurants, med spas, service businesses"),
   ("Dunedin & Safety Harbor", "Main St in Dunedin and Safety Harbor.", "Restaurants, breweries, boutiques")],
  note=("Beach traffic means beach floors", "Clearwater businesses near the water deal with sand, salt film on glass and heavy foot traffic in season. We schedule extra entry and floor care during the busy months instead of charging you for it later."),
  faqs=[("Which parts of Clearwater do you serve?", "All of Clearwater, including Downtown, Clearwater Beach, Countryside and the US-19 and Gulf-to-Bay corridors, plus Dunedin, Safety Harbor and Palm Harbor."),
        ("Do you clean condo and HOA common areas?", "Yes. Lobbies, hallways, fitness rooms and amenity spaces. See our <a href=\"/blog/property-management-cleaning\">property management guide</a>.")],
  nearby=["commercial-cleaning-largo", "commercial-cleaning-st-petersburg", "commercial-cleaning-tampa"],
  img="/images/commercial-restroom.jpg"),

 dict(name="Wesley Chapel", slug="commercial-cleaning-wesley-chapel", alt="Bright modern dental office", county="Pasco County",
  title="Commercial cleaning in Wesley Chapel.",
  lede="Wesley Chapel is full of new medical buildings, plazas and restaurants. We keep them looking new with after-hours cleaning, a written protocol for your space, and a direct line to the owner.",
  areas=[
   ("Wiregrass Ranch", "The Shops at Wiregrass and the offices around Wiregrass Ranch Blvd.", "Restaurants, retail, med spas, offices"),
   ("Cypress Creek & SR 56", "Tampa Premium Outlets, Cypress Creek Town Center and SR 56.", "Retail, restaurants, fitness studios"),
   ("Bruce B. Downs Blvd", "BBD from SR 56 north through the SR 54 intersection.", "Dental offices, urgent care, plazas"),
   ("The hospital area", "Medical office buildings near AdventHealth Wesley Chapel and BayCare Hospital Wesley Chapel.", "Medical, dental and specialty practices"),
   ("SR 54 corridor", "SR 54 from Wesley Chapel Blvd east toward Zephyrhills.", "Gyms, service businesses, restaurants"),
   ("Seven Oaks & Meadow Pointe", "The plazas serving Seven Oaks, Meadow Pointe and Watergrass.", "Salons, med spas, professional offices")],
  note=("New buildings still need a protocol", "Brand-new construction looks clean on day one, but fresh drywall dust, tile haze and heavy foot traffic catch up fast. If you just opened, we can start with a one-time post-construction clean and roll straight into a recurring protocol."),
  faqs=[("Do you serve Wesley Chapel and the rest of Pasco County?", "Yes. Wesley Chapel, Wiregrass Ranch, Seven Oaks, Meadow Pointe, Lutz, Land O' Lakes and New Tampa are all in our regular service area."),
        ("Can you clean a new office or medical suite before we open?", "Yes. We do one-time post-construction cleans for new suites, then set up recurring service. See our <a href=\"/blog/post-construction-cleaning\">post-construction guide</a>.")],
  nearby=["commercial-cleaning-new-tampa", "commercial-cleaning-lutz", "commercial-cleaning-land-o-lakes"],
  img="https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&w=1600&q=80"),

 dict(name="Lutz", slug="commercial-cleaning-lutz", alt="Clean medical treatment room", county="Hillsborough & Pasco Counties",
  title="Commercial cleaning in Lutz.",
  lede="After-hours cleaning for Lutz medical and dental offices, med spas, restaurants and plazas along Dale Mabry, US-41 and SR 54. A written protocol, trained crews, and the owner's number in your phone.",
  areas=[
   ("Dale Mabry Hwy", "North Dale Mabry from Carrollwood up through Lutz.", "Dental and medical offices, retail, restaurants"),
   ("US-41 (N Florida Ave)", "The US-41 corridor through central Lutz.", "Service businesses, offices, restaurants"),
   ("SR 54 & Sunlake", "SR 54 near Sunlake Blvd and the Pasco line.", "New plazas, gyms, med spas"),
   ("Van Dyke Rd", "Van Dyke Rd near St. Joseph's Hospital-North and Lutz Lake Fern Rd.", "Medical offices, clinics, professional offices"),
   ("Livingston Ave", "Livingston Ave toward New Tampa.", "Dental offices, restaurants, salons")],
  note=("Small offices, same standard", "A lot of Lutz businesses are single suites in a plaza: a dental office, a chiropractor, a salon. You get the same written checklist and signed visit log as a large account, sized and priced for your space."),
  faqs=[("Do you clean small offices in Lutz?", "Yes. Many Lutz accounts are a single suite. We build the checklist around your space and send a flat per-visit price after a free walkthrough."),
        ("Which areas near Lutz do you serve?", "Lutz, Carrollwood, Citrus Park, Land O' Lakes, Wesley Chapel and New Tampa.")],
  nearby=["commercial-cleaning-land-o-lakes", "commercial-cleaning-wesley-chapel", "commercial-cleaning-new-tampa", "commercial-cleaning-tampa"],
  img="https://images.unsplash.com/photo-1704455306251-b4634215d98f?auto=format&fit=crop&w=1600&q=80"),

 dict(name="New Tampa", slug="commercial-cleaning-new-tampa", alt="Modern open office with workstations", county="Hillsborough County",
  title="Commercial cleaning in New Tampa.",
  lede="After-hours cleaning for New Tampa medical offices, med spas, restaurants and office parks along Bruce B. Downs. A written protocol for your space and a direct line to the owner.",
  areas=[
   ("Tampa Palms", "The Tampa Palms business area and Commerce Park Blvd.", "Professional and medical offices"),
   ("Highwoods Preserve", "The Highwoods Preserve office park.", "Corporate and professional offices"),
   ("Bruce B. Downs Blvd", "BBD from Fowler Ave north to the Pasco line.", "Dental offices, restaurants, retail plazas"),
   ("Cross Creek & K-Bar Ranch", "Cross Creek Blvd and Morris Bridge Rd.", "Med spas, fitness studios, salons"),
   ("USF & Fowler Ave", "Fowler Ave and the area around USF.", "Clinics, restaurants, offices")],
  note=("Office parks run on schedules", "Highwoods and Tampa Palms tenants usually need cleaning done after 6 PM and badge-access rules followed. We work around building management's rules and keep every access step in the written protocol."),
  faqs=[("Can you work with our building's after-hours access rules?", "Yes. During onboarding we get your building's access, badge and alarm steps, and they go into the written protocol for every visit."),
        ("Which areas near New Tampa do you serve?", "New Tampa, Tampa Palms, Cross Creek, K-Bar Ranch, the USF area, Wesley Chapel and Lutz.")],
  nearby=["commercial-cleaning-wesley-chapel", "commercial-cleaning-lutz", "commercial-cleaning-tampa"],
  img="https://images.unsplash.com/photo-1718220216044-006f43e3a9b1?auto=format&fit=crop&w=1600&q=80"),

 dict(name="Brandon", slug="commercial-cleaning-brandon", alt="Medical office waiting room", county="Hillsborough County",
  title="Commercial cleaning in Brandon.",
  lede="After-hours cleaning for Brandon medical plazas, dental offices, med spas, restaurants and offices along SR 60 and Lumsden. A written protocol, trained crews, and the owner reachable directly.",
  areas=[
   ("Brandon Blvd (SR 60)", "SR 60 from I-75 east past Westfield Brandon.", "Restaurants, retail, med spas"),
   ("The hospital area", "Medical buildings near HCA Florida Brandon Hospital.", "Medical, dental and specialty practices"),
   ("Lumsden & Bloomingdale", "Lumsden Rd and Bloomingdale Ave.", "Dental offices, gyms, plazas"),
   ("Causeway Blvd", "Causeway Blvd and the Brandon–Riverview edge.", "Offices, service businesses"),
   ("Valrico & Bloomingdale", "SR 60 east and Bell Shoals Rd.", "Medical offices, salons, restaurants")],
  note=("Busy plazas, shared entries", "Many Brandon practices share a plaza entrance or restroom with neighbors. We agree on exactly what's yours during the walkthrough and write it into the protocol, so nothing gets skipped or double-billed."),
  faqs=[("Which areas around Brandon do you serve?", "Brandon, Valrico, Bloomingdale, Seffner and Riverview."),
        ("Do you clean medical offices near the hospital?", "Yes. See what's on a medical checklist on our <a href=\"/medical-dental-office-cleaning\">medical and dental office page</a>.")],
  nearby=["commercial-cleaning-riverview", "commercial-cleaning-tampa"],
  img="https://images.unsplash.com/photo-1779281887548-f676406dea2f?auto=format&fit=crop&w=1600&q=80"),

 dict(name="Riverview", slug="commercial-cleaning-riverview", alt="Clean dental operatory", county="Hillsborough County",
  title="Commercial cleaning in Riverview.",
  lede="After-hours cleaning for Riverview medical offices, dental practices, restaurants and plazas along Big Bend Rd and US-301. A written protocol for your space and a direct line to the owner.",
  areas=[
   ("Big Bend Rd", "Big Bend Rd from I-75 east to US-301.", "Restaurants, dental offices, retail"),
   ("US-301", "The US-301 corridor through Riverview.", "Plazas, gyms, service businesses"),
   ("The hospital area", "Medical buildings near St. Joseph's Hospital-South.", "Medical and specialty practices"),
   ("Boyette & Bloomingdale", "Boyette Rd and the Bloomingdale area.", "Med spas, salons, professional offices"),
   ("Apollo Beach & Ruskin", "The South Shore communities toward the bay.", "Restaurants, retail, offices")],
  note=("Growing fast means hiring fast", "Riverview businesses are opening faster than reliable cleaners can keep up. You get trained, consistent crews and a written checklist, so a new hire on our side never means a worse clean on yours."),
  faqs=[("Which areas near Riverview do you serve?", "Riverview, Gibsonton, Apollo Beach, Ruskin and Brandon."),
        ("How fast can you start?", "We usually schedule the walkthrough the same week, and the first clean follows within about 5 to 10 business days.")],
  nearby=["commercial-cleaning-brandon", "commercial-cleaning-tampa"],
  img="https://images.unsplash.com/photo-1704455306925-1401c3012117?auto=format&fit=crop&w=1600&q=80"),

 dict(name="Land O' Lakes", slug="commercial-cleaning-land-o-lakes", alt="Modern reception desk and lobby", county="Pasco County",
  title="Commercial cleaning in Land O' Lakes.",
  lede="After-hours cleaning for Land O' Lakes medical and dental offices, med spas, restaurants and plazas along SR 54, US-41 and Collier Pkwy. A written protocol and the owner's number in your phone.",
  areas=[
   ("SR 54 corridor", "SR 54 from US-41 west toward Odessa.", "New plazas, restaurants, gyms"),
   ("Land O' Lakes Blvd (US-41)", "US-41 through central Land O' Lakes.", "Medical and dental offices, service businesses"),
   ("Collier Pkwy", "Collier Pkwy and the plazas along it.", "Med spas, salons, professional offices"),
   ("Connerton & Bexley", "The newer communities north of SR 54.", "New retail, clinics, preschools")],
  note=("Pasco growth, done right", "New Land O' Lakes plazas fill with medical, beauty and fitness tenants that each need a different checklist. We build yours around what your clients actually touch, not a generic office list."),
  faqs=[("Do you serve Land O' Lakes and Odessa?", "Yes. Land O' Lakes, Odessa, Lutz and Wesley Chapel are all in our regular service area."),
        ("Do you clean med spas?", "Yes. See how a treatment room reset works on our <a href=\"/med-spa-cleaning\">med spa cleaning page</a>.")],
  nearby=["commercial-cleaning-lutz", "commercial-cleaning-wesley-chapel"],
  img="https://images.unsplash.com/photo-1758448500688-3ababa93fd67?auto=format&fit=crop&w=1600&q=80"),

 dict(name="Largo", slug="commercial-cleaning-largo", alt="Commercial lobby with reception desk", county="Pinellas County",
  title="Commercial cleaning in Largo.",
  lede="After-hours cleaning for Largo medical offices, dental practices, restaurants and offices along Ulmerton, East Bay and Seminole Blvd. A written protocol, trained crews, and the owner reachable directly.",
  areas=[
   ("Ulmerton Rd", "Ulmerton Rd and the mid-Pinellas office parks.", "Corporate offices, medical buildings"),
   ("The hospital area", "Medical buildings near HCA Florida Largo Hospital.", "Medical, dental and specialty practices"),
   ("East Bay Dr", "East Bay Dr from Seminole Blvd toward US-19.", "Restaurants, retail, gyms"),
   ("Seminole Blvd", "Seminole Blvd through Largo and Seminole.", "Dental offices, salons, plazas"),
   ("Pinellas Park", "Park Blvd and the Gateway edge.", "Offices, service businesses")],
  note=("Mid-Pinellas, in the middle of it", "Largo sits between St. Pete and Clearwater, so it's on our regular routes. That keeps scheduling flexible if you ever need a visit moved or an extra clean before an inspection."),
  faqs=[("Which areas near Largo do you serve?", "Largo, Seminole, Pinellas Park, Belleair and Clearwater."),
        ("Can you add an extra clean before an inspection or event?", "Yes. Ask during the walkthrough, or text the owner when you need one.")],
  nearby=["commercial-cleaning-clearwater", "commercial-cleaning-st-petersburg"],
  img="https://images.unsplash.com/photo-1758448093806-88b2089068ab?auto=format&fit=crop&w=1600&q=80"),
]
BY_SLUG = {c["slug"]: c for c in CITIES}

COMMON_FAQ = [
 ("Do you clean after hours?", "Yes. Early mornings, evenings or weekends, whenever your business is closed. Your times go into your written protocol."),
 ("Is there a long-term contract?", "No. Recurring service is month-to-month with 30 days' written notice to cancel."),
 ("Is there really a free trial clean?", "Yes. New recurring accounts get one free trial clean after a free walkthrough, so you can see the work before you commit."),
]

CSS = """
<style>
.cty-hero{background:var(--soft);position:relative;overflow:hidden;border-bottom:1px solid #e3ecec}
.cty-hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:56px;align-items:center;padding-top:84px;padding-bottom:84px}
@media(max-width:900px){.cty-hero .wrap{grid-template-columns:1fr;gap:32px;padding-top:52px;padding-bottom:56px}}
.cty-hero h1{font-size:clamp(40px,6vw,68px)}
.cty-hero .dots{position:absolute;right:28px;top:28px;width:120px;height:90px;background-image:radial-gradient(var(--sky) 2px,transparent 2.5px);background-size:15px 15px;opacity:.9}
.cty-photo{border-radius:24px;overflow:hidden;aspect-ratio:4/3;box-shadow:0 24px 60px rgba(31,81,89,.16);position:relative}
.cty-photo img{width:100%;height:100%;object-fit:cover;display:block}
.cty-photo .tag{position:absolute;left:16px;bottom:16px;background:#fff;border-radius:999px;padding:8px 14px;font:700 12px var(--sub);letter-spacing:.14em;text-transform:uppercase;color:var(--teal)}
.cty-facts{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:22px;font-size:14px;color:var(--grey)}
.cty-facts span{display:flex;align-items:center;gap:8px}
.cty-facts span::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--teal)}

.cty-areas{padding:92px 0;background:#fff}
.cty-agrid{display:grid;grid-template-columns:.9fr 1.1fr;gap:36px;margin-top:32px;align-items:stretch}
@media(max-width:900px){.cty-agrid{grid-template-columns:1fr;gap:18px}}
.cty-list{display:flex;flex-direction:column;gap:8px}
@media(max-width:900px){.cty-list{flex-direction:row;overflow-x:auto;scrollbar-width:none;padding-bottom:4px}.cty-list::-webkit-scrollbar{display:none}}
.cty-list button{all:unset;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:14px;padding:16px 20px;border-radius:14px;border:1.5px solid #e1eced;font:600 16px var(--body);color:var(--charcoal);background:#fff;white-space:nowrap;box-sizing:border-box}
.cty-list button::after{content:"";width:8px;height:8px;border-right:2px solid currentColor;border-top:2px solid currentColor;transform:rotate(45deg);opacity:.4}
@media(max-width:900px){.cty-list button::after{display:none}}
.cty-list button[aria-selected="true"]{background:var(--teal);border-color:var(--teal);color:#fff}
.cty-list button[aria-selected="true"]::after{opacity:1}
.cty-list button:focus-visible{outline:3px solid var(--sky);outline-offset:2px}
.cty-card{background:var(--mist);border-radius:24px;padding:36px;position:relative;overflow:hidden;min-height:260px;display:flex;flex-direction:column}
.cty-card .pin{width:44px;height:44px;border-radius:50%;background:var(--teal);display:grid;place-items:center;margin-bottom:18px}
.cty-card .pin svg{width:22px;height:22px;stroke:#fff;fill:none;stroke-width:2}
.cty-card h3{margin:0 0 8px;font-size:30px}
.cty-card p{margin:0 0 18px;font-size:17px}
.cty-card .who{margin-top:auto;padding-top:18px;border-top:1px solid #cfe5e7;font-size:15px}
.cty-card .who b{display:block;font:700 12px var(--sub);letter-spacing:.16em;text-transform:uppercase;color:var(--teal);margin-bottom:6px}
.cty-card .ring{position:absolute;right:-60px;top:-60px;width:220px;height:220px;border-radius:50%;border:2px dashed #b9d9dc;opacity:.7}
.cty-fade{animation:ctyF .3s ease}@keyframes ctyF{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:none}}

.cty-niche{padding:92px 0;background:var(--soft)}
.cty-ngrid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:30px}
@media(max-width:980px){.cty-ngrid{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.cty-ngrid{grid-template-columns:1fr}}
.cty-n{background:#fff;border-radius:20px;padding:26px;text-decoration:none;color:inherit;border:1.5px solid transparent;transition:border-color .2s,transform .2s;display:flex;flex-direction:column}
.cty-n:hover{border-color:var(--teal);transform:translateY(-3px)}
.cty-n .k{font:700 11px var(--sub);letter-spacing:.16em;text-transform:uppercase;color:var(--teal)}
.cty-n h4{margin:10px 0 8px;font-size:21px}
.cty-n p{margin:0 0 16px;font-size:15px;color:var(--grey)}
.cty-n .go{margin-top:auto;font:600 14px var(--body);color:var(--teal)}

.cty-note{padding:84px 0;background:var(--teal);color:#fff;position:relative;overflow:hidden}
.cty-note .wrap{display:grid;grid-template-columns:.8fr 1.2fr;gap:48px;align-items:center}
@media(max-width:900px){.cty-note .wrap{grid-template-columns:1fr;gap:16px}}
.cty-note h2{color:#fff}
.cty-note p{font-size:18px;opacity:.94;margin:0}
.cty-note .eyebrow{color:var(--sky)}.cty-note .eyebrow::before{background:var(--sky)}

.cty-steps{padding:92px 0;background:#fff}
.cty-sgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:30px}
@media(max-width:900px){.cty-sgrid{grid-template-columns:1fr}}
.cty-s{padding:28px;border-radius:20px;border:1.5px solid #e3ecec}
.cty-s i{font-style:normal;width:40px;height:40px;border-radius:50%;background:var(--teal);color:#fff;display:grid;place-items:center;font:700 16px var(--sub);margin-bottom:14px}
.cty-s h4{margin:0 0 6px}.cty-s p{margin:0;font-size:15px;color:var(--grey)}

.cty .sp-wrap{padding:92px 0;background:var(--soft)}
.cty .ind-faq{padding:84px 0 40px;background:#fff}
.cty-near{padding:20px 0 92px;background:#fff}
.cty-near .chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.cty-near a{padding:11px 18px;border-radius:999px;border:1.5px solid #cfe3e5;text-decoration:none;color:var(--teal);font:600 14px var(--body)}
.cty-near a:hover{background:var(--teal);color:#fff;border-color:var(--teal)}
""" + SCOPE_CSS + FAQ_CSS + "</style>"

PIN = '<svg viewBox="0 0 24 24"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>'


def build(c):
    name = c["name"]; short = c.get("short", name)
    url = f"{SITE}/{c['slug']}"
    title = f"Commercial Cleaning in {name}, FL | Protocol Facility Services"
    desc = (f"After-hours commercial cleaning in {name}, FL for medical and dental offices, med spas, restaurants and offices. "
            "Written protocol, trained crews, free walkthrough and trial clean.")
    if len(desc) > 160:
        desc = f"Commercial cleaning in {name}, FL for medical offices, med spas, restaurants and offices. Written protocol, free walkthrough and trial clean."
    faqs = c["faqs"] + COMMON_FAQ
    strip = lambda t: re.sub(r"<[^>]+>", "", t)
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": f"Commercial cleaning in {name}, FL", "serviceType": "Commercial cleaning",
         "url": url, "description": desc, "provider": {"@id": f"{SITE}/#business"},
         "areaServed": {"@type": "City", "name": f"{name}, FL"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Service Areas", "item": SITE + "/service-areas"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url}]}]}
    head = HEAD
    head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", head, count=1)
    for prop in ['name="description"', 'property="og:description"']:
        head = re.sub(r'(<meta ' + prop + r' content=")[^"]*', lambda m: m.group(1) + html.escape(desc), head, count=1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(title), head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head, count=1)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head, count=1)
    og = c['img'] if c['img'].startswith('http') else SITE + c['img']
    head = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og, head, count=1)
    head = re.sub(r'(<meta name="geo.placename" content=")[^"]*', lambda m: m.group(1) + html.escape(name), head, count=1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + "</script>", head, count=1, flags=re.S)

    a0 = c["areas"][0]
    tabs = "\n".join(
        f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" data-i="{i}">{html.escape(a[0])}</button>'
        for i, a in enumerate(c["areas"]))
    areas_json = json.dumps([{"n": a[0], "d": a[1], "w": a[2]} for a in c["areas"]])
    facts = "".join(f"<span>{html.escape(a[0])}</span>" for a in c["areas"][:4])
    nearby = "\n".join(f'<a href="/{s}">{html.escape(BY_SLUG[s]["name"])}</a>' for s in c["nearby"] if s in BY_SLUG)
    nearby += '\n<a href="/service-areas">All service areas</a>'

    main = f"""
<main class="cty">
<section class="cty-hero">
  <div class="dots" aria-hidden="true"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Commercial Cleaning · {html.escape(name)}, FL</span>
      <h1>{html.escape(c['title'])}</h1>
      <p class="lede">{html.escape(c['lede'])}</p>
      <div class="btn-row">
        <a class="btn primary" href="#scope">Book a free walkthrough</a>
        <a class="btn outline" href="{TEL}">{PHONE_ICON}{PHONE}</a>
      </div>
      <div class="cty-facts">{facts}</div>
    </div>
    <div class="cty-photo reveal d1">
      <img src="{c['img']}" alt="{html.escape(c.get('alt','Professionally cleaned commercial space'))}" loading="eager">
      <span class="tag">Serving {html.escape(short)} · {html.escape(c['county'])}</span>
    </div>
  </div>
</section>

<section class="cty-areas">
  <div class="wrap">
    <div class="reveal" style="max-width:660px">
      <span class="eyebrow">Where we clean</span>
      <h2>Across {html.escape(short)}.</h2>
      <p class="lede">Pick an area to see the kinds of businesses we clean there.</p>
    </div>
    <div class="cty-agrid reveal d1">
      <div class="cty-list" role="tablist" aria-label="Areas in {html.escape(name)}">
{tabs}
      </div>
      <div class="cty-card" role="tabpanel" aria-live="polite">
        <div class="ring" aria-hidden="true"></div>
        <div id="ctyCard"><div class="pin">{PIN}</div><h3>{html.escape(a0[0])}</h3><p>{html.escape(a0[1])}</p>
        <div class="who"><b>Who we clean for here</b>{html.escape(a0[2])}</div></div>
      </div>
    </div>
  </div>
</section>

<section class="cty-niche">
  <div class="wrap">
    <div class="reveal" style="max-width:660px">
      <span class="eyebrow">Who we clean for</span>
      <h2>Built for businesses where clean is the product.</h2>
    </div>
    <div class="cty-ngrid reveal d1">
      <a class="cty-n" href="/med-spa-cleaning"><span class="k">Med spas</span><h4>Treatment rooms, reset nightly</h4><p>Beds, counters, glass and every surface your clients touch.</p><span class="go">Med spa cleaning →</span></a>
      <a class="cty-n" href="/medical-dental-office-cleaning"><span class="k">Medical &amp; dental</span><h4>Inspection-ready practices</h4><p>A checklist for every zone and a signed log each night.</p><span class="go">Medical office cleaning →</span></a>
      <a class="cty-n" href="/restaurant-cleaning"><span class="k">Restaurants</span><h4>The after-close reset</h4><p>Dining room, bar, restrooms and entry, ready by open.</p><span class="go">Restaurant cleaning →</span></a>
      <a class="cty-n" href="/commercial"><span class="k">Offices &amp; more</span><h4>Every other facility</h4><p>Offices, gyms, retail, coworking and common areas.</p><span class="go">All commercial cleaning →</span></a>
    </div>
  </div>
</section>

<section class="cty-note">
  <div class="wrap">
    <div><span class="eyebrow">{html.escape(name)} notes</span><h2>{html.escape(c['note'][0])}</h2></div>
    <p>{html.escape(c['note'][1])}</p>
  </div>
</section>

<section class="cty-steps">
  <div class="wrap">
    <div class="reveal" style="max-width:660px"><span class="eyebrow">How it works</span><h2>Three steps. No friction.</h2></div>
    <div class="cty-sgrid reveal d1">
      <div class="cty-s"><i>1</i><h4>Tell us about your facility</h4><p>Use the form below, call or text. Square footage, hours and what matters most.</p></div>
      <div class="cty-s"><i>2</i><h4>Free walkthrough</h4><p>We respond within 24 hours and walk your space, usually the same week.</p></div>
      <div class="cty-s"><i>3</i><h4>Your written protocol</h4><p>A checklist for your space, a flat per-visit price, and a free trial clean to start.</p></div>
    </div>
  </div>
</section>

{scope_section(page_key="cty", eyebrow=f"{html.escape(name)} walkthrough", title="Tell us about your space.",
   intro="Tap the areas you need covered and how often. Your request goes out with your choices, so we arrive with a plan.",
   areas=["Offices & desks", "Reception & lobby", "Restrooms", "Treatment or exam rooms", "Dining room & bar", "Break room & kitchen", "Floors", "Glass & entry"],
   facility=f"Commercial ({name})")}

<section class="ind-faq">
  <div class="wrap" style="max-width:860px">
    <span class="eyebrow">Questions</span>
    <h2 style="margin-bottom:10px">Commercial cleaning in {html.escape(short)}: common questions.</h2>
    {faq(faqs)}
  </div>
</section>

<section class="cty-near">
  <div class="wrap" style="max-width:860px">
    <span class="eyebrow">Nearby</span>
    <div class="chips">
{nearby}
    </div>
  </div>
</section>
</main>
"""
    js = """
<script>
(function(){
  var A=""" + areas_json + """,card=document.getElementById('ctyCard'),tabs=[].slice.call(document.querySelectorAll('.cty-list [role=tab]')),pin=card.querySelector('.pin').outerHTML;
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;');}
  function sel(t,focus){var a=A[+t.dataset.i];tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;});
    card.innerHTML=pin+'<h3>'+esc(a.n)+'</h3><p>'+esc(a.d)+'</p><div class="who"><b>Who we clean for here</b>'+esc(a.w)+'</div>';
    card.classList.remove('cty-fade');void card.offsetWidth;card.classList.add('cty-fade');if(focus)t.focus();}
  tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t);});
    t.addEventListener('keydown',function(e){var d=/Right|Down/.test(e.key)?1:/Left|Up/.test(e.key)?-1:0;if(d){e.preventDefault();sel(tabs[(i+d+tabs.length)%tabs.length],true);}});});
})();
</script>"""
    out = head + CSS + PRE + main + FOOT
    out = out.replace("</body>", SCOPE_JS + js + "\n</body>", 1)
    open(f"{c['slug']}.html", "w", encoding="utf-8").write(out)
    print("wrote", c["slug"])


if __name__ == "__main__":
    for c in CITIES:
        build(c)
