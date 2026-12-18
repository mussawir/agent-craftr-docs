# Which app for which business: CoAgent + 3 Agent apps

Status: proposal for the team, 2026-12-19. Follows [APPS-AND-ENGINES.md](APPS-AND-ENGINES.md). Replaces the 14 trade apps (SaudaSulf, KhanaPeena, DawaDaru, …) with 3 general business apps. Decisions marked ❓ are Mussawir's.

## 1. The rule in one line

**Same work, different words → same app, a different mode. Different work → a different app.**

A grocery and a restaurant both take orders, so they share one app with different labels. A salon and a hotel are both *booked for a time*, so they share one app too: a slot for an hour, or a room for nights.

We make a new app only if its **main screen is a different kind of work**, its **data entry is mostly new**, or its **users are different people**. Everything else is a mode: different words, renamed stages, a few extra fields, modules on or off.

## 2. The apps

| If your business… | App | Old app names it replaces | Trades |
|---|---|---|---|
| **sells** from a list (cart → order → delivered) | **Ordering Agent** | SaudaSulf, KhanaPeena, ThokMandi, KaarKhana, KhetKhalyan | 63 |
| **gets booked** (a slot with a person, or dates on a room / car / hall) | **Booking Agent** | DawaDaru, SajDhaj, SairSapata | 35 |
| **serves clients** (quote, job, case, complaint, enquiry) | **Service Agent** | KaamKaaj, HaqHisab, SalahMashwara, LenDen, KhidmatKhalq | 37 |
| needs only WhatsApp, customers, team, payments, khata, marketing | **CoAgent** alone | — | 14 |
| is a school, academy, tutor or course (education) | **Education app** (later, name ❓) | IlmHunar | 8 |

**Education is left out of the 3 Agent apps** (decided 2026-12-19). Its work (classes, batches, fees, admissions, parents) is different enough to need its own app, built later. Until then, education businesses use CoAgent. Driving school stays in Booking Agent (General): it books lessons.

**CoAgent comes with every WhatsApp package.** A business adds **one** Agent app for its main work. Examples:
- A beauty salon, skincare clinic, spa, gym or hotel uses **Booking Agent**.
- A grocery, restaurant, pharmacy or factory uses **Ordering Agent**.
- A plumber, lawyer, accountant, bank or NGO uses **Service Agent**.

What we tell the owner, in one line: *"You sell → Ordering Agent. You get booked → Booking Agent. You serve clients → Service Agent."*

## 3. Modes and labels per app

One code per app. The mode decides the words, the main tab, the extra fields and the modules. **No mode has its own tables or its own status flow.**

### Ordering Agent (Orders engine, schema `orders` + `public`)

| Mode | Trades | People | Stage words | Extra fields / modules |
|---|---|---|---|---|
| Shop | Retail, grocery, apparel, auto parts, other sellers | Customers | New · Packed · Out for delivery · Delivered | Khata, sizes / colours |
| Food | Restaurants, cafés, bakeries, tiffin, catering | Customers | New · Preparing · Ready · Out for delivery · Delivered | Table number, menu options, dine-in / takeaway |
| Pharmacy | Pharmacy, medical store | Customers | As Shop | Prescription photo, batch + expiry |
| Wholesale / B2B | Wholesale, industry, exporters, importers | Buyers | As Shop | Price tiers, minimum quantity, quotes, khata |
| Farm | Agriculture, livestock | Customers / buyers | As Shop | Season, unit (maund, bag) |

The customer side (customers add the shop by code and order in the app) stays part of Ordering Agent, as it is in SaudaSulf today.

### Booking Agent (Appointments + Stays engines, schema `bookings` + `public`)

The two engines share one app. The mode sets the **unit of time**:

| Mode | Time unit | Trades | People | Booked with / on | Extra fields / modules |
|---|---|---|---|---|---|
| Health | Slots | Clinics, dentist, physio | Patients | Doctor | Private visit notes, age, follow-up date |
| Beauty & fitness | Slots | Salon, skincare, spa, barber, gym | Clients / members | Stylist / trainer | Service menu, memberships, before–after photos |
| General | Slots | Studios, sports grounds, consultants, others | Clients | Staff | — |
| Rooms | Dates (nights) | Hotels, guest houses | Guests | Room | CNIC, guests, deposit |
| Vehicles | Dates (days) | Rent a car | Customers | Car | Driver, licence / CNIC, deposit |
| Venues & equipment | Dates (days) | Marriage halls, marquees, sound, tents | Customers | Hall / item | Event type, guests, deposit |

The screens are the same for both: a calendar, who books, what is booked, when, deposit and status. Only the calendar's unit changes.

### Service Agent (Requests engine, schema `requests` + `public`)

| Mode | Trades | People | Record called | Extra fields / modules |
|---|---|---|---|---|
| Jobs | Repairs, home services, workshops, contractors | Customers | Job | Address, photos before / after, field reports |
| Cases | Lawyers, accountants, agencies, media | Clients | Case | Hearing or due date, documents |
| Complaints | Banks, finance, insurance | Account holders | Complaint | Category, due date, closing reason |
| Community | Mosques, NGOs, public services | Members | Request | Contribution, announcements |

### CoAgent (shared layer, schema `public`)

Every business gets CoAgent. Its main work tab shows a **basic** version of the business's Agent app. Field-staff mode (security, sites, transport) opens on New report.

## 4. Every feature has one home

| Feature (workflow) | Full version in | Trades using it |
|---|---|---|
| AI answers, chat | CoAgent | 157 |
| Payments (proof → confirm) | CoAgent, and inside each Agent app | 108 |
| Orders | Ordering Agent | 63 |
| Price list | CoAgent (the AI quotes it) | 56 |
| Bookings (slots, staff) | Booking Agent | 50 |
| Quotes | Service Agent (Ordering Agent's Wholesale mode reuses them) | 44 |
| Deals pipeline | CoAgent | 44 |
| Broadcasts | CoAgent | 39 |
| Tracking ("where is my order / job") | Ordering Agent / Service Agent | 27 |
| Enquiries (questions) | Service Agent | 24 |
| Complaints (tickets) | Service Agent | 8 |
| Stays (rentals) | Booking Agent | 8 |
| Field reports | CoAgent (field staff) | 7 |
| Khata, CRM, tasks, approvals | CoAgent (khata also in Ordering Agent) | all |

Each feature's logic is written **once**, in the backend. An app only shows it.

## 5. Front-end logic: one profile from the server

1. **The server sends one `app_profile`** per business at login (e.g. `GET settings/app-profile`):
   ```json
   { "app": "booking", "mode": "beauty", "time_unit": "slot",
     "labels": { "people": "Clients", "person": "Client", "staff": "Stylist", "main_tab": "Appointments" },
     "stages": { "booked": "Booked", "done": "Done" },
     "modules": ["payments", "khata", "memberships"],
     "fields": [ { "key": "skin_type", "label": "Skin type", "type": "choice", "options": ["Dry","Oily","Mixed"] } ] }
   ```
2. **Each app has one shell.** Tabs, lists and forms read the profile. A new trade is a new row on the server: no new screen, no new app build.
3. **Extra fields come from `fields`**, using the Customer-field types (`crm_field_service`: text, number, date, choice, yes/no), and are stored in the record's `custom_fields` JSONB.
4. **Labels are in English and Urdu** inside the profile, so a new mode needs no store update.
5. **Modules the profile doesn't list are hidden**, as `capability_service` hides menus today.
6. CoAgent's own trade map (`co-agent/lib/core/trade_sectors.dart`) is replaced by the profile.

## 6. Backend: 3 engine schemas

| Schema | Holds | App |
|---|---|---|
| `public` | Shared layer: companies, users, contacts, chat, payments, khata, deals, tasks, field reports | CoAgent |
| `orders` | App-only order tables (today's `saudasulf` schema, renamed ❓) + food, pharmacy, wholesale extras | Ordering Agent |
| `bookings` | App-only booking and stay tables + health, beauty, education, deposit extras | Booking Agent |
| `requests` | App-only request tables + legal, finance, community extras | Service Agent |

| Kind of difference | Where it lives | Example |
|---|---|---|
| Words, stage names | `app_profile` (data, no table) | "Patients", "Preparing" |
| A few fields, rarely searched | `custom_fields` JSONB on the engine's record | Blood group, table number |
| Structured and searched | One extra table in the engine's schema, with `company_id` | `orders.product_batches`, `bookings.visit_notes`, `requests.case_hearings` |
| Shared (customer, payment, khata, chat) | `public`, never copied | contacts, payment proofs |

Existing engine tables (`orders`, `products`, `appointments`, `rentals`, `requests`, `field_reports` in `public`) stay where they are. Only new app-only tables go into the engine schemas.

## 7. How a business is given its app

### At sign-up
1. The business picks its **trade** ("What kind of business?", already asked).
2. The server reads the trade's `app` + `mode` (section 10) and sends the `app_profile`.
3. Sign-up ends with one line: **"Your app: CoAgent. For your bookings, also install Booking Agent"**, with the store link. Trades that only answer questions get CoAgent alone.
4. A Franchise holder or Trade Partner adding a business gets the same line to send on WhatsApp.

### Where it is stored (proposal)
- `business_types.app` (ordering | booking | service | coagent) and `business_types.mode`: filled by `scripts/load_trades.py` from section 9. SuperAdmin can change them on Business types.
- `company.app_override`, `company.mode_override`: NULL means follow the trade. Set by SuperAdmin, or by the owner in Settings.
- `app_profile` = the override, else the trade's values, plus `capability_service` modules and the trade's fields. This is the **one place** that decides.

### When the business changes or grows
| Case | What happens |
|---|---|
| Trade changed within the same app (grocery → bakery) | Mode and words change at the next app open. Data untouched. |
| Trade changed to another app (salon → selling skincare products) | The profile names the new app; CoAgent shows "Your work now runs in Ordering Agent, install it". Old bookings stay readable; nothing is moved or deleted. |
| Several trades (clinic + pharmacy) | The main trade decides the main app. A trade on another app adds that app as a **second** Agent app with its own subscription. |
| An app with open work (orders, upcoming bookings) | It can't be removed until the work is finished, the same rule as capabilities "in use". |
| Owner wants other words (a café that wants Shop words) | Mode override in Settings. Same app, same tables. |

### Billing
The WhatsApp package includes CoAgent. Each Agent app is its own subscription (SaudaSulf already is: `product_subscription_service`). Add-ons such as Order by voice stay inside their app.

## 8. What changes from today

| Area | Today | After |
|---|---|---|
| Apps planned | 14 + CoAgent | CoAgent + Ordering Agent + Booking Agent + Service Agent |
| SaudaSulf | Its own name and brand | Becomes **Ordering Agent**: new store name, icon and in-app text. Code, package id and `saudasulf://` links can stay. |
| Schemas | One per app (only `saudasulf` exists) | `public` + `orders`, `bookings`, `requests` |
| Trade words | Copied inside CoAgent | `app_profile` from the server |
| Who picks the app | Unclear | The trade, with owner / SuperAdmin override |

### Work to do (size, not dates)
1. `business_types.app/mode` + `company` overrides + loader update (small).
2. `app_profile` endpoint: labels, stages, modules, fields, in English and Urdu (medium).
3. CoAgent reads `app_profile` instead of `trade_sectors.dart` (small).
4. Rename SaudaSulf to Ordering Agent in the stores and the app (small); add the Food, Pharmacy, Wholesale and Farm modes (medium each).
5. Booking Agent: a new Flutter app on `appointment_service` + `rental_service`, with a slot / date calendar switch (large).
6. Service Agent: a new Flutter app on `request_service` (large).
7. Sign-up and partner "Your app" line + store links (small).

## 9. Decisions for Mussawir ❓

1. ✅ App names: Ordering Agent, Booking Agent, Service Agent (2026-12-19). Before launch, check that the names are free on Google Play, the App Store and the Pakistan trademark registry.
2. Schemas (`orders`, `bookings`, `requests`, and renaming `saudasulf`): to be decided with the team.
3. ✅ Vehicles and Venues & equipment are two modes in Booking Agent (2026-12-19).
4. ✅ Education gets its own app later; not part of the 3 Agent apps (2026-12-19). Name, scope and timing ❓.
5. ✅ Real estate agent stays in Booking Agent (General), booking property visits (2026-12-19). Lawyer and accountant / tax consultant are in Service Agent Cases (2026-12-18).
6. Pricing of the Agent apps (to discuss later), incl. a second Agent app for businesses with trades on two apps.


## 10. All 157 trades: app and mode

Generated from `agentcraftr-backend/data/trades.csv`. App = the engine of the trade's main work (first match: orders → rentals → bookings (but bookings with quotes / tracking / tickets / field reports = KaamKaaj: a visit that becomes a job) → field reports → tickets → quotes → questions; none = CoAgent only). Every Education trade goes to the separate Education app, to be built later (decided 2026-12-19). Lawyer and Accountant / tax consultant are set to KaamKaaj Cases by decision (2026-12-18), although their workflows only book consultations. Mode = from sector and trade name. These are the proposed starting values of `business_types.app` / `.mode`; SuperAdmin can change any row.

### Count per app and mode

| App | Mode | Trades |
|---|---|---|
| Booking Agent | Beauty & fitness | 5 |
| Booking Agent | General | 13 |
| Booking Agent | Health | 9 |
| Booking Agent | Rooms | 4 |
| Booking Agent | Vehicles | 1 |
| Booking Agent | Venues & equipment | 3 |
| CoAgent | CoAgent only | 11 |
| CoAgent | Field staff | 3 |
| Education app (later) | — | 8 |
| Ordering Agent | Farm | 5 |
| Ordering Agent | Food | 8 |
| Ordering Agent | Pharmacy | 2 |
| Ordering Agent | Shop | 39 |
| Ordering Agent | Wholesale / B2B | 9 |
| Service Agent | Cases | 13 |
| Service Agent | Community | 1 |
| Service Agent | Complaints | 3 |
| Service Agent | Jobs | 20 |
| **Total** | | **157** |

### Every trade

| # | App | Mode | Sector | Trade | Workflows it uses |
|---|---|---|---|---|---|
| 1 | Booking Agent | Beauty & fitness | Beauty, Spa and Salon | Barber shop | bookings · staff · prices |
| 2 | Booking Agent | Beauty & fitness | Beauty, Spa and Salon | Beauty salon / parlour | bookings · staff · prices · payments · broadcasts |
| 3 | Booking Agent | Beauty & fitness | Beauty, Spa and Salon | Bridal makeup | bookings · prices · payments · deals |
| 4 | Booking Agent | Beauty & fitness | Beauty, Spa and Salon | Nail & lash studio | bookings · staff · prices |
| 5 | Booking Agent | Beauty & fitness | Beauty, Spa and Salon | Spa | bookings · staff · prices |
| 6 | Booking Agent | General | Automotive | Car showroom / dealer | deals · questions · bookings |
| 7 | Booking Agent | General | Automotive | Car wash / detailing | bookings · prices |
| 8 | Booking Agent | General | Education | Driving school | bookings · prices · payments |
| 9 | Booking Agent | General | Entertainment | Gaming zone / play area | bookings · prices |
| 10 | Booking Agent | General | Entertainment | Sports ground / futsal & cricket | bookings · prices · payments |
| 11 | Booking Agent | General | Event Planning and Service | Mehndi & henna artist | bookings · prices · payments |
| 12 | Booking Agent | General | Home Services | Water tank & sewer cleaning | bookings · prices |
| 13 | Booking Agent | General | Media and Creators | Music & recording studio | bookings · prices · payments |
| 14 | Booking Agent | General | Media and Creators | Podcast & video studio | bookings · prices · payments |
| 15 | Booking Agent | General | Professional Services | Real estate agent | deals · questions · bookings |
| 16 | Booking Agent | General | Religious Services | Nikah khawan / marriage registrar | bookings · prices |
| 17 | Booking Agent | General | Religious Services | Ziyarat / religious tours | prices · bookings · payments · questions |
| 18 | Booking Agent | General | Travel and Transportation | Bus / van service | bookings · prices · payments |
| 19 | Booking Agent | Health | Medical and Health | Dental clinic | bookings · staff · prices · payments |
| 20 | Booking Agent | Health | Medical and Health | General clinic | bookings · staff · payments |
| 21 | Booking Agent | Health | Medical and Health | Gym / fitness | prices · bookings · payments · broadcasts |
| 22 | Booking Agent | Health | Medical and Health | Hair & skin clinic | bookings · staff · prices · payments · broadcasts |
| 23 | Booking Agent | Health | Medical and Health | Nutritionist / dietitian | bookings · prices · payments |
| 24 | Booking Agent | Health | Medical and Health | Physiotherapy | bookings · staff · prices |
| 25 | Booking Agent | Health | Medical and Health | Psychologist / counsellor | bookings · staff · prices · payments |
| 26 | Booking Agent | Health | Medical and Health | Specialist / hospital OPD | bookings · staff · payments |
| 27 | Booking Agent | Health | Medical and Health | Veterinary clinic | bookings · prices |
| 28 | Booking Agent | Rooms | Hotel and Lodging | Co-working space | rentals · bookings · prices · payments |
| 29 | Booking Agent | Rooms | Hotel and Lodging | Farmhouse / resort rental | rentals · prices · payments · deals |
| 30 | Booking Agent | Rooms | Hotel and Lodging | Hostel | rentals · prices · payments |
| 31 | Booking Agent | Rooms | Hotel and Lodging | Hotel / guest house | rentals · prices · payments |
| 32 | Booking Agent | Vehicles | Travel and Transportation | Rent a car | rentals · prices · payments |
| 33 | Booking Agent | Venues & equipment | Event Planning and Service | Marriage hall / marquee | rentals · prices · payments · deals |
| 34 | Booking Agent | Venues & equipment | Event Planning and Service | Sound & lighting | rentals · quotes · payments |
| 35 | Booking Agent | Venues & equipment | Event Planning and Service | Tent & catering equipment rental | rentals · quotes · payments |
| 36 | CoAgent | CoAgent only | Automotive | Petrol pump / CNG station | prices · broadcasts |
| 37 | CoAgent | CoAgent only | Clothing and Apparel | Cobbler / shoe repair | prices · tracking |
| 38 | CoAgent | CoAgent only | Entertainment | Cinema / events tickets | prices · payments · broadcasts |
| 39 | CoAgent | CoAgent only | Entertainment | Snooker & games club | prices · broadcasts |
| 40 | CoAgent | CoAgent only | Finance and Banking | Easypaisa / JazzCash agent | prices |
| 41 | CoAgent | CoAgent only | Finance and Banking | Money exchange | prices |
| 42 | CoAgent | CoAgent only | Non-profit | Charity / NGO | payments · broadcasts |
| 43 | CoAgent | CoAgent only | Non-profit | Mosque / madrasa | broadcasts · payments |
| 44 | CoAgent | CoAgent only | Religious Services | Qurbani service (ijtimai qurbani) | prices · payments · broadcasts · tracking |
| 45 | CoAgent | CoAgent only | Wholesale Markets | Fruit & vegetable mandi / commission agent | prices · deals · payments |
| 46 | CoAgent | CoAgent only | Wholesale Markets | Grain market / arhti | prices · deals · payments |
| 47 | CoAgent | Field staff | Professional Services | Construction contractor | quotes · deals · field_reports |
| 48 | CoAgent | Field staff | Professional Services | Security services | field_reports |
| 49 | CoAgent | Field staff | Travel and Transportation | Transport / trucking company | quotes · tracking · field_reports |
| 50 | Education app (later) | — | Education | Academy / tuition centre | questions · prices · payments · broadcasts |
| 51 | Education app (later) | — | Education | Computer / IT courses | questions · prices · payments · broadcasts |
| 52 | Education app (later) | — | Education | Daycare / Montessori | questions · prices · payments · broadcasts |
| 53 | Education app (later) | — | Education | Home tutor | bookings · prices |
| 54 | Education app (later) | — | Education | Quran teacher / online Quran academy | bookings · staff · prices · payments |
| 55 | Education app (later) | — | Education | School | questions · payments · broadcasts |
| 56 | Education app (later) | — | Education | Test preparation (MDCAT, CSS, IELTS) | questions · prices · payments · broadcasts |
| 57 | Education app (later) | — | Education | Training institute / short courses | questions · prices · payments · broadcasts |
| 58 | Ordering Agent | Farm | Agriculture and Livestock | Agriculture / farm supplies | orders · payments |
| 59 | Ordering Agent | Farm | Agriculture and Livestock | Livestock / dairy farm | orders · deals · payments · field_reports |
| 60 | Ordering Agent | Farm | Agriculture and Livestock | Poultry farm | orders · deals · payments |
| 61 | Ordering Agent | Farm | Agriculture and Livestock | Seed & fertiliser dealer | orders · payments · broadcasts |
| 62 | Ordering Agent | Farm | Agriculture and Livestock | Tractor & machinery dealer | deals · questions · orders · payments |
| 63 | Ordering Agent | Food | Food and Grocery | Bakery & sweets | orders · payments · quotes |
| 64 | Ordering Agent | Food | Restaurant | BBQ & karahi | orders · payments · bookings |
| 65 | Ordering Agent | Food | Restaurant | Café | orders · bookings |
| 66 | Ordering Agent | Food | Restaurant | Fast food / pizza | orders · payments · broadcasts · tracking |
| 67 | Ordering Agent | Food | Restaurant | Home kitchen / tiffin service | orders · payments |
| 68 | Ordering Agent | Food | Restaurant | Ice cream & juice shop | orders · payments · broadcasts |
| 69 | Ordering Agent | Food | Restaurant | Restaurant (delivery & takeaway) | orders · payments · broadcasts · tracking |
| 70 | Ordering Agent | Food | Restaurant | Tea stall / dhaba | orders |
| 71 | Ordering Agent | Pharmacy | Medical and Health | Medical store (wholesale) | orders · payments · deals |
| 72 | Ordering Agent | Pharmacy | Medical and Health | Pharmacy | orders · payments |
| 73 | Ordering Agent | Shop | Automotive | Motorcycle dealer & workshop | deals · bookings · orders |
| 74 | Ordering Agent | Shop | Automotive | Spare parts | orders · payments |
| 75 | Ordering Agent | Shop | Automotive | Tyre & battery shop | orders · prices · bookings |
| 76 | Ordering Agent | Shop | Clothing and Apparel | Cloth / fabric house | orders · payments · broadcasts |
| 77 | Ordering Agent | Shop | Clothing and Apparel | Clothing / boutique | orders · payments · broadcasts |
| 78 | Ordering Agent | Shop | Clothing and Apparel | Shoes & bags | orders · payments · broadcasts |
| 79 | Ordering Agent | Shop | Food and Grocery | Dry fruits & spices | orders · payments · broadcasts |
| 80 | Ordering Agent | Shop | Food and Grocery | Flour mill / chakki | orders · payments |
| 81 | Ordering Agent | Shop | Food and Grocery | Frozen foods | orders · payments · broadcasts |
| 82 | Ordering Agent | Shop | Food and Grocery | Fruit & vegetable shop | orders · payments |
| 83 | Ordering Agent | Shop | Food and Grocery | Karyana / general store | orders · payments · broadcasts · tracking |
| 84 | Ordering Agent | Shop | Food and Grocery | LPG cylinder dealer | orders · payments · tracking |
| 85 | Ordering Agent | Shop | Food and Grocery | Meat & poultry shop | orders · payments |
| 86 | Ordering Agent | Shop | Food and Grocery | Milk shop / dairy | orders · payments |
| 87 | Ordering Agent | Shop | Food and Grocery | Supermarket / mart | orders · payments · broadcasts · tracking |
| 88 | Ordering Agent | Shop | Food and Grocery | Water delivery | orders · payments · tracking |
| 89 | Ordering Agent | Shop | Home Services | Laundry / dry cleaning | orders · tracking |
| 90 | Ordering Agent | Shop | Medical and Health | Eye clinic / optician | bookings · prices · orders |
| 91 | Ordering Agent | Shop | Medical and Health | Homeopathic / hakeem | bookings · prices · orders |
| 92 | Ordering Agent | Shop | Medical and Health | Medical equipment supplier | orders · quotes · payments · deals |
| 93 | Ordering Agent | Shop | Religious Services | Islamic books & prayer items | orders · payments · broadcasts |
| 94 | Ordering Agent | Shop | Shopping and Retail | Books & stationery | orders · payments |
| 95 | Ordering Agent | Shop | Shopping and Retail | Carpets & rugs | orders · quotes · payments |
| 96 | Ordering Agent | Shop | Shopping and Retail | Computer & laptop shop | orders · payments · deals · quotes |
| 97 | Ordering Agent | Shop | Shopping and Retail | Cosmetics & perfumes | orders · payments · broadcasts |
| 98 | Ordering Agent | Shop | Shopping and Retail | Crockery & kitchenware | orders · payments · broadcasts |
| 99 | Ordering Agent | Shop | Shopping and Retail | Electronics & appliances | orders · payments · deals |
| 100 | Ordering Agent | Shop | Shopping and Retail | Florist | orders · payments · tracking |
| 101 | Ordering Agent | Shop | Shopping and Retail | Furniture | orders · quotes · payments · deals |
| 102 | Ordering Agent | Shop | Shopping and Retail | Hardware & building materials | orders · quotes · payments |
| 103 | Ordering Agent | Shop | Shopping and Retail | Mobile phone shop | orders · payments · broadcasts |
| 104 | Ordering Agent | Shop | Shopping and Retail | Online store (COD) | orders · payments · broadcasts · tracking |
| 105 | Ordering Agent | Shop | Shopping and Retail | Optical shop | orders · prices · bookings · payments |
| 106 | Ordering Agent | Shop | Shopping and Retail | Paint shop | orders · quotes · payments |
| 107 | Ordering Agent | Shop | Shopping and Retail | Pet shop | orders · payments |
| 108 | Ordering Agent | Shop | Shopping and Retail | Sanitary & tiles | orders · quotes · payments · deals |
| 109 | Ordering Agent | Shop | Shopping and Retail | Solar & UPS / inverter dealer | quotes · deals · orders · payments |
| 110 | Ordering Agent | Shop | Shopping and Retail | Sports goods | orders · payments · broadcasts |
| 111 | Ordering Agent | Shop | Shopping and Retail | Toys & gifts | orders · payments · broadcasts |
| 112 | Ordering Agent | Wholesale / B2B | Food and Grocery | Wholesale / distributor | orders · payments · deals · quotes |
| 113 | Ordering Agent | Wholesale / B2B | Industry and Trade (B2B) | Factory / manufacturer | quotes · deals · orders · field_reports |
| 114 | Ordering Agent | Wholesale / B2B | Industry and Trade (B2B) | Importer / trading house | quotes · orders · deals · tracking · payments |
| 115 | Ordering Agent | Wholesale / B2B | Industry and Trade (B2B) | Packaging & printing supplier | quotes · orders · deals · tracking |
| 116 | Ordering Agent | Wholesale / B2B | Industry and Trade (B2B) | Textile / garment unit | quotes · deals · orders · tracking · field_reports |
| 117 | Ordering Agent | Wholesale / B2B | Wholesale Markets | Cloth wholesaler | orders · deals · payments · broadcasts |
| 118 | Ordering Agent | Wholesale / B2B | Wholesale Markets | Cosmetics & general items wholesaler | orders · deals · payments · broadcasts |
| 119 | Ordering Agent | Wholesale / B2B | Wholesale Markets | Electronics & mobile wholesaler | orders · deals · payments · broadcasts |
| 120 | Ordering Agent | Wholesale / B2B | Wholesale Markets | Hardware & sanitary wholesaler | orders · quotes · deals · payments |
| 121 | Service Agent | Cases | Media and Creators | Content creator / influencer | quotes · deals |
| 122 | Service Agent | Cases | Media and Creators | Local newspaper / magazine | prices · quotes · payments · broadcasts |
| 123 | Service Agent | Cases | Professional Services | Accountant / tax consultant | bookings · questions · prices |
| 124 | Service Agent | Cases | Professional Services | Architect / interior designer | questions · quotes · deals · bookings |
| 125 | Service Agent | Cases | Professional Services | Digital marketing agency | questions · quotes · deals |
| 126 | Service Agent | Cases | Professional Services | Internet / cable provider | tickets · payments · broadcasts |
| 127 | Service Agent | Cases | Professional Services | Lawyer | bookings · questions |
| 128 | Service Agent | Cases | Professional Services | Printing & advertising | quotes · tracking · payments |
| 129 | Service Agent | Cases | Professional Services | Property developer / housing society | deals · questions · payments · broadcasts |
| 130 | Service Agent | Cases | Professional Services | Recruitment / manpower agency | questions · deals · tracking |
| 131 | Service Agent | Cases | Professional Services | Software / IT services | deals · quotes |
| 132 | Service Agent | Cases | Professional Services | Translation & documents | prices · quotes · tracking · payments |
| 133 | Service Agent | Cases | Professional Services | Visa & immigration consultant | questions · bookings · deals · payments · tracking |
| 134 | Service Agent | Community | Public Service | Public office / helpline | tickets |
| 135 | Service Agent | Complaints | Finance and Banking | Bank branch | tickets · questions |
| 136 | Service Agent | Complaints | Finance and Banking | Insurance agent | questions · quotes · deals |
| 137 | Service Agent | Complaints | Finance and Banking | Microfinance | questions · tickets |
| 138 | Service Agent | Jobs | Automotive | Car workshop / mechanic | bookings · quotes · tracking |
| 139 | Service Agent | Jobs | Automotive | Rickshaw / loader dealer | deals · questions · payments |
| 140 | Service Agent | Jobs | Clothing and Apparel | Embroidery & stitching unit | quotes · deals · tracking · payments |
| 141 | Service Agent | Jobs | Clothing and Apparel | Jewellery | prices · quotes · deals · payments |
| 142 | Service Agent | Jobs | Clothing and Apparel | Tailor | quotes · tracking · payments |
| 143 | Service Agent | Jobs | Event Planning and Service | Event planner / decorator | quotes · deals · payments |
| 144 | Service Agent | Jobs | Event Planning and Service | Photographer / videographer | bookings · prices · quotes · payments |
| 145 | Service Agent | Jobs | Home Services | CCTV & security systems installer | quotes · bookings · tickets |
| 146 | Service Agent | Jobs | Home Services | Carpenter / furniture repair | quotes · bookings · tickets |
| 147 | Service Agent | Jobs | Home Services | Cleaning / pest control | bookings · quotes |
| 148 | Service Agent | Jobs | Home Services | Home services (plumber, electrician, AC) | bookings · quotes · tickets |
| 149 | Service Agent | Jobs | Home Services | Movers & packers | quotes · bookings · tracking · payments |
| 150 | Service Agent | Jobs | Home Services | Painter / house renovation | quotes · bookings · deals · field_reports |
| 151 | Service Agent | Jobs | Industry and Trade (B2B) | Exporter | quotes · deals · tracking · questions |
| 152 | Service Agent | Jobs | Medical and Health | Diagnostic lab | prices · bookings · tracking · payments |
| 153 | Service Agent | Jobs | Medical and Health | Home nursing / care | questions · quotes |
| 154 | Service Agent | Jobs | Restaurant | Catering | quotes · deals · payments |
| 155 | Service Agent | Jobs | Shopping and Retail | Mobile & electronics repair | quotes · tickets · tracking · payments |
| 156 | Service Agent | Jobs | Travel and Transportation | Courier & cargo | quotes · tracking · payments |
| 157 | Service Agent | Jobs | Travel and Transportation | Travel agency / Umrah & Hajj | prices · deals · payments · questions |
