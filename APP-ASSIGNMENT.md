# Our apps: 15 titles + CoAgent, from 6 engines

Status: agreed direction, 2026-12-19. Replaces the earlier 3-app and 5-app versions of this doc. App names below are **working titles**; brand names come next. Decisions still open are marked ❓.

## 1. In short

- **One app per kind of business**: a clinic gets *the clinic app*, a salon gets *the salon app*. Their customers are patients or clients, and their screens and words match their work. That sells better than one general app.
- **The backend does not multiply.** All 15 apps run on **6 engines** written once. Each app is a shared shell + its own main screens + a few extra tables.
- **The stores accept them** because each app has really different main screens and features, not just a new name and colour.
- **We launch in 4 waves**, starting with 3 apps, so the stores and the market trust us before the next wave.

## 2. The apps

### Tier A: different daily work (9 apps + CoAgent)

| App (working title) | For | The screen that makes it different | Engine | Wave |
|---|---|---|---|---|
| **CoAgent** (hub) | Every business | WhatsApp chats and orders, customers, payments, marketing, team, field staff (no khata) | Shared layer | Built |
| **Shop** (SaudaSulf today) | Shops of every kind, farm supplies | Order queue, stock, delivery, khata | Orders | 1 |
| **Food** | Restaurants, cafés, bakeries, catering | Kitchen board (preparing / ready), tables, menu add-ons, prep time | Orders | 1 |
| **Clinic** | Doctors, dentists, physio, vets, counsellors | Patient tokens, patient history, prescriptions, follow-ups | Appointments | 2 |
| **Salon** | Salons, barbers, spas, bridal, nails, mehndi | Day by stylist, service durations, bridal packages | Appointments | 2 |
| **Jobs & repairs** (KaamKaaj) | Repairs, home services, workshops, contractors, tailors | Job board, technician dispatch, on-site quote, before/after photos, warranty | Requests | 2 |
| **Gym & sports** | Gyms, sports grounds, play areas, driving schools | Members, check-in, membership expiry, sessions, classes with seats | Memberships (new) + Appointments | 3 |
| **Stays** (SairSapata) | Hotels, guest houses, hostels, farmhouses | Rooms × dates grid, check-in / out, guest CNIC, deposits | Stays | 3 |
| **Cases** | Lawyers, accountants, consultants, agencies | Case files, hearing / deadline calendar, documents, retainers | Requests | 3 |
| **Education** | Schools, academies, tutors, courses | Batches, attendance, monthly fees, parents | Memberships (new) | 4 |

**CoAgent stays the hub, not a do-everything app** (decided 2026-12-19). Its job is WhatsApp chats and orders, customers, marketing and the team. Features a business pays an app for, such as **khata / credit**, live only in that app (Shop, Wholesale, Pharmacy, …), never in CoAgent, or the apps become harder to sell.

### Tier B: same engine, own title only once its must-have features are built (6 apps)

| App | Built on | Must have before it is published | Wave |
|---|---|---|---|
| **Pharmacy** | Shop | Prescription photo → order, search by salt / formula, batch and expiry, substitutes | 3 |
| **Wholesale** (B2B) | Shop | Daily rate board, quantity price tiers, buyer groups with credit, delivery by route day, quotes | 4 |
| **Lab** | Clinic | Test packages, home sample collection, report upload and sharing | 4 |
| **Car rental** | Stays | Handover / return photos, km and fuel, driver option, licence and CNIC | 4 |
| **Events & venues** | Stays | Halls, studios and equipment by date or hour, event packages, per-head menu, advance and balance | 4 |
| **Property** | Cases | Listings (marla / kanal, price, photos), visits, matching buyers to listings | 4 |

### Tier C: never a separate app
Trades that differ only in words stay a **mode** inside their app: grocery vs. clothes vs. electronics (Shop), barber vs. salon (Salon), dentist vs. GP (Clinic), plumber vs. electrician (Jobs & repairs). A copy with new words would be rejected by the stores.

## 3. Why the stores accept this

- **Apple 4.3 (Spam)** rejects many copies of the same app that differ only in name, place or content. **Apple 4.2.6** rejects apps made from a template. **Google Play (Repetitive content)** removes apps that give the same experience as another app. Check the current wording when we publish.
- So every app must have **its own main screens and features** (the "screen that makes it different" column). Shared login, backend and design are fine.
- **Each store listing is its own**: name, icon, description, screenshots of *its* screens, its own landing page. Never copy a listing.
- **Waves, not all at once.** A new developer account that publishes 15 similar apps in a month gets flagged. Each wave starts only after the last one is accepted and stable.

## 4. Waves

| Wave | Apps | Why |
|---|---|---|
| 1 | CoAgent, Shop, Food | Built or nearly built; the largest markets (Shop 41 trades, Food 9) |
| 2 | Clinic, Salon, Jobs & repairs | Big, clear markets; engines already exist |
| 3 | Gym & sports, Stays, Cases, Pharmacy | Needs the new Memberships engine (gym); Pharmacy features on Shop |
| 4 | Wholesale, Lab, Car rental, Events & venues, Property, Education | Tier B extras + Education on Memberships |

Nobody waits: until their app exists, a business uses **CoAgent**, which already has basic screens for orders, appointments, stays and requests.

## 5. How one backend serves 15 apps

### 6 engines, written once

| Engine | What it does | Apps | Schema |
|---|---|---|---|
| Orders | list → cart → order → status → paid or on khata | Shop, Food, Pharmacy, Wholesale | `orders` |
| Appointments | a person × time slots | Clinic, Salon, Lab, Gym & sports (slots) | `appointments` |
| Stays | units × dates (or hours) | Stays, Car rental, Events & venues | `stays` |
| Requests | numbered record: quote, job, case, complaint, enquiry | Jobs & repairs, Cases, Property | `requests` |
| **Memberships** (new) | members, sessions, attendance, recurring fees | Gym & sports, Education | `memberships` |
| Shared layer | customers, chat + AI, payments, khata data (shown only in the selling apps), deals, broadcasts, tasks, field reports | All, and CoAgent | `public` |

### Where each app's differences live

| Difference | Where | Example |
|---|---|---|
| Words, stage names | `app_profile` from the server | Patients, Clients, Preparing |
| A few fields | `custom_fields` on the engine's record | Blood group, table number |
| Structured, searched | One extra table in the engine's schema | `orders.kitchen_tickets`, `appointments.visit_notes`, `orders.product_batches` |
| Shared data | `public`, never copied | Customers, payments, khata |

### Front end
- **One Flutter codebase, split into packages**: a shared core (login, chat, customers, payments, design) + **one package per app** with its own main screens. Not one app re-skinned.
- Each app reads `app_profile` at login (app, mode, words, modules, fields in English and Urdu).
- **One account across apps.** A clinic that also runs a pharmacy logs into both with the same login and customers.

### Server (Awaab's architecture)
- One database, one schema per engine; an engine's tables may point at `public`, never at another engine.
- Each engine gets a database user that writes only its own schema.
- **Now:** WhatsApp and the scheduler in their own processes, a standby database, code walls between engines.
- **When load grows:** Redis for live updates, then one process per engine (nginx sends `/orders/…` to Orders, and so on).
- **Only if really needed:** a separate database for one engine; its schema moves as a whole.
- In the apps, a switch per engine: if one is down, only its screens say "temporarily unavailable".

## 6. How a business gets its app

1. At sign-up the business picks its **trade**. The trade decides the app and mode (section 9).
2. Sign-up ends with one line: **"Your apps: CoAgent + Clinic"**, with store links. Franchise holders send the same line on WhatsApp.
3. Stored as `business_types.app` + `.mode` (loader fills them from section 9; SuperAdmin can change) and `company.app_override` / `mode_override`.
4. If the trade changes, the new app is offered; old data stays readable; nothing is moved.
5. A business with trades in two apps (clinic + pharmacy) uses both, same account, its own subscription each.
6. An app with open work can't be removed until the work is finished.

## 7. Decisions

- ✅ One app per kind of business; 9 Tier A + 6 Tier B + CoAgent; 4 waves (2026-12-19).
- ✅ Clinic and Salon are separate apps (patients vs. clients).
- ✅ Education is its own app (wave 4).
- ✅ Lawyer and accountant: Cases.
- ✅ CoAgent is the hub (WhatsApp chats and orders, customers, marketing, team). No khata / credit in CoAgent; paid features live in the apps.
- ✅ Awaab's server plan: one database, one schema per engine, separate processes.
- ❓ Brand names for the 15 titles.
- ❓ Schema names and renaming `saudasulf` → `orders`: with the team.
- ❓ Real estate agent now goes to **Property** (was Booking Agent): confirm.
- ❓ Driving school now goes to **Gym & sports** (lessons as session packages): confirm.
- ❓ Car showroom, rickshaw / tractor dealers: CoAgent with deals for now, Property-style listings later?
- ❓ Pricing, including a second app.

## 8. Work to do

0. Take khata out of CoAgent (More → Khata, customer khata section, "Put on khata" on orders); the Ac Khata edition is dropped. Khata data and API stay for the selling apps (small).

1. `business_types.app/mode` + overrides + loader (small).
2. `app_profile` endpoint (medium).
3. Flutter: split into shared core + per-app packages (medium).
4. Wave 1: Shop modes, Food app (kitchen board, tables, add-ons) (large).
5. Wave 2: Clinic, Salon, Jobs & repairs apps (large each).
6. Memberships engine (large) before wave 3.
7. Server: WhatsApp + scheduler processes, standby database (medium).

## 9. All 157 trades

Working assignment. SuperAdmin can change any trade's app later (`business_types.app`).

### Count per app

| App | Wave | Trades |
|---|---|---|
| CoAgent | Built | 16 |
| Shop | 1 | 41 |
| Food | 1 | 9 |
| Clinic | 2 | 11 |
| Salon | 2 | 6 |
| Jobs & repairs | 2 | 19 |
| Gym & sports | 3 | 4 |
| Stays | 3 | 3 |
| Cases | 3 | 12 |
| Pharmacy | 3 | 2 |
| Wholesale | 4 | 13 |
| Lab | 4 | 1 |
| Car rental | 4 | 2 |
| Events & venues | 4 | 8 |
| Property | 4 | 2 |
| Education | 4 | 8 |
| **Total** | | **157** |

### Trades in each app

- **CoAgent** (16): Bank branch, Car showroom / dealer, Charity / NGO, Cinema / events tickets, Easypaisa / JazzCash agent, Local newspaper / magazine, Microfinance, Money exchange, Mosque / madrasa, Nikah khawan / marriage registrar, Petrol pump / CNG station, Public office / helpline, Rickshaw / loader dealer, Security services, Snooker & games club, Tractor & machinery dealer
- **Shop** (41): Agriculture / farm supplies, Books & stationery, Carpets & rugs, Cloth / fabric house, Clothing / boutique, Computer & laptop shop, Cosmetics & perfumes, Crockery & kitchenware, Dry fruits & spices, Electronics & appliances, Florist, Flour mill / chakki, Frozen foods, Fruit & vegetable shop, Furniture, Hardware & building materials, Islamic books & prayer items, Jewellery, Karyana / general store, LPG cylinder dealer, Livestock / dairy farm, Meat & poultry shop, Milk shop / dairy, Mobile phone shop, Motorcycle dealer & workshop, Online store (COD), Optical shop, Paint shop, Pet shop, Poultry farm, Qurbani service (ijtimai qurbani), Sanitary & tiles, Seed & fertiliser dealer, Shoes & bags, Solar & UPS / inverter dealer, Spare parts, Sports goods, Supermarket / mart, Toys & gifts, Tyre & battery shop, Water delivery
- **Food** (9): BBQ & karahi, Bakery & sweets, Café, Catering, Fast food / pizza, Home kitchen / tiffin service, Ice cream & juice shop, Restaurant (delivery & takeaway), Tea stall / dhaba
- **Clinic** (11): Dental clinic, Eye clinic / optician, General clinic, Hair & skin clinic, Home nursing / care, Homeopathic / hakeem, Nutritionist / dietitian, Physiotherapy, Psychologist / counsellor, Specialist / hospital OPD, Veterinary clinic
- **Salon** (6): Barber shop, Beauty salon / parlour, Bridal makeup, Mehndi & henna artist, Nail & lash studio, Spa
- **Jobs & repairs** (19): CCTV & security systems installer, Car wash / detailing, Car workshop / mechanic, Carpenter / furniture repair, Cleaning / pest control, Cobbler / shoe repair, Construction contractor, Courier & cargo, Embroidery & stitching unit, Home services (plumber, electrician, AC), Internet / cable provider, Laundry / dry cleaning, Mobile & electronics repair, Movers & packers, Painter / house renovation, Printing & advertising, Tailor, Transport / trucking company, Water tank & sewer cleaning
- **Gym & sports** (4): Driving school, Gaming zone / play area, Gym / fitness, Sports ground / futsal & cricket
- **Stays** (3): Farmhouse / resort rental, Hostel, Hotel / guest house
- **Cases** (12): Accountant / tax consultant, Architect / interior designer, Content creator / influencer, Digital marketing agency, Insurance agent, Lawyer, Recruitment / manpower agency, Software / IT services, Translation & documents, Travel agency / Umrah & Hajj, Visa & immigration consultant, Ziyarat / religious tours
- **Pharmacy** (2): Medical store (wholesale), Pharmacy
- **Wholesale** (13): Cloth wholesaler, Cosmetics & general items wholesaler, Electronics & mobile wholesaler, Exporter, Factory / manufacturer, Fruit & vegetable mandi / commission agent, Grain market / arhti, Hardware & sanitary wholesaler, Importer / trading house, Medical equipment supplier, Packaging & printing supplier, Textile / garment unit, Wholesale / distributor
- **Lab** (1): Diagnostic lab
- **Car rental** (2): Bus / van service, Rent a car
- **Events & venues** (8): Co-working space, Event planner / decorator, Marriage hall / marquee, Music & recording studio, Photographer / videographer, Podcast & video studio, Sound & lighting, Tent & catering equipment rental
- **Property** (2): Property developer / housing society, Real estate agent
- **Education** (8): Academy / tuition centre, Computer / IT courses, Daycare / Montessori, Home tutor, Quran teacher / online Quran academy, School, Test preparation (MDCAT, CSS, IELTS), Training institute / short courses

### Every trade

| # | App | Sector | Trade | Workflows it uses |
|---|---|---|---|---|
| 1 | CoAgent | Agriculture and Livestock | Tractor & machinery dealer | deals · questions · orders · payments |
| 2 | CoAgent | Automotive | Car showroom / dealer | deals · questions · bookings |
| 3 | CoAgent | Automotive | Petrol pump / CNG station | prices · broadcasts |
| 4 | CoAgent | Automotive | Rickshaw / loader dealer | deals · questions · payments |
| 5 | CoAgent | Entertainment | Cinema / events tickets | prices · payments · broadcasts |
| 6 | CoAgent | Entertainment | Snooker & games club | prices · broadcasts |
| 7 | CoAgent | Finance and Banking | Bank branch | tickets · questions |
| 8 | CoAgent | Finance and Banking | Easypaisa / JazzCash agent | prices |
| 9 | CoAgent | Finance and Banking | Microfinance | questions · tickets |
| 10 | CoAgent | Finance and Banking | Money exchange | prices |
| 11 | CoAgent | Media and Creators | Local newspaper / magazine | prices · quotes · payments · broadcasts |
| 12 | CoAgent | Non-profit | Charity / NGO | payments · broadcasts |
| 13 | CoAgent | Non-profit | Mosque / madrasa | broadcasts · payments |
| 14 | CoAgent | Professional Services | Security services | field_reports |
| 15 | CoAgent | Public Service | Public office / helpline | tickets |
| 16 | CoAgent | Religious Services | Nikah khawan / marriage registrar | bookings · prices |
| 17 | Shop | Agriculture and Livestock | Agriculture / farm supplies | orders · payments |
| 18 | Shop | Agriculture and Livestock | Livestock / dairy farm | orders · deals · payments · field_reports |
| 19 | Shop | Agriculture and Livestock | Poultry farm | orders · deals · payments |
| 20 | Shop | Agriculture and Livestock | Seed & fertiliser dealer | orders · payments · broadcasts |
| 21 | Shop | Automotive | Motorcycle dealer & workshop | deals · bookings · orders |
| 22 | Shop | Automotive | Spare parts | orders · payments |
| 23 | Shop | Automotive | Tyre & battery shop | orders · prices · bookings |
| 24 | Shop | Clothing and Apparel | Cloth / fabric house | orders · payments · broadcasts |
| 25 | Shop | Clothing and Apparel | Clothing / boutique | orders · payments · broadcasts |
| 26 | Shop | Clothing and Apparel | Jewellery | prices · quotes · deals · payments |
| 27 | Shop | Clothing and Apparel | Shoes & bags | orders · payments · broadcasts |
| 28 | Shop | Food and Grocery | Dry fruits & spices | orders · payments · broadcasts |
| 29 | Shop | Food and Grocery | Flour mill / chakki | orders · payments |
| 30 | Shop | Food and Grocery | Frozen foods | orders · payments · broadcasts |
| 31 | Shop | Food and Grocery | Fruit & vegetable shop | orders · payments |
| 32 | Shop | Food and Grocery | Karyana / general store | orders · payments · broadcasts · tracking |
| 33 | Shop | Food and Grocery | LPG cylinder dealer | orders · payments · tracking |
| 34 | Shop | Food and Grocery | Meat & poultry shop | orders · payments |
| 35 | Shop | Food and Grocery | Milk shop / dairy | orders · payments |
| 36 | Shop | Food and Grocery | Supermarket / mart | orders · payments · broadcasts · tracking |
| 37 | Shop | Food and Grocery | Water delivery | orders · payments · tracking |
| 38 | Shop | Religious Services | Islamic books & prayer items | orders · payments · broadcasts |
| 39 | Shop | Religious Services | Qurbani service (ijtimai qurbani) | prices · payments · broadcasts · tracking |
| 40 | Shop | Shopping and Retail | Books & stationery | orders · payments |
| 41 | Shop | Shopping and Retail | Carpets & rugs | orders · quotes · payments |
| 42 | Shop | Shopping and Retail | Computer & laptop shop | orders · payments · deals · quotes |
| 43 | Shop | Shopping and Retail | Cosmetics & perfumes | orders · payments · broadcasts |
| 44 | Shop | Shopping and Retail | Crockery & kitchenware | orders · payments · broadcasts |
| 45 | Shop | Shopping and Retail | Electronics & appliances | orders · payments · deals |
| 46 | Shop | Shopping and Retail | Florist | orders · payments · tracking |
| 47 | Shop | Shopping and Retail | Furniture | orders · quotes · payments · deals |
| 48 | Shop | Shopping and Retail | Hardware & building materials | orders · quotes · payments |
| 49 | Shop | Shopping and Retail | Mobile phone shop | orders · payments · broadcasts |
| 50 | Shop | Shopping and Retail | Online store (COD) | orders · payments · broadcasts · tracking |
| 51 | Shop | Shopping and Retail | Optical shop | orders · prices · bookings · payments |
| 52 | Shop | Shopping and Retail | Paint shop | orders · quotes · payments |
| 53 | Shop | Shopping and Retail | Pet shop | orders · payments |
| 54 | Shop | Shopping and Retail | Sanitary & tiles | orders · quotes · payments · deals |
| 55 | Shop | Shopping and Retail | Solar & UPS / inverter dealer | quotes · deals · orders · payments |
| 56 | Shop | Shopping and Retail | Sports goods | orders · payments · broadcasts |
| 57 | Shop | Shopping and Retail | Toys & gifts | orders · payments · broadcasts |
| 58 | Food | Food and Grocery | Bakery & sweets | orders · payments · quotes |
| 59 | Food | Restaurant | BBQ & karahi | orders · payments · bookings |
| 60 | Food | Restaurant | Café | orders · bookings |
| 61 | Food | Restaurant | Catering | quotes · deals · payments |
| 62 | Food | Restaurant | Fast food / pizza | orders · payments · broadcasts · tracking |
| 63 | Food | Restaurant | Home kitchen / tiffin service | orders · payments |
| 64 | Food | Restaurant | Ice cream & juice shop | orders · payments · broadcasts |
| 65 | Food | Restaurant | Restaurant (delivery & takeaway) | orders · payments · broadcasts · tracking |
| 66 | Food | Restaurant | Tea stall / dhaba | orders |
| 67 | Clinic | Medical and Health | Dental clinic | bookings · staff · prices · payments |
| 68 | Clinic | Medical and Health | Eye clinic / optician | bookings · prices · orders |
| 69 | Clinic | Medical and Health | General clinic | bookings · staff · payments |
| 70 | Clinic | Medical and Health | Hair & skin clinic | bookings · staff · prices · payments · broadcasts |
| 71 | Clinic | Medical and Health | Home nursing / care | questions · quotes |
| 72 | Clinic | Medical and Health | Homeopathic / hakeem | bookings · prices · orders |
| 73 | Clinic | Medical and Health | Nutritionist / dietitian | bookings · prices · payments |
| 74 | Clinic | Medical and Health | Physiotherapy | bookings · staff · prices |
| 75 | Clinic | Medical and Health | Psychologist / counsellor | bookings · staff · prices · payments |
| 76 | Clinic | Medical and Health | Specialist / hospital OPD | bookings · staff · payments |
| 77 | Clinic | Medical and Health | Veterinary clinic | bookings · prices |
| 78 | Salon | Beauty, Spa and Salon | Barber shop | bookings · staff · prices |
| 79 | Salon | Beauty, Spa and Salon | Beauty salon / parlour | bookings · staff · prices · payments · broadcasts |
| 80 | Salon | Beauty, Spa and Salon | Bridal makeup | bookings · prices · payments · deals |
| 81 | Salon | Beauty, Spa and Salon | Nail & lash studio | bookings · staff · prices |
| 82 | Salon | Beauty, Spa and Salon | Spa | bookings · staff · prices |
| 83 | Salon | Event Planning and Service | Mehndi & henna artist | bookings · prices · payments |
| 84 | Jobs & repairs | Automotive | Car wash / detailing | bookings · prices |
| 85 | Jobs & repairs | Automotive | Car workshop / mechanic | bookings · quotes · tracking |
| 86 | Jobs & repairs | Clothing and Apparel | Cobbler / shoe repair | prices · tracking |
| 87 | Jobs & repairs | Clothing and Apparel | Embroidery & stitching unit | quotes · deals · tracking · payments |
| 88 | Jobs & repairs | Clothing and Apparel | Tailor | quotes · tracking · payments |
| 89 | Jobs & repairs | Home Services | CCTV & security systems installer | quotes · bookings · tickets |
| 90 | Jobs & repairs | Home Services | Carpenter / furniture repair | quotes · bookings · tickets |
| 91 | Jobs & repairs | Home Services | Cleaning / pest control | bookings · quotes |
| 92 | Jobs & repairs | Home Services | Home services (plumber, electrician, AC) | bookings · quotes · tickets |
| 93 | Jobs & repairs | Home Services | Laundry / dry cleaning | orders · tracking |
| 94 | Jobs & repairs | Home Services | Movers & packers | quotes · bookings · tracking · payments |
| 95 | Jobs & repairs | Home Services | Painter / house renovation | quotes · bookings · deals · field_reports |
| 96 | Jobs & repairs | Home Services | Water tank & sewer cleaning | bookings · prices |
| 97 | Jobs & repairs | Professional Services | Construction contractor | quotes · deals · field_reports |
| 98 | Jobs & repairs | Professional Services | Internet / cable provider | tickets · payments · broadcasts |
| 99 | Jobs & repairs | Professional Services | Printing & advertising | quotes · tracking · payments |
| 100 | Jobs & repairs | Shopping and Retail | Mobile & electronics repair | quotes · tickets · tracking · payments |
| 101 | Jobs & repairs | Travel and Transportation | Courier & cargo | quotes · tracking · payments |
| 102 | Jobs & repairs | Travel and Transportation | Transport / trucking company | quotes · tracking · field_reports |
| 103 | Gym & sports | Education | Driving school | bookings · prices · payments |
| 104 | Gym & sports | Entertainment | Gaming zone / play area | bookings · prices |
| 105 | Gym & sports | Entertainment | Sports ground / futsal & cricket | bookings · prices · payments |
| 106 | Gym & sports | Medical and Health | Gym / fitness | prices · bookings · payments · broadcasts |
| 107 | Stays | Hotel and Lodging | Farmhouse / resort rental | rentals · prices · payments · deals |
| 108 | Stays | Hotel and Lodging | Hostel | rentals · prices · payments |
| 109 | Stays | Hotel and Lodging | Hotel / guest house | rentals · prices · payments |
| 110 | Cases | Finance and Banking | Insurance agent | questions · quotes · deals |
| 111 | Cases | Media and Creators | Content creator / influencer | quotes · deals |
| 112 | Cases | Professional Services | Accountant / tax consultant | bookings · questions · prices |
| 113 | Cases | Professional Services | Architect / interior designer | questions · quotes · deals · bookings |
| 114 | Cases | Professional Services | Digital marketing agency | questions · quotes · deals |
| 115 | Cases | Professional Services | Lawyer | bookings · questions |
| 116 | Cases | Professional Services | Recruitment / manpower agency | questions · deals · tracking |
| 117 | Cases | Professional Services | Software / IT services | deals · quotes |
| 118 | Cases | Professional Services | Translation & documents | prices · quotes · tracking · payments |
| 119 | Cases | Professional Services | Visa & immigration consultant | questions · bookings · deals · payments · tracking |
| 120 | Cases | Religious Services | Ziyarat / religious tours | prices · bookings · payments · questions |
| 121 | Cases | Travel and Transportation | Travel agency / Umrah & Hajj | prices · deals · payments · questions |
| 122 | Pharmacy | Medical and Health | Medical store (wholesale) | orders · payments · deals |
| 123 | Pharmacy | Medical and Health | Pharmacy | orders · payments |
| 124 | Wholesale | Food and Grocery | Wholesale / distributor | orders · payments · deals · quotes |
| 125 | Wholesale | Industry and Trade (B2B) | Exporter | quotes · deals · tracking · questions |
| 126 | Wholesale | Industry and Trade (B2B) | Factory / manufacturer | quotes · deals · orders · field_reports |
| 127 | Wholesale | Industry and Trade (B2B) | Importer / trading house | quotes · orders · deals · tracking · payments |
| 128 | Wholesale | Industry and Trade (B2B) | Packaging & printing supplier | quotes · orders · deals · tracking |
| 129 | Wholesale | Industry and Trade (B2B) | Textile / garment unit | quotes · deals · orders · tracking · field_reports |
| 130 | Wholesale | Medical and Health | Medical equipment supplier | orders · quotes · payments · deals |
| 131 | Wholesale | Wholesale Markets | Cloth wholesaler | orders · deals · payments · broadcasts |
| 132 | Wholesale | Wholesale Markets | Cosmetics & general items wholesaler | orders · deals · payments · broadcasts |
| 133 | Wholesale | Wholesale Markets | Electronics & mobile wholesaler | orders · deals · payments · broadcasts |
| 134 | Wholesale | Wholesale Markets | Fruit & vegetable mandi / commission agent | prices · deals · payments |
| 135 | Wholesale | Wholesale Markets | Grain market / arhti | prices · deals · payments |
| 136 | Wholesale | Wholesale Markets | Hardware & sanitary wholesaler | orders · quotes · deals · payments |
| 137 | Lab | Medical and Health | Diagnostic lab | prices · bookings · tracking · payments |
| 138 | Car rental | Travel and Transportation | Bus / van service | bookings · prices · payments |
| 139 | Car rental | Travel and Transportation | Rent a car | rentals · prices · payments |
| 140 | Events & venues | Event Planning and Service | Event planner / decorator | quotes · deals · payments |
| 141 | Events & venues | Event Planning and Service | Marriage hall / marquee | rentals · prices · payments · deals |
| 142 | Events & venues | Event Planning and Service | Photographer / videographer | bookings · prices · quotes · payments |
| 143 | Events & venues | Event Planning and Service | Sound & lighting | rentals · quotes · payments |
| 144 | Events & venues | Event Planning and Service | Tent & catering equipment rental | rentals · quotes · payments |
| 145 | Events & venues | Hotel and Lodging | Co-working space | rentals · bookings · prices · payments |
| 146 | Events & venues | Media and Creators | Music & recording studio | bookings · prices · payments |
| 147 | Events & venues | Media and Creators | Podcast & video studio | bookings · prices · payments |
| 148 | Property | Professional Services | Property developer / housing society | deals · questions · payments · broadcasts |
| 149 | Property | Professional Services | Real estate agent | deals · questions · bookings |
| 150 | Education | Education | Academy / tuition centre | questions · prices · payments · broadcasts |
| 151 | Education | Education | Computer / IT courses | questions · prices · payments · broadcasts |
| 152 | Education | Education | Daycare / Montessori | questions · prices · payments · broadcasts |
| 153 | Education | Education | Home tutor | bookings · prices |
| 154 | Education | Education | Quran teacher / online Quran academy | bookings · staff · prices · payments |
| 155 | Education | Education | School | questions · payments · broadcasts |
| 156 | Education | Education | Test preparation (MDCAT, CSS, IELTS) | questions · prices · payments · broadcasts |
| 157 | Education | Education | Training institute / short courses | questions · prices · payments · broadcasts |
