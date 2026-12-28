import json, os, sys, datetime
OUT = sys.argv[1]
DOMAIN = "https://www.ctgrievancelawyer.com"   # swap once the domain is chosen
NAME = "Rich Rochlin"
FIRM = "Rich Rochlin Law Group, LLC"
PHONE = "(860) 357-9158"
PHONE_TEL = "+18603579158"
EMAIL = "rich@richrochlinlaw.com"

OFFICES_L = [("West Hartford","10 N Main St #3","West Hartford, CT 06107","(860) 357-9158","+18603579158"),
 ("Middletown","124 Washington Street, Suite 300","Middletown, CT 06457","(860) 357-9158","+18603579158"),
 ("Bristol","5 Maple St","Bristol, CT 06010","(860) 847-8537","+18608478537")]
OFFICES = "".join(f'<p>{n}<br>{a}<br>{c}<br><a href="tel:{t}">{ph}</a></p>' for n,a,c,ph,t in OFFICES_L)
NAV = [("index.html","Home"),("grievance-complaint-defense.html","Grievance complaints"),
       ("reviewing-committee-hearing.html","Reviewing committee hearings"),("presentment-defense.html","Presentments"),
       ("trust-account-overdraft.html","Trust account overdrafts"),("how-to-respond-to-a-grievance.html","How to respond to a grievance"),
       ("ct-grievance-process.html","The CT grievance process"),("faq.html","FAQ"),("about.html","About"),("contact.html","Contact")]

# Landing pages: in the sitemap, not in the menus
LANDING = [("just-grieved.html","Just received a grievance")]

import hashlib
FONTS_URL = "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,500&display=swap"
FONT_LINK = f'<link href="{FONTS_URL}" rel="stylesheet">'
# Home page loads fonts without blocking first paint (kept from the live site)
FONT_LINK_ASYNC = f'<link href="{FONTS_URL}" rel="stylesheet" media="print" onload="this.media=\'all\'">\n  <noscript>{FONT_LINK}</noscript>'
CSSV = hashlib.md5(open(os.path.join(OUT,'style.css'),'rb').read()).hexdigest()[:8]
LANDING_CSS = '\n<link rel="stylesheet" href="landing.css?v=' + hashlib.md5(open(os.path.join(OUT,'landing.css'),'rb').read()).hexdigest()[:8] + '">'
FOOTNAV = NAV[1:]
TOPNAV = [("grievance-complaint-defense.html","Grievances"),("presentment-defense.html","Presentments"),("ct-grievance-process.html","The Process"),("about.html","About"),("faq.html","FAQ")]
def page(fn, title, desc, h1crumb, body, schema=None, landing=False):
    # landing=True: no site menu and a short footer, so the page asks for one thing
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fn else ""}>{t}</a>' for h,t in TOPNAV)
    canon = DOMAIN + "/" + ("" if fn=="index.html" else fn)
    crumbs = ""
    ld = []
    if fn != "index.html":
        crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> &nbsp;/&nbsp; {h1crumb}</nav>'
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
            {"@type":"ListItem","position":2,"name":h1crumb,"item":canon}]})
    if schema: ld += schema
    ldtags = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    body = body.replace("{CRUMBS}", crumbs)
    offices = "".join(f'<p>{n}<br>{a}<br>{c}<br><a href="tel:{t}" style="display:inline">{ph}</a></p>' for n,a,c,ph,t in OFFICES_L)
    legal = f'''<p class="legal">Attorney advertising. This website is general information about the Connecticut attorney discipline process and is not legal advice. Contacting this office does not create an attorney-client relationship. Prior results do not guarantee a similar outcome. Best Lawyers and Super Lawyers recognitions are awarded by those organizations; see their websites for selection methodology. Attorney Rochlin does not represent attorneys in any matter in which he participated as a member of a grievance panel.</p>'''
    menu_nav = f'''<nav class="main" id="mainnav" aria-label="Main">{nav}<a class="navcta" href="contact.html">Consultation</a></nav>''' if not landing else ""
    menu_btn = '''<button class="menu" aria-expanded="false" aria-controls="mainnav" aria-label="Menu"><i></i><i></i><i></i></button>''' if not landing else ""
    menu_js = '''<script>(()=>{const h=document.getElementById('top'),b=h.querySelector('.menu');b.addEventListener('click',()=>{const o=h.classList.toggle('open');b.setAttribute('aria-expanded',o)});})();</script>''' if not landing else ""
    footer = f'''<footer><div class="wrap">
<div><b class="f">{NAME}</b><p>Defending Connecticut lawyers before grievance panels, the Statewide Grievance Committee and the Superior Court.</p><p>{FIRM}<br><a href="https://www.richrochlinlaw.com/" style="display:inline">richrochlinlaw.com</a><br><a href="mailto:{EMAIL}" style="display:inline">{EMAIL}</a></p></div>
<div><h4>Defense</h4>{"".join(f'<a href="{h}">{t}</a>' for h,t in FOOTNAV[:4])}</div>
<div><h4>Guides</h4>{"".join(f'<a href="{h}">{t}</a>' for h,t in FOOTNAV[4:7])}<h4 style="margin-top:28px">Firm</h4>{"".join(f'<a href="{h}">{t}</a>' for h,t in FOOTNAV[7:])}</div>
<div><h4>Offices</h4>{offices}</div>
{legal}
</div></footer>''' if not landing else f'''<footer class="lp-foot"><div class="wrap"><p>{FIRM}, 10 N Main St #3, West Hartford, CT 06107. <a href="tel:{PHONE_TEL}">{PHONE}</a></p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p><a href="index.html">{DOMAIN.replace("https://www.","")}</a></p>{legal}</div></footer>'''
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{"" if fn=="404.html" else f'<link rel="canonical" href="{canon}">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME} | Connecticut Grievance Defense"><meta property="og:locale" content="en_US"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/img/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{DOMAIN}/img/share.jpg">
<meta name="geo.region" content="US-CT">{'<meta name="google-site-verification" content="leGTScp9_Dg78jGHP7dIliTYwz16ifFyOdU0pQoDyKs">' if fn=='index.html' else ''}
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="robots" content="{"noindex,follow" if fn=="404.html" else "index,follow,max-image-preview:large"}">{'<base href="/">' if fn=="404.html" else ""}
<meta name="theme-color" content="#1e2225">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT_LINK if fn!="index.html" else FONT_LINK_ASYNC}
<link rel="stylesheet" href="style.css?v={CSSV}">{LANDING_CSS if landing else ""}
{ldtags}
</head>
<body{' class="lp"' if landing else ''}>
<header class="top" id="top"><div class="wrap">
<a class="brand" href="index.html"><b>{NAME}</b><small>Connecticut Grievance Defense</small></a>
{menu_nav}
<a class="phone" href="tel:{PHONE_TEL}"><small>Confidential line</small>{PHONE}</a>
<a class="callm" href="tel:{PHONE_TEL}">Call</a>
{menu_btn}
</div></header>
<main>
{body}
</main>
{footer}
{menu_js}
<script>(function (w,d,s,v,odl){{(w[v]=w[v]||{{}})['odl']=odl;;
var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;
j.src='https://cdn.intaker.com/widget/chat.min.js';
f.parentNode.insertBefore(j,f);
}})(window, document, 'script','Intaker', 'richrochlin');
</script>
</body>
</html>'''
    open(os.path.join(OUT, fn), "w").write(html)

def head(kicker, h1, lead):
    return f'<section class="pagehead"><div class="wrap">{{CRUMBS}}<p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

HERO_SVG = '''<svg viewBox="0 0 560 400" role="img" aria-labelledby="ht">
<title id="ht">The four stages of Connecticut attorney discipline, rising from a grievance complaint to a presentment in Superior Court</title>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16395c"/><stop offset="1" stop-color="#0f2a44"/></linearGradient></defs>
<rect width="560" height="400" fill="url(#sky)" rx="6"/>
<g font-family="Inter,sans-serif" text-anchor="middle">
<rect x="18" y="300" width="128" height="84" fill="#1f4a72"/><rect x="18" y="300" width="128" height="6" fill="#6f9cc6"/>
<rect x="148" y="240" width="128" height="144" fill="#275985"/><rect x="148" y="240" width="128" height="6" fill="#7eaad3"/>
<rect x="278" y="180" width="128" height="204" fill="#306899"/><rect x="278" y="180" width="128" height="6" fill="#8db7de"/>
<rect x="408" y="120" width="134" height="264" fill="#3a78ad"/><rect x="408" y="120" width="134" height="6" fill="#9cc4e8"/>
<path d="M146 306v78h2v-78zM276 246v138h2v-138zM406 186v198h2v-198z" fill="#0b2238" opacity=".5"/>
<g fill="#ffffff" font-size="15" font-weight="600">
<text x="82" y="334">Complaint</text><text x="82" y="353">filed</text>
<text x="212" y="274">Grievance</text><text x="212" y="293">panel</text>
<text x="342" y="214">Reviewing</text><text x="342" y="233">committee</text>
<text x="475" y="300">Superior</text><text x="475" y="319">Court</text></g>
<g fill="#d8e6f3" font-size="12.5">
<text x="82" y="373">Written response</text>
<text x="212" y="314">Probable cause?</text>
<text x="342" y="254">Public hearing</text>
<text x="475" y="340">Presentment</text></g>
<g transform="translate(475 0)">
<path d="M-52 112h104v8h-104z" fill="#e8f0f7"/>
<path d="M-46 60h92v8h-92z" fill="#e8f0f7"/>
<path d="M-52 60L0 30l52 30z" fill="#f4f8fb"/><path d="M0 30l52 30h-12L0 37z" fill="#c9d9e8"/>
<g fill="#dbe7f1"><rect x="-40" y="68" width="10" height="44"/><rect x="-19" y="68" width="10" height="44"/><rect x="9" y="68" width="10" height="44"/><rect x="30" y="68" width="10" height="44"/></g>
<g fill="#b3c8dc"><rect x="-32" y="68" width="2" height="44"/><rect x="-11" y="68" width="2" height="44"/><rect x="17" y="68" width="2" height="44"/><rect x="38" y="68" width="2" height="44"/></g></g>
<path d="M82 296C120 250 170 250 212 236S300 196 342 176S430 130 470 116" fill="none" stroke="#ffffff" stroke-width="2" stroke-dasharray="5 6" opacity=".55"/>
<g transform="translate(60 228)"><path d="M0 0v70" stroke="#ff5a64" stroke-width="3"/><path d="M0 0h86v30H0z" fill="#c1121f"/>
<text x="43" y="20" fill="#fff" font-size="13.5" font-weight="600">Call us here</text></g>
</g></svg>'''

STEPS = [
 ("A grievance complaint is filed","Anyone, including a client, opposing party or judge, can file. Statewide Bar Counsel screens it and either refers it to the local grievance panel or recommends dismissal. You receive a copy and a short deadline to answer in writing."),
 ("The local grievance panel investigates","Each judicial district has a panel of two lawyers and one non-lawyer, all from outside that district. The panel may take evidence or hold a hearing, then decides whether there is probable cause of misconduct. A no-probable-cause finding ends most matters for good."),
 ("A reviewing committee holds a hearing","If probable cause is found, Disciplinary Counsel presents the case at a public hearing before a reviewing committee of the Statewide Grievance Committee: two lawyers and one non-lawyer. Witnesses testify, exhibits come in and the record is made."),
 ("The committee decides, or orders a presentment","The committee dismisses the complaint or imposes discipline, such as conditions or a reprimand. Where it finds misconduct by clear and convincing evidence and believes more serious discipline is warranted, it orders a presentment in Superior Court, where suspension and disbarment are on the table."),
]
steps_html = '<ol class="steps">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in STEPS) + "</ol>"

FAQ = [
 ("I just received a grievance complaint. What should I do first?","Do not respond on your own and do not contact the complainant. Note your response deadline, preserve the file, your emails and billing records, and call a lawyer who knows the process. The written response is often the most important document in the case, because it is what the grievance panel reads first."),
 ("Is my grievance public?","A grievance panel's probable cause determination is a matter of public record, and hearings before a reviewing committee are open to the public. Discipline that is imposed goes on your permanent record and is published on the Judicial Branch website. A dismissal at the panel stage keeps the matter from ever reaching a public hearing, which is why early defense matters."),
 ("What discipline can the Statewide Grievance Committee impose?","The committee can dismiss the complaint, impose conditions such as continuing legal education, restitution, fee arbitration, audits or treatment, or issue a reprimand. It cannot suspend or disbar you; for that it must order Disciplinary Counsel to file a presentment in Superior Court."),
 ("What is a presentment?","A presentment is a complaint filed against a lawyer in the Superior Court by Disciplinary Counsel. A judge hears the evidence and decides whether to dismiss or impose discipline, which can include suspension or disbarment. A presentment is litigation, and it should be defended like a trial."),
 ("Can a reprimand lead to a presentment?","Yes. Under the Practice Book, a lawyer who receives more than three reprimands within five years must be presented to the Superior Court. A lawyer who fails to meet a condition on time can also be brought before the court."),
 ("Why hire a lawyer who served on a grievance panel?","Having decided grievance complaints for six years, Rich Rochlin knows how panel members read a file, which responses persuade and which hurt. He has no influence over any panel or committee and does not take matters he heard. What he brings is judgment about how the process actually works."),
 ("Do I need a lawyer if I think the complaint is baseless?","Many baseless complaints are dismissed, but a dismissal is not automatic, and a poorly framed response can create problems the original complaint did not. A short consultation costs little compared with a finding of probable cause."),
 ("Is our conversation confidential?","Yes. Consultations about a grievance are confidential. Please do not send confidential details by email; use it only to ask for a call."),
]

def faq_html(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items)

faq_schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
org_schema = {"@context":"https://schema.org","@type":["LegalService","Attorney"],"@id":DOMAIN+"/#firm","name":FIRM,"alternateName":"Connecticut Grievance Lawyer","image":DOMAIN+"/img/share.jpg","logo":DOMAIN+"/apple-touch-icon.png","url":DOMAIN+"/","telephone":PHONE_TEL,
  "areaServed":{"@type":"State","name":"Connecticut"},
  "description":"Defense of Connecticut attorneys in grievance complaints, Statewide Grievance Committee hearings and Superior Court presentments.",
  "knowsAbout":["Attorney grievance defense","Statewide Grievance Committee","Presentment defense","Attorney discipline","Rules of Professional Conduct"],
  "founder":{"@id":DOMAIN+"/#rich"},"employee":{"@id":DOMAIN+"/#rich"},"parentOrganization":{"@type":"LegalService","name":FIRM,"url":"https://www.richrochlinlaw.com/"},"sameAs":["https://www.richrochlinlaw.com/"],
  "address":[{"@type":"PostalAddress","streetAddress":"10 N Main St #3","addressLocality":"West Hartford","addressRegion":"CT","postalCode":"06107","addressCountry":"US"},
   {"@type":"PostalAddress","streetAddress":"124 Washington Street, Suite 300","addressLocality":"Middletown","addressRegion":"CT","postalCode":"06457","addressCountry":"US"},
   {"@type":"PostalAddress","streetAddress":"5 Maple St","addressLocality":"Bristol","addressRegion":"CT","postalCode":"06010","addressCountry":"US"}]}
website_schema = {"@context":"https://schema.org","@type":"WebSite","@id":DOMAIN+"/#website","url":DOMAIN+"/","name":"Connecticut Grievance Lawyer | Rich Rochlin","publisher":{"@id":DOMAIN+"/#firm"},"inLanguage":"en-US"}
person_schema = {"@context":"https://schema.org","@type":"Person","@id":DOMAIN+"/#rich","name":NAME,"image":DOMAIN+"/img/rich.jpg","url":DOMAIN+"/about.html","jobTitle":"Attorney","worksFor":{"@type":"LegalService","name":FIRM,"url":"https://www.richrochlinlaw.com/"},"sameAs":["https://www.richrochlinlaw.com/attorneys/rich-rochlin/"],
  "description":"Connecticut trial lawyer with 26 years of practice and six years of service on the Middlesex grievance panel.","award":["Connecticut Super Lawyers 2020-2026","The Best Lawyers in America 2027, Family Law"],
  "knowsAbout":["Attorney grievance defense","Trial practice","Civil litigation"]}

HAS_RICH = os.path.exists(os.path.join(OUT, "img", "rich.jpg"))
PORTRAIT = '<div class="portrait"><img src="img/rich.jpg" alt="Attorney Rich Rochlin" width="800" height="1000" loading="lazy"></div>' if HAS_RICH else ''
OFFICE_CARDS = '<div class="offices">' + "".join(f'<div><b>{n}</b><p>{a}<br>{c}<br><a href="tel:{t}">{ph}</a></p></div>' for n,a,c,ph,t in OFFICES_L) + '</div>'

CTA = f'''<section class="band cta-band"><div class="wrap">
<div><h2>A grievance is a case. Defend it like one.</h2><p>Confidential consultations for Connecticut lawyers. Call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p></div>
<a class="btn" href="contact.html">Request a consultation</a>
</div></section>'''

# ---------------- Home
cards = [
 ("grievance-complaint-defense.html","Grievance complaints","You have a complaint and a deadline. We build the written response, gather the records and prepare you for any panel hearing, aiming for a no-probable-cause finding."),
 ("reviewing-committee-hearing.html","Reviewing committee hearings","Once probable cause is found, the hearing is a trial in all but name. We cross-examine, present witnesses and make the record you may need on appeal."),
 ("presentment-defense.html","Presentments in Superior Court","Suspension and disbarment are decided by a judge. We defend presentments with full trial preparation, and negotiate when that serves you better."),
 ("trust-account-overdraft.html","Trust account and overdraft inquiries","A bank-reported overdraft or record-keeping question can open a grievance. We help you answer quickly and fix the books before small problems grow."),
 ("contact.html","Reinstatement and conditions","Help meeting conditions on time, and representation for lawyers seeking reinstatement after suspension."),
 ("contact.html","Ethics counsel before a grievance","Confidential advice when a client dispute, fee question or conflict looks like it may turn into a complaint."),
]
services = '<div class="services">' + "".join(f'<article><span class="n">{i+1:02d}</span><h3><a href="{h}">{t}</a></h3><p>{d}</p></article>' for i,(h,t,d) in enumerate(cards)) + '</div>'
steps_dark = '<ol class="steps">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in STEPS) + "</ol>"

# Decorative "case file" card for the home hero. aria-hidden: it repeats the four stages described in full below.
DOCKET = '<div class="docket" aria-hidden="true"><p class="tab">Confidential file</p><p class="re">In re: Grievance complaint</p><ol>' + "".join(f'<li><span>Stage {i+1}</span>{a}</li>' for i,(a,b) in enumerate(STEPS)) + '</ol><p class="stamp">Response due</p><p class="foot">The written response is often the only thing the panel reads.</p></div>'
meet_left = PORTRAIT if HAS_RICH else '<div class="panel"><p class="kicker">At a glance</p><p><strong>6 years</strong> on the Middlesex grievance panel</p><p><strong>26 years</strong> in practice</p><p><strong>Super Lawyers</strong> 2020 to 2026</p><p><strong>Best Lawyers</strong> 2027</p></div>'

home = f'''<section class="hero"><div class="wrap"><div class="hero-copy">
<h1 class="kicker">Connecticut attorney grievance defense lawyer</h1>
<p class="h1">Your license. Defended by a trial lawyer who sat on the panel.</p>
<p class="lead">Rich Rochlin spent six years deciding grievance complaints on the Middlesex grievance panel and 26 years in practice, much of it in the courtroom. He knows how panel members read a file, and he defends lawyers like a trial.</p>
<div class="cta"><a class="btn" href="contact.html">Confidential consultation</a><a class="btn ghost" href="ct-grievance-process.html">How the process works</a></div>
</div>{DOCKET}
</div></section>
<section class="creds"><div class="wrap">
<div><b>6 years</b><span>Middlesex judicial district grievance panel</span></div>
<div><b>26 years</b><span>in practice, from Shipman &amp; Goodwin partner to trial counsel</span></div>
<div><b>Super Lawyers</b><span>Connecticut Super Lawyers, 2020 to 2026</span></div>
<div><b>Best Lawyers</b><span>The Best Lawyers in America, 2027</span></div>
</div></section>
<section class="band"><div class="wrap">
<div class="split center"><div><p class="kicker">What we do</p><h2>Defense at every stage of Connecticut attorney discipline</h2></div>
<p class="lead">From the first letter from Statewide Bar Counsel through a presentment in Superior Court, for Connecticut lawyers in every practice area.</p></div>
{services}
</div></section>
<section class="band stone"><div class="wrap split center">
<div>{meet_left}</div>
<div><p class="kicker">Six years on the other side of the table</p>
<h2>He has read the file the way the panel will.</h2>
<p>As a member of the Middlesex grievance panel, Rich Rochlin reviewed complaints, read respondents' answers and voted on probable cause. He saw which responses close a file and which keep it open: the defensive tone that reads as evasive, the missing document that invites a hearing, the explanation that arrives too late.</p>
<blockquote>Once probable cause is found, a grievance is litigation. It should be prepared like a trial.</blockquote>
<p class="note">Attorney Rochlin no longer serves on a panel, has no influence over any panel or committee, and does not represent lawyers in matters he heard.</p>
<p><a class="more" href="about.html">About Rich</a></p></div>
</div></section>
<section class="band dark"><div class="wrap">
<div class="split center"><div><p class="kicker">The process</p><h2>How a Connecticut grievance moves</h2></div>
<p class="lead">Four stages, each with its own decision-makers and its own chance to end the case. <a href="ct-grievance-process.html">Read the full guide</a>.</p></div>
{steps_dark}
</div></section>
<section class="band"><div class="wrap split wide">
<div><p class="kicker">A trial lawyer's defense</p><h2>Aggressive where it helps. Measured where it persuades.</h2>
<p>Once probable cause is found, Disciplinary Counsel presents evidence, witnesses testify and a record is made. Lawyers who treat that hearing as a conversation are often surprised by the result.</p>
<ul class="checks"><li>Theory of the case, built from the first response</li><li>Witness preparation and cross-examination</li><li>Documents and exhibits that prove what happened</li><li>Mitigation presented as evidence, not apology</li><li>A record built for appeal</li></ul></div>
<div><p class="kicker">Common questions</p>{faq_html(FAQ[:4])}<p style="margin-top:20px"><a class="more" href="faq.html">More questions and answers</a></p></div>
</div></section>
{CTA}'''
page("index.html","Connecticut Grievance Defense Lawyer | Rich Rochlin",
 "Connecticut attorney grievance defense from a trial lawyer who sat six years on the Middlesex grievance panel. Grievance complaints, hearings and presentments.",
 "Home", home, [org_schema, website_schema, person_schema])

# ---------------- Grievance complaint defense
gc = head("Grievance complaints","Defending a grievance complaint in Connecticut","The written response is usually the first, and sometimes the only, thing the grievance panel reads about you. It should be written by someone who has read hundreds of them from the panel's side.") + f'''
<section class="band"><div class="wrap split wide"><div>
<h2>What happens when you are grieved</h2>
<p>Statewide Bar Counsel sends you the complaint and refers it to the grievance panel for the judicial district. You have a short deadline, usually 30 days, to file a written response, and the panel then decides whether there is probable cause that you violated the Rules of Professional Conduct.</p>
<p>If the panel finds no probable cause, the complaint is dismissed and, unless the complaint alleged a crime, that decision is final. If it finds probable cause, the matter goes to a public hearing before a reviewing committee of the Statewide Grievance Committee.</p>
<h2 style="margin-top:48px">What we do</h2>
<ul class="checks"><li>Review the complaint, your file and the rules actually at issue</li>
<li>Assemble the documents, emails and billing records the panel will want to see</li>
<li>Write a response that answers every allegation, plainly and completely</li>
<li>Prepare you for any panel hearing or interview with grievance counsel</li>
<li>Resolve fee disputes, file returns and other issues early where possible</li></ul>
<p>Read our step-by-step guide: <a class="more" href="how-to-respond-to-a-grievance.html">how to respond to a grievance complaint</a>.</p>
</div><div class="panel">
<p class="kicker">From the panel's side</p><h3>Mistakes panels see every month</h3>
<p><strong>Attacking the complainant.</strong> Panels notice tone. Anger at a former client reads as the problem, not the defense.</p>
<p><strong>Answering only part of the complaint.</strong> An allegation left unanswered looks conceded.</p>
<p><strong>Missing the deadline.</strong> Late or missing responses can lead to their own findings.</p>
<p><strong>Over-explaining.</strong> Long narratives bury the documents that prove you were right.</p>
<p><strong>Ignoring the rule.</strong> The question is whether a specific rule was violated, not whether the client was unhappy.</p>
</div></div></section>
{CTA}'''
page("grievance-complaint-defense.html","Grievance Complaint Defense for CT Attorneys | Rich Rochlin",
 "Received a grievance complaint in Connecticut? A former grievance panel member and trial lawyer prepares your response and defends you before the grievance panel.",
 "Grievance complaints", gc)

# ---------------- Presentment
pr = head("Presentments","Presentment defense in Connecticut Superior Court","A presentment puts your license before a Superior Court judge, who can suspend or disbar you. It is a trial, and it needs a trial lawyer.") + f'''
<section class="band"><div class="wrap split"><div>
<h2>How a presentment starts</h2>
<p>The Statewide Grievance Committee may direct Disciplinary Counsel to file a presentment when it finds misconduct by clear and convincing evidence and believes the court should impose discipline more serious than the committee can. A presentment also follows when a lawyer receives more than three reprimands in five years, and can follow a failure to meet a condition on time.</p>
<p>The court holds a hearing and may dismiss the complaint or impose any discipline it considers appropriate to protect the public, including reprimand, suspension or disbarment, with or without conditions.</p>
</div><div>
<h2>How we defend it</h2>
<ul class="checks"><li>Full review of the grievance record and the committee's findings</li>
<li>Discovery and investigation, including witnesses Disciplinary Counsel did not call</li>
<li>Expert and character evidence, and mitigation presented as evidence</li>
<li>Cross-examination of complainants and other witnesses</li>
<li>Negotiated resolutions where they protect your practice better than a hearing</li>
<li>Preserving the record for appeal</li></ul>
<p>Before a presentment there is usually a <a class="more" href="reviewing-committee-hearing.html">reviewing committee hearing</a>, and the record made there matters.</p>
</div></div></section>
{CTA}'''
page("presentment-defense.html","Presentment Defense Lawyer, Connecticut | Rich Rochlin",
 "Defense of Connecticut attorneys facing presentment in Superior Court, where suspension or disbarment is possible. Trial-tested representation from a former grievance panel member.",
 "Presentments", pr)

# ---------------- Process guide
proc = head("The process","The Connecticut attorney grievance process, step by step","A plain-language guide for lawyers who have been grieved, written by a lawyer who served on a grievance panel. It describes the usual path under the Connecticut Practice Book; your matter may differ.") + f'''
<section class="band stone"><div class="wrap"><p class="kicker">Four stages</p><h2>From complaint to courtroom</h2>{steps_dark}</div></section>
<section class="band"><div class="wrap split wide"><div>
<h2>Possible outcomes</h2>
<div class="outcomes two">
<div><h3>Dismissal</h3><p>The best result, available at the panel stage, at the reviewing committee and in court.</p></div>
<div><h3>Conditions</h3><p>Continuing legal education, restitution, fee arbitration, audits, return of a file or treatment.</p></div>
<div><h3>Reprimand</h3><p>A public finding of misconduct on your permanent record. More than three in five years requires a presentment.</p></div>
<div><h3>Presentment</h3><p>Referral to the Superior Court, which may impose any discipline up to disbarment.</p></div>
</div></div>
<div class="panel"><p class="kicker">Who decides what</p>
<p><strong>Statewide Bar Counsel</strong> screens new complaints and refers them to a grievance panel or recommends dismissal.</p>
<p><strong>Local grievance panels</strong>, one for each judicial district, investigate and decide probable cause. Each has two lawyers and one non-lawyer, none with an office in that district.</p>
<p><strong>The Statewide Grievance Committee</strong> hears probable cause matters through reviewing committees of two lawyers and one non-lawyer.</p>
<p><strong>The Office of Chief Disciplinary Counsel</strong> presents cases at reviewing committee hearings and prosecutes presentments.</p>
<p><strong>The Superior Court</strong> hears presentments and alone can suspend or disbar.</p></div>
</div><div class="wrap"><p style="margin-top:32px">Related: <a class="more" href="how-to-respond-to-a-grievance.html">How to respond to a grievance</a> &nbsp; <a class="more" href="reviewing-committee-hearing.html">Reviewing committee hearings</a> &nbsp; <a class="more" href="trust-account-overdraft.html">Trust account overdrafts</a></p>
<p class="note" style="margin-top:32px">Sources: Connecticut Judicial Branch, Statewide Grievance Committee FAQ; Connecticut Practice Book chapter 2.</p></div></section>
{CTA}'''
page("ct-grievance-process.html","Connecticut Attorney Grievance Process, Step by Step",
 "How a Connecticut attorney grievance works: Statewide Bar Counsel, local grievance panels, probable cause, reviewing committee hearings, reprimands and presentments.",
 "The CT grievance process", proc)

# ---------------- About
about = head("About","Rich Rochlin","Trial lawyer. Former Middlesex grievance panel member. Counsel to lawyers whose licenses are on the line.") + f'''
<section class="band"><div class="wrap split wide"><div>
<p>Rich Rochlin has practiced law in Connecticut for 26 years. He began in large-firm practice at Bingham McCutchen and Dechert, and became a partner at Shipman &amp; Goodwin in its Corporate Trust and Commercial Finance groups. He then founded Rich Rochlin Law Group, where he has handled complex civil litigation, business disputes and contested family cases, and served as local counsel to the New York Yankees in a case against the State of Connecticut. His <a href="https://www.richrochlinlaw.com/attorneys/rich-rochlin/">full attorney biography</a> is on the firm's website.</p>
<p>For six years he served on the Middlesex judicial district grievance panel, reviewing complaints against lawyers, reading their responses and deciding whether there was probable cause of misconduct. He saw what good lawyers get wrong when they are suddenly the respondent, and what persuades a panel to close a file.</p>
<blockquote>Good lawyers get grieved. What matters is how the first response is written, and who is ready if it goes to a hearing.</blockquote>
<p>He has been appointed a special master by the Hartford Superior Court, Family Division, has taught continuing legal education programs for the Connecticut Bar Association, and instructs other lawyers through the Hartford County Bar Association.</p>
<p>His grievance defense practice brings those experiences together: an insider's understanding of the process and a trial lawyer's willingness to fight when a case has to be tried.</p>
</div><div>{PORTRAIT}
<div class="panel" style="margin-top:{'48px' if HAS_RICH else '0'}"><p class="kicker">Background</p>
<p><strong>Grievance panel:</strong> six years, Middlesex judicial district</p>
<p><strong>Practice:</strong> 26 years; founder, Rich Rochlin Law Group, LLC; former partner, Shipman &amp; Goodwin LLP</p>
<p><strong>Super Lawyers:</strong> Connecticut Super Lawyers, 2020 to 2026; Rising Stars, 2010 to 2015</p>
<p><strong>Best Lawyers:</strong> The Best Lawyers in America, 2027, Family Law</p>
<p><strong>Court appointment:</strong> Special master, Hartford Superior Court, Family Division</p>
<p><strong>Teaching:</strong> CLE programs for the Connecticut Bar Association; Hartford County Bar Association instructor</p>
</div></div></div></section>
{CTA}'''
page("about.html","About Rich Rochlin | CT Grievance Defense Attorney",
 "Connecticut trial lawyer with 26 years of practice and six years on the Middlesex grievance panel. Super Lawyers 2020 to 2026; Best Lawyers 2027.",
 "About", about, [person_schema, org_schema])

# ---------------- FAQ
faqp = head("FAQ","Connecticut grievance questions, answered","Straight answers to what lawyers ask in the first call after being grieved.") + f'''
<section class="band"><div class="wrap" style="max-width:920px">{faq_html(FAQ)}</div></section>
{CTA}'''
page("faq.html","Connecticut Attorney Grievance FAQ | Rich Rochlin",
 "Answers for Connecticut lawyers facing a grievance: first steps, confidentiality, possible discipline, presentments and why panel experience matters.",
 "FAQ", faqp, [faq_schema])

# ---------------- Contact
contact = head("Contact","Request a confidential consultation",f"Call {PHONE}, or email and we will call you back, usually the same business day.") + f'''
<section class="band"><div class="wrap split wide"><div>
<h2>Talk to Rich today</h2>
<p>Please do not put details of the complaint in an email. We will discuss them by phone, where the conversation is confidential.</p>
<p style="display:flex;flex-wrap:wrap;gap:14px;margin-top:28px"><a class="btn" href="tel:{PHONE_TEL}">Call {PHONE}</a><a class="btn line" href="mailto:{EMAIL}">Email {EMAIL}</a></p>
<p class="note">If you email, send only your name and number. Contacting this office does not create an attorney-client relationship.</p>
</div><div class="panel"><p class="kicker">If you were just grieved</p>
<ul class="checks"><li>Note your response deadline</li><li>Do not contact the complainant</li><li>Preserve the file, emails and billing records</li><li>Do not file a response before getting advice</li></ul></div></div>
<div class="wrap" style="margin-top:72px"><p class="kicker">Offices</p>{OFFICE_CARDS}</div></section>'''
page("contact.html","Contact a CT Grievance Defense Lawyer | Rich Rochlin",
 "Request a confidential consultation about a Connecticut grievance complaint, reviewing committee hearing or presentment.",
 "Contact", contact)

# ---------------- Reviewing committee hearing
rc = head("Reviewing committee hearings","Statewide Grievance Committee hearing defense","When a grievance panel finds probable cause, your case goes to a public hearing before a reviewing committee. That hearing is where the record is made, and it should be tried like a case.") + f'''
<section class="band"><div class="wrap split wide"><div>
<h2>What a reviewing committee hearing is</h2>
<p>After a local grievance panel finds probable cause that a lawyer violated the Rules of Professional Conduct, the complaint is assigned to a reviewing committee of the Statewide Grievance Committee. A reviewing committee is made up of two lawyers and one non-lawyer. Disciplinary Counsel presents the case against you, and you have the right to be represented, to testify, to call witnesses and to cross-examine the witnesses against you.</p>
<p>The hearing is public, testimony is taken under oath and a record is made. The committee then decides whether misconduct has been proven by clear and convincing evidence and, if it has, what discipline to impose or whether to direct Disciplinary Counsel to file a presentment in Superior Court.</p>
<h2 style="margin-top:48px">Why the hearing is a trial</h2>
<p>A reviewing committee decides on the evidence in front of it. The record built at the hearing is the record on any later review or appeal, so what is not offered at the hearing may never be considered. Lawyers who treat the hearing as an informal conversation with colleagues are often surprised by the result.</p>
<h2 style="margin-top:48px">How we prepare</h2>
<ul class="checks"><li>Analyze the panel's probable cause finding and the rules actually charged</li>
<li>Build a theory of the defense and the exhibits that prove it</li>
<li>Prepare you to testify, including on cross-examination by Disciplinary Counsel</li>
<li>Identify and prepare favorable witnesses, including character and expert witnesses</li>
<li>Cross-examine the complainant and other witnesses</li>
<li>Present mitigation as evidence, and make a record built for review</li></ul>
</div><div class="panel"><p class="kicker">Possible results</p>
<p><strong>Dismissal.</strong> The committee finds misconduct was not proven by clear and convincing evidence.</p>
<p><strong>Conditions.</strong> Such as continuing legal education, restitution, fee arbitration or audits.</p>
<p><strong>Reprimand.</strong> A public finding of misconduct on your record.</p>
<p><strong>Presentment.</strong> Referral to the Superior Court, where suspension or disbarment is possible.</p>
<p class="note" style="margin-top:24px">Deadlines to seek review of a reviewing committee decision are short. Call promptly if you have received a decision.</p>
</div></div></section>
{CTA}'''
page("reviewing-committee-hearing.html","Statewide Grievance Committee Hearing Lawyer | Connecticut",
 "Facing a reviewing committee hearing before the Connecticut Statewide Grievance Committee after a probable cause finding? Trial-tested defense from a former grievance panel member.",
 "Reviewing committee hearings", rc)

# ---------------- Trust account overdrafts
od = head("Trust account overdrafts","Connecticut trust account overdraft notices and audits","An overdraft in your clients' funds account is reported to the Statewide Grievance Committee automatically. How you answer the first letter often decides whether it becomes a grievance.") + f'''
<section class="band"><div class="wrap split wide"><div>
<h2>How an overdraft becomes a grievance matter</h2>
<p>Connecticut requires banks that hold lawyers' clients' funds accounts to report overdrafts, and checks presented against insufficient funds, to Statewide Bar Counsel. Statewide Bar Counsel then asks the lawyer or firm, in writing, to explain the overdraft, and the Statewide Grievance Committee reviews the explanation. Where the explanation does not resolve the matter, it can be referred to a grievance panel for investigation, just like a complaint.</p>
<p>The Statewide Grievance Committee also conducts random audits of registered clients' funds accounts. An audit can surface record-keeping problems that lead to the same process.</p>
<h2 style="margin-top:48px">What we do</h2>
<ul class="checks"><li>Find out what caused the overdraft: bank error, a deposit timing problem, a fee taken early or something more serious</li>
<li>Reconstruct the account records the committee will expect to see</li>
<li>Write a complete, accurate explanation, supported by documents</li>
<li>Put corrective record-keeping in place so the explanation is credible</li>
<li>Represent you before the grievance panel if the matter is referred</li></ul>
</div><div class="panel"><p class="kicker">First steps</p>
<p><strong>Do not ignore the letter.</strong> Failing to respond can become its own problem.</p>
<p><strong>Do not guess.</strong> An explanation that later proves wrong does more damage than the overdraft.</p>
<p><strong>Pull the records now.</strong> Bank statements, ledgers, reconciliations and the checks involved.</p>
<p><strong>Get advice before you answer.</strong> The first response sets the course of the matter.</p>
</div></div></section>
{CTA}'''
page("trust-account-overdraft.html","CT Trust Account Overdraft Notice Lawyer | Rich Rochlin",
 "Received an overdraft notice from Connecticut Statewide Bar Counsel about your clients' funds account, or a random audit? Get help answering before it becomes a grievance.",
 "Trust account overdrafts", od)

# ---------------- How to respond guide
HOWTO = [
 ("Read the complaint and calendar the deadline","Under Practice Book section 2-32 (a) (1), your response is due within 30 days of the date the notice was mailed to you, not the date you received it. Only the grievance panel can extend that time, for good cause, so ask in writing before the deadline runs."),
 ("Do not contact the complainant","Do not call, email or write to the person who filed the complaint about the grievance. It can look like retaliation or an attempt to get the complaint withdrawn."),
 ("Preserve and gather your records","Collect the client file, engagement letter, emails, texts, billing records and trust account records. The panel will expect documents, not recollection."),
 ("Identify the rules actually at issue","A grievance is decided under specific Rules of Professional Conduct. Map each allegation to the rule it implicates, and answer that question."),
 ("Answer every allegation, plainly","Respond to each allegation in order. Attach the documents that prove your account. Keep the tone professional and do not attack the complainant."),
 ("Have it reviewed before you file","Your written response is usually the first thing the grievance panel reads about you, and it becomes part of the record. Have a lawyer who knows the process review it before it goes in."),
]
howto_schema = {"@context":"https://schema.org","@type":"HowTo","name":"How to respond to a grievance complaint in Connecticut",
  "description":"Steps for a Connecticut lawyer who has received a grievance complaint from Statewide Bar Counsel.",
  "step":[{"@type":"HowToStep","position":i+1,"name":a,"text":b} for i,(a,b) in enumerate(HOWTO)]}
howto_html = '<ol class="howto">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in HOWTO) + "</ol>"
hw = head("Guide","How to respond to a grievance complaint in Connecticut","Six steps for the first days after you receive a grievance, from a lawyer who read respondents' answers for six years on the Middlesex grievance panel.") + f'''
<section class="band"><div class="wrap split wide"><div>
{howto_html}
<h2 style="margin-top:48px">What the rules say about the process</h2>
<p>Practice Book section 2-32 sets out how a complaint moves after it is filed with Statewide Bar Counsel:</p>
<ul>
<li><strong>A late response is its own violation.</strong> Failing to respond on time is misconduct unless you show good cause (section 2-32 (a) (1)). Rule 8.1 of the Rules of Professional Conduct also bars knowingly failing to respond to a lawful demand for information from a disciplinary authority.</li>
<li><strong>Some complaints are screened out early.</strong> Statewide Bar Counsel, with the committee chair or an attorney designee and a nonattorney member, has 14 days to decide whether to dismiss a complaint before it goes to a panel. If it is dismissed, you receive a copy of the complaint and the reasons, and the complainant has 14 days to appeal the dismissal (sections 2-32 (b) and (c)).</li>
<li><strong>Fee disputes may go to arbitration.</strong> A complaint that alleges only a fee dispute may be stayed and referred to fee arbitration (section 2-32 (a) (3)).</li>
<li><strong>The panel investigation is confidential</strong> unless you ask that it be public (section 2-32 (g)). You may ask the panel for a hearing, which it may hold for good cause (section 2-32 (h)).</li>
<li><strong>The panel decides probable cause within 110 days</strong> of the date the complaint was referred to it, unless the Statewide Grievance Committee grants an extension of up to 30 days (sections 2-32 (i) and (j)). Your response and the complaint become part of the panel's record.</li>
<li><strong>What happens next depends on that decision.</strong> If the panel finds no probable cause, the complaint is dismissed and that decision is final, unless the complaint alleges a crime. If it finds probable cause, the matter goes to the Statewide Grievance Committee, and the finding becomes a matter of public record (sections 2-32 (i) and (k)).</li>
</ul>
<p class="note">Sources: Connecticut Practice Book, official 2026 edition, published by the Connecticut Judicial Branch: <a href="https://www.jud.ct.gov/Publications/PracticeBook/PB.pdf#page=148">section 2-32, filing complaints against attorneys</a>; <a href="https://www.jud.ct.gov/Publications/PracticeBook/PB.pdf#page=73">Rule 8.1 of the Rules of Professional Conduct</a>. See also the <a href="https://www.jud.ct.gov/sgc/">Statewide Grievance Committee</a> on the Judicial Branch website. Also checked against the <a href="https://www.jud.ct.gov/legalresources/Docs/LJDocs/Misc/2026/26/pblj_8752.pdf">Superior Court rule amendments effective January 1, 2027</a>, which do not change section 2-32 or Rule 8.1. Last checked against the rules on December 19, 2026.</p>
<p class="note">This guide is general information about the Connecticut grievance process, not legal advice about your matter.</p>
</div><div class="panel"><p class="kicker">From the panel's side</p><h3>What persuades a grievance panel</h3>
<p>A response that is complete, organized and documented, that takes the complaint seriously without conceding what is not true, and that shows the lawyer understands the rule at issue.</p>
<p>What hurts: anger at the complainant, gaps in the story, missing documents and explanations that change over time.</p>
<p style="margin-top:28px"><a class="btn" href="contact.html">Have your response reviewed</a></p>
<p style="margin-top:20px"><a class="more" href="grievance-complaint-defense.html">Grievance complaint defense</a></p>
</div></div></section>
{CTA}'''
page("how-to-respond-to-a-grievance.html","How to Respond to a Grievance Complaint in Connecticut",
 "Got a grievance complaint? Six steps for Connecticut lawyers, and what Practice Book 2-32 says about the 30-day response, confidentiality and probable cause.",
 "How to respond to a grievance", hw, [howto_schema])

# ---------------- Landing page: just received a grievance
# Sorts out which letter arrived and gets the reader on the phone. The step-by-step response guide stays on
# how-to-respond-to-a-grievance.html; link to it rather than repeating it here.
PB = "https://www.jud.ct.gov/Publications/PracticeBook/PB.pdf#page="
LETTERS = [
 ("A complaint sent to a grievance panel","Someone has filed a complaint and the panel wants your written answer. This is the letter most lawyers mean when they say they have been grieved.","Your response is due within 30 days of the date the notice was mailed.","Practice Book 2-32 (a) (1)"),
 ("A dismissal from Statewide Bar Counsel","The complaint was screened out before it reached a panel. Keep the letter: the person who filed it can still appeal.","The complainant has 14 days from the mailing of the notice to appeal.","Practice Book 2-32 (c)"),
 ("An overdraft or records request","Your bank reported an overdraft on a trust account. This is not yet a grievance, and the explanation you give can decide whether it becomes one. <a href=\"trust-account-overdraft.html\">More on overdraft letters</a>.","Use the date in the letter. Not responding is grounds for Disciplinary Counsel to seek an interim suspension.","Practice Book 2-28 (h)"),
 ("A finding of probable cause","The panel has finished and the case is going forward. The finding is public, and so is the hearing that follows. <a href=\"reviewing-committee-hearing.html\">More on these hearings</a>.","Start preparing for the hearing now.","Practice Book 2-32 (k) and 2-35 (g)"),
 ("A presentment complaint","Disciplinary Counsel has sued in Superior Court, where a judge can suspend or disbar. <a href=\"presentment-defense.html\">More on presentments</a>.","The rule calls for a hearing within 60 days of the date the complaint was filed with the court.","Practice Book 2-47 (a)"),
]
letters_html = '<ul class="paths">' + "".join(f'<li{" class=\"main\"" if i==0 else ""}><h3>{a}</h3><p>{b}</p><p class="when">{c}<span class="cite">{d}</span></p></li>' for i,(a,b,c,d) in enumerate(LETTERS)) + '</ul>'
LP_FAQ = [
 ("Will anyone find out about this?","The panel's investigation is confidential unless you ask for it to be public. That changes if the panel finds probable cause: the finding is a public record, and the hearing after it is public (Practice Book 2-32 (g) and (k), 2-35 (g))."),
 ("Can I get more time to respond?","Sometimes. Only the grievance panel can extend the 30 days, and only for good cause. A late response is itself misconduct unless you show good cause, so ask before the deadline passes (Practice Book 2-32 (a) (1))."),
 ("Can I use my client's file to defend myself?","Yes, within limits. Rule 1.6 (d) lets a lawyer reveal client information to respond to allegations in a proceeding about the lawyer's representation of that client. The commentary says to disclose no more than you reasonably believe necessary, so decide what goes in before you attach the whole file."),
 ("The person who filed it is still my client. What now?","Raise this first when you call. Whether you can stay in the case, and what you can say to the client in the meantime, depends on the facts and on any court dates coming up."),
]
jg = f'''<section class="lp-hero"><div class="wrap"><div>
<h1>Just received a Connecticut grievance?</h1>
<p class="lead">Talk to a lawyer before you answer it. Rich Rochlin sat on the Middlesex grievance panel for six years, reading responses like the one you are about to write. He now defends Connecticut lawyers.</p>
<div class="lp-act"><a class="btn" href="tel:{PHONE_TEL}">Call {PHONE}</a><a class="btn line" href="mailto:{EMAIL}">Email Rich</a></div>
<p class="note">The call is confidential. If you email {EMAIL}, send only your name and number, not details of the complaint.</p>
</div><div class="lp-clock"><b>30</b><p class="unit">days to respond</p><p>If a complaint was sent to a grievance panel, the time runs from the date the notice was mailed to you, not the date you opened it.</p><p>Find the mailing date before you call. <a href="{PB}148">Practice Book 2-32 (a) (1)</a></p></div>
</div></section>
<section class="band"><div class="wrap">
<h2>Which letter did you get?</h2>
<p class="lead">Connecticut lawyers use the word grievance for several different letters. Each has its own clock.</p>
{letters_html}
</div></section>
<section class="band stone"><div class="wrap split">
<div><h2>What can wait until we talk</h2>
<ul class="checks"><li>Answering the complaint, even with a short note</li><li>Calling or writing to the person who filed it</li><li>Offering a refund or anything else to make it go away</li><li>Changing or adding to the file. Keep it exactly as it is.</li></ul>
<p>When you are ready to work on the response, read <a class="more" href="how-to-respond-to-a-grievance.html">how to respond to a grievance</a>.</p></div>
<div><h2>What we will cover on the call</h2>
<ul class="checks"><li>Which stage you are in and the date that controls it</li><li>Which Rules of Professional Conduct are really at issue</li><li>What the panel will want to see, and what to leave out</li><li>Whether your malpractice policy asks you to give notice</li><li>Whether you need a lawyer for this, and what comes next if you do</li></ul></div>
</div></section>
<section class="band"><div class="wrap split center">
<div>{PORTRAIT}</div>
<div><h2>He has been on the other side of your letter.</h2>
<p>For six years Rich Rochlin read complaints and responses on the Middlesex judicial district grievance panel and voted on probable cause. He has practiced in Connecticut for 26 years, much of it in the courtroom.</p>
<p>Good lawyers get grieved. The first response matters because it is what the panel reads first.</p>
<p class="note">Attorney Rochlin no longer serves on a panel, has no influence over any panel or committee, and does not represent lawyers in matters he heard.</p>
<p><a class="btn" href="tel:{PHONE_TEL}">Call {PHONE}</a></p></div>
</div></section>
<section class="band stone"><div class="wrap" style="max-width:920px">
<h2>Questions lawyers ask first</h2>
{faq_html(LP_FAQ)}
<p style="margin-top:32px">If this is weighing on you, Lawyers Concerned for Lawyers Connecticut is free and confidential: <a href="tel:+18004971422">1-800-497-1422</a>.</p>
<p class="note" style="margin-top:32px">Sources: Connecticut Practice Book, official 2026 edition: <a href="{PB}148">section 2-32</a>, <a href="{PB}144">section 2-28</a>, <a href="{PB}153">section 2-35</a>, <a href="{PB}161">section 2-47</a>, and <a href="{PB}22">Rule 1.6 of the Rules of Professional Conduct</a>. Also checked against the <a href="https://www.jud.ct.gov/legalresources/Docs/LJDocs/Misc/2026/26/pblj_8752.pdf">Superior Court rule amendments effective January 1, 2027</a>, which do not change the provisions described here. Assistance program: <a href="https://www.jud.ct.gov/LCL.htm">Connecticut Judicial Branch</a>. Last checked December 25, 2026. This page is general information, not legal advice about your matter.</p>
</div></section>'''
page("just-grieved.html","Just Received a Connecticut Grievance? Call Before You Answer",
 "Connecticut lawyers: which grievance letter did you get, and what is its deadline? Talk to a former Middlesex grievance panel member before you answer.",
 "Just received a grievance", jg, landing=True)

# ---------------- 404
nf = head("Page not found","That page is not here","The page may have moved. Try one of these instead.") + f'''
<section class="band"><div class="wrap"><ul class="checks" style="max-width:560px">{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div></section>'''
page("404.html","Page not found | Rich Rochlin","The page you were looking for could not be found.","Page not found", nf)

# ---------------- sitemap & robots
urls = [DOMAIN+"/"] + [DOMAIN+"/"+h for h,_ in NAV[1:]+LANDING]
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n" for u in urls)+"</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
print("ok")
