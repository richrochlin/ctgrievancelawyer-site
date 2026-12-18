import json, os, sys
OUT = sys.argv[1]
DOMAIN = "https://www.ctgrievancelawyer.com"   # swap once the domain is chosen
NAME = "Rich Rochlin"
FIRM = "Rich Rochlin Law Group, LLC"
PHONE = "(860) 357-9158"
PHONE_TEL = "+18603579158"

OFFICES_L = [("West Hartford","10 N Main St #3","West Hartford, CT 06107","(860) 357-9158","+18603579158"),
 ("Middletown","124 Washington Street, Suite 300","Middletown, CT 06457","(860) 357-9158","+18603579158"),
 ("Bristol","5 Maple St","Bristol, CT 06010","(860) 847-8537","+18608478537")]
OFFICES = "".join(f'<p>{n}<br>{a}<br>{c}<br><a href="tel:{t}">{ph}</a></p>' for n,a,c,ph,t in OFFICES_L)
NAV = [("index.html","Home"),("grievance-complaint-defense.html","Grievance complaints"),
       ("presentment-defense.html","Presentments"),("ct-grievance-process.html","The CT process"),
       ("about.html","About"),("faq.html","FAQ"),("contact.html","Contact")]

def page(fn, title, desc, h1crumb, body, schema=None):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fn else ""}>{t}</a>' for h,t in NAV)
    canon = DOMAIN + "/" + ("" if fn=="index.html" else fn)
    crumbs = ""
    ld = []
    if fn != "index.html":
        crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / {h1crumb}</nav>'
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
            {"@type":"ListItem","position":2,"name":h1crumb,"item":canon}]})
    if schema: ld += schema
    ldtags = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    body = body.replace("{CRUMBS}", crumbs)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Draft website for a Connecticut lawyer who defends attorneys facing grievance complaints, reviewing committee hearings and presentments. Visitors read about the grievance process, the lawyer's background and request a confidential consultation. Deep blue law-firm style with a serif headline and a stepped illustration of the discipline process.">
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}">
<meta name="robots" content="index,follow">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
{ldtags}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html">{NAME}<small>Connecticut attorney grievance defense</small></a>
<nav class="main" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="band"><div class="wrap">
<div><p><strong>{FIRM}</strong></p><p>Defending Connecticut lawyers before grievance panels, the Statewide Grievance Committee and the Superior Court.</p></div>
<div><p><strong>Offices</strong></p>{OFFICES}<p><a href="https://www.richrochlinlaw.com/">richrochlinlaw.com</a></p></div>
<div><p><strong>Pages</strong></p>{"".join(f'<a href="{h}">{t}</a>' for h,t in NAV[1:])}</div>
<p class="disclaimer">Attorney advertising. This website is general information about the Connecticut attorney discipline process and is not legal advice. Contacting this office does not create an attorney-client relationship. Prior results do not guarantee a similar outcome. Best Lawyers and Super Lawyers recognitions are awarded by those organizations; see their websites for selection methodology. Attorney Rochlin does not represent attorneys in any matter in which he participated as a member of a grievance panel.</p>
</div></footer>
<script>{{const f=document.getElementById('consult');if(f){{f.addEventListener('submit',e=>{{e.preventDefault();document.getElementById('sent').textContent='Thank you. In this draft the form is not connected yet; on the live site this goes straight to the office.';f.reset();}});}}}}</script>
</body>
</html>'''
    open(os.path.join(OUT, fn), "w").write(html)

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
 ("Is our conversation confidential?","Yes. Consultations about a grievance are confidential. Please do not send confidential details through the website form; use it only to ask for a call."),
]

def faq_html(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items)

faq_schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
org_schema = {"@context":"https://schema.org","@type":"LegalService","name":FIRM,"url":DOMAIN+"/","telephone":PHONE_TEL,
  "areaServed":{"@type":"State","name":"Connecticut"},
  "description":"Defense of Connecticut attorneys in grievance complaints, Statewide Grievance Committee hearings and Superior Court presentments.",
  "knowsAbout":["Attorney grievance defense","Statewide Grievance Committee","Presentment defense","Attorney discipline","Rules of Professional Conduct"],
  "founder":{"@type":"Person","name":NAME},"parentOrganization":{"@type":"LegalService","name":FIRM,"url":"https://www.richrochlinlaw.com/"},"sameAs":["https://www.richrochlinlaw.com/"],
  "address":[{"@type":"PostalAddress","streetAddress":"10 N Main St #3","addressLocality":"West Hartford","addressRegion":"CT","postalCode":"06107","addressCountry":"US"},
   {"@type":"PostalAddress","streetAddress":"124 Washington Street, Suite 300","addressLocality":"Middletown","addressRegion":"CT","postalCode":"06457","addressCountry":"US"},
   {"@type":"PostalAddress","streetAddress":"5 Maple St","addressLocality":"Bristol","addressRegion":"CT","postalCode":"06010","addressCountry":"US"}]}
person_schema = {"@context":"https://schema.org","@type":"Person","name":NAME,"jobTitle":"Attorney","worksFor":{"@type":"LegalService","name":FIRM,"url":"https://www.richrochlinlaw.com/"},"sameAs":["https://www.richrochlinlaw.com/attorneys/rich-rochlin/"],
  "description":"Connecticut trial lawyer with 26 years of practice and six years of service on the Middlesex grievance panel.","award":["Connecticut Super Lawyers 2020-2026","The Best Lawyers in America 2027, Family Law"],
  "knowsAbout":["Attorney grievance defense","Trial practice","Civil litigation"]}

CTA = f'''<section class="band dark"><div class="wrap split">
<div><h2>A grievance is a case. Defend it like one.</h2><p class="muted">Early, careful work at the panel stage is the best chance of ending a grievance before it becomes public. Call for a confidential consultation.</p></div>
<div><p><a class="btn" href="contact.html">Request a confidential consultation</a></p><p>Or call <a href="tel:{PHONE_TEL}">{PHONE}</a></p></div>
</div></section>'''

# ---------------- Home
cards = [
 ("grievance-complaint-defense.html","Grievance complaints","You have a complaint and a deadline. We build the written response, gather the records and prepare you for any panel hearing, with the aim of a no-probable-cause finding."),
 ("ct-grievance-process.html","Reviewing committee hearings","When probable cause is found, the hearing is a trial in all but name. We cross-examine, present witnesses and make the record you may need on appeal."),
 ("presentment-defense.html","Presentments and Superior Court discipline","Suspension and disbarment are decided by a judge. We defend presentments with full trial preparation, and negotiate when that serves you better."),
 ("contact.html","Trust account and overdraft inquiries","A bank-reported overdraft or record-keeping question can open a grievance. We help you answer quickly and fix the books before small problems grow."),
 ("contact.html","Reinstatement and conditions","Help meeting conditions on time, and representing lawyers seeking reinstatement after suspension."),
 ("contact.html","Ethics guidance before a grievance","Confidential advice when a client dispute, fee question or conflict looks like it may turn into a complaint."),
]
home = f'''<section class="hero band"><div class="wrap">
<div><h1>Connecticut attorney grievance defense from a trial lawyer who sat on the panel</h1>
<p class="lead">If you have been grieved, you need someone who knows how panel members read a file and who will defend your license like a trial. Rich Rochlin spent six years deciding grievance complaints on the Middlesex grievance panel and 26 years in practice, much of it in the courtroom.</p>
<div class="cta"><a class="btn" href="contact.html">Confidential consultation</a><a class="btn ghost" href="ct-grievance-process.html">How the process works</a></div></div>
<div>{HERO_SVG}</div>
</div></section>
<section class="band"><div class="wrap">
<div class="facts"><div><b>6 years</b><span>on the Middlesex judicial district grievance panel, deciding probable cause</span></div>
<div><b>26 years</b><span>of practice, from Shipman &amp; Goodwin partner to courtroom litigator</span></div>
<div><b>Super Lawyers</b><span>Connecticut Super Lawyers 2020 to 2026; Best Lawyers in America 2027</span></div></div>
</div></section>
<section class="band"><div class="wrap">
<h2>Who we defend, and how</h2>
<p>Connecticut lawyers in every practice area, at every stage of the discipline process: from the first letter from Statewide Bar Counsel through a presentment in Superior Court.</p>
<div class="grid">{"".join(f'<div class="card"><h3><a href="{h}">{t}</a></h3><p>{d}</p></div>' for h,t,d in cards)}</div>
</div></section>
<section class="band panel"><div class="wrap split">
<div><h2>Six years on the other side of the table</h2>
<p>As a member of the Middlesex grievance panel, Rich Rochlin reviewed complaints, read respondents' answers and voted on probable cause. That experience shows which responses close a file and which keep it open: the defensive tone that reads as evasive, the missing document that invites a hearing, the explanation that arrives too late.</p>
<p>He no longer serves on a panel, has no influence over any panel or committee, and does not represent lawyers in matters he heard. What he offers is judgment, earned on the panel, about what persuades.</p></div>
<div><h2>A trial lawyer's defense</h2>
<p>Once probable cause is found, a grievance becomes adversarial: Disciplinary Counsel presents evidence, witnesses testify and a record is made. Lawyers who treat that hearing as a conversation are often surprised by the result.</p>
<p>Rich prepares a reviewing committee hearing or a presentment the way he prepares a trial: theory of the case, witness preparation, cross-examination, exhibits and a record built for appeal. Aggressive where it helps, measured where it persuades.</p></div>
</div></section>
<section class="band"><div class="wrap split">
<div><h2>How a Connecticut grievance moves</h2><p>Four stages, each with its own decision-makers and its own chance to end the case. <a href="ct-grievance-process.html">Read the full guide</a>.</p></div>
<div>{steps_html}</div>
</div></section>
<section class="band panel"><div class="wrap"><h2>Common questions</h2>{faq_html(FAQ[:4])}<p style="margin-top:16px"><a href="faq.html">More questions and answers</a></p></div></section>
{CTA}'''
page("index.html","Connecticut Grievance Defense Lawyer | Attorney Discipline Defense | Rich Rochlin",
 "Connecticut attorney grievance defense from a trial lawyer who served six years on the Middlesex grievance panel. Defending lawyers before grievance panels, the Statewide Grievance Committee and in presentments.",
 "Home", home, [org_schema])

# ---------------- Grievance complaint defense
gc = f'''<section class="band"><div class="wrap">{{CRUMBS}}
<h1>Defending a grievance complaint in Connecticut</h1>
<p class="lead">The written response to a grievance complaint is usually the first, and sometimes the only, thing the grievance panel reads about you. It should be written by someone who has read hundreds of them from the panel's side.</p>
<div class="split" style="margin-top:28px"><div>
<h2>What happens when you are grieved</h2>
<p>Statewide Bar Counsel sends you the complaint and refers it to the grievance panel for the judicial district. You have a short deadline, usually 30 days, to file a written response, and the panel then decides whether there is probable cause that you violated the Rules of Professional Conduct.</p>
<p>If the panel finds no probable cause, the complaint is dismissed and, unless the complaint alleged a crime, that decision is final. If it finds probable cause, the matter goes to a public hearing before a reviewing committee of the Statewide Grievance Committee.</p>
<h2>What we do</h2>
<ul><li>Review the complaint, your file and the rules actually at issue</li>
<li>Assemble the documents, emails and billing records the panel will want to see</li>
<li>Write a response that answers every allegation, plainly and completely</li>
<li>Prepare you for any panel hearing or interview with grievance counsel</li>
<li>Advise on fee disputes, file returns and other issues that can be resolved early</li></ul>
</div><div class="card">
<h2>Mistakes panels see every month</h2>
<p><strong>Attacking the complainant.</strong> Panels notice tone. Anger at a former client reads as the problem, not the defense.</p>
<p><strong>Answering only part of the complaint.</strong> An allegation left unanswered looks conceded.</p>
<p><strong>Missing the deadline.</strong> Late or missing responses can lead to their own findings.</p>
<p><strong>Over-explaining.</strong> Long narratives bury the documents that prove you were right.</p>
<p><strong>Ignoring the rule.</strong> The question is whether a specific rule was violated, not whether the client was unhappy.</p>
</div></div></div></section>
{CTA}'''
page("grievance-complaint-defense.html","Grievance Complaint Defense for Connecticut Attorneys | Rich Rochlin",
 "Received a grievance complaint in Connecticut? A former grievance panel member and trial lawyer prepares your response and defends you before the grievance panel.",
 "Grievance complaints", gc)

# ---------------- Presentment
pr = f'''<section class="band"><div class="wrap">{{CRUMBS}}
<h1>Presentment defense in Connecticut Superior Court</h1>
<p class="lead">A presentment puts your license before a Superior Court judge, who can suspend or disbar you. It is a trial, and it needs a trial lawyer.</p>
<div class="split" style="margin-top:28px"><div>
<h2>How a presentment starts</h2>
<p>The Statewide Grievance Committee may direct Disciplinary Counsel to file a presentment when it finds misconduct by clear and convincing evidence and believes the court should impose discipline more serious than the committee can. A presentment also follows when a lawyer receives more than three reprimands in five years, and can follow a failure to meet a condition on time.</p>
<p>The court holds a hearing and may dismiss the complaint or impose any discipline it considers appropriate to protect the public, including reprimand, suspension or disbarment, with or without conditions.</p>
</div><div>
<h2>How we defend it</h2>
<ul><li>Full review of the grievance record and the committee's findings</li>
<li>Discovery and investigation, including witnesses Disciplinary Counsel did not call</li>
<li>Expert and character evidence, and mitigation presented as evidence rather than as pleas</li>
<li>Cross-examination of complainants and other witnesses</li>
<li>Negotiated resolutions where they protect your practice better than a hearing</li>
<li>Preserving the record for appeal</li></ul>
</div></div></div></section>
{CTA}'''
page("presentment-defense.html","Presentment Defense Lawyer in Connecticut | Suspension and Disbarment Defense",
 "Defense of Connecticut attorneys facing presentment in Superior Court, where suspension or disbarment is possible. Trial-tested representation from a former grievance panel member.",
 "Presentments", pr)

# ---------------- Process guide
proc = f'''<section class="band"><div class="wrap">{{CRUMBS}}
<h1>The Connecticut attorney grievance process, step by step</h1>
<p class="lead">A plain-language guide for lawyers who have been grieved, written by a lawyer who served on a grievance panel. It describes the usual path under the Connecticut Practice Book; your matter may differ.</p>
<div class="split" style="margin-top:28px"><div>{steps_html}</div>
<div class="card"><h2>Who decides what</h2>
<p><strong>Statewide Bar Counsel</strong> screens new complaints and refers them to a grievance panel or recommends dismissal.</p>
<p><strong>Local grievance panels</strong>, one for each judicial district, investigate and decide probable cause. Each has two lawyers and one non-lawyer, none with an office in that district.</p>
<p><strong>The Statewide Grievance Committee</strong> hears probable cause matters through reviewing committees of two lawyers and one non-lawyer.</p>
<p><strong>The Office of Chief Disciplinary Counsel</strong> presents cases at reviewing committee hearings and prosecutes presentments.</p>
<p><strong>The Superior Court</strong> hears presentments and alone can suspend or disbar.</p></div></div>
<h2 style="margin-top:40px">Possible outcomes</h2>
<div class="grid">
<div class="card"><h3>Dismissal</h3><p>The best result, available at the panel stage, at the reviewing committee and in court.</p></div>
<div class="card"><h3>Conditions</h3><p>Continuing legal education, restitution, fee arbitration, audits, return of a file or treatment, often alongside a reprimand.</p></div>
<div class="card"><h3>Reprimand</h3><p>A public finding of misconduct on your permanent record. More than three in five years requires a presentment.</p></div>
<div class="card"><h3>Presentment</h3><p>Referral to the Superior Court, which may impose any discipline up to disbarment.</p></div>
</div>
<p class="note" style="margin-top:20px">Sources: Connecticut Judicial Branch, Statewide Grievance Committee FAQ; Connecticut Practice Book chapter 2.</p>
</div></section>
{CTA}'''
page("ct-grievance-process.html","Connecticut Attorney Grievance Process Explained | Probable Cause to Presentment",
 "How a Connecticut attorney grievance works: Statewide Bar Counsel, local grievance panels, probable cause, reviewing committee hearings, reprimands and presentments.",
 "The CT grievance process", proc)

# ---------------- About
about = f'''<section class="band"><div class="wrap">{{CRUMBS}}
<div class="split"><div>
<h1>Rich Rochlin</h1>
<p class="lead">Trial lawyer. Former Middlesex grievance panel member. Counsel to lawyers whose licenses are on the line.</p>
<p>Rich Rochlin has practiced law in Connecticut for 26 years. He began in large-firm practice at Bingham McCutchen and Dechert, and became a partner at Shipman &amp; Goodwin in its Corporate Trust and Commercial Finance groups. He then founded Rich Rochlin Law Group, where he has handled complex civil litigation, business disputes and contested family cases, and served as local counsel to the New York Yankees in a case against the State of Connecticut.</p>
<p>For six years he served on the Middlesex judicial district grievance panel, reviewing complaints against lawyers, reading their responses and deciding whether there was probable cause of misconduct. He saw what good lawyers get wrong when they are suddenly the respondent, and what persuades a panel to close a file.</p>
<p>He has been appointed a special master by the Hartford Superior Court, Family Division, has taught continuing legal education programs for the Connecticut Bar Association, and instructs other lawyers through the Hartford County Bar Association.</p>
<p>His grievance defense practice brings those experiences together: an insider's understanding of the process and a trial lawyer's willingness to fight when a case has to be tried.</p>
</div><div class="card">
<h2>Background</h2>
<p><strong>Grievance panel:</strong> six years, Middlesex judicial district grievance panel</p>
<p><strong>Practice:</strong> 26 years; founder, Rich Rochlin Law Group, LLC; former partner, Shipman &amp; Goodwin LLP</p>
<p><strong>Super Lawyers:</strong> Connecticut Super Lawyers, 2020 to 2026; Connecticut Rising Stars, 2010 to 2015</p>
<p><strong>Best Lawyers:</strong> The Best Lawyers in America, 2027, Family Law</p>
<p><strong>Court appointments:</strong> Special master, Hartford Superior Court, Family Division</p>
<p><strong>Teaching:</strong> CLE programs for the Connecticut Bar Association; Hartford County Bar Association instructor</p>
</div></div></div></section>
{CTA}'''
page("about.html","About Rich Rochlin | Connecticut Grievance Defense and Trial Lawyer",
 "Rich Rochlin is a Connecticut trial lawyer with 26 years of practice who served six years on the Middlesex grievance panel. Connecticut Super Lawyers 2020 to 2026; Best Lawyers 2027.",
 "About", about, [person_schema])

# ---------------- FAQ
faqp = f'''<section class="band"><div class="wrap">{{CRUMBS}}
<h1>Connecticut grievance questions, answered</h1>
<p class="lead">Straight answers to what lawyers ask in the first call after being grieved.</p>
{faq_html(FAQ)}
</div></section>
{CTA}'''
page("faq.html","Connecticut Attorney Grievance FAQ | What to Do When You Are Grieved",
 "Answers for Connecticut lawyers facing a grievance: first steps, confidentiality, possible discipline, presentments and why panel experience matters.",
 "FAQ", faqp, [faq_schema])

# ---------------- Contact
contact = f'''<section class="band"><div class="wrap">{{CRUMBS}}
<div class="split"><div>
<h1>Request a confidential consultation</h1>
<p class="lead">Call <a href="tel:{PHONE_TEL}">{PHONE}</a>, or request a call back and we will reach you, usually the same business day.</p>
<p>Please do not include details of the complaint here. We will discuss them by phone, where the conversation is confidential.</p>
<h2 style="margin-top:28px">Offices</h2>{OFFICES}<p class="note">Contacting this office does not create an attorney-client relationship.</p>
</div><div>
<div class="card"><h2>Talk to Rich today</h2>
<p><a class="btn" href="tel:{PHONE_TEL}">Call {PHONE}</a></p>
<p><a class="btn ghost" href="https://intaker.com/richrochlin/main">Request a call back online</a></p>
<p class="note">The online request goes to the Rich Rochlin Law Group intake team. Share only your name and number; we will discuss the details by phone.</p></div></div></div></div></section>'''
page("contact.html","Contact a Connecticut Grievance Defense Lawyer | Confidential Consultation",
 "Request a confidential consultation about a Connecticut grievance complaint, reviewing committee hearing or presentment.",
 "Contact", contact)

# ---------------- sitemap & robots
urls = [DOMAIN+"/"] + [DOMAIN+"/"+h for h,_ in NAV[1:]]
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)+"</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
print("ok")
