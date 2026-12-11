"""Build mockups/coagent/data-entry-screens.html with the design system of mockups/coagent/index.html.

Copies index.html's <head> styles, SVG icon sprite, palette/mode toolbar and switcher script, so the
page always follows the chosen theme (Firoza, Neela, Shaam; Light, Dark). Run: python scripts/make_coagent_data_entry_page.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1] / "mockups" / "coagent"
src = (ROOT / "index.html").read_text(encoding="utf-8")
head = src[: src.index("</svg>", src.index('<svg width="0"')) + len("</svg>")]
head = re.sub(r"<title>.*?</title>", "<title>CoAgent: data entry screens for every trade</title>", head)
toolbar = re.search(r'<div class="toolbar".*?\n  </div>\n', src, re.S).group(0)
script = src[src.rindex("<script>"):]

def ic(n, c=""): return f'<svg class="i {c}"><use href="#i-{n}"/></svg>'
CHEV = ic("chev", "chev flip")
def li(t, s="", icon=None, trail=CHEV):
    lic = f'<div class="lic p">{ic(icon)}</div>' if icon else ""
    sub = f'<div class="sub">{s}</div>' if s else ""
    return f'<div class="li c">{lic}<div class="fx"><div class="t-s">{t}</div>{sub}</div>{trail}</div>'
def val(v): return f'<div class="t-s" style="font-size:14px;white-space:nowrap">{v}</div>'
def lst(*rows): return '<div class="list">' + "".join(rows) + "</div>"
def fld(l, v, icon=None):
    i = ic(icon, "ico") if icon else ""
    return f'<div class="field">{i}<div class="fx"><label>{l}</label><div class="v">{v}</div></div></div>'
def two(a, b): return f'<div class="row2">{a}{b}</div>'
def sw(t, s="", on=True):
    sub = f'<div class="sub">{s}</div>' if s else ""
    return (f'<div class="card p" style="display:flex;align-items:center;gap:12px;padding:12px 14px"><div class="fx" style="flex:1">'
            f'<div class="t-s">{t}</div>{sub}</div><div class="sw2{" on" if on else ""}"></div></div>')
def over(t): return f'<div class="over">{t}</div>'
def search(t): return f'<div class="search">{ic("search")}<span>{t}</span></div>'
def chips(a, on=0): return '<div class="chips">' + "".join(f'<span class="chip{" on" if i == on else ""}">{x}</span>' for i, x in enumerate(a)) + "</div>"
def tag(t, k="ok"): return f'<span class="tag {k}">{t}</span>'
def add(t): return f'<span class="ghostb" style="align-self:flex-start">{ic("plus","xs")} {t}</span>'
def mini(head_, rows):
    """A compact table inside a card: rows of (name, sub, value)."""
    h = f'<div class="over" style="padding:12px 14px 0">{head_}</div>' if head_ else ""
    return '<div class="list">' + h + "".join(li(a, b, trail=val(c)) for a, b, c in rows) + "</div>"

def phone(pid, title, cap, body, fab=None, foot="Save"):
    f = f'<div class="fab">{ic("plus")} {fab}</div>' if fab else ""
    ft = f'<div class="foot"><div class="btn primary">{ic("check")}{foot}</div></div>' if foot and not fab else ""
    return (f'<figure><div class="device"><div class="phone"><div class="sb"><span>9:41</span><svg><use href="#sbar"/></svg></div>'
            f'<div class="appbar"><div class="ib">{ic("back","flip")}</div><h1>{title}</h1><div class="ib">{ic("vdots")}</div></div>'
            f'<div class="body" style="gap:12px;padding-top:2px">{body}</div>{f}{ft}<div class="hi"></div></div></div>'
            f'<figcaption><b class="pl">{pid}</b><span class="pltag">Planned</span><strong>{cap[0]}.</strong> {cap[1]}</figcaption></figure>')

def sec(title, pill, figs): return f'<div class="sec-h"><h2>{title}</h2><span class="pill plan">{pill}</span></div><div class="grid">{"".join(figs)}</div>'

S = []  # (title, pill, [figures])
S.append(("1 · Categories", "2 screens · retail, food, wholesale, industry, agriculture, services", [
 phone("D1", "Categories", ("Categories list", "Main categories with their subcategories in one tree. Drag to reorder."),
  search("Search categories") + lst(li("Grocery", "3 subcategories · 182 products", "basket"),
   li("&nbsp;&nbsp;&nbsp;Rice and flour", "64 products"), li("&nbsp;&nbsp;&nbsp;Oils and ghee", "41 products"), li("&nbsp;&nbsp;&nbsp;Pulses", "77 products"),
   li("Beverages", "2 subcategories · 58 products", "bag"), li("Personal care", "31 products · " + tag("Hidden", "warn"), "sparkle")), fab="Category"),
 phone("D2", "Edit category", ("Add / edit category", "The same screen makes a main category or a subcategory. Only Inside changes."),
  fld("Name", "Oils and ghee", "edit") + fld("Name in Urdu", "تیل اور گھی", "lang") + fld("Inside", "Grocery", "tasks")
  + fld("Photo", "oils.jpg", "img") + fld("Order", "2nd in Grocery", "trend") + sw("Show to customers", "The agent offers this category"))]))
S.append(("2 · Products and variations", "2 screens · SaudaSulf, KhanaPeena, ThokMandi, KaarKhana, KhetKhalyan", [
 phone("D3", "Products", ("Products list", "Filter by category. Out-of-stock items are marked."),
  search("Search 271 products") + chips(["All", "Rice and flour", "Oils", "Out of stock"]) + lst(
   li("Basmati rice", "Rice and flour · 3 sizes", "bag", val("Rs 380+")), li("Dalda cooking oil", "Oils and ghee · 2 sizes", "bag", val("Rs 560+")),
   li("Tapal Danedar tea", "Beverages · " + tag("1 size out", "err"), "bag", val("Rs 290+")), li("Zinger burger", "Menu › Burgers · Regular, Large", "bag", val("Rs 650+"))), fab="Product"),
 phone("D4", "Edit product", ("Add / edit product", "Variations are a section of the product, each with its own price and stock. A second option such as colour can be added."),
  fld("Name", "Basmati rice", "edit") + two(fld("Category", "Rice and flour"), fld("Unit", "Bag")) + fld("Photos", "3 photos", "img")
  + mini("Variations · size", [("1 kg", "Stock 40", "Rs 380"), ("5 kg", "Stock 12", "Rs 1,650"), ("10 kg", tag("Out of stock", "err"), "Rs 3,200")])
  + add("Add variation · Add option (colour)") + sw("Available now"))]))
S.append(("3 · Add-ons and options", "2 screens · KhanaPeena, SajDhaj, SairSapata", [
 phone("D5", "Add-ons", ("Add-on groups", "A group is made once and attached to many items."),
  lst(li("Spice level", "Pick 1 · " + tag("Required", "warn") + " · on 18 items", "flash"), li("Extra toppings", "Pick up to 3 · optional · on 12 items", "plus"),
   li("Drink with meal", "Pick 1 · optional · on 9 items", "plus"), li("Extra bed", "Optional · on 4 rooms", "bed")), fab="Add-on group"),
 phone("D6", "Extra toppings", ("Add / edit add-on group", "Choices have their own extra price. Minimum and maximum picks. A single choice can be sold out."),
  fld("Group name", "Extra toppings", "edit") + sw("Customer must choose", on=False) + two(fld("Pick at least", "0"), fld("Pick up to", "3"))
  + mini("Choices", [("Cheese slice", "", "+ Rs 80"), ("Jalapeños", tag("Sold out", "err"), "+ Rs 60"), ("Extra patty", "", "+ Rs 250")]) + add("Add choice")
  + fld("Used on", "Burgers (8) · Pizzas (4)", "link"))]))
S.append(("4 · Bundles and deals", "2 screens · every app with products or services", [
 phone("D7", "Deals", ("Bundles and deals", "Combos, offers and packages. A bundle can mix products and services."),
  chips(["Active", "Scheduled", "Ended"]) + lst(li("Family deal", "2 large pizzas + 1.5 L drink · Fri–Sun", "star", val("Rs 3,499")),
   li("Ramzan ration pack", "9 items · ends 30 Mar", "star", val("Rs 8,900")), li("Bridal package", "Makeup, mehndi, hair", "star", val("Rs 45,000")),
   li("Full body test", "12 tests · DawaDaru", "star", val("Rs 6,500"))), fab="Deal"),
 phone("D8", "Family deal", ("Add / edit bundle", "Fixed items or a slot such as any 1 from Pizzas. One price; the saving is shown to customers."),
  fld("Name", "Family deal", "edit") + mini("What's in it", [("Any large pizza", "Slot from Pizzas", "× 2"), ("Drink 1.5 L", "Fixed item", "× 1")]) + add("Add product, service or slot")
  + two(fld("Deal price", "Rs 3,499"), fld("Saves", "Rs 600")) + two(fld("Valid", "1–31 Dec"), fld("Days", "Fri–Sun")) + fld("Limit per customer", "2", "user"))]))
S.append(("5 · Services", "2 screens · DawaDaru, SajDhaj, IlmHunar, KaamKaaj, HaqHisab, LenDen, SalahMashwara, KhidmatKhalq", [
 phone("D9", "Services", ("Services list", "Grouped by category, with price and time."),
  search("Search services") + chips(["All", "Hair", "Skin", "Nails"]) + lst(li("Haircut", "Hair · Short, Long · 30–45 min", "brief", val("Rs 800+")),
   li("Facial", "Skin · 60 min", "brief", val("Rs 3,500")), li("Consultation", "Doctor visit · 15 min", "brief", val("Rs 2,000")),
   li("AC service", "Repairs · at home", "brief", val("Rs 2,500"))), fab="Service"),
 phone("D10", "Haircut", ("Add / edit service", "Variations work like product variations, with a time each."),
  fld("Name", "Haircut", "edit") + fld("Category", "Hair", "tasks") + mini("Variations", [("Short", "30 min", "Rs 800"), ("Long", "45 min", "Rs 1,200")]) + add("Add variation")
  + fld("Price is", "Per visit", "receipt") + sw("Needs a staff member", "Booked with a person's free slot") + sw("Can be done at home", on=False))]))
S.append(("6 · People and schedules", "2 screens · doctors, stylists, teachers, technicians, lawyers, agents", [
 phone("D11", "Doctors", ("People list", "Shows who is on today."),
  chips(["All", "On today", "Off"]) + lst(li("Dr Ayesha Khan", "Gynaecologist · " + tag("On today 5–9 pm"), "user"),
   li("Dr Kamran Ali", "Child specialist · off today", "user"), li("Dr Sara Malik", "Skin · " + tag("On today 11–3"), "user")), fab="Doctor"),
 phone("D12", "Dr Ayesha Khan", ("Add / edit person", "Weekly hours, slot length and days off decide what the agent can book."),
  fld("Name", "Dr Ayesha Khan", "user") + two(fld("Role", "Gynaecologist"), fld("PMDC no.", "12345-P")) + fld("Does these services", "Consultation, Ultrasound", "brief")
  + over("Weekly hours") + chips(["Mon–Fri", "Sat", "Sun"]) + two(fld("From", "5:00 pm"), fld("To", "9:00 pm")) + two(fld("Each slot", "15 min"), fld("Per day", "16 patients"))
  + fld("Days off", "24–26 Dec", "cal"))]))
S.append(("7 · Places and resources", "2 screens · rooms, vehicles, halls, tables, property listings", [
 phone("D13", "Rooms", ("Places list", "Rooms, tables, halls, vehicles or listings, with how many there are."),
  chips(["Rooms", "Vehicles", "Halls"]) + lst(li("Deluxe room", "2 of these · 2 guests · 1 booked tonight", "bed", val("Rs 9,000")),
   li("Family suite", "1 · 5 guests", "bed", val("Rs 16,000")), li("Corolla with driver", "2 · per day", "truck", val("Rs 12,000")),
   li("Banquet hall", "300 guests · per event", "sofa", val("Rs 250k"))), fab="Room"),
 phone("D14", "Deluxe room", ("Add / edit place", "Booked dates come from bookings. The owner can block more."),
  fld("Name", "Deluxe room", "edit") + two(fld("Type", "Room"), fld("How many", "2")) + two(fld("Guests", "2 (+1 extra bed)"), fld("Advance", "30%"))
  + two(fld("Per night", "Rs 9,000"), fld("Weekend", "Rs 11,000")) + two(fld("Check-in", "2:00 pm"), fld("Check-out", "12:00 pm"))
  + fld("Photos", "6 photos", "img") + fld("Blocked dates", "31 Dec (repair)", "block") + fld("Extras", "Extra bed, Breakfast", "plus"))]))
S.append(("8 · Timetable", "2 screens · IlmHunar, SajDhaj, SairSapata, KhidmatKhalq", [
 phone("D15", "Timetable", ("Timetable", "This week by day: classes, batches, departures, jamaat."),
  chips(["Mon", "Tue", "Wed", "Thu", "Fri"]) + lst(li("Yoga", "7:00 am · Hall 1 · Sana", "cal", val("8 left")),
   li("Maths, batch A", "4:00 pm · Room 2 · Sir Imran", "cal", tag("Full", "err")), li("Lahore › Islamabad", "8:00 am · Coach 3", "truck", val("12 left")),
   li("Zuhr jamaat", "1:30 pm · Main hall", "clock", "")), fab="Class"),
 phone("D16", "Yoga", ("Add / edit class", "Repeats every week or happens once."),
  fld("Title", "Yoga", "edit") + fld("Repeats", "Every week", "refresh") + chips(["Mon", "Wed", "Fri", "Sat"]) + two(fld("From", "7:00 am"), fld("To", "8:00 am"))
  + two(fld("Place", "Hall 1"), fld("Seats", "20")) + fld("Person", "Sana", "user") + fld("Fee", "From service: Monthly yoga", "receipt") + sw("Members only", on=False))]))
S.append(("9 · Price lists and rates", "2 screens · ThokMandi, KaarKhana, KhetKhalyan, LenDen", [
 phone("D17", "Today's rates", ("Rate board", "Prices that change daily, then bulk tiers and buyer groups."),
  '<div class="cap">Updated today 9:10 am</div>' + lst(li("Sugar 50 kg", tag("+ Rs 50", "warn"), "trend", val("Rs 7,350")),
   li("Atta 40 kg", "No change", "trend", val("Rs 4,600")), li("Ghee 16 kg tin", tag("− Rs 100"), "trend", val("Rs 8,900")))
  + f'<div class="btn tonal">{ic("edit")} Update today\'s rates</div>' + over("Price lists")
  + lst(li("Bulk tiers", "On 24 products", "tag"), li("Buyer group: shops", "5% below list · credit 15 days · 38 buyers", "users")), foot=None),
 phone("D18", "Sugar 50 kg", ("Edit bulk tiers", "The price drops as the quantity grows. Buyer groups get their own price."),
  two(fld("Unit", "Bag 50 kg"), fld("Min order", "5 bags")) + mini("Price by quantity", [("1 – 9 bags", "", "Rs 7,350"), ("10 – 49 bags", "", "Rs 7,300"), ("50+ bags", "", "Rs 7,250")])
  + add("Add tier") + mini("Buyer groups", [("Shops", "Credit 15 days", "Rs 7,280"), ("Distributors", "Credit 30 days", "Rs 7,200")]))]))
S.append(("10 · Questions the agent asks", "2 screens · bookings, quotes, admissions, intake", [
 phone("D19", "Questions", ("Forms", "The agent asks these, in order, before it books or quotes."),
  lst(li("Booking form", "4 questions · Appointments", "help"), li("Quote request", "5 questions · Requests", "help"), li("Admission form", "7 questions · IlmHunar", "help")), fab="Form"),
 phone("D20", "Quote request", ("Add / edit form", "Each question has a type and can be required. Drag to reorder."),
  lst(li("1 · What needs repair?", "Text · " + tag("Required", "warn"), "note", ""), li("2 · Photo of the problem", "Photo · optional", "cam", ""),
   li("3 · Your area", "Area · " + tag("Required", "warn"), "pin", ""), li("4 · When is a good time?", "Date and time · " + tag("Required", "warn"), "cal", ""),
   li("5 · Brand", "Choice: Gree, Haier, Dawlance, Other", "tasks", "")) + add("Add question"))]))
S.append(("11 · Delivery or service areas", "2 screens · SaudaSulf, KhanaPeena, ThokMandi, KaamKaaj, KhetKhalyan", [
 phone("D21", "Delivery areas", ("Areas list", "Fee, free above and time per area."),
  lst(li("DHA Phase 5", "Free over Rs 1,500 · else Rs 100 · 30–45 min", "pin"), li("Bahria Town", "Free over Rs 2,000 · else Rs 200 · 60 min", "pin"),
   li("Gulberg", "Min order Rs 800 · Rs 150 · 45 min", "pin"), li("Johar Town", tag("Paused", "warn") + " · Rs 150", "pin")), fab="Area"),
 phone("D22", "Bahria Town", ("Add / edit area", "Other spellings help the agent match what customers type."),
  fld("Area", "Bahria Town", "pin") + fld("Other spellings", "bahria, behria, BT", "lang") + two(fld("Delivery fee", "Rs 200"), fld("Free above", "Rs 2,000"))
  + two(fld("Minimum order", "Rs 500"), fld("Time", "About 60 min")) + fld("Delivery days", "Every day (wholesale: Tue, Fri)", "cal") + sw("Delivering now"))]))
S.append(("12 · Knowledge base", "2 screens · every app", [
 phone("D23", "Knowledge", ("Knowledge list", "Filter by type. Shows AI text, Send to customers and times used."),
  search("Search what the agent knows") + chips(["All", "Notes", "Photos", "Audio", "Video", "Files"]) + lst(li("Return policy", "Note · used 41 times", "note"),
   li("Shop front and parking", "Photo · AI text · " + tag("Send to customers"), "img"), li("How to order on WhatsApp", "Audio 0:42 · used 12 times", "mic"),
   li("Menu PDF", "File · " + tag("Send to customers"), "book")), fab="Add"),
 phone("D24", "Edit entry", ("Add / edit entry", "The text is what the agent searches. The file is sent back only if allowed."),
  '<div class="field" style="align-items:flex-start;min-height:110px"><div class="fx"><label>Text</label><div class="v" style="font-size:14.5px;line-height:21px;font-weight:500">Parking is behind the shop, free for customers. Look for the green gate.</div></div></div>'
  + fld("File", "parking.jpg", "img") + sw("Add AI description of the photo", "Added to the text; you can edit it") + sw("Send to customers", "When a question matches")
  + f'<div class="cap">{ic("warn","xs")} Prices in the text? CoAgent offers to move them to a table.</div>')]))
S.append(("13 · Opening hours and closures", "1 screen · every app", [
 phone("D25", "Opening hours", ("Opening hours", "One screen for weekly hours, breaks and one-off closures."),
  lst(li("Mon – Thu", "", "clock", val("9 am – 10 pm")), li("Friday", "Break 1 – 3 pm", "clock", val("9 am – 10 pm")),
   li("Saturday", "", "clock", val("10 am – 11 pm")), li("Sunday", "", "clock", tag("Closed", "err"))) + over("Closures")
  + lst(li("25 Dec", "Closed all day", "cal"), li("Eid ul Fitr", "30 Mar – 1 Apr", "cal")) + add("Add closure") + sw("Agent takes orders when closed", "Orders wait for the morning"))]))
S.append(("14 · Teach hub and Check before saving", "2 screens · every app", [
 phone("D26", "Teach the agent", ("Teach the agent", "Photo, voice, typing or forwarding. Unanswered questions come first."),
  lst(li("Photo", "Price list, menu, timetable", "cam"), li("Speak", "In Urdu or English", "mic"), li("Type", "A question and its answer", "edit"), li("Forward", "A WhatsApp message or PDF", "share"))
  + over("The agent couldn't answer (2)") + lst(li("“Do you have family rooms?”", "Asked 3 times", "help", '<span class="ghostb">Answer</span>')), foot=None),
 phone("D27", "Check before saving", ("Check before saving", "Lines read from a photo or voice go to the right table only after the owner checks them."),
  '<div class="cap">menu-page-2.jpg · read 6 lines</div>' + lst(li("Zinger burger", "To Menu items", "check", val("Rs 650")), li("Fries, large", "To Menu items", "check", val("Rs 350")),
   li("Cheese slice", "To Add-ons", "check", val("Rs 80")), li("Family deal", "To Deals", "check", val("Rs 3,499")), li("Shake ?", tag("Unclear: not saved", "err"), "warn", val("Rs ?"))),
  foot="Save 5 lines")]))

# ---------- Part 2: each app ----------
ICON = {"Categories": "tasks", "Products": "bag", "Add-ons": "plus", "Bundles": "star", "Services": "brief", "People": "users", "Places": "bed",
        "Timetable": "cal", "Rates": "trend", "Questions": "help", "Areas": "truck"}
APPS = [
 ("SaudaSulf", "Retail and supplies", [("Categories", "Categories", "12"), ("Products", "Products", "271"), ("Bundles", "Deals", "4"), ("Areas", "Delivery areas", "6")]),
 ("KhanaPeena", "Restaurants and food", [("Categories", "Menu sections", "9"), ("Products", "Menu items", "64"), ("Add-ons", "Add-ons", "7"), ("Bundles", "Combos and deals", "5"), ("Areas", "Delivery areas", "8"), ("Places", "Tables", "14")]),
 ("DawaDaru", "Healthcare", [("Categories", "Departments", "5"), ("Services", "Services and fees", "22"), ("People", "Doctors", "6"), ("Bundles", "Test packages", "4"), ("Questions", "Booking questions", "1")]),
 ("SajDhaj", "Beauty and fitness", [("Categories", "Categories", "6"), ("Services", "Services", "31"), ("Add-ons", "Extras", "5"), ("People", "Staff", "7"), ("Bundles", "Packages, memberships", "6"), ("Timetable", "Classes", "9")]),
 ("IlmHunar", "Education", [("Categories", "Programs", "4"), ("Services", "Courses and fees", "18"), ("People", "Teachers", "12"), ("Timetable", "Batches", "15"), ("Questions", "Admission form", "1")]),
 ("SairSapata", "Travel and stays", [("Categories", "Categories", "3"), ("Places", "Rooms and vehicles", "11"), ("Services", "Tours", "6"), ("Add-ons", "Extras", "4"), ("Bundles", "Tour packages", "3"), ("Timetable", "Departures", "8"), ("Questions", "Booking questions", "1")]),
 ("KaamKaaj", "Repairs and field services", [("Categories", "Categories", "5"), ("Services", "Services and rates", "24"), ("People", "Technicians", "5"), ("Questions", "Job questions", "2"), ("Areas", "Service areas", "7")]),
 ("HaqHisab", "Lawyers and professionals", [("Categories", "Practice areas", "4"), ("Services", "Services and fees", "12"), ("People", "Lawyers", "3"), ("Questions", "Case intake", "1")]),
 ("SalahMashwara", "Agencies, property, media", [("Categories", "Categories", "4"), ("Places", "Listings", "37"), ("Services", "Services", "8"), ("People", "Agents", "4"), ("Questions", "Enquiry questions", "1")]),
 ("LenDen", "Financial services", [("Categories", "Categories", "3"), ("Services", "Products and plans", "9"), ("Rates", "Today's rates", "6"), ("Questions", "Application questions", "2")]),
 ("ThokMandi", "Wholesale", [("Categories", "Categories", "8"), ("Products", "Products and units", "140"), ("Rates", "Rates and bulk tiers", "24"), ("Bundles", "Lot deals", "3"), ("Areas", "Delivery areas", "10")]),
 ("KaarKhana", "Industry and B2B", [("Categories", "Categories", "6"), ("Products", "Products and specs", "48"), ("Rates", "Price tiers", "12"), ("Questions", "Quote request", "1")]),
 ("KhetKhalyan", "Agriculture and livestock", [("Categories", "Categories", "4"), ("Products", "Produce and livestock", "26"), ("Rates", "Mandi rates", "10"), ("Areas", "Delivery areas", "5")]),
 ("KhidmatKhalq", "Community and religious", [("Categories", "Categories", "3"), ("Services", "Services", "7"), ("Timetable", "Jamaat and events", "11"), ("People", "People", "5"), ("Questions", "Request questions", "1")]),
]
ALWAYS = lst(li("Opening hours", "", "clock"), li("Knowledge", "", "book"), li("Teach the agent", "Includes Check before saving", "sparkle"))
app_figs = []
for i, (name, trade, rows) in enumerate(APPS, 1):
    n = 5 + 2 * len(rows)
    body = over("Your data") + lst(*[li(t, f"{c} · {k.lower()}", ICON[k]) for k, t, c in rows]) + over("Always on") + ALWAYS
    app_figs.append(phone(f"A{i}", "Your business data", (f"{name}, {n} screens", f"{trade}. " + ", ".join(t for _, t, _ in rows) + ", plus the 5 always-on screens."), body, foot=None))

summary = ('<table style="border-collapse:collapse;width:100%;margin-top:14px;font-size:14px;background:var(--doc-card);border-radius:14px;overflow:hidden">'
  '<tr>' + "".join(f'<th style="text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)">{h}</th>' for h in ("App", "Screen sets beyond the 5 always on", "Screens")) + "</tr>"
  + "".join(f'<tr><td style="padding:9px 12px;border-bottom:1px solid var(--line-soft)"><b>{a}</b></td><td style="padding:9px 12px;border-bottom:1px solid var(--line-soft)">{", ".join(t for _, t, _ in r)}</td>'
            f'<td style="padding:9px 12px;border-bottom:1px solid var(--line-soft)"><b>{5 + 2 * len(r)}</b></td></tr>' for a, _, r in APPS)
  + '<tr><td style="padding:9px 12px"><b>Built once</b></td><td style="padding:9px 12px">13 kinds of data, Teach hub and Check before saving</td><td style="padding:9px 12px"><b>27</b></td></tr></table>')

intro = ('<header class="top"><div class="mark">' + ic("edit") + '</div><div><div class="eyebrow">CoAgent · Data entry · Proposal 11 Dec 2026</div>'
  '<h1>Data entry screens for every trade</h1><p><strong>27 shared screens</strong> cover all 14 apps. Each kind of data has a list and an add / edit screen. '
  'An app shows only the sets it needs, in its own words. Variations live inside the product, and categories and subcategories are one tree. '
  'Per-app fields: <code>data-entry-screens-by-app.md</code>. Same palettes and modes as the main mockups.</p></div></header>')

# ---------- Part 3: pick a trade, see all its screens ----------
import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from coagent_trade_screens import T as TRADES
def rows_html(spec, icon):
    out = []
    for r in [x.strip() for x in spec.split(" ; ") if x.strip()]:
        a = (r.split("|") + ["", ""])[:3]
        out.append(li(a[0], a[1], icon, val(a[2]) if a[2] else CHEV))
    return lst(*out)
def form_html(spec):
    out = []
    for it in [x.strip() for x in spec.split(" ; ") if x.strip()]:
        if it.startswith("#"):
            h, body = it[1:].split(":", 1)
            out.append(mini(h.strip(), [tuple((r.strip().split("|") + ["", ""])[:3]) for r in body.split(" , ")]))
        elif it.startswith("?!"): out.append(sw(it[2:].strip(), on=False))
        elif it.startswith("?"):
            if " && " in it:
                a, b = it[1:].split(" && "); k, v = b.split("=", 1)
                out.append(sw(a.strip(), f"{k}: {v}"))
            else: out.append(sw(it[1:].strip()))
        elif it.startswith("+"): out.append(add(it[1:].strip()))
        elif it.startswith("^"): out.append(over(it[1:].strip()))
        elif " && " in it:
            a, b = it.split(" && "); out.append(two(fld(*a.split("=", 1)), fld(*b.split("=", 1))))
        else: out.append(fld(*it.split("=", 1)))
    return "".join(out)
always_figs = "".join(S[11][2] + S[12][2] + S[13][2])
picker = ('<div class="toolbar" role="toolbar" aria-label="Trade" style="position:sticky;top:0;z-index:20;background:var(--doc-bg,var(--bg));padding:10px 0">'
          '<div class="tg"><span class="tg-l">Trade</span><div class="seg-doc" style="flex-wrap:wrap">'
          + "".join(f'<button data-set-trade="{c}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (c, n, _) in enumerate(TRADES))
          + "</div></div></div>")
blocks = []
for ti, (code, name, sets) in enumerate(TRADES):
    figs, k = [], 0
    for kind, lt, fab, rows, et, form in sets:
        k += 1; figs.append(phone(f"{code}{k}", lt, (f"{lt}", f"List. {name}."), rows_html(rows, ICON[kind]), fab=fab))
        k += 1; figs.append(phone(f"{code}{k}", et, (f"Add / edit · {lt}", f"{name}."), form_html(form)))
    n = 5 + 2 * len(sets)
    blocks.append(f'<div class="tradeset" data-trade="{code}"{"" if ti == 0 else " hidden"}>'
                  f'<div class="sec-h"><h2>{name}</h2><span class="pill plan">{n} screens · {2 * len(sets)} for the trade + 5 always on</span></div>'
                  f'<div class="grid">{"".join(figs)}</div><div class="sec-h"><h2>{name} · always on</h2><span class="pill">5 screens · same in every app</span></div>'
                  f'<div class="grid">{always_figs}</div></div>')
part3_html = ('<div class="sec-h" id="by-trade"><h2>Part 3 · All screens for one trade</h2><span class="pill">pick a trade · or add ?trade=KP to the link</span></div>'
              + picker + "".join(blocks))
trade_js = """<script>
(function(){
  function pick(c){document.querySelectorAll('.tradeset').forEach(function(d){d.hidden=d.dataset.trade!==c});
    document.querySelectorAll('[data-set-trade]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.setTrade===c))});}
  document.querySelectorAll('[data-set-trade]').forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.setTrade)})});
  var t=new URLSearchParams(location.search).get('trade'); if(t) pick(t.toUpperCase());
})();
</script>
"""

parts = [sec(t, p, f) for t, p, f in S]
html = (head + '\n<div class="wrap">\n' + intro + "\n" + toolbar
        + '<div class="sec-h"><h2>Part 1 · The 27 screens</h2><span class="pill">by kind of data · <a href="#by-trade">jump to Part 3: pick a trade</a></span></div>' + "".join(parts)
        + sec("Part 2 · What each of the 14 apps shows", "More › Your business data", app_figs)
        + '<div class="sec-h"><h2>Summary</h2></div>' + summary + part3_html
        + '<p class="foot-doc">CoAgent data entry mockups · December 2026 · Proposal, not yet confirmed. Names, numbers and businesses are sample data.</p>\n</div>\n\n' + script.replace('</body>', trade_js + '</body>'))
(ROOT / "data-entry-screens.html").write_text(html, encoding="utf-8")
print("wrote", ROOT / "data-entry-screens.html", len(html))
