"""Writes site/data/pages/coagent-hub.js from the trades catalogue plus fixed prose."""
import csv, html, sys
from collections import OrderedDict

CSV = r"G:\agentcraftr-backend\data\trades.csv"
OUT = r"G:\agent-craftr-docs\site\data\pages\coagent-hub.js"

# Main app per sector; trades that belong elsewhere are listed as exceptions.
SECTOR_APP = {
    "Food and Grocery": "SaudaSulf", "Restaurant": "KhanaPeena", "Medical and Health": "DawaDaru",
    "Beauty, Spa and Salon": "SajDhaj", "Shopping and Retail": "SaudaSulf", "Clothing and Apparel": "SaudaSulf",
    "Automotive": "KaamKaaj", "Education": "IlmHunar", "Finance and Banking": "LenDen",
    "Hotel and Lodging": "SairSapata", "Travel and Transportation": "SairSapata",
    "Event Planning and Service": "SairSapata", "Professional Services": "SalahMashwara",
    "Home Services": "KaamKaaj", "Entertainment": "SajDhaj", "Public Service": "KhidmatKhalq",
    "Non-profit": "KhidmatKhalq", "Industry and Trade (B2B)": "KaarKhana",
    "Agriculture and Livestock": "KhetKhalyan", "Wholesale Markets": "ThokMandi",
    "Media and Creators": "SalahMashwara", "Religious Services": "KhidmatKhalq",
}
EXCEPT = {
    "Wholesale / distributor": "ThokMandi", "Gym / fitness": "SajDhaj", "Pharmacy": "SaudaSulf",
    "Medical store (wholesale)": "ThokMandi", "Medical equipment supplier": "SaudaSulf",
    "Mobile & electronics repair": "KaamKaaj", "Tailor": "KaamKaaj", "Cobbler / shoe repair": "KaamKaaj",
    "Embroidery & stitching unit": "KaamKaaj", "Car showroom / dealer": "SaudaSulf", "Spare parts": "SaudaSulf",
    "Tyre & battery shop": "SaudaSulf", "Rickshaw / loader dealer": "SaudaSulf",
    "Petrol pump / CNG station": "SaudaSulf", "Courier & cargo": "KaamKaaj",
    "Transport / trucking company": "KaarKhana", "Event planner / decorator": "KaamKaaj",
    "Photographer / videographer": "KaamKaaj", "Mehndi & henna artist": "SajDhaj",
    "Sound & lighting": "KaamKaaj", "Construction contractor": "KaamKaaj",
    "Internet / cable provider": "KaamKaaj", "Security services": "KaamKaaj",
    "Printing & advertising": "KaamKaaj", "Islamic books & prayer items": "SaudaSulf",
    "Ziyarat / religious tours": "SairSapata", "Qurbani service (ijtimai qurbani)": "SaudaSulf",
    "Lawyer": "HaqHisab", "Accountant / tax consultant": "HaqHisab", "Architect / interior designer": "HaqHisab",
    "Visa & immigration consultant": "HaqHisab", "Translation & documents": "HaqHisab", "Daycare / Montessori": "IlmHunar",
    "Co-working space": "SairSapata", "Cinema / events tickets": "SajDhaj",
}
SKILL_NAMES = {
    "answers": "Answer from knowledge", "payments": "Payment proof", "orders": "Take orders",
    "prices": "Price list", "bookings": "Book appointments", "quotes": "Quotes", "deals": "Deals / sales pipeline",
    "broadcasts": "Broadcasts", "tracking": "Order / job status", "questions": "Intake questions",
    "staff": "Staff assignment", "tickets": "Tickets", "rentals": "Rentals / stays", "field_reports": "Field reports",
}

rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
by_sector = OrderedDict()
app_trades = OrderedDict((a, []) for a in ["SaudaSulf", "KhanaPeena", "DawaDaru", "SajDhaj", "IlmHunar", "SairSapata",
                                          "KaamKaaj", "HaqHisab", "SalahMashwara", "LenDen", "ThokMandi",
                                          "KaarKhana", "KhetKhalyan", "KhidmatKhalq"])
app_skills = {a: set() for a in app_trades}
for r in rows:
    app = EXCEPT.get(r["trade"], SECTOR_APP[r["sector"]])
    by_sector.setdefault(r["sector"], []).append((r["trade"], app))
    app_trades[app].append(r["trade"])
    app_skills[app].update(r["workflows"].split())
missing = [t for t in EXCEPT if t not in {r["trade"] for r in rows}]
if missing:
    sys.exit(f"exceptions not in catalogue: {missing}")

e = html.escape
order = ["answers", "prices", "payments", "orders", "bookings", "quotes", "deals", "rentals", "tickets", "tracking",
         "questions", "staff", "field_reports", "broadcasts"]

def skills_of(app):
    return ", ".join(SKILL_NAMES[s] for s in order if s in app_skills[app])

trade_rows = []
for sector, items in by_sector.items():
    main = SECTOR_APP[sector]
    names = "; ".join(e(t) + ("" if a == main else f" <i>({a})</i>") for t, a in items)
    trade_rows.append(f"<tr><td><b>{e(sector)}</b><br><small>{len(items)} trades</small></td><td>{main}</td><td>{names}</td></tr>")

app_rows = "\n".join(
    f"<tr><td><b>{a}</b></td><td>{len(ts)}</td><td>{skills_of(a)}</td></tr>" for a, ts in app_trades.items())

body = f"""
<p>The question: one account (say a company with <b>12 WhatsApp numbers</b>, using <b>several of our apps</b>) needs to see everything in <b>CoAgent</b>: what every app did, what every agent did, what every staff member did, and every customer across all of it. This page is the plan for that, with the skills every trade needs and the full list of trades.</p>

<h2>The apps</h2>
<p>CoAgent is the hub (free with WhatsApp). Under it sit the business apps, each owning one kind of work (see <a href="#/page/ecosystem">The ecosystem</a>):</p>
<table>
<tr><th>App</th><th>The work it owns</th></tr>
<tr><td><b>CoAgent</b></td><td>The hub: chats, customers and CRM, staff, marketing, reports, and the basic version of every app's work</td></tr>
<tr><td>1. SaudaSulf</td><td>Retail and everyday supplies: product orders, delivery, khata</td></tr>
<tr><td>2. KhanaPeena</td><td>Restaurants and prepared food: meal orders, tables, catering</td></tr>
<tr><td>3. DawaDaru</td><td>Healthcare: appointments, tests, care requests</td></tr>
<tr><td>4. SajDhaj</td><td>Beauty, fitness, recreation: sessions and slots</td></tr>
<tr><td>5. IlmHunar</td><td>Education: enquiries, admissions, lessons, fees</td></tr>
<tr><td>6. SairSapata</td><td>Travel, stays, rentals, venues: date-range bookings, deposits</td></tr>
<tr><td>7. KaamKaaj</td><td>Repairs and field services: jobs, quotes, job stages</td></tr>
<tr><td>8. HaqHisab <small>(new)</small></td><td>Lawyers and other professionals (accountants, tax, architects, visa consultants, documents): consultations, case or file intake, file status, fees</td></tr>
<tr><td>9. SalahMashwara</td><td>Agencies, property and media (real estate, IT, marketing, recruitment, creators): enquiries, proposals, deals</td></tr>
<tr><td>10. LenDen</td><td>Financial services: enquiries, quotations, rates</td></tr>
<tr><td>11. ThokMandi</td><td>Wholesale: market rates, bulk orders, credit buyers, repeat orders</td></tr>
<tr><td>12. KaarKhana <small>(new)</small></td><td>Industry and B2B: factories, exporters, importers, transport: bulk quotes, production and shipment status</td></tr>
<tr><td>13. KhetKhalyan <small>(new)</small></td><td>Agriculture and livestock: farm supplies, seed and fertiliser on credit till harvest, machinery, dairy and poultry orders</td></tr>
<tr><td>14. KhidmatKhalq</td><td>Community, religious and public services: announcements, requests, contributions</td></tr>
</table>
<p><b>Changed 2026-12-09:</b> ThokMandi is split into three (ThokMandi for wholesale, KaarKhana for industry, KhetKhalyan for agriculture), and lawyers and other professionals get their own app, HaqHisab. That makes 14 business apps plus CoAgent. The new names are proposals.</p>

<h2>One account, many businesses, many numbers</h2>
<table>
<tr><th>Level</th><th>What it is</th><th>Example</th></tr>
<tr><td><b>Account</b></td><td>The owner's login and one bill view. Sees everything below.</td><td>Raza Group</td></tr>
<tr><td><b>Business</b></td><td>One brand or branch with its own trade, team, knowledge and apps</td><td>Raza Store, Raza Pharmacy, Raza Clinic…</td></tr>
<tr><td><b>WhatsApp number</b></td><td>A line into a business. Each has its own agent, set to that business's knowledge and skills</td><td>12 numbers across the businesses</td></tr>
<tr><td><b>App</b></td><td>A paid app the business uses for its main work</td><td>SaudaSulf for the store, DawaDaru for the clinic</td></tr>
</table>
<p>One customer who messages two numbers is still <b>one person</b> in CoAgent, with one timeline (matched by phone number), but each business keeps its own notes and khata.</p>

<h2>How every app reports back to CoAgent</h2>
<p><b>One activity stream.</b> Every app, every agent and every staff action writes one short event to a shared activity log in the common database. CoAgent only reads that log; it never reaches into each app's own tables. A new app joins by writing events, with no change to CoAgent.</p>
<table>
<tr><th>Each event says</th><th>Example</th></tr>
<tr><td>Which account, business, WhatsApp number and app</td><td>Raza Group · Raza Store · 0300 111 2233 · SaudaSulf</td></tr>
<tr><td>Who did it: the agent, a staff member, or the customer</td><td>Agent</td></tr>
<tr><td>What happened (a fixed list of types)</td><td>order created · booking confirmed · payment confirmed · handed to a person · agent stepped in · knowledge added</td></tr>
<tr><td>Which customer and which record, with a link</td><td>Ayesha Khan · Order #1042 → "Open in SaudaSulf"</td></tr>
<tr><td>Amount, if any</td><td>Rs 4,350</td></tr>
</table>
<p>From this one stream CoAgent builds every report below, for the whole account or filtered by business, number, app, staff member or date.</p>

<h3>What CoAgent shows the account owner</h3>
<table>
<tr><th>Report</th><th>Answers</th></tr>
<tr><td><b>Account home</b></td><td>Today across all businesses: chats, orders, bookings, money in, what needs attention. One card per business and per paid app.</td></tr>
<tr><td><b>Apps</b></td><td>Each app's key numbers: SaudaSulf orders and khata, DawaDaru appointments and no-shows, KaamKaaj open jobs, IlmHunar admissions…</td></tr>
<tr><td><b>Agents</b></td><td>Per number: chats handled alone, handed to a person, stepped in after the wait, questions it couldn't answer (to teach), orders and bookings it made, AI messages used.</td></tr>
<tr><td><b>Staff</b></td><td>Per person: chats replied, first-reply time, times the agent had to step in for them, orders and bookings made, payments confirmed, knowledge taught (if allowed), hours active.</td></tr>
<tr><td><b>CRM</b></td><td>One customer list across all businesses; each customer's timeline across apps; leads and stages; follow-ups due; who owns each lead; won and lost; repeat customers. (Khata and credit stay in SaudaSulf and the trade apps.)</td></tr>
<tr><td><b>Ask your business</b></td><td>Questions in plain words over the same stream: "Which branch had the most missed chats this week?"</td></tr>
</table>
<p>Staff see the same screens limited to the businesses they work in and their own work. Warehouse and riders see only their tasks.</p>

<h2>How each of the 14 apps appears in CoAgent</h2>
<p>Every app shows up in CoAgent in the same five places, so the owner learns one layout:</p>
<ol>
<li>a <b>card on Account home</b> with today's numbers;</li>
<li><b>lines on the customer's timeline</b>, each with an "Open in…" button;</li>
<li>items in <b>Waiting</b> (alerts that need a person);</li>
<li>its own block in the <b>Agents</b> and <b>Staff</b> reports;</li>
<li>without the paid app, the <b>main work tab</b> where CoAgent does the basic version.</li>
</ol>
<pre>
Account home · Raza Group                 today
┌ SaudaSulf · Raza Store ─────────────────────┐
│ 38 orders · Rs 84,200 · 5 waiting delivery  │
│ Khata owed Rs 41,000         [Open app]     │
└─────────────────────────────────────────────┘
┌ HaqHisab · Raza Law Chambers ───────────────┐
│ 6 consultations · 2 hearings tomorrow       │
│ 3 files waiting documents    [Open app]     │
└─────────────────────────────────────────────┘
Waiting (7): 2 payment proofs · 3 unanswered chats · 2 overdue jobs
</pre>
<table>
<tr><th>App</th><th>Home card (today)</th><th>Customer timeline lines</th><th>Waiting / alerts</th><th>Main tab without the app</th><th>Contacts are</th></tr>
<tr><td><b>SaudaSulf</b></td><td>Orders, sales, deliveries pending, khata owed</td><td>Order placed / delivered, payment, khata entry</td><td>Payment proofs, late deliveries, low stock</td><td>Orders</td><td>Customers</td></tr>
<tr><td><b>KhanaPeena</b></td><td>Orders, preparing / ready, table bookings, sales</td><td>Meal order, table booked, catering quote</td><td>Orders not accepted, late orders</td><td>Orders</td><td>Customers</td></tr>
<tr><td><b>DawaDaru</b></td><td>Appointments, no-shows, tests booked</td><td>Appointment, visit done, test result sent</td><td>Unconfirmed appointments, reports to send</td><td>Appointments</td><td>Patients</td></tr>
<tr><td><b>SajDhaj</b></td><td>Sessions, free slots, memberships due</td><td>Session booked / done, membership renewed</td><td>Renewals due, no-shows</td><td>Appointments</td><td>Clients / Members</td></tr>
<tr><td><b>IlmHunar</b></td><td>Enquiries, admissions, fees received</td><td>Enquiry, admission, fee paid, announcement</td><td>Fees overdue, enquiries not followed up</td><td>Enquiries → Admissions</td><td>Students / Parents</td></tr>
<tr><td><b>SairSapata</b></td><td>Check-ins / outs, occupancy, deposits</td><td>Booking, deposit, check-in, check-out</td><td>Deposits not paid, arrivals today</td><td>Bookings (dates)</td><td>Guests</td></tr>
<tr><td><b>KaamKaaj</b></td><td>Open jobs, quotes sent, jobs done</td><td>Request, quote, job stage, field report</td><td>Overdue jobs, quotes without reply</td><td>Jobs</td><td>Customers</td></tr>
<tr><td><b>HaqHisab</b></td><td>Consultations, open files / cases, hearings and deadlines, fees</td><td>Consultation, file opened, document received, hearing / deadline, fee paid</td><td>Deadlines this week, files waiting documents, fees due</td><td>Files (cases)</td><td>Clients</td></tr>
<tr><td><b>SalahMashwara</b></td><td>New leads, proposals sent, deals won</td><td>Enquiry, site visit, proposal, deal won / lost</td><td>Leads not followed up, proposals waiting</td><td>Enquiries</td><td>Clients</td></tr>
<tr><td><b>LenDen</b></td><td>Enquiries, complaints open, rates published</td><td>Enquiry, complaint opened / closed</td><td>Complaints near due date</td><td>Complaints</td><td>Account holders</td></tr>
<tr><td><b>ThokMandi</b></td><td>Today's rates, bulk orders, credit owed by buyers</td><td>Rate sent, bulk order, payment, khata entry</td><td>Credit limits crossed, rates not updated today</td><td>Quotes → Orders</td><td>Buyers</td></tr>
<tr><td><b>KaarKhana</b></td><td>Quotes, orders in production, shipments</td><td>RFQ, quote, order, production stage, shipment</td><td>Quotes due, late shipments</td><td>Quotes</td><td>Buyers</td></tr>
<tr><td><b>KhetKhalyan</b></td><td>Orders, credit till harvest, milk / egg supply</td><td>Order, credit entry, supply delivered, payment</td><td>Harvest-time collections, missed supply</td><td>Orders</td><td>Farmers / Buyers</td></tr>
<tr><td><b>KhidmatKhalq</b></td><td>Requests, announcements sent, contributions</td><td>Request, contribution, announcement</td><td>Open requests</td><td>Requests</td><td>Members</td></tr>
</table>
<p>The same rows drive the <b>Agents</b> report (what the agent did for that app: orders taken, bookings made, intake questions finished) and the <b>Staff</b> report (what each person did in it). In every row the record itself lives in the app; CoAgent only shows it and opens the app to act on it.</p>

<h2>Skills</h2>
<p>A <b>skill</b> is something the agent can do in a chat. Every agent has the core skills. A business switches on trade skills by its trade, and a paid app adds its full version (in CoAgent the skill is the basic, free version).</p>
<h3>Core skills (every trade)</h3>
<table>
<tr><th>Skill</th><th>What the agent does</th><th>Status</th></tr>
<tr><td>Answer from knowledge</td><td>Answers from the items, price list, documents, photos, voice and links it was taught</td><td>Built</td></tr>
<tr><td>Hand over to a person</td><td>Knows when to call staff and alerts them</td><td>Built</td></tr>
<tr><td>Step in when nobody answers</td><td>Replies again after the owner's set wait</td><td>To build</td></tr>
<tr><td>Capture a lead</td><td>Saves a new person as a prospect with what they want</td><td>Built</td></tr>
<tr><td>Payment proof</td><td>Reads a payment screenshot and attaches it for staff to confirm</td><td>Built</td></tr>
<tr><td>Status question</td><td>"Where is my order / job?" answered from the record</td><td>Partly (tracking trades)</td></tr>
<tr><td>Complaint</td><td>Opens a complaint and alerts the manager at once</td><td>To build</td></tr>
<tr><td>Cancel or change</td><td>Finds the order or booking and asks to confirm the change</td><td>To build</td></tr>
<tr><td>Follow-up and broadcasts</td><td>Reminders and messages to groups of the business's own customers</td><td>Built</td></tr>
<tr><td>Learn what it missed</td><td>Lists questions it couldn't answer, for the owner to teach</td><td>To build</td></tr>
</table>
<h3>Trade skills, by app</h3>
<p>From the trades catalogue: the skills the trades under each app use today.</p>
<table>
<tr><th>App</th><th>Trades</th><th>Skills its trades need</th></tr>
{app_rows}
</table>
<p>Skill counts across all 157 trades: answers 157, payment proof 108, orders 63, price list 56, bookings 50, quotes 44, deals 44, broadcasts 39, status 27, intake questions 24, staff assignment 11, tickets 8, rentals 8, field reports 7.</p>

<h2>All trades and their app</h2>
<p>157 trades in 22 sectors (the same list as <a href="#/page/sectors-and-trades">Sectors and trades</a>). The app column is the main app for the sector; a trade that belongs to a different app shows it in brackets. <b>This mapping is a proposal</b> for Mussawir to confirm; once agreed it fills each app's trade list in the database.</p>
<table>
<tr><th>Sector</th><th>Main app</th><th>Trades</th></tr>
{chr(10).join(trade_rows)}
</table>

<h2>Build order (suggested)</h2>
<ol>
<li><b>Activity stream</b> in the common database, with SaudaSulf and CoAgent writing to it first.</li>
<li><b>Account home and the business switcher</b> in CoAgent (one login, many businesses).</li>
<li><b>Agent and staff reports</b>, including "step in when nobody answers" and "learn what it missed".</li>
<li><b>Cross-app customer timeline</b> in the CRM.</li>
<li>Each new app writes its events from day one, and adds its key numbers card.</li>
</ol>

<h2>Decisions needed</h2>
<ol>
<li>Confirm the new app names: HaqHisab (lawyers and professionals), KaarKhana (industry), KhetKhalyan (agriculture).</li>
<li>Confirm the trade → app mapping above, especially the bracketed exceptions.</li>
<li>One bill per business (as now), or one bill for the whole account?</li>
<li>Can staff of one business see customers of another business in the same account? (Suggested: no, unless the owner allows.)</li>
</ol>
"""

js = ('Docs.page({\n  id: "coagent-hub", group: "Understand it", icon: "🧩", title: "CoAgent as the hub: apps, skills and reports",\n'
      '  summary: "How one account with many WhatsApp numbers and many apps sees every app, agent, staff member and customer in CoAgent; the skills each trade needs; and all 157 trades with their app.",\n'
      '  body: `' + body.replace("`", "\\`") + '`\n});\n')
open(OUT, "w", encoding="utf-8", newline="\n").write(js)
print("wrote", OUT, {a: len(t) for a, t in app_trades.items()})
