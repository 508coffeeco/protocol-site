"""Build /free-trial: the QR-code / offer landing page for the free walkthrough + free trial clean.
Run from the repo root:  python3 _build/build_free_trial.py
"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
from industry_shared import *  # noqa

HEAD, PRE, FOOT = split_template()
SLUG = "free-trial"

head = set_head(HEAD, slug=SLUG,
    title="Free Walkthrough + Free Trial Clean | Protocol Facility Services",
    desc="See the clean before you sign. Book a free walkthrough of your Tampa Bay business, and new recurring accounts get their first clean free. No contract to try.",
    service_name="Free Walkthrough and Trial Clean", service_type="Commercial cleaning")
head = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + SITE + "/images/founder-headshot.jpg", head, count=1)

FAQS = [
    ("Is the trial clean really free?",
     "Yes. Businesses looking for recurring service get one full trial clean of the scope we write up at the walkthrough, at no charge. One trial clean per business."),
    ("Do I have to sign anything first?",
     "No. The walkthrough and the trial clean come with no contract. If you like the work, recurring service is month-to-month with 30 days' written notice to cancel."),
    ("How fast can this happen?",
     "We reply within 24 hours and usually walk your space the same week. The trial clean is typically scheduled 5 to 10 business days after the walkthrough."),
    ("I already have a cleaner. Can I still do this?",
     "Yes. We can schedule the trial on a night your current crew is off, so you can compare the two side by side before you decide anything."),
    ("What kinds of businesses is this for?",
     "Offices, medical and dental practices, med spas, restaurants, retail, gyms, and property common areas across Tampa Bay and Pasco County. We clean commercial spaces only."),
    ("Who actually does the walkthrough?",
     "Brenna, the owner. She walks your space, writes the protocol and checks the trial clean herself."),
]

CSS = """<style>
#tcsTrialOv,#tcsTrialLauncher{display:none!important}
.ft-hero{background:linear-gradient(160deg,#1f4f56 0%,#2e6d76 70%);color:#fff;padding:70px 0 80px;position:relative;overflow:hidden}
.ft-hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:center;position:relative;z-index:1}
.ft-hero h1{color:#fff;font-size:clamp(40px,5.6vw,62px)}
.ft-hero h1 em{color:var(--sky);font-style:italic}
.ft-hero .lede{color:#D9EAEC}
.ft-hero .eyebrow{color:var(--sky)}
.ft-chips{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 0}
.ft-chip{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22);border-radius:999px;padding:9px 16px;font-size:14px;color:#fff}
.ft-chip svg{width:16px;height:16px;stroke:var(--sky);fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.ft-card{background:#fff;border-radius:22px;padding:30px 28px;box-shadow:0 30px 70px rgba(0,0,0,.25);color:var(--charcoal)}
.ft-card h3{font-size:26px;margin:0 0 4px}
.ft-card .sub{color:var(--grey);font-size:14.5px;margin:0 0 18px}
.ft-card .row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ft-card .fld{margin-bottom:12px}
.ft-card label{display:block;font-family:var(--sub);font-weight:700;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--teal);margin-bottom:6px}
.ft-card input,.ft-card select{width:100%;padding:13px 14px;border:1.5px solid #d5e5e7;border-radius:12px;font:inherit;font-size:15.5px;background:#fbfdfd;color:var(--charcoal)}
.ft-card input:focus,.ft-card select:focus{outline:none;border-color:var(--teal);background:#fff}
.ft-card .btn{width:100%;padding:16px 24px;font-size:16px;margin-top:6px}
.ft-card .fine{font-size:12.5px;color:var(--grey);text-align:center;margin:12px 0 0;line-height:1.5}
@media(max-width:920px){.ft-hero .wrap{grid-template-columns:1fr;gap:34px}.ft-hero{padding:44px 0 56px}}
@media(max-width:480px){.ft-card .row{grid-template-columns:1fr;gap:0}}

.ft-steps{background:var(--soft)}
.ft-steps-head{max-width:640px;margin-bottom:40px}
.ft-track{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;position:relative}
.ft-track:before{content:"";position:absolute;left:8%;right:8%;top:31px;height:2px;background:repeating-linear-gradient(90deg,var(--sky) 0 10px,transparent 10px 18px)}
.ft-step{position:relative;text-align:left;cursor:pointer;background:none;border:0;padding:0;font:inherit;color:inherit}
.ft-num{width:62px;height:62px;border-radius:50%;background:#fff;border:2px solid var(--sky);display:flex;align-items:center;justify-content:center;font-family:var(--serif);font-weight:700;font-size:22px;color:var(--teal);position:relative;z-index:1;transition:.25s}
.ft-step .free{position:absolute;top:-8px;left:44px;z-index:2;background:var(--teal);color:#fff;font-family:var(--sub);font-weight:800;font-size:10px;letter-spacing:.12em;padding:4px 8px;border-radius:999px}
.ft-step h4{font-size:21px;margin:16px 0 6px}
.ft-step p{font-size:15px;color:var(--grey);line-height:1.55;margin:0}
.ft-step.on .ft-num{background:var(--teal);color:#fff;border-color:var(--teal);transform:scale(1.06)}
.ft-detail{margin-top:34px;background:#fff;border-radius:18px;padding:26px 28px;border:1px solid #e2eeef;display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:start;min-height:120px}
.ft-detail .tag{font-family:var(--sub);font-weight:800;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--teal);background:var(--mist);border-radius:999px;padding:7px 12px;white-space:nowrap}
.ft-detail h5{font-family:var(--serif);font-size:20px;color:var(--teal-dk);margin:0 0 8px}
.ft-detail ul{margin:0;padding-left:18px;color:var(--charcoal);line-height:1.7;font-size:15.5px}
@media(max-width:820px){.ft-track{grid-template-columns:1fr 1fr;row-gap:30px}.ft-track:before{display:none}.ft-detail{grid-template-columns:1fr}}

.ft-proof .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center}
.ft-report{background:#fff;border-radius:20px;box-shadow:0 24px 60px rgba(46,109,118,.16);border:1px solid #e2eeef;overflow:hidden}
.ft-report-top{background:var(--teal-dk,#1f4f56);color:#fff;padding:18px 22px;display:flex;justify-content:space-between;align-items:center;gap:12px}
.ft-report-top b{font-family:var(--serif);font-size:19px}
.ft-report-top small{display:block;color:#cfe5e7;font-size:12.5px;margin-top:2px}
.ft-sample{font-family:var(--sub);font-weight:800;font-size:10px;letter-spacing:.14em;background:rgba(255,255,255,.16);padding:5px 9px;border-radius:999px}
.ft-tabs{display:flex;gap:6px;padding:14px 18px 0;flex-wrap:wrap}
.ft-tab{border:1.5px solid #d5e5e7;background:#fff;border-radius:999px;padding:7px 13px;font:inherit;font-size:13.5px;color:var(--teal);cursor:pointer}
.ft-tab.on{background:var(--teal);border-color:var(--teal);color:#fff}
.ft-list{list-style:none;margin:0;padding:14px 22px 8px}
.ft-list li{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px dashed #e2eeef;font-size:15px;opacity:0;transform:translateY(6px);transition:.35s}
.ft-list li.in{opacity:1;transform:none}
.ft-list li:last-child{border-bottom:0}
.ft-tick{flex:0 0 22px;height:22px;border-radius:50%;background:var(--teal);display:flex;align-items:center;justify-content:center;margin-top:1px}
.ft-tick svg{width:12px;height:12px;stroke:#fff;fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.ft-sign{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 22px 18px;border-top:1px solid #e2eeef;font-size:13px;color:var(--grey)}
.ft-sign i{font-family:var(--serif);font-size:19px;color:var(--teal-dk);font-style:italic}
@media(max-width:920px){.ft-proof .wrap{grid-template-columns:1fr;gap:36px}}

.ft-vs{background:var(--mist)}
.ft-vs-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:30px}
.ft-col{border-radius:18px;padding:28px 26px;background:#fff;border:1px solid #dcebec}
.ft-col.us{background:var(--teal);color:#fff;border-color:var(--teal)}
.ft-col h4{font-size:22px;margin:0 0 14px}
.ft-col.us h4{color:#fff}
.ft-col ul{list-style:none;margin:0;padding:0}
.ft-col li{padding:9px 0 9px 28px;position:relative;font-size:15.5px;line-height:1.5}
.ft-col li:before{content:"";position:absolute;left:4px;top:15px;width:12px;height:2px;background:#b9a9a0}
.ft-col.us li:before{width:12px;height:7px;border:solid var(--sky);border-width:0 0 2.5px 2.5px;transform:rotate(-45deg);background:none;top:13px}
@media(max-width:720px){.ft-vs-grid{grid-template-columns:1fr}}

.ft-owner .wrap{display:grid;grid-template-columns:320px 1fr;gap:50px;align-items:center}
.ft-owner img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:22px}
.ft-owner blockquote{font-family:var(--serif);font-size:clamp(22px,2.8vw,30px);line-height:1.35;color:var(--teal-dk);margin:0 0 16px}
.ft-owner .who{font-family:var(--sub);font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:12px;color:var(--teal)}
@media(max-width:820px){.ft-owner .wrap{grid-template-columns:1fr;gap:28px}.ft-owner img{max-width:300px}}

.ft-faq details{border-bottom:1px solid #e2eeef;padding:18px 0}
.ft-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;font-family:var(--serif);font-size:19px;color:var(--teal-dk)}
.ft-faq summary::-webkit-details-marker{display:none}
.ft-faq summary:after{content:"+";font-family:var(--sans,inherit);color:var(--teal);font-size:22px;line-height:1}
.ft-faq details[open] summary:after{content:"\\2013"}
.ft-faq details p{margin:10px 0 0;color:var(--charcoal);line-height:1.65;max-width:760px}

.ft-final{background:linear-gradient(160deg,#1f4f56,#2e6d76);color:#fff;text-align:center}
.ft-final h2{color:#fff}
.ft-final p{color:#D9EAEC;max-width:560px;margin:0 auto 26px}
.ft-final .btns{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
</style>"""

CHECK = '<svg viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"></polyline></svg>'

def chip(t):
    return f'<span class="ft-chip">{CHECK}{t}</span>'

STEPS = [
    ("1", "Free walkthrough", "We walk your space with you, usually the same week.", True,
     "Walkthrough", "What happens on the walkthrough",
     ["Brenna walks every room with you and notes each surface that matters to your business",
      "We confirm your hours, access, alarm steps and the nights that work",
      "You tell us what your last cleaner kept missing"]),
    ("2", "Your written protocol", "A checklist built for your space and a flat per-visit price.", True,
     "Protocol", "What you get in writing",
     ["A room-by-room checklist: what gets cleaned every visit, weekly and monthly",
      "A flat per-visit price, so there are no surprise invoices",
      "A schedule around your hours, not ours"]),
    ("3", "Free trial clean", "We clean once, exactly to that protocol, at no charge.", True,
     "Trial clean", "How the trial clean works",
     ["One full visit of the scope we wrote, done the way every visit will be done",
      "A signed checklist for the visit, so you can see what was done",
      "Brenna checks the work, then you walk it the next morning"]),
    ("4", "You decide", "Like it? Start recurring service. If not, you owe nothing.", False,
     "Decision", "No pressure either way",
     ["Recurring service is month-to-month, with 30 days' written notice to cancel",
      "Re-clean guarantee: if we miss something, we come back and fix it at no charge",
      "If it isn't a fit, you walk away and owe nothing"]),
]

def steps_html():
    out = []
    for i, (n, h, p, free, *_r) in enumerate(STEPS):
        badge = '<span class="free">FREE</span>' if free else ''
        out.append(f'<button type="button" class="ft-step{" on" if i == 0 else ""}" data-i="{i}"><div class="ft-num">{n}</div>{badge}<h4>{h}</h4><p>{p}</p></button>')
    return "".join(out)

REPORT = {
    "Restrooms": ["Toilets, urinals and partitions disinfected", "Sinks, faucets and mirrors polished, no water spots", "Soap, paper and liners restocked", "Floors scrubbed and drains cleared"],
    "Work areas": ["Desks and counters wiped where cleared", "Door handles, switches and push plates disinfected", "Trash and recycling emptied, liners replaced", "Floors vacuumed and mopped edge to edge"],
    "Break room": ["Counters, sink and backsplash cleaned and dried", "Microwave and fridge fronts wiped", "Tables and chairs wiped down", "Floor mopped"],
    "Entry": ["Entry glass streak-free", "Reception desk and waiting area dusted", "Mats vacuumed, entry floor mopped"],
}

def faq_html():
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQS)

FORM = f"""<div class="ft-card" id="book">
  <h3>Book your free walkthrough</h3>
  <p class="sub">We reply within 24 hours to set a time.</p>
  <form id="ftForm" onsubmit="return false">
    <div class="row">
      <div class="fld"><label for="ftName">Your name *</label><input id="ftName" type="text" required autocomplete="name" placeholder="First &amp; last name"></div>
      <div class="fld"><label for="ftBiz">Business name *</label><input id="ftBiz" type="text" required autocomplete="organization" placeholder="Company"></div>
    </div>
    <div class="row">
      <div class="fld"><label for="ftPhone">Phone *</label><input id="ftPhone" type="tel" required autocomplete="tel" placeholder="(813) 555-0123"></div>
      <div class="fld"><label for="ftEmail">Email</label><input id="ftEmail" type="email" autocomplete="email" placeholder="you@company.com"></div>
    </div>
    <div class="fld"><label for="ftType">Type of business</label><select id="ftType">
      <option>Office / Coworking</option><option>Medical / Dental</option><option>Med Spa / Salon</option><option>Restaurant / Bar</option><option>Retail / Showroom</option><option>Gym / Studio</option><option>Property common areas</option><option>Other commercial space</option></select></div>
    <div class="row">
      <div class="fld"><label for="ftSize">Approx. size</label><select id="ftSize">
        <option>Not sure</option><option>Under 2,500 sq ft</option><option>2,500–5,000 sq ft</option><option>5,000–10,000 sq ft</option><option>10,000+ sq ft</option></select></div>
      <div class="fld"><label for="ftFreq">How often?</label><select id="ftFreq">
        <option>Not sure yet</option><option>Nightly (5+ nights)</option><option>3x a week</option><option>2x a week</option><option>Weekly</option></select></div>
    </div>
    <input type="hidden" id="ftSrc" name="Source" value="website">
    <button type="button" class="btn primary" onclick="var f=tcsBox(this);if(!tcsValid(f))return;tcsSend(f,'Free walkthrough + trial clean request (free-trial page)')">Book my free walkthrough</button>
    <p class="fine">No contract to try. One free trial clean per business, for businesses looking for recurring service.</p>
  </form>
</div>"""

MAIN = f"""
<section class="ft-hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">For Tampa Bay businesses</span>
      <h1>See the clean <em>before</em> you sign.</h1>
      <p class="lede">Book a free walkthrough. If you're looking for recurring cleaning, your first clean is on us. You judge the work in your own space before you commit to anything.</p>
      <div class="ft-chips">{chip("Free walkthrough")}{chip("Free trial clean")}{chip("No contract to try")}{chip("Owner-led")}</div>
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px">
        <a class="btn light" href="#book">Book my free walkthrough</a>
        <a class="btn outline-light" href="{TEL}">{PHONE_ICON} Call or text {PHONE}</a>
      </div>
    </div>
    {FORM}
  </div>
</section>

<section class="ft-steps">
  <div class="wrap">
    <div class="ft-steps-head">
      <span class="eyebrow">How it works</span>
      <h2>Four steps. The first three are free.</h2>
      <p class="lede">Tap a step to see exactly what happens.</p>
    </div>
    <div class="ft-track">{steps_html()}</div>
    <div class="ft-detail" id="ftDetail" aria-live="polite"></div>
  </div>
</section>

<section class="ft-proof">
  <div class="wrap">
    <div>
      <span class="eyebrow">The proof</span>
      <h2>You don't have to take our word for it.</h2>
      <p class="lede">Every visit runs off a written checklist that the crew signs. The trial clean is no different, so you see exactly what was done, room by room, before you spend a dollar.</p>
      <p style="color:var(--grey);font-size:15px;margin-top:14px">Tap a room to see a sample of the checklist your trial is signed against. Yours is written for your space at the walkthrough.</p>
    </div>
    <div class="ft-report">
      <div class="ft-report-top"><div><b>Trial clean checklist</b><small>Your business · Night of your trial</small></div><span class="ft-sample">SAMPLE</span></div>
      <div class="ft-tabs" id="ftTabs"></div>
      <ul class="ft-list" id="ftList"></ul>
      <div class="ft-sign"><span>Crew lead sign-off</span><i>Checked by Brenna</i></div>
    </div>
  </div>
</section>

<section class="ft-vs">
  <div class="wrap">
    <span class="eyebrow">Why we start with a free clean</span>
    <h2>Switching cleaners shouldn't be a gamble.</h2>
    <div class="ft-vs-grid">
      <div class="ft-col"><h4>The usual way</h4><ul>
        <li>Sign an agreement off a quick quote</li><li>Hope the first month goes well</li><li>Find out what they skip after you've paid</li><li>Manage the cleaner yourself</li></ul></div>
      <div class="ft-col us"><h4>The Protocol way</h4><ul>
        <li>A written checklist for your space first</li><li>One full clean free, so you see the work</li><li>Month-to-month after that, no long contract</li><li>One owner to call or text, who checks the work herself</li></ul></div>
    </div>
  </div>
</section>

<section class="ft-owner">
  <div class="wrap">
    <img src="/images/founder-headshot.jpg" alt="Brenna Kerrigan, founder of Protocol Facility Services" loading="lazy">
    <div>
      <span class="eyebrow">Who you'll meet</span>
      <blockquote>“I'd rather show you than sell you. Let me walk your space, write it down, and clean it once. Then you decide.”</blockquote>
      <div class="who">Brenna Kerrigan · Founder &amp; Owner</div>
    </div>
  </div>
</section>

<section class="ft-faq bg-white">
  <div class="wrap" style="max-width:860px">
    <span class="eyebrow">Quick answers</span>
    <h2>Questions before you book</h2>
    {faq_html()}
  </div>
</section>

<section class="ft-final">
  <div class="wrap">
    <h2>Your first clean is on us.</h2>
    <p>Book the walkthrough today. We'll reply within 24 hours and usually see your space the same week.</p>
    <div class="btns"><a class="btn light" href="#book">Book my free walkthrough</a><a class="btn outline-light" href="{TEL}">Call {PHONE}</a></div>
  </div>
</section>
"""

JS = """<script>
(function(){
  var S=%s, R=%s;
  var det=document.getElementById('ftDetail'), steps=[].slice.call(document.querySelectorAll('.ft-step'));
  function show(i){steps.forEach(function(b,j){b.classList.toggle('on',j===i);});var s=S[i];
    det.innerHTML='<span class="tag">'+s[0]+'</span><div><h5>'+s[1]+'</h5><ul>'+s[2].map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul></div>';}
  steps.forEach(function(b,i){b.addEventListener('click',function(){show(i);});});show(0);
  var tabs=document.getElementById('ftTabs'), list=document.getElementById('ftList'), keys=Object.keys(R);
  var tick='<span class="ft-tick"><svg viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"></polyline></svg></span>';
  function room(k){[].forEach.call(tabs.children,function(t){t.classList.toggle('on',t.dataset.k===k);});
    list.innerHTML=R[k].map(function(x){return '<li>'+tick+'<span>'+x+'</span></li>';}).join('');
    [].forEach.call(list.children,function(li,i){setTimeout(function(){li.classList.add('in');},120*i+60);});}
  keys.forEach(function(k){var b=document.createElement('button');b.type='button';b.className='ft-tab';b.dataset.k=k;b.textContent=k;b.onclick=function(){room(k);};tabs.appendChild(b);});
  room(keys[0]);
  try{var src=new URLSearchParams(location.search).get('src');if(src)document.getElementById('ftSrc').value=src;}catch(e){}
})();
</script>""" % (json.dumps([[s[4], s[5], s[6]] for s in STEPS]), json.dumps(REPORT))

out = head + CSS + PRE + MAIN + FOOT
out = out.replace("</body>", JS + "\n</body>", 1)
open(f"{SLUG}.html", "w", encoding="utf-8").write(out)
print("wrote", SLUG + ".html", len(out))
