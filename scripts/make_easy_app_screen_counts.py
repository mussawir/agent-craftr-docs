"""Builds AgentCraftr-app screen flows per Easy app subscription (HTML, then printed to PDF by Chrome)."""
import html, sys

B, U, P = "built", "unlock", "planned"   # built today / built but locked to the paid app / new screen to build

# Hub basics: every business sees these, with or without an Easy app.
HUB = [
    ("Login", "Phone or email login. A login with several businesses goes to the business switcher.", B),
    ("Business switcher", "Top of the app: one card per business (its own number, subscription, data). Tap to switch.", P),
    ("Today", "New and active orders (or bookings, jobs…), today's numbers, one card per paid Easy app.", B),
    ("Notifications", "Alerts: new orders, needs you, payment proofs.", B),
    ("Chats → Thread", "WhatsApp inbox, AI answering / needs you, reply, step in.", B),
    ("Customers → Profile", "List in the trade's word (Patients, Clients…), timeline, follow-ups.", B),
    ("Leads", "Prospects and stages (when deals are on).", B),
    ("Marketing", "Broadcasts to own customers, links, shop QR.", B),
    ("Payments", "Payment proofs read by the agent, staff confirm.", B),
    ("Tasks", "Staff tasks and field staff work.", B),
    ("Teach the agent / Knowledge", "Notes, photos, voice, files; unanswered questions.", B),
    ("Ask your business", "Questions in plain words over the business's data.", B),
    ("Setup (admins)", "Data, Items, AI rules, Agent knowledge and personality, Team, WhatsApp number.", B),
]

# name, engine, wave, trades, people tab, work tab, today card, flow (main path), screens [(name, what, status)], extras note
APPS = [
 ("EasyShop", "Orders", "1", 41, "Customers", "Orders",
  "Orders · sales · waiting delivery · khata owed · low stock",
  ["Today", "Orders", "Order detail", "Assign rider", "Delivered + proof", "Put on khata"],
  [("Orders queue", "New / confirmed / out for delivery / delivered, filter by status.", B),
   ("Order detail", "Items, total, address, status buttons, receipt print.", B),
   ("Khata", "Who owes the shop, credit limits, write udhaar or a payment.", U),
   ("Customer → khata section", "Balance and entries on the customer's profile.", U),
   ("\"Put on khata\" on an order", "Close an order on credit instead of paid.", U),
   ("Products & stock", "Categories, products, variations, stock, low-stock alert.", B),
   ("Deals", "Bundles with deal price and dates.", B),
   ("Delivery areas", "Fee, free above, minimum, time per area.", B),
   ("Field staff (riders)", "Rider's own Tasks / Orders / More app view.", B),
   ("Printer / Shop QR", "Receipt printer, QR for the counter.", B),
   ("Shop modes", "Grocery, clothes, electronics… words and fields per mode (Tier C).", P)],
  "Shown in the AgentCraftr app for a business that does NOT pay for EasyShop: Khata, khata on customer, and \"Put on khata\" show \"Unlock with EasyShop\"."),
 ("EasyKhana", "Orders", "1", 9, "Customers", "Orders",
  "Orders · preparing / ready · table bookings · sales",
  ["Today", "Orders", "Kitchen board", "Ready", "Out / served"],
  [("Orders queue / detail", "Same orders screens as EasyShop, food words.", B),
   ("Menu sections & items", "Categories and products in menu words, sizes, available now.", B),
   ("Add-ons", "Spice level, extra cheese, drinks; required or optional.", B),
   ("Combos & deals", "Lunch deal 12–4, any 1 from Burgers.", B),
   ("Delivery areas", "Time includes prep.", B),
   ("Table bookings", "Bookings for tables (More → Appointments).", B),
   ("Tables", "Tables, seats, hall / rooftop, free or booked now.", B),
   ("Kitchen board", "Preparing / ready columns, prep timer per order.", P),
   ("Tables board", "Live floor: which table has which order.", P),
   ("Prep time", "Per item, shown to the customer by the agent.", P)],
  "No khata in EasyKhana. Kitchen board and Tables board show \"Unlock with EasyKhana\" for a food business without it."),
 ("EasyClinic", "Appointments", "2", 11, "Patients", "Appointments",
  "Appointments · no-shows · tokens waiting · follow-ups due",
  ["Today", "Appointments (day)", "Patient token", "Visit notes", "Prescription", "Follow-up"],
  [("Appointments (day view)", "Booked / confirmed / done / didn't come.", B),
   ("Book a slot", "Pick doctor, service, time.", B),
   ("Appointment setup / Crew", "Doctor hours, slot length, capacity, reminder.", B),
   ("Appointment questions", "Patient name, age, problem, first visit.", B),
   ("Follow-ups", "Due follow-ups on Patients.", B),
   ("Patient tokens", "Today's queue: token number, called, in room, done.", P),
   ("Patient history", "Visit notes per patient (appointments.visit_notes).", P),
   ("Prescriptions", "Write and send on WhatsApp.", P),
   ("Follow-up reminders", "Auto message N days after a visit.", P)],
  "Tokens, history and prescriptions show \"Unlock with EasyClinic\"."),
 ("EasySalon", "Appointments", "2", 6, "Clients", "Bookings",
  "Bookings · free slots · by stylist · packages sold",
  ["Today", "Bookings", "Day by stylist", "Service done", "Payment"],
  [("Bookings (day view) / Book", "Same booking screens, client words.", B),
   ("Crew (stylists)", "Who takes bookings, who is on today.", B),
   ("Services & extras", "Items with time and price, extras (add-ons).", B),
   ("Packages", "Deals used as packages.", B),
   ("Day by stylist", "One column per stylist, drag to move.", P),
   ("Service durations", "Booking blocks sized by service time.", P),
   ("Bridal packages", "Multi-day bridal bookings with advance.", P)],
  "Day by stylist and bridal packages show \"Unlock with EasySalon\"."),
 ("EasyFix", "Requests", "2", 19, "Customers", "Jobs",
  "Open jobs · quotes sent · jobs done · overdue",
  ["Today", "Jobs", "Job detail", "Dispatch technician", "On-site quote", "Done + photos"],
  [("Jobs board / Job detail / New job", "Requests screens, kind = job, stages.", B),
   ("Quotes", "Requests of kind quote (More).", B),
   ("Field reports", "Technician reports with photos.", B),
   ("Technicians (field staff)", "Technician's Tasks view.", B),
   ("Service areas & rates", "Areas, visit fee, rates.", B),
   ("Technician dispatch", "Assign by skill and area, map.", P),
   ("On-site quote", "Technician writes quote, customer approves on WhatsApp.", P),
   ("Before / after photos", "On the job, sent with the bill.", P),
   ("Warranty", "Warranty days per job, claim lookup.", P)],
  "Dispatch, on-site quote and warranty show \"Unlock with EasyFix\"."),
 ("EasyGym", "Memberships (new) + Appointments", "3", 4, "Members", "Bookings",
  "Check-ins today · memberships expiring · class seats",
  ["Today", "Members", "Check-in", "Renew fee", "Class seats"],
  [("Bookings / Timetable", "Classes and slots (built engines).", B),
   ("Members", "Members list with plan and expiry.", P),
   ("Check-in", "Scan or tap a member at the door.", P),
   ("Membership expiry / renew", "Expiring list, fee reminder on WhatsApp.", P),
   ("Sessions & classes with seats", "Seat count per class.", P)],
  "Needs the new Memberships engine; until then the business uses Bookings + Timetable."),
 ("EasyStay", "Stays", "3", 3, "Guests", "Stays",
  "Arrivals · departures · occupancy · deposits due",
  ["Today", "Stays", "Rooms × dates grid", "Check-in (CNIC)", "Check-out", "Deposit"],
  [("Date bookings", "Stays list (built).", B),
   ("Rooms / places", "Rooms, rate per night, shortest / longest stay.", B),
   ("Rooms × dates grid", "Calendar grid of every room.", P),
   ("Check-in / check-out", "Guest CNIC photo, arrival, keys.", P),
   ("Deposits", "Advance, balance, refund.", P)],
  "Grid, check-in and deposits show \"Unlock with EasyStay\"."),
 ("EasyCase", "Requests", "3", 12, "Clients", "Enquiries",
  "Consultations · open files · hearings / deadlines this week · fees due",
  ["Today", "Enquiries", "Open case file", "Hearing calendar", "Documents", "Retainer"],
  [("Enquiries / Quotes", "Requests screens, kind = enquiry or quote.", B),
   ("Consultations", "Bookings for consultations.", B),
   ("Intake questions", "What the agent asks before opening a file.", B),
   ("Case files", "Number, client, stage, next date.", P),
   ("Hearing / deadline calendar", "Dates with reminders to client.", P),
   ("Documents", "Files received from client on WhatsApp.", P),
   ("Retainers", "Fee plan and payments.", P)],
  "Case files, calendar, documents show \"Unlock with EasyCase\"."),
 ("EasyEducation", "Memberships (new)", "4", 8, "Students", "Enquiries",
  "Enquiries · admissions · fees received / overdue · attendance",
  ["Today", "Enquiries", "Admission", "Batch", "Attendance", "Monthly fee"],
  [("Enquiries", "Requests, kind = enquiry.", B),
   ("Timetable", "Batches and classes per week.", B),
   ("Broadcasts to parents", "Marketing to students / parents.", B),
   ("Batches", "Course, days, teacher, seats.", P),
   ("Attendance", "Per batch per day; absent alert to parent.", P),
   ("Monthly fees", "Fee due, paid, overdue.", P),
   ("Parents", "Parent linked to student.", P)],
  "Needs the Memberships engine."),
 ("EasyMedStore", "Orders (on EasyShop)", "3", 2, "Customers", "Orders",
  "Orders · prescriptions waiting · near expiry · khata owed",
  ["Today", "Orders", "Prescription photo", "Make order", "Delivered", "Khata"],
  [("Everything in EasyShop's list", "Orders, products, khata, areas, riders.", U),
   ("Prescription photo → order", "Agent reads the photo, staff check, order made.", P),
   ("Search by salt / formula", "Find medicines by salt.", P),
   ("Batch & expiry", "orders.product_batches, near-expiry list.", P),
   ("Substitutes", "Same salt, other brand.", P)],
  "Includes khata."),
 ("EasyWholeSale", "Orders (on EasyShop)", "4", 13, "Buyers", "Quotes",
  "Today's rates · bulk orders · credit owed · route deliveries",
  ["Today", "Rates", "Broadcast rates", "Quote", "Order", "Khata"],
  [("Today's rates", "Daily prices, bulk prices (10+ bags).", B),
   ("Buyer groups", "Groups with their own prices.", B),
   ("Quotes → Orders", "Requests kind quote, then order.", B),
   ("Khata (buyer credit)", "Credit limits per buyer.", U),
   ("Daily rate board", "Rate broadcast to buyer groups.", P),
   ("Quantity price tiers", "Tiered prices on order.", P),
   ("Delivery by route day", "Route plan per weekday.", P)],
  "Includes khata."),
 ("EasyLab", "Appointments (on EasyClinic)", "4", 1, "Patients", "Appointments",
  "Tests booked · home samples · reports to send",
  ["Today", "Appointments", "Home sample", "Report upload", "Share on WhatsApp"],
  [("Appointments / Book", "Test slots.", B),
   ("Test packages", "Tests included, price, preparation.", P),
   ("Home sample collection", "Rider assignment, address, time.", P),
   ("Report upload & sharing", "PDF to patient on WhatsApp.", P)], ""),
 ("EasyCars", "Stays (on EasyStay)", "4", 2, "Customers", "Stays",
  "Cars out · returns today · deposits",
  ["Today", "Stays", "Handover photos", "Return (km / fuel)", "Settle"],
  [("Date bookings / vehicles", "Vehicles as places, per day rate.", B),
   ("Handover / return photos", "Photos on both ends.", P),
   ("Km and fuel", "Readings at handover / return, extra charge.", P),
   ("Driver option", "With or without driver.", P),
   ("Licence & CNIC", "Photos on the booking.", P)], ""),
 ("EasyEvents", "Stays (on EasyStay)", "4", 8, "Clients", "Stays",
  "Events this week · halls booked · advance / balance",
  ["Today", "Stays", "Hall × date / hour", "Package & per-head menu", "Advance", "Balance"],
  [("Date bookings / places", "Halls, studios as places.", B),
   ("By date or hour", "Hourly slots for studios.", P),
   ("Event packages", "Decor, sound, menu bundles.", P),
   ("Per-head menu", "Guests × menu price.", P),
   ("Advance & balance", "Schedule of payments.", P)], ""),
 ("EasyRealEstate", "Requests (on EasyCase)", "4", 2, "Clients", "Enquiries",
  "New leads · visits today · matches found",
  ["Today", "Enquiries", "Match listing", "Site visit", "Deal won"],
  [("Enquiries / Leads", "Requests + leads pipeline.", B),
   ("Listings", "Marla / kanal, price, photos.", P),
   ("Visits", "Site visits calendar.", P),
   ("Buyer ↔ listing matching", "Suggest listings to a buyer.", P)], ""),
]

# Screens per row when not 1 (0 = a section or button inside another screen, not its own screen).
N = {
 "Chats → Thread": 2, "Customers → Profile": 3, "Marketing": 3, 
 "Teach the agent / Knowledge": 2, "Setup (admins)": 6,
 ("EasyShop", "Customer → khata section"): 0, ("EasyShop", "\"Put on khata\" on an order"): 0,
 ("EasyShop", "Products & stock"): 3, ("EasyShop", "Field staff (riders)"): 2, ("EasyShop", "Shop modes"): 0,
 ("EasyKhana", "Orders queue / detail"): 2, ("EasyKhana", "Menu sections & items"): 3, ("EasyKhana", "Prep time"): 0,
 ("EasyClinic", "Appointment setup / Crew"): 2,
 ("EasySalon", "Bookings (day view) / Book"): 2, ("EasySalon", "Services & extras"): 3, ("EasySalon", "Service durations"): 0,
 ("EasyFix", "Jobs board / Job detail / New job"): 3, ("EasyFix", "Service areas & rates"): 2,
 ("EasyCase", "Enquiries / Quotes"): 2,
 ("EasyMedStore", "Everything in EasyShop's list"): 11,
 ("EasyWholeSale", "Quotes → Orders"): 3, ("EasyWholeSale", "Quantity price tiers"): 0,
 ("EasyLab", "Appointments / Book"): 2,
 ("EasyCars", "Date bookings / vehicles"): 2, ("EasyCars", "Km and fuel"): 0, ("EasyCars", "Driver option"): 0, ("EasyCars", "Licence & CNIC"): 0,
 ("EasyEvents", "Date bookings / places"): 2, ("EasyEvents", "Per-head menu"): 0,
 ("EasyRealEstate", "Enquiries / Leads"): 2,
}
def cnt(app, row): return N.get((app, row) if app else row, 1)
def cell(n): return f'<td class="n">{n if n else "in screen"}</td>'
HUB_N = sum(cnt(None, r[0]) for r in HUB)
def app_counts(a):
    c = {B: 0, U: 0, P: 0}
    for r in a[8]: c[r[2]] += cnt(a[0], r[0])
    return c

TAG = {B: ("Built", "b"), U: ("Built · unlocks", "u"), P: ("To build", "p")}
e = html.escape

def tag(s): t, c = TAG[s]; return f'<span class="tag {c}">{t}</span>'

def flow(steps):
    return '<div class="flow">' + '<span class="ar">→</span>'.join(f'<span class="st">{e(s)}</span>' for s in steps) + '</div>'

def tabs(work, people):
    return '<div class="tabs">' + ''.join(f'<span class="{"on" if i == 2 else ""}">{e(x)}</span>'
        for i, x in enumerate(["Today", "Chats", work, people, "More"])) + '</div>'

pages = []
# Cover + common
pages.append(f"""
<section class="cover">
 <h1>AgentCraftr app: what each Easy app unlocks</h1>
 <p class="sub">Screen flows in the AgentCraftr app for a business that pays for each of the 15 Easy apps.</p>
 <p class="meta">Proposal · 22 Dec 2026 · based on the Easy apps plan (updated 2026-12-21) and the screens in the co-agent app today</p>
 <h2>The rule</h2>
 <ul>
  <li><b>One WhatsApp number = one business = one account.</b> Each business has its own subscription.</li>
  <li>Every business gets the <b>hub basics</b> in the AgentCraftr app.</li>
  <li>The AgentCraftr app carries every Easy module. A module <b>unlocks only for a business that pays for that Easy app</b>. Otherwise it shows <i>"Unlock with EasyShop"</i> (or whichever app).</li>
  <li>The trade decides the words: the main work tab (Orders, Bookings, Jobs…) and what people are called (Customers, Patients, Clients…).</li>
 </ul>
 <h2>How to read each page</h2>
 <p>{tag(B)} on screen in the AgentCraftr app today &nbsp; {tag(U)} built, shown only to a paying business &nbsp; {tag(P)} new screen from that Easy app, not built yet</p>
 <h2>Common flow (every business)</h2>
 {flow(["Login", "Business switcher (if several)", "Today", "Bottom tabs"])}
 {tabs("Work tab", "People")}
 <p class="note">The middle tab is the trade's main work. The fourth tab uses the trade's word for people.</p>
 <p><b>Hub basics: {HUB_N} screens</b>, the same for every business.</p>
 <table><tr><th>Hub basic</th><th>What it shows</th><th>Screens</th><th>Status</th></tr>
 {''.join(f'<tr><td>{e(n)}</td><td>{e(w)}</td>{cell(cnt(None, n))}<td>{tag(s)}</td></tr>' for n, w, s in HUB)}
 <tr class="tot"><td colspan="2">Total hub basics</td><td class="n">{HUB_N}</td><td></td></tr>
 </table>
</section>""")

# Summary matrix
def crow(a):
    c = app_counts(a); own = sum(c.values())
    return (f'<tr><td><b>{a[0]}</b></td><td>{e(a[1])}</td><td>{a[2]}</td><td>{e(a[5])}</td><td>{e(a[4])}</td>'
            f'<td>{"Yes" if a[0] in ("EasyShop","EasyMedStore","EasyWholeSale") else "–"}</td>'
            f'<td class="n">{c[B]}</td><td class="n">{c[U]}</td><td class="n">{c[P]}</td><td class="n">{own}</td><td class="n"><b>{HUB_N + own}</b></td></tr>')
rows = ''.join(crow(a) for a in APPS)
pages.append(f"""
<section>
 <h2>All 15 apps at a glance</h2>
 <p>Screens in the AgentCraftr app for a business that pays for each app: the {HUB_N} hub screens plus the app's own screens. Sections and buttons inside another screen are not counted.</p>
 <table class="small"><tr><th>Paid app</th><th>Engine</th><th>Wave</th><th>Work tab</th><th>People tab</th><th>Khata</th><th>Built</th><th>Built · unlocks</th><th>To build</th><th>App's own</th><th>Total with hub</th></tr>{rows}</table>
 <h2>Card on Today, per app</h2>
 <table class="small"><tr><th>Paid app</th><th>Card on Today</th></tr>{''.join(f'<tr><td><b>{a[0]}</b></td><td>{e(a[6])}</td></tr>' for a in APPS)}</table>
 <h2>No Easy app (WhatsApp only)</h2>
 {flow(["Login", "Today", "Chats", "Orders / Bookings / Stays / Requests (basic)", "More"])}
 <p>Hub basics plus the basic work screens. Every paid module shows <i>"Unlock with …"</i> naming the app for the business's trade.</p>
 <h2>Several businesses</h2>
 {flow(["Login", "Business switcher", "Ali's Kitchen → EasyKhana screens", "switch", "Ali Mart → EasyShop screens"])}
 <p>One login. Each business shows only the modules it pays for.</p>
</section>""")

for (name, engine, wave, trades, people, work, card, steps, screens, note) in APPS:
    trs = ''.join(f'<tr><td>{e(n)}</td><td>{e(w)}</td>{cell(cnt(name, n))}<td>{tag(s)}</td></tr>' for n, w, s in screens)
    c = app_counts(APPS[[a[0] for a in APPS].index(name)]); own = sum(c.values())
    pages.append(f"""
<section>
 <div class="apphead"><h2>{name}</h2><span>{e(engine)} engine · wave {wave} · {trades} trades</span></div>
 <div class="count"><b>{HUB_N + own} screens</b> in the AgentCraftr app = {HUB_N} hub + {own} {name} screens ({c[B]} built · {c[U]} built, unlock · {c[P]} to build)</div>
 {tabs(work, people)}
 <p><b>Card on Today:</b> {e(card)}</p>
 <p><b>Main flow:</b></p>
 {flow(steps)}
 <table><tr><th>Screen in the AgentCraftr app</th><th>What it shows</th><th>Screens</th><th>Status</th></tr>
 <tr class="grp"><td colspan="2">Hub basics: as on page 1</td><td class="n">{HUB_N}</td><td></td></tr>{trs}
 <tr class="tot"><td colspan="2">Total for a business paying for {name}</td><td class="n">{HUB_N + own}</td><td></td></tr></table>
 {f'<p class="note">{e(note)}</p>' if note else ''}
</section>""")

css = """
@page { size: A4; margin: 14mm 13mm; }
body { font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; color: #1b2a2a; font-size: 10.5pt; line-height: 1.4; }
section { page-break-after: always; }
section:last-child { page-break-after: auto; }
h1 { font-size: 22pt; margin: 0 0 4px; color: #0f4c45; }
h2 { font-size: 14pt; color: #0f4c45; border-bottom: 2px solid #12756a; padding-bottom: 3px; margin: 16px 0 8px; }
.sub { font-size: 12pt; margin: 2px 0; } .meta { color: #667; font-size: 9pt; }
.apphead { display: flex; align-items: baseline; gap: 12px; border-bottom: 2px solid #12756a; margin-bottom: 10px; }
.apphead h2 { border: 0; margin: 0; font-size: 18pt; } .apphead span { color: #556; }
table { width: 100%; border-collapse: collapse; margin: 8px 0; }
th { background: #e6f4f1; text-align: left; font-size: 9.5pt; }
th, td { border-bottom: 1px solid #d6e3e0; padding: 5px 6px; vertical-align: top; }
table.small td, table.small th { font-size: 8.8pt; padding: 4px 5px; }
tr.grp td { color: #667; font-style: italic; background: #f7faf9; }
.tag { display: inline-block; padding: 1px 7px; border-radius: 9px; font-size: 8pt; font-weight: 700; white-space: nowrap; }
.tag.b { background: #dff3e4; color: #1d6b34; } .tag.u { background: #fff1cc; color: #7a5300; } .tag.p { background: #e3e9ff; color: #2d3f99; }
.flow { display: flex; flex-wrap: wrap; align-items: center; gap: 4px; margin: 6px 0 10px; }
.st { border: 1.5px solid #12756a; border-radius: 7px; padding: 4px 9px; background: #f2faf8; font-weight: 600; font-size: 9.5pt; }
.ar { color: #12756a; font-weight: 700; }
.tabs { display: flex; width: 330px; border: 1.5px solid #c9d8d5; border-radius: 12px; overflow: hidden; margin: 6px 0 8px; }
.tabs span { flex: 1; text-align: center; padding: 7px 2px; font-size: 9pt; color: #556; border-right: 1px solid #e3ecea; }
.tabs span:last-child { border-right: 0; } .tabs span.on { background: #12756a; color: #fff; font-weight: 700; }
.note { background: #f7faf9; border-left: 3px solid #12756a; padding: 6px 9px; font-size: 9.5pt; }
td.n { text-align: center; white-space: nowrap; } th { white-space: nowrap; }
tr.tot td { font-weight: 700; background: #e6f4f1; }
.count { background: #12756a; color: #fff; border-radius: 8px; padding: 7px 11px; margin: 4px 0 8px; font-size: 10.5pt; }
ul { margin: 4px 0 8px 18px; padding: 0; }
"""
out = sys.argv[1]
open(out, "w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>AgentCraftr app: screens per Easy app</title><style>{css}</style></head><body>{"".join(pages)}</body></html>')
print("wrote", out)
