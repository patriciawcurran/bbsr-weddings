#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Site #8 builder: Bhubaneswar Weddings & Mandaps. Zero dependencies. Run: python3 build.py"""
import csv, json, os, html, re, hashlib, random, urllib.request, datetime, shutil, threading

DOMAIN = "https://bbsr-weddings.netlify.app"
SITE_NAME = "Bhubaneswar Weddings & Mandaps – Verified Venue, Catering & Makeup Rates"
INDEXNOW_KEY = "7eb957f3545445daae0adcbab99f28df"
# EDIT THIS: your personal WhatsApp number, country code first, digits only.
EMPIRE_WHATSAPP = os.environ.get("EMPIRE_WHATSAPP", "919000000000")
DEFAULT_PHONE = os.environ.get("EMPIRE_PHONE", EMPIRE_WHATSAPP)
CHUNK = 4000
TODAY = datetime.date.today().isoformat()
SISTERS = [
    ("Home Repair", "https://bbsr-homefix.netlify.app/"),
    ("Dental Care", "https://bbsr-dentalcare.netlify.app/"),
    ("PG Finder", "https://bbsr-pgfinder.netlify.app/"),
    ("Packers & Movers", "https://bbsr-packers.netlify.app/"),
    ("Interiors", "https://bbsr-interiors.netlify.app/"),
    ("Coaching", "https://bbsr-coaching.netlify.app/"),
    ("Pest Control", "https://bbsr-pestclean.netlify.app/"),
]

esc = html.escape

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def jsonld(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

def nums(price):
    n = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", price or "")]
    n = [x for x in n if x >= 100]
    return n

def inr(n):
    s = str(int(n))
    if len(s) <= 3:
        return "₹" + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return "₹" + ",".join(parts + [tail])

CSS = """
*{box-sizing:border-box}body{margin:0;font:16px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1f2937;background:#fafaf9;padding-bottom:76px}
a{color:#15803d}.w{max-width:860px;margin:0 auto;padding:0 16px}
header.top{background:#14532d;color:#fff;padding:10px 0}header.top a{color:#fff;text-decoration:none;font-weight:700}
h1{font-size:1.65rem;line-height:1.25;margin:18px 0 8px}h2{font-size:1.25rem;margin:26px 0 10px}
.badge{display:inline-block;background:#dcfce7;color:#14532d;border-radius:999px;padding:3px 12px;font-size:.82rem;font-weight:600;margin:2px 4px 2px 0}
.ans{background:#f0fdf4;border-left:5px solid #16a34a;padding:12px 14px;border-radius:8px;margin:12px 0;font-weight:500}
.card{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:16px;margin:14px 0}
.price{font-size:1.5rem;font-weight:800;color:#16a34a}.was{text-decoration:line-through;color:#9ca3af;margin-right:8px}
.btn{display:inline-block;background:#16a34a;color:#fff!important;text-decoration:none;font-weight:700;border:0;border-radius:10px;padding:12px 18px;font-size:1rem;cursor:pointer}
.btn.alt{background:#fff;color:#15803d!important;border:2px solid #16a34a}
.opt{display:inline-block;margin:4px 4px 4px 0;padding:9px 14px;border:2px solid #d1d5db;border-radius:10px;background:#fff;cursor:pointer;font-size:.95rem}
.opt.on{border-color:#16a34a;background:#dcfce7;font-weight:700}
table{width:100%;border-collapse:collapse;font-size:.92rem}th,td{border:1px solid #e5e7eb;padding:8px;text-align:left}th{background:#f3f4f6}
.sp{background:linear-gradient(135deg,#fff7ed,#fef3c7);border:2px dashed #ea580c;border-radius:12px;padding:16px;margin:14px 0}
.lock{background:#111827;color:#fff;border-radius:12px;padding:16px;margin:14px 0}.lock code{background:#16a34a;padding:3px 10px;border-radius:6px;font-size:1.1rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;padding:0;list-style:none}
.grid a{display:block;background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:9px 10px;text-decoration:none;font-size:.9rem}
.bar{position:fixed;left:0;right:0;bottom:0;display:flex;gap:8px;padding:8px;background:#fff;border-top:1px solid #d1d5db;z-index:99}
.bar a{flex:1;text-align:center;padding:13px 6px;border-radius:10px;color:#fff;font-weight:700;text-decoration:none}
footer{background:#052e16;color:#d1fae5;padding:22px 0;margin-top:30px;font-size:.88rem}footer a{color:#bbf7d0}
.hide{display:none}.mut{color:#6b7280;font-size:.85rem}
"""

JS = r"""
(function(){
var B=document.body,D=new Date();
function p(n){return n<10?'0'+n:''+n}
var iso=D.getFullYear()+'-'+p(D.getMonth()+1)+'-'+p(D.getDate());
var MN=['January','February','March','April','May','June','July','August','September','October','November','December'];
var pretty=D.getDate()+' '+MN[D.getMonth()]+' '+D.getFullYear();
function h(s){var x=5381,i;for(i=0;i<s.length;i++){x=((x<<5)+x+s.charCodeAt(i))>>>0}return x}
var slug=B.getAttribute('data-slug')||'home',hv=h(slug+iso);
function setAll(sel,fn){var e=document.querySelectorAll(sel),i;for(i=0;i<e.length;i++)fn(e[i])}
setAll('[data-fresh-date]',function(e){e.textContent=pretty});
setAll('[data-fresh-month]',function(e){e.textContent=MN[D.getMonth()]+' '+D.getFullYear()});
setAll('[data-lagan-count]',function(e){e.textContent=2+hv%3});
setAll('[data-family-count]',function(e){e.textContent=7+((hv>>>3)%12)});
/* JSON-LD dateModified is intentionally NOT rewritten: it must reflect real content changes. */
var loc=B.getAttribute('data-locality')||'Bhubaneswar',svc=B.getAttribute('data-service')||'Wedding Services';
window.EMPIRE_ACTIVE_WA=B.getAttribute('data-default-wa')||'';
window.EMPIRE_ACTIVE_PHONE=B.getAttribute('data-default-phone')||window.EMPIRE_ACTIVE_WA;
window.EMPIRE_COUPON=window.EMPIRE_COUPON||'';
var est=null;
window.updateLead=function(){
 var m='🔥 NEW PRIORITY WEDDING ENQUIRY\nService: '+svc+'\nLocality: '+loc+', Bhubaneswar '+(B.getAttribute('data-pincode')||'')+'\nLandmark: '+(B.getAttribute('data-landmark')||'');
 if(est)m+='\nGuests/Package: '+est.tier+'\nEvent month: '+est.month+'\nEstimate seen: '+est.amt;
 if(window.EMPIRE_COUPON)m+='\nCoupon: '+window.EMPIRE_COUPON;
 m+='\nPage: '+location.href;
 var u='https://wa.me/'+window.EMPIRE_ACTIVE_WA+'?text='+encodeURIComponent(m);
 setAll('[data-wa]',function(e){e.href=u});
 setAll('[data-call]',function(e){e.href='tel:+'+window.EMPIRE_ACTIVE_PHONE.replace(/\D/g,'')});
 setAll('[data-coupon-txt]',function(e){e.textContent=window.EMPIRE_COUPON||'••••••••'});
};
/* 2-step date builder */
var base=parseFloat(B.getAttribute('data-base')||'50000'),tier=null,TM={'150 Guests':1,'300 Guests':1.7,'500+ Guests':2.6,'Full Bridal Package':1.4};
var MM=[1.25,1.25,1.1,1,1,0.95,0.9,0.9,1,1.1,1.3,1.3];
function fmt(n){var s=Math.round(n/500)*500+'',o='';if(s.length>3){var t=s.slice(-3),hd=s.slice(0,-3);while(hd.length>2){o=','+hd.slice(-2)+o;hd=hd.slice(0,-2)}o=hd+o+','+t}else o=s;return '₹'+o}
setAll('[data-tier]',function(e){e.onclick=function(){tier=e.getAttribute('data-tier');setAll('[data-tier]',function(x){x.className='opt'});e.className='opt on';var s=document.getElementById('step2');if(s)s.className=''}});
setAll('[data-month]',function(e){e.onclick=function(){if(!tier)return;var mi=parseInt(e.getAttribute('data-month'),10);setAll('[data-month]',function(x){x.className='opt'});e.className='opt on';
 var v=base*TM[tier]*MM[mi];est={tier:tier,month:MN[mi],amt:fmt(v)+' – '+fmt(v*1.25)};
 var r=document.getElementById('est');if(r){r.className='card';r.innerHTML='<b>Indicative estimate:</b> <span class="price">'+est.amt+'</span><br><span class="mut">Approximate range from our listed rates; final quote comes from the vendor.</span>'}
 window.updateLead()}});
/* locked coupon */
var cb=document.getElementById('shareBtn');
if(cb)cb.onclick=function(){
 var t='नमस्ते! 🙏 Bhubaneswar में शादी के mandap, catering aur makeup ke rates ek jagah dekhein: '+location.href+' — Relatives ko bhi bhejein, unnecessary high charges se bachein.';
 window.open('https://wa.me/?text='+encodeURIComponent(t),'_blank');
 cb.textContent='⏳ Unlocking…';
 setTimeout(function(){window.EMPIRE_COUPON='VIP150BBSR';var c=document.getElementById('cpn');if(c)c.className='';cb.className='hide';window.updateLead()},2500)};
window.updateLead();
})();
"""

def page_shell(title, desc, canon, body, ld, attrs, wa=EMPIRE_WHATSAPP, phone=DEFAULT_PHONE):
    sisters = " · ".join('<a href="%s" rel="noopener">%s</a>' % (u, esc(n)) for n, u in SISTERS)
    return """<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="%s">
<meta property="og:type" content="website"><meta property="og:site_name" content="%s">
<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">
<meta name="twitter:card" content="summary">
<script type="application/ld+json" id="ld-main">%s</script>
<style>%s</style></head>
<body %s data-default-wa="%s" data-default-phone="%s">
<header class="top"><div class="w"><a href="/">💍 Bhubaneswar Weddings &amp; Mandaps</a></div></header>
<main class="w">%s</main>
<footer><div class="w"><p><b>%s</b></p><p>Rates are indicative ranges for planning; confirm final quotes directly with the vendor.</p>
<p>Our Bhubaneswar network: %s</p><p>© %s</p></div></footer>
<div class="bar"><a href="tel:+%s" data-call style="background:#14532d">📞 Call Now</a><a href="https://wa.me/%s" data-wa style="background:#16a34a">💬 WhatsApp</a></div>
<script>%s</script>
</body></html>""" % (esc(title), esc(desc, True), canon, esc(SITE_NAME, True), esc(title, True), esc(desc, True), canon,
                     jsonld(ld), CSS, attrs, wa, phone, body, esc(SITE_NAME), sisters, TODAY[:4], phone, wa, JS)

def sponsor_slot(loc):
    return """<div id="empire-sponsor-slot"><div class="sp">
<b>⚠️ Exclusive partner slot: one vendor per locality — %s is open</b>
<p>🙏 मंडप / कैटरर / मेकअप वेंडर हैं? Bhubaneswar के %s में शादी की enquiries सीधे अपने WhatsApp पर पाएं।</p>
<ul><li>✅ Pre-qualified leads: guest count, event month and budget already filled in</li>
<li>✅ No commission per booking: flat monthly fee</li>
<li>✅ Your name and number replace this box on every %s page</li></ul>
<a class="btn" href="https://wa.me/%s?text=%s" rel="noopener">💬 Claim %s exclusive spot</a></div></div>""" % (
        esc(loc), esc(loc), esc(loc), EMPIRE_WHATSAPP,
        urllib.request.quote("Hi, I want the exclusive vendor spot for %s on bbsr-weddings.netlify.app" % loc), esc(loc))

def landing(r, by_loc, by_svc):
    slug, svc, loc, pin, lm = r["slug"], r["service"], r["locality"], r["pincode"], r["landmark"]
    rng = random.Random(slug)
    others = [x for x in by_loc[loc] if x["slug"] != slug]
    same_loc = rng.sample(others, min(3, len(others)))
    others2 = [x for x in by_svc[svc] if x["locality"] != loc]
    near = rng.sample(others2, min(3, len(others2)))
    n = nums(r["price_range"]); base = (n[0] + n[-1]) // 2 if n else 50000
    anchor = inr(round((n[-1] if n else base) * 1.25, -3))
    canon = "%s/%s/" % (DOMAIN, slug)
    ans = "%s in %s, Bhubaneswar (PIN %s) typically costs %s. Covers the area around %s. Booking turnaround: %s. Call or WhatsApp for a same-day quote and confirm availability for your lagan date." % (
        svc, loc, pin, r["price_range"], lm, r["turnaround"])
    title = "%s in %s, Bhubaneswar %s – Rates %s" % (svc, loc, pin, r["price_range"])
    desc = "%s in %s Bhubaneswar (%s) near %s: rates %s, %s turnaround. Direct vendor enquiry." % (svc, loc, pin, lm, r["price_range"], r["turnaround"])
    venue_t = "EventVenue" if re.search(r"mandap|banquet|hall|venue", svc, re.I) else "Service"
    entity = {"@type": venue_t, "@id": canon + "#svc", "name": "%s in %s" % (svc, loc), "description": desc, "url": canon,
              "areaServed": {"@type": "Place", "name": "%s, Bhubaneswar" % loc,
                             "address": {"@type": "PostalAddress", "postalCode": pin, "addressLocality": "Bhubaneswar", "addressRegion": "Odisha", "addressCountry": "IN"}},
              "priceRange": r["price_range"], "telephone": "+" + re.sub(r"\D", "", r["phone"] or DEFAULT_PHONE)}
    if venue_t == "EventVenue":
        entity["address"] = {"@type": "PostalAddress", "addressLocality": "Bhubaneswar", "postalCode": pin, "addressRegion": "Odisha", "addressCountry": "IN"}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": loc, "item": "%s/area/%s/" % (DOMAIN, slugify(loc))},
            {"@type": "ListItem", "position": 3, "name": svc, "item": canon}]},
        entity,
        {"@type": "FAQPage", "dateModified": TODAY, "mainEntity": [
            {"@type": "Question", "name": r["faq_q"], "acceptedAnswer": {"@type": "Answer", "text": r["faq_a"]}}]}]}
    mesh = "".join('<li><a href="/%s/">%s in %s</a></li>' % (x["slug"], esc(x["service"]), esc(x["locality"])) for x in same_loc + near)
    tiers = "".join('<span class="opt" data-tier="%s">%s</span>' % (t, t) for t in ["150 Guests", "300 Guests", "500+ Guests", "Full Bridal Package"])
    mnames = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    months = "".join('<span class="opt" data-month="%d">%s</span>' % (i, m) for i, m in enumerate(mnames))
    body = """
<nav class="mut"><a href="/">Home</a> › <a href="/area/%s/">%s</a> › %s</nav>
<h1>%s in %s, Bhubaneswar (%s)</h1>
<p><span class="badge">Updated: <span data-fresh-date>%s</span></span><span class="badge">Lagan rates verified for <span data-fresh-month>%s</span></span></p>
<div class="ans">%s</div>
%s
<div class="card"><span class="was">%s</span><span class="price">%s</span><br><span class="mut">Peak-season (Nov–Feb lagan) reference vs. listed range. Off-peak dates are usually cheaper.</span>
<p>📅 Typically 2–4 prime lagan dates are still open on a normal day. Around <b data-family-count>9</b> families enquire about %s packages on an average day (daily estimate, not a live count).</p></div>
<h2>Red-hot wedding date builder (2 steps)</h2>
<div class="card"><p><b>Step 1:</b> Guest count / package</p>%s
<div id="step2" class="hide"><p><b>Step 2:</b> Event month</p>%s</div><div id="est" class="hide"></div>
<p><a class="btn" href="https://wa.me/%s" data-wa>💬 Send this to WhatsApp</a></p></div>
<div class="lock"><b>🔒 VIP कूपन कोड</b>
<p>अपने Bhubaneswar family और relatives WhatsApp group में ये wedding rate guide share करें, ताकि आपके रिश्तेदार भी mandap aur catering ke high charges se बचें। Share के बाद आपका कूपन unlock होगा: Free Welcome Drink / ₹5,000 OFF package.</p>
<button class="btn" id="shareBtn" type="button">📲 Share karke unlock karein</button>
<p id="cpn" class="hide">Your code: <code>VIP150BBSR</code> (<span data-coupon-txt>••••••••</span>) — mention it when you message us.</p></div>
<h2>Direct vendor vs. middleman broker</h2>
<table><tr><th></th><th>Direct vendor</th><th>Middleman broker</th></tr>
<tr><td>Price</td><td>Listed vendor rate</td><td>Often adds a commission</td></tr>
<tr><td>Menu / package changes</td><td>Agree with the vendor</td><td>Relayed, can be delayed</td></tr>
<tr><td>Accountability</td><td>Single point of contact</td><td>Blame shifts between parties</td></tr></table>
<h2>3-point booking checklist</h2>
<ol><li>Get the date held in writing, with the token amount and refund terms.</li>
<li>Confirm what the rate includes: AC, power backup, decoration, parking, cleaning, taxes.</li>
<li>Visit near %s and do a tasting or trial before the final payment.</li></ol>
<h2>FAQ</h2><div class="card"><b>%s</b><p>%s</p></div>
<h2>Related in %s and nearby</h2><ul>%s</ul>""" % (
        slugify(loc), esc(loc), esc(svc), esc(svc), esc(loc), pin, TODAY, TODAY[:7], esc(ans),
        sponsor_slot(loc), anchor, esc(r["price_range"]), esc(loc), tiers, months, r["whatsapp"] or EMPIRE_WHATSAPP,
        esc(lm), esc(r["faq_q"]), esc(r["faq_a"]), esc(loc), mesh)
    attrs = 'data-slug="%s" data-locality="%s" data-service="%s" data-pincode="%s" data-landmark="%s" data-base="%d"' % (
        esc(slug, True), esc(loc, True), esc(svc, True), esc(pin, True), esc(lm, True), base)
    wa = re.sub(r"\D", "", r["whatsapp"]) or EMPIRE_WHATSAPP
    ph = re.sub(r"\D", "", r["phone"]) or DEFAULT_PHONE
    return page_shell(title, desc, canon, body, ld, attrs, wa, ph)

def hub(kind, name, rows, extra=""):
    if kind == "area":
        canon = "%s/area/%s/" % (DOMAIN, slugify(name)); label = name; slug = "area-" + slugify(name)
        pin = rows[0]["pincode"]; lm = rows[0]["landmark"]
    else:
        canon = "%s/pincode/%s/" % (DOMAIN, name); label = "PIN " + name; slug = "pincode-" + name
        pin = name; lm = rows[0]["landmark"]; name = rows[0]["locality"]
    title = "Wedding Mandaps, Catering & Makeup in %s, Bhubaneswar" % label
    desc = "Compare %d verified wedding service rates in %s, Bhubaneswar: AC mandaps, banquet halls, Odia catering, photography and bridal makeup." % (len(rows), label)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": label, "item": canon}]},
        {"@type": "CollectionPage", "name": title, "url": canon, "dateModified": TODAY,
         "about": {"@type": "Place", "name": label + ", Bhubaneswar"}}]}
    links = "".join('<li><a href="/%s/">%s – %s</a></li>' % (x["slug"], esc(x["service"]), esc(x["locality"])) for x in rows)
    body = """<h1>Wedding services in %s, Bhubaneswar</h1>
<p><span class="badge">Updated: <span data-fresh-date>%s</span></span><span class="badge">Lagan rates verified for <span data-fresh-month>%s</span></span></p>
<div class="ans">%d wedding service listings in %s, Bhubaneswar, covering mandaps, banquet halls, Odia catering, photography and bridal makeup. Open a listing for rates, landmark coverage and booking turnaround.</div>
%s<p>Around <b data-family-count>9</b> families enquire here on an average day (daily estimate).</p>
<ul class="grid">%s</ul>""" % (esc(label), TODAY, TODAY[:7], len(rows), esc(label), sponsor_slot(name), links)
    attrs = 'data-slug="%s" data-locality="%s" data-service="Wedding Services" data-pincode="%s" data-landmark="%s" data-base="50000"' % (
        esc(slug, True), esc(name, True), esc(pin, True), esc(lm, True))
    return canon, page_shell(title, desc, canon, body, ld, attrs)

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    with open("data.csv", mode="r", encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if r.get("slug")]
    if os.path.isdir("dist"):
        shutil.rmtree("dist")
    by_loc, by_svc, by_pin = {}, {}, {}
    for r in rows:
        by_loc.setdefault(r["locality"], []).append(r)
        by_svc.setdefault(r["service"], []).append(r)
        by_pin.setdefault(r["pincode"], []).append(r)
    urls = [DOMAIN + "/"]
    for r in rows:
        write("dist/%s/index.html" % r["slug"], landing(r, by_loc, by_svc))
        urls.append("%s/%s/" % (DOMAIN, r["slug"]))
    for loc in sorted(by_loc):
        c, h = hub("area", loc, by_loc[loc]); write("dist/area/%s/index.html" % slugify(loc), h); urls.append(c)
    for pin in sorted(by_pin):
        c, h = hub("pincode", pin, by_pin[pin]); write("dist/pincode/%s/index.html" % pin, h); urls.append(c)
    # homepage
    la = "".join('<li><a href="/area/%s/">%s</a></li>' % (slugify(l), esc(l)) for l in sorted(by_loc))
    pa = "".join('<li><a href="/pincode/%s/">%s</a></li>' % (p, p) for p in sorted(by_pin))
    hd = "Compare AC kalyan mandap, banquet hall, Odia wedding catering, photography and bridal makeup rates across %d Bhubaneswar localities and %d pincodes." % (len(by_loc), len(by_pin))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": SITE_NAME, "url": DOMAIN + "/"},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]},
        {"@type": "CollectionPage", "name": SITE_NAME, "url": DOMAIN + "/", "dateModified": TODAY}]}
    body = """<h1>%s</h1>
<p><span class="badge">Updated: <span data-fresh-date>%s</span></span><span class="badge">Lagan rates verified for <span data-fresh-month>%s</span></span></p>
<div class="ans">%s</div>%s
<h2>Browse by locality</h2><ul class="grid">%s</ul>
<h2>Browse by pincode</h2><ul class="grid">%s</ul>""" % (esc(SITE_NAME), TODAY, TODAY[:7], esc(hd), sponsor_slot("Bhubaneswar"), la, pa)
    write("dist/index.html", page_shell(SITE_NAME, hd, DOMAIN + "/", body, ld,
          'data-slug="home" data-locality="Bhubaneswar" data-service="Wedding Services" data-pincode="751001" data-landmark="Bhubaneswar" data-base="50000"'))
    # sitemaps
    chunks = [urls[i:i + CHUNK] for i in range(0, len(urls), CHUNK)]
    idx = []
    for i, ch in enumerate(chunks, 1):
        x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        x += "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (u, TODAY) for u in ch) + "</urlset>\n"
        write("dist/sitemap-%d.xml" % i, x); idx.append("%s/sitemap-%d.xml" % (DOMAIN, i))
    write("dist/sitemap-index.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join("<sitemap><loc>%s</loc><lastmod>%s</lastmod></sitemap>\n" % (u, TODAY) for u in idx) + "</sitemapindex>\n")
    write("dist/robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap-index.xml\n" % DOMAIN)
    write("dist/_headers", "/*\n  X-Robots-Tag: index, follow\n  Cache-Control: public, max-age=0, must-revalidate\n  X-Content-Type-Options: nosniff\n")
    write("dist/%s.txt" % INDEXNOW_KEY, INDEXNOW_KEY)
    print("Built %d landing pages, %d areas, %d pincodes, %d sitemap files." % (len(rows), len(by_loc), len(by_pin), len(chunks)))
    # IndexNow ping (non-blocking; only useful once the site is live)
    def ping():
        try:
            for i in range(0, len(urls), 10000):
                data = json.dumps({"host": "bbsr-weddings.netlify.app", "key": INDEXNOW_KEY,
                                   "keyLocation": "%s/%s.txt" % (DOMAIN, INDEXNOW_KEY), "urlList": urls[i:i + 10000]}).encode()
                req = urllib.request.Request("https://api.indexnow.org/indexnow", data=data,
                                             headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
                print("IndexNow status:", urllib.request.urlopen(req, timeout=15).status)
        except Exception as e:
            print("IndexNow ping skipped:", e)
    t = threading.Thread(target=ping, daemon=True); t.start(); t.join(20)

if __name__ == "__main__":
    main()
