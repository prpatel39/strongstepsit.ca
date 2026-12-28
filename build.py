import re
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
services=[("Managed IT Services","L1–L3 support, helpdesk, patching, remote monitoring and asset management."),
("Microsoft 365 & Digital Workplace","Exchange, SharePoint, Teams, Entra ID, Intune and migrations."),
("Network & Infrastructure","LAN/WAN, firewalls, switches, VLANs, Wi-Fi, VPN and cabling."),
("Cybersecurity Services","EDR/MDR, SOC partner, MFA, assessments, training and incident response."),
("Cloud Infrastructure & Engineering","Azure virtual machines, cloud networking, migrations, hybrid cloud and FinOps."),
("Backup & Disaster Recovery","Microsoft 365, endpoint, server and cloud backups, recovery plans and testing."),
("IT Hardware & Procurement","Laptops, servers, network gear, licensing and lifecycle management."),
("IT Consulting & Strategy","Assessments, health checks, roadmaps, vCIO services and budgeting."),
("Business Automation & Software","Power Automate, Power Apps, API, ERP and CRM integration, and AI workflows."),
("Data Analytics & BI","Power BI dashboards, SQL support, ETL and data warehousing."),
("Server, Database & Enterprise","Windows and Linux Server, Active Directory, Group Policy, Hyper-V, VMware and database administration."),
("Communications & Collaboration","VoIP, Teams Phone, conference rooms and telecom management.")]
industries=[("Professional Services","Secure files, reliable email and quick help for client-facing teams."),
("Healthcare Clinics","Protect patient information and keep booking and records systems available."),
("Construction & Engineering","Connect offices and job sites, and manage field devices."),
("Retail & Hospitality","Dependable Wi-Fi, point of sale networks and multi-location support."),
("Manufacturing","Keep production networks, servers and backups dependable."),
("Non-profits","Practical technology plans that respect tight budgets.")]
esc=lambda s:s.replace('&','&amp;')
def cards(items): return '<div class="grid">'+''.join(f'<article id="{slug(n)}"><h3>{esc(n)}</h3><p>{d}</p></article>' for n,d in items)+'</div>'
mark='<svg width="36" height="36" viewBox="0 0 96 96" aria-hidden="true"><path fill="#0ea5e9" d="M32 8H88V28H52V40H88V68H64V88H8V68H44V56H8V32H32Z"/></svg>'
def menu(t,links): return f'<details name="nav"><summary>{t}</summary><div>'+''.join(f'<a href="{h}">{esc(n)}</a>' for n,h in links)+'</div></details>'
nav=(menu("Services",[("All services","services.html")]+[(n,f"services.html#{slug(n)}") for n,_ in services])
 +menu("Industries",[(n,f"industries.html#{slug(n)}") for n,_ in industries])
 +menu("Resources",[("Free IT evaluation","evaluation.html"),("Common questions","resources.html")])
 +menu("About",[("About us","about.html"),("Book a meeting","book.html")])
 +'<a href="pricing.html">Pricing</a><a class="btn" href="book.html">Book a meeting</a>')
def page(file,title,body):
    open(file,'w').write(f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Strong Steps IT</title>
<link rel="icon" href="favicon.svg">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><a class="logo" href="index.html">{mark}<span>Strong Steps <b>IT</b></span></a><nav>{nav}</nav></header>
<main>{body}</main>
<footer><p>© 2026 Strong Steps IT · <a href="mailto:info@strongstepsit.ca">info@strongstepsit.ca</a></p></footer>
<script src="site.js"></script>
</body>
</html>''')
cta='<section class="band"><h2>Not sure where your IT stands?</h2><p>Get a free evaluation of your IT structure.</p><a class="btn" href="evaluation.html">Request a free evaluation</a></section>'
def hero(h,p,extra=''): return f'<section class="hero"><h1>{h}</h1><p>{p}</p>{extra}</section>'
def form(kind,button): return f'''<form data-kind="{kind}"><label>Name<input name="Name" required></label><label>Work email<input type="email" name="Email" required></label><label>Company<input name="Company"></label><label>Number of users<input type="number" min="1" name="Users"></label><label>Preferred days and times, or details<textarea name="Details" rows="4" required></textarea></label><button class="btn">{button}</button><p>This opens your email app. Press send there to reach us.</p></form>'''
page('index.html','Managed IT services',hero('Strong steps for your technology.','Support, security, cloud and strategy from one team.','<a class="btn" href="book.html">Book a meeting</a> <a class="btn alt" href="evaluation.html">Free IT evaluation</a>')
 +'<section><h2>What we do</h2>'+cards(services[:6])+'<p><a href="services.html">See all 12 services</a></p></section>'
 +'<section><h2>How we get started</h2><div class="grid"><article><h3>1. Meet</h3><p>Tell us what is slowing you down.</p></article><article><h3>2. Evaluate</h3><p>We review your IT structure at no cost.</p></article><article><h3>3. Improve</h3><p>You get priorities and we agree on the next steps.</p></article></div></section>'+cta)
page('services.html','Services',hero('Our 12 services','Choose what you need now and add more as you grow.')+'<section>'+cards(services)+'</section>'+cta)
page('industries.html','Industries',hero('Industries we support','Technology shaped around how your organisation works.')+'<section>'+cards(industries)+'</section>'+cta)
tiers=[("Essentials","For small, cloud-based teams.",["Helpdesk support","Patching and monitoring","Microsoft 365 administration"]),
("Managed","For growing businesses with servers or several sites.",["Everything in Essentials","Network and server management","Backup monitoring and testing"]),
("Managed + Security","For businesses with stricter security needs.",["Everything in Managed","EDR/MDR and security training","Incident response planning and vCIO reviews"])]
page('pricing.html','Pricing',hero('Managed IT plans','Every plan is quoted in writing after we understand your setup.')+'<section id="pricing"><div class="grid">'+''.join(f'<article><h3>{n}</h3><p>{d}</p><p class="price">Custom quote</p><ul>'+''.join(f'<li>{x}</li>' for x in f)+'</ul><a class="btn" href="book.html">Get a quote</a></article>' for n,d,f in tiers)+'</div></section>'+cta)
qs=["Have you restored a file from backup in the last 6 months?","Is multi-factor authentication on for every account?","Is access removed the same day someone leaves?","Are computers and servers patched on a schedule?","Is your network and equipment documented?","Do you have a written disaster recovery plan?"]
quiz='<section><h2>Quick self-check</h2><div id="quiz">'+''.join(f'<label class="q"><input type="checkbox"> {q}</label>' for q in qs)+'</div><p id="score" aria-live="polite">Tick everything you can answer yes to.</p></section>'
page('evaluation.html','Free IT evaluation',hero('Free evaluation of your IT structure','We look at your network, devices, accounts, security and backups, then tell you the gaps and what to fix first.')+quiz+'<section><h2>Request your free evaluation</h2>'+form('Free IT evaluation','Request evaluation')+'</section>')
faq=[("Is the evaluation really free?","Yes. There is no obligation to buy anything afterwards."),("Can you work with our internal IT person?","Yes. We can support your staff or take on specific areas."),("Do we need to replace our equipment?","Not necessarily. We first review what you have.")]
page('resources.html','Resources',hero('Resources','Answers to common questions.')+'<section>'+''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)+'</section>'+cta)
page('about.html','About',hero('About Strong Steps IT','We help organisations improve their technology one solid step at a time.')+'<section><h2>How we work</h2>'+cards([("Plain language","You should understand what we recommend and why."),("Written scope","You know what is covered before work starts."),("Your systems stay yours","You keep ownership of your accounts and documentation.")])+'</section>'+cta)
page('book.html','Book a meeting',hero('Book a meeting','A 30-minute conversation about your business and your IT.','<a id="booking" class="btn" hidden>Choose a time online</a>')+'<section>'+form('Meeting request','Request a meeting')+'</section>')
open('favicon.svg','w').write(mark.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))
