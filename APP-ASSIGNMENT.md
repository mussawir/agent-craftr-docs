# Our apps: CoAgent + 15 Easy apps, from 6 engines

Status: agreed direction, 2026-12-19. Replaces the earlier 3-app and 5-app versions of this doc. App names are **locked** (2026-12-19). Decisions still open are marked ❓.

## 1. In short

- **One app per kind of business**: a clinic gets *the clinic app*, a salon gets *the salon app*. Their customers are patients or clients, and their screens and words match their work. That sells better than one general app.
- **The backend does not multiply.** All 15 apps run on **6 engines** written once. Each app is a shared shell + its own main screens + a few extra tables.
- **The stores accept them** because each app has really different main screens and features, not just a new name and colour.
- **We launch in 4 waves**, starting with 3 apps, so the stores and the market trust us before the next wave.

## 2. The apps

### Names (locked 2026-12-19)

| App | For | Store title (≤ 30 characters) |
|---|---|---|
| **EasyShop** | Shops (SaudaSulf today) | EasyShop: Orders & Stock |
| **EasyKhana** | Restaurants, food | EasyKhana: Restaurant Orders |
| **EasyClinic** | Clinics, doctors | EasyClinic: Patients & Tokens |
| **EasySalon** | Salons, beauty | EasySalon: Bookings & Clients |
| **EasyFix** | Repairs, jobs | EasyFix: Jobs & Technicians |
| **EasyGym** | Gyms, sports | EasyGym: Members & Fees |
| **EasyStay** | Hotels, guest houses | EasyStay: Hotel Bookings |
| **EasyCase** | Lawyers, accountants, consultants | EasyCase: Clients & Hearings |
| **EasyEducation** | Schools, academies | EasyEducation: Fees & Classes |
| **EasyMedStore** | Pharmacies | EasyMedStore: Pharmacy Orders |
| **EasyWholeSale** | Wholesale, B2B | EasyWholeSale: Rates & Credit |
| **EasyLab** | Labs | EasyLab: Tests & Reports |
| **EasyCars** | Car rental | EasyCars: Rent a Car Manager |
| **EasyEvents** | Halls, venues, events | EasyEvents: Halls & Bookings |
| **EasyRealEstate** | Property dealers | EasyRealEstate: Listings |

One line for marketing: *"CoAgent answers your WhatsApp. Easy runs your business."*

**Before launch:** check each name on Google Play, the App Store and the Pakistan trademark registry. Get a lawyer's view on "Easy" next to **Easypaisa** (Telenor), especially for apps with money or credit (EasyShop, EasyWholeSale). Plain "Easy + word" names are hard to trademark alone; a family mark such as **"Easy by AgentCraftr"** protects them all.

### Tier A: different daily work (9 apps + CoAgent)

| App | For | The screen that makes it different | Engine | Wave |
|---|---|---|---|---|
| **CoAgent** (hub) | Every business | WhatsApp chats and orders, customers, payments, marketing, team, field staff (no khata) | Shared layer | Built |
| **EasyShop** (SaudaSulf today) | Shops of every kind, farm supplies | Order queue, stock, delivery, khata | Orders | 1 |
| **EasyKhana** | Restaurants, cafés, bakeries, catering | Kitchen board (preparing / ready), tables, menu add-ons, prep time | Orders | 1 |
| **EasyClinic** | Doctors, dentists, physio, vets, counsellors | Patient tokens, patient history, prescriptions, follow-ups | Appointments | 2 |
| **EasySalon** | Salons, barbers, spas, bridal, nails, mehndi | Day by stylist, service durations, bridal packages | Appointments | 2 |
| **EasyFix** (KaamKaaj) | Repairs, home services, workshops, contractors, tailors | Job board, technician dispatch, on-site quote, before/after photos, warranty | Requests | 2 |
| **EasyGym** | Gyms, sports grounds, play areas, driving schools | Members, check-in, membership expiry, sessions, classes with seats | Memberships (new) + Appointments | 3 |
| **EasyStay** (Stays; SairSapata today) | Hotels, guest houses, hostels, farmhouses | Rooms × dates grid, check-in / out, guest CNIC, deposits | Stays | 3 |
| **EasyCase** | Lawyers, accountants, consultants, agencies | Case files, hearing / deadline calendar, documents, retainers | Requests | 3 |
| **EasyEducation** | Schools, academies, tutors, courses | Batches, attendance, monthly fees, parents | Memberships (new) | 4 |

**CoAgent stays the hub, not a do-everything app** (decided 2026-12-19). Its job is WhatsApp chats and orders, customers, marketing and the team. Features a business pays an app for, such as **khata / credit**, live only in that app (EasyShop, EasyWholeSale, EasyMedStore, …), never in CoAgent, or the apps become harder to sell.

### Tier B: same engine, own title only once its must-have features are built (6 apps)

| App | Built on | Must have before it is published | Wave |
|---|---|---|---|
| **EasyMedStore** | EasyShop | Prescription photo → order, search by salt / formula, batch and expiry, substitutes | 3 |
| **EasyWholeSale** (B2B) | EasyShop | Daily rate board, quantity price tiers, buyer groups with credit, delivery by route day, quotes | 4 |
| **EasyLab** | EasyClinic | Test packages, home sample collection, report upload and sharing | 4 |
| **EasyCars** | EasyStay | Handover / return photos, km and fuel, driver option, licence and CNIC | 4 |
| **EasyEvents** | EasyStay | Halls, studios and equipment by date or hour, event packages, per-head menu, advance and balance | 4 |
| **EasyRealEstate** | EasyCase | Listings (marla / kanal, price, photos), visits, matching buyers to listings | 4 |

### Tier C: never a separate app
Trades that differ only in words stay a **mode** inside their app: grocery vs. clothes vs. electronics (EasyShop), barber vs. salon (EasySalon), dentist vs. GP (EasyClinic), plumber vs. electrician (EasyFix). A copy with new words would be rejected by the stores.

## 3. Why the stores accept this

- **Apple 4.3 (Spam)** rejects many copies of the same app that differ only in name, place or content. **Apple 4.2.6** rejects apps made from a template. **Google Play (Repetitive content)** removes apps that give the same experience as another app. Check the current wording when we publish.
- So every app must have **its own main screens and features** (the "screen that makes it different" column). Shared login, backend and design are fine.
- **Each store listing is its own**: name, icon, description, screenshots of *its* screens, its own landing page. Never copy a listing.
- **Waves, not all at once.** A new developer account that publishes 15 similar apps in a month gets flagged. Each wave starts only after the last one is accepted and stable.

## 4. Waves

| Wave | Apps | Why |
|---|---|---|
| 1 | CoAgent, EasyShop, EasyKhana | Built or nearly built; the largest markets (EasyShop 41 trades, EasyKhana 9) |
| 2 | EasyClinic, EasySalon, EasyFix | Big, clear markets; engines already exist |
| 3 | EasyGym, EasyStay, EasyCase, EasyMedStore | Needs the new Memberships engine (gym); EasyMedStore features on EasyShop |
| 4 | EasyWholeSale, EasyLab, EasyCars, EasyEvents, EasyRealEstate, EasyEducation | Tier B extras + EasyEducation on Memberships |

Nobody waits: until their app exists, a business uses **CoAgent**, which already has basic screens for orders, appointments, stays and requests.

## 5. How one backend serves 15 apps

### 6 engines, written once

| Engine | What it does | Apps | Schema |
|---|---|---|---|
| Orders | list → cart → order → status → paid or on khata | EasyShop, EasyKhana, EasyMedStore, EasyWholeSale | `orders` |
| Appointments | a person × time slots | EasyClinic, EasySalon, EasyLab, EasyGym (slots) | `appointments` |
| Stays | units × dates (or hours) | EasyStay, EasyCars, EasyEvents | `stays` |
| Requests | numbered record: quote, job, case, complaint, enquiry | EasyFix, EasyCase, EasyRealEstate | `requests` |
| **Memberships** (new) | members, sessions, attendance, recurring fees | EasyGym, EasyEducation | `memberships` |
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

### Code and deployment (apps)

**One Flutter repo with shared packages, and a separate app project for each store app.** Each app is built and uploaded on its own.

```
easy-apps/                      one Git repo (monorepo)
  packages/                     shared code, written once
    core/        login, API client, session, offline queue, push, live updates
    ui/          design: colours, buttons, lists, forms, Urdu / right-to-left
    customers/   customer list + profile
    chat/        WhatsApp inbox + thread
    payments/    payment proofs
    khata/       khata screens (EasyShop, EasyWholeSale, EasyMedStore; not CoAgent)
    orders/      order screens (queue, order detail)
    bookings/    appointment screens (day view, slots)
    stays/       date-grid screens
    requests/    job / case board screens
  apps/                         one folder per store app
    coagent/     own main.dart, app id, icon, name, store listing
    easyshop/    shared packages + its own screens
    easykhana/   orders + its OWN kitchen board, tables, menu add-ons
    easyclinic/  bookings + its OWN patient history, tokens, prescriptions
    ...          one folder per app as each wave starts
```

- **packages/** is the common code. A fix there reaches every app at its next build.
- **apps/** holds one small Flutter project per store app, with its own app id (e.g. `com.agentcraftr.easyclinic`), name, icon, home screen and the screens that make it different.
- About **80 % shared packages, 20 % its own screens**. That 20 % is what keeps the stores (Apple 4.3, Google repetitive content) happy.

| Step | What happens |
|---|---|
| Build | `cd apps/easyclinic` then `flutter build appbundle` (Android) or `flutter build ipa` (iPhone). Each app builds separately. |
| Upload | Each app is its own listing on Google Play and the App Store, under **one** AgentCraftr developer account. |
| Versions | Each app has its own version and release; EasyKhana can ship without touching EasyClinic. |
| CI | A change in `apps/easyclinic` rebuilds only EasyClinic. A change in `packages/` rebuilds every app that uses it. |
| Tooling | Dart **pub workspaces** (or Melos) link the packages, run all tests and build only what changed. |

**Why not "flavors" of one app.** Flavors build the same app with a different name and icon. Every app then has the **same screens**, which is exactly what the stores reject as spam. Separate app projects on shared packages give each app its own screens and still share the code.

**Backend: no change.** One backend repo, one deployment. Every app calls the same API and says which app it is; the server returns that app's `app_profile`. Awaab's separate processes change how the server runs, not how the code is split.

**From today's repos.** `co-agent` and `saudasulf` are two separate repos today and already repeat some code.

1. Make the monorepo; move the shared parts of both apps into `packages/` (login, API, chat, customers, payments, khata, orders).
2. `apps/coagent` and `apps/easyshop` (from SaudaSulf) are the first two apps. They keep their current package ids, so existing installs still update.
3. Take khata out of CoAgent during the move.
4. Every later app is a new folder in `apps/`.

Medium-sized work, best done **before EasyKhana starts**; after that every new app starts 80 % built.

### Server (Awaab's architecture)
- One database, one schema per engine; an engine's tables may point at `public`, never at another engine.
- Each engine gets a database user that writes only its own schema.
- **Now:** WhatsApp and the scheduler in their own processes, a standby database, code walls between engines.
- **When load grows:** Redis for live updates, then one process per engine (nginx sends `/orders/…` to Orders, and so on).
- **Only if really needed:** a separate database for one engine; its schema moves as a whole.
- In the apps, a switch per engine: if one is down, only its screens say "temporarily unavailable".

## 6. How a business gets its app

1. At sign-up the business picks its **trade**. The trade decides the app and mode (section 9).
2. Sign-up ends with one line: **"Your apps: CoAgent + EasyClinic"**, with store links. Franchise holders send the same line on WhatsApp.
3. Stored as `business_types.app` + `.mode` (loader fills them from section 9; SuperAdmin can change) and `company.app_override` / `mode_override`.
4. If the trade changes, the new app is offered; old data stays readable; nothing is moved.
5. A business with trades in two apps (clinic + pharmacy) uses both, same account, its own subscription each.
6. An app with open work can't be removed until the work is finished.

## 7. Decisions

- ✅ One app per kind of business; 9 Tier A + 6 Tier B + CoAgent; 4 waves (2026-12-19).
- ✅ EasyClinic and EasySalon are separate apps (patients vs. clients).
- ✅ EasyEducation is its own app (wave 4).
- ✅ Lawyer and accountant: EasyCase.
- ✅ CoAgent is the hub (WhatsApp chats and orders, customers, marketing, team). No khata / credit in CoAgent; paid features live in the apps.
- ✅ Awaab's server plan: one database, one schema per engine, separate processes.
- ✅ App names locked: EasyShop, EasyKhana, EasyClinic, EasySalon, EasyFix, EasyGym, EasyStay, EasyCase, EasyEducation, EasyMedStore, EasyWholeSale, EasyLab, EasyCars, EasyEvents, EasyRealEstate (2026-12-19). Trademark and store check still to do.
- ❓ Schema names and renaming `saudasulf` → `orders`: with the team.
- ❓ Real estate agent now goes to **EasyRealEstate** (was Booking Agent): confirm.
- ❓ Driving school now goes to **EasyGym** (lessons as session packages): confirm.
- ❓ Car showroom, rickshaw / tractor dealers: CoAgent with deals for now, EasyRealEstate-style listings later?
- ❓ Pricing, including a second app.

## 8. Work to do

0. Take khata out of CoAgent (More → Khata, customer khata section, "Put on khata" on orders); the Ac Khata edition is dropped. Khata data and API stay for the selling apps (small).

1. `business_types.app/mode` + overrides + loader (small).
2. `app_profile` endpoint (medium).
3. Flutter: monorepo with shared packages + one app project per store app; move co-agent and saudasulf in (medium, before EasyKhana).
4. Wave 1: EasyShop modes, EasyKhana app (kitchen board, tables, add-ons) (large).
5. Wave 2: EasyClinic, EasySalon, EasyFix apps (large each).
6. Memberships engine (large) before wave 3.
7. Server: WhatsApp + scheduler processes, standby database (medium).

## 9. All 157 trades

Working assignment. SuperAdmin can change any trade's app later (`business_types.app`).

### Count per app

| App | Wave | Trades |
|---|---|---|
| CoAgent | Built | 16 |
| EasyShop | 1 | 41 |
| EasyKhana | 1 | 9 |
| EasyClinic | 2 | 11 |
| EasySalon | 2 | 6 |
| EasyFix | 2 | 19 |
| EasyGym | 3 | 4 |
| EasyStay | 3 | 3 |
| EasyCase | 3 | 12 |
| EasyMedStore | 3 | 2 |
| EasyWholeSale | 4 | 13 |
| EasyLab | 4 | 1 |
| EasyCars | 4 | 2 |
| EasyEvents | 4 | 8 |
| EasyRealEstate | 4 | 2 |
| EasyEducation | 4 | 8 |
| **Total** | | **157** |

### Trades in each app

- **CoAgent** (16): Bank branch, Car showroom / dealer, Charity / NGO, Cinema / events tickets, Easypaisa / JazzCash agent, Local newspaper / magazine, Microfinance, Money exchange, Mosque / madrasa, Nikah khawan / marriage registrar, Petrol pump / CNG station, Public office / helpline, Rickshaw / loader dealer, Security services, Snooker & games club, Tractor & machinery dealer
- **EasyShop** (41): Agriculture / farm supplies, Books & stationery, Carpets & rugs, Cloth / fabric house, Clothing / boutique, Computer & laptop shop, Cosmetics & perfumes, Crockery & kitchenware, Dry fruits & spices, Electronics & appliances, Florist, Flour mill / chakki, Frozen foods, Fruit & vegetable shop, Furniture, Hardware & building materials, Islamic books & prayer items, Jewellery, Karyana / general store, LPG cylinder dealer, Livestock / dairy farm, Meat & poultry shop, Milk shop / dairy, Mobile phone shop, Motorcycle dealer & workshop, Online store (COD), Optical shop, Paint shop, Pet shop, Poultry farm, Qurbani service (ijtimai qurbani), Sanitary & tiles, Seed & fertiliser dealer, Shoes & bags, Solar & UPS / inverter dealer, Spare parts, Sports goods, Supermarket / mart, Toys & gifts, Tyre & battery shop, Water delivery
- **EasyKhana** (9): BBQ & karahi, Bakery & sweets, Café, Catering, Fast food / pizza, Home kitchen / tiffin service, Ice cream & juice shop, Restaurant (delivery & takeaway), Tea stall / dhaba
- **EasyClinic** (11): Dental clinic, Eye clinic / optician, General clinic, Hair & skin clinic, Home nursing / care, Homeopathic / hakeem, Nutritionist / dietitian, Physiotherapy, Psychologist / counsellor, Specialist / hospital OPD, Veterinary clinic
- **EasySalon** (6): Barber shop, Beauty salon / parlour, Bridal makeup, Mehndi & henna artist, Nail & lash studio, Spa
- **EasyFix** (19): CCTV & security systems installer, Car wash / detailing, Car workshop / mechanic, Carpenter / furniture repair, Cleaning / pest control, Cobbler / shoe repair, Construction contractor, Courier & cargo, Embroidery & stitching unit, Home services (plumber, electrician, AC), Internet / cable provider, Laundry / dry cleaning, Mobile & electronics repair, Movers & packers, Painter / house renovation, Printing & advertising, Tailor, Transport / trucking company, Water tank & sewer cleaning
- **EasyGym** (4): Driving school, Gaming zone / play area, Gym / fitness, Sports ground / futsal & cricket
- **EasyStay** (3): Farmhouse / resort rental, Hostel, Hotel / guest house
- **EasyCase** (12): Accountant / tax consultant, Architect / interior designer, Content creator / influencer, Digital marketing agency, Insurance agent, Lawyer, Recruitment / manpower agency, Software / IT services, Translation & documents, Travel agency / Umrah & Hajj, Visa & immigration consultant, Ziyarat / religious tours
- **EasyMedStore** (2): Medical store (wholesale), Pharmacy
- **EasyWholeSale** (13): Cloth wholesaler, Cosmetics & general items wholesaler, Electronics & mobile wholesaler, Exporter, Factory / manufacturer, Fruit & vegetable mandi / commission agent, Grain market / arhti, Hardware & sanitary wholesaler, Importer / trading house, Medical equipment supplier, Packaging & printing supplier, Textile / garment unit, Wholesale / distributor
- **EasyLab** (1): Diagnostic lab
- **EasyCars** (2): Bus / van service, Rent a car
- **EasyEvents** (8): Co-working space, Event planner / decorator, Marriage hall / marquee, Music & recording studio, Photographer / videographer, Podcast & video studio, Sound & lighting, Tent & catering equipment rental
- **EasyRealEstate** (2): Property developer / housing society, Real estate agent
- **EasyEducation** (8): Academy / tuition centre, Computer / IT courses, Daycare / Montessori, Home tutor, Quran teacher / online Quran academy, School, Test preparation (MDCAT, CSS, IELTS), Training institute / short courses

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
| 17 | EasyShop | Agriculture and Livestock | Agriculture / farm supplies | orders · payments |
| 18 | EasyShop | Agriculture and Livestock | Livestock / dairy farm | orders · deals · payments · field_reports |
| 19 | EasyShop | Agriculture and Livestock | Poultry farm | orders · deals · payments |
| 20 | EasyShop | Agriculture and Livestock | Seed & fertiliser dealer | orders · payments · broadcasts |
| 21 | EasyShop | Automotive | Motorcycle dealer & workshop | deals · bookings · orders |
| 22 | EasyShop | Automotive | Spare parts | orders · payments |
| 23 | EasyShop | Automotive | Tyre & battery shop | orders · prices · bookings |
| 24 | EasyShop | Clothing and Apparel | Cloth / fabric house | orders · payments · broadcasts |
| 25 | EasyShop | Clothing and Apparel | Clothing / boutique | orders · payments · broadcasts |
| 26 | EasyShop | Clothing and Apparel | Jewellery | prices · quotes · deals · payments |
| 27 | EasyShop | Clothing and Apparel | Shoes & bags | orders · payments · broadcasts |
| 28 | EasyShop | Food and Grocery | Dry fruits & spices | orders · payments · broadcasts |
| 29 | EasyShop | Food and Grocery | Flour mill / chakki | orders · payments |
| 30 | EasyShop | Food and Grocery | Frozen foods | orders · payments · broadcasts |
| 31 | EasyShop | Food and Grocery | Fruit & vegetable shop | orders · payments |
| 32 | EasyShop | Food and Grocery | Karyana / general store | orders · payments · broadcasts · tracking |
| 33 | EasyShop | Food and Grocery | LPG cylinder dealer | orders · payments · tracking |
| 34 | EasyShop | Food and Grocery | Meat & poultry shop | orders · payments |
| 35 | EasyShop | Food and Grocery | Milk shop / dairy | orders · payments |
| 36 | EasyShop | Food and Grocery | Supermarket / mart | orders · payments · broadcasts · tracking |
| 37 | EasyShop | Food and Grocery | Water delivery | orders · payments · tracking |
| 38 | EasyShop | Religious Services | Islamic books & prayer items | orders · payments · broadcasts |
| 39 | EasyShop | Religious Services | Qurbani service (ijtimai qurbani) | prices · payments · broadcasts · tracking |
| 40 | EasyShop | Shopping and Retail | Books & stationery | orders · payments |
| 41 | EasyShop | Shopping and Retail | Carpets & rugs | orders · quotes · payments |
| 42 | EasyShop | Shopping and Retail | Computer & laptop shop | orders · payments · deals · quotes |
| 43 | EasyShop | Shopping and Retail | Cosmetics & perfumes | orders · payments · broadcasts |
| 44 | EasyShop | Shopping and Retail | Crockery & kitchenware | orders · payments · broadcasts |
| 45 | EasyShop | Shopping and Retail | Electronics & appliances | orders · payments · deals |
| 46 | EasyShop | Shopping and Retail | Florist | orders · payments · tracking |
| 47 | EasyShop | Shopping and Retail | Furniture | orders · quotes · payments · deals |
| 48 | EasyShop | Shopping and Retail | Hardware & building materials | orders · quotes · payments |
| 49 | EasyShop | Shopping and Retail | Mobile phone shop | orders · payments · broadcasts |
| 50 | EasyShop | Shopping and Retail | Online store (COD) | orders · payments · broadcasts · tracking |
| 51 | EasyShop | Shopping and Retail | Optical shop | orders · prices · bookings · payments |
| 52 | EasyShop | Shopping and Retail | Paint shop | orders · quotes · payments |
| 53 | EasyShop | Shopping and Retail | Pet shop | orders · payments |
| 54 | EasyShop | Shopping and Retail | Sanitary & tiles | orders · quotes · payments · deals |
| 55 | EasyShop | Shopping and Retail | Solar & UPS / inverter dealer | quotes · deals · orders · payments |
| 56 | EasyShop | Shopping and Retail | Sports goods | orders · payments · broadcasts |
| 57 | EasyShop | Shopping and Retail | Toys & gifts | orders · payments · broadcasts |
| 58 | EasyKhana | Food and Grocery | Bakery & sweets | orders · payments · quotes |
| 59 | EasyKhana | Restaurant | BBQ & karahi | orders · payments · bookings |
| 60 | EasyKhana | Restaurant | Café | orders · bookings |
| 61 | EasyKhana | Restaurant | Catering | quotes · deals · payments |
| 62 | EasyKhana | Restaurant | Fast food / pizza | orders · payments · broadcasts · tracking |
| 63 | EasyKhana | Restaurant | Home kitchen / tiffin service | orders · payments |
| 64 | EasyKhana | Restaurant | Ice cream & juice shop | orders · payments · broadcasts |
| 65 | EasyKhana | Restaurant | Restaurant (delivery & takeaway) | orders · payments · broadcasts · tracking |
| 66 | EasyKhana | Restaurant | Tea stall / dhaba | orders |
| 67 | EasyClinic | Medical and Health | Dental clinic | bookings · staff · prices · payments |
| 68 | EasyClinic | Medical and Health | Eye clinic / optician | bookings · prices · orders |
| 69 | EasyClinic | Medical and Health | General clinic | bookings · staff · payments |
| 70 | EasyClinic | Medical and Health | Hair & skin clinic | bookings · staff · prices · payments · broadcasts |
| 71 | EasyClinic | Medical and Health | Home nursing / care | questions · quotes |
| 72 | EasyClinic | Medical and Health | Homeopathic / hakeem | bookings · prices · orders |
| 73 | EasyClinic | Medical and Health | Nutritionist / dietitian | bookings · prices · payments |
| 74 | EasyClinic | Medical and Health | Physiotherapy | bookings · staff · prices |
| 75 | EasyClinic | Medical and Health | Psychologist / counsellor | bookings · staff · prices · payments |
| 76 | EasyClinic | Medical and Health | Specialist / hospital OPD | bookings · staff · payments |
| 77 | EasyClinic | Medical and Health | Veterinary clinic | bookings · prices |
| 78 | EasySalon | Beauty, Spa and Salon | Barber shop | bookings · staff · prices |
| 79 | EasySalon | Beauty, Spa and Salon | Beauty salon / parlour | bookings · staff · prices · payments · broadcasts |
| 80 | EasySalon | Beauty, Spa and Salon | Bridal makeup | bookings · prices · payments · deals |
| 81 | EasySalon | Beauty, Spa and Salon | Nail & lash studio | bookings · staff · prices |
| 82 | EasySalon | Beauty, Spa and Salon | Spa | bookings · staff · prices |
| 83 | EasySalon | Event Planning and Service | Mehndi & henna artist | bookings · prices · payments |
| 84 | EasyFix | Automotive | Car wash / detailing | bookings · prices |
| 85 | EasyFix | Automotive | Car workshop / mechanic | bookings · quotes · tracking |
| 86 | EasyFix | Clothing and Apparel | Cobbler / shoe repair | prices · tracking |
| 87 | EasyFix | Clothing and Apparel | Embroidery & stitching unit | quotes · deals · tracking · payments |
| 88 | EasyFix | Clothing and Apparel | Tailor | quotes · tracking · payments |
| 89 | EasyFix | Home Services | CCTV & security systems installer | quotes · bookings · tickets |
| 90 | EasyFix | Home Services | Carpenter / furniture repair | quotes · bookings · tickets |
| 91 | EasyFix | Home Services | Cleaning / pest control | bookings · quotes |
| 92 | EasyFix | Home Services | Home services (plumber, electrician, AC) | bookings · quotes · tickets |
| 93 | EasyFix | Home Services | Laundry / dry cleaning | orders · tracking |
| 94 | EasyFix | Home Services | Movers & packers | quotes · bookings · tracking · payments |
| 95 | EasyFix | Home Services | Painter / house renovation | quotes · bookings · deals · field_reports |
| 96 | EasyFix | Home Services | Water tank & sewer cleaning | bookings · prices |
| 97 | EasyFix | Professional Services | Construction contractor | quotes · deals · field_reports |
| 98 | EasyFix | Professional Services | Internet / cable provider | tickets · payments · broadcasts |
| 99 | EasyFix | Professional Services | Printing & advertising | quotes · tracking · payments |
| 100 | EasyFix | Shopping and Retail | Mobile & electronics repair | quotes · tickets · tracking · payments |
| 101 | EasyFix | Travel and Transportation | Courier & cargo | quotes · tracking · payments |
| 102 | EasyFix | Travel and Transportation | Transport / trucking company | quotes · tracking · field_reports |
| 103 | EasyGym | Education | Driving school | bookings · prices · payments |
| 104 | EasyGym | Entertainment | Gaming zone / play area | bookings · prices |
| 105 | EasyGym | Entertainment | Sports ground / futsal & cricket | bookings · prices · payments |
| 106 | EasyGym | Medical and Health | Gym / fitness | prices · bookings · payments · broadcasts |
| 107 | EasyStay | Hotel and Lodging | Farmhouse / resort rental | rentals · prices · payments · deals |
| 108 | EasyStay | Hotel and Lodging | Hostel | rentals · prices · payments |
| 109 | EasyStay | Hotel and Lodging | Hotel / guest house | rentals · prices · payments |
| 110 | EasyCase | Finance and Banking | Insurance agent | questions · quotes · deals |
| 111 | EasyCase | Media and Creators | Content creator / influencer | quotes · deals |
| 112 | EasyCase | Professional Services | Accountant / tax consultant | bookings · questions · prices |
| 113 | EasyCase | Professional Services | Architect / interior designer | questions · quotes · deals · bookings |
| 114 | EasyCase | Professional Services | Digital marketing agency | questions · quotes · deals |
| 115 | EasyCase | Professional Services | Lawyer | bookings · questions |
| 116 | EasyCase | Professional Services | Recruitment / manpower agency | questions · deals · tracking |
| 117 | EasyCase | Professional Services | Software / IT services | deals · quotes |
| 118 | EasyCase | Professional Services | Translation & documents | prices · quotes · tracking · payments |
| 119 | EasyCase | Professional Services | Visa & immigration consultant | questions · bookings · deals · payments · tracking |
| 120 | EasyCase | Religious Services | Ziyarat / religious tours | prices · bookings · payments · questions |
| 121 | EasyCase | Travel and Transportation | Travel agency / Umrah & Hajj | prices · deals · payments · questions |
| 122 | EasyMedStore | Medical and Health | Medical store (wholesale) | orders · payments · deals |
| 123 | EasyMedStore | Medical and Health | Pharmacy | orders · payments |
| 124 | EasyWholeSale | Food and Grocery | Wholesale / distributor | orders · payments · deals · quotes |
| 125 | EasyWholeSale | Industry and Trade (B2B) | Exporter | quotes · deals · tracking · questions |
| 126 | EasyWholeSale | Industry and Trade (B2B) | Factory / manufacturer | quotes · deals · orders · field_reports |
| 127 | EasyWholeSale | Industry and Trade (B2B) | Importer / trading house | quotes · orders · deals · tracking · payments |
| 128 | EasyWholeSale | Industry and Trade (B2B) | Packaging & printing supplier | quotes · orders · deals · tracking |
| 129 | EasyWholeSale | Industry and Trade (B2B) | Textile / garment unit | quotes · deals · orders · tracking · field_reports |
| 130 | EasyWholeSale | Medical and Health | Medical equipment supplier | orders · quotes · payments · deals |
| 131 | EasyWholeSale | Wholesale Markets | Cloth wholesaler | orders · deals · payments · broadcasts |
| 132 | EasyWholeSale | Wholesale Markets | Cosmetics & general items wholesaler | orders · deals · payments · broadcasts |
| 133 | EasyWholeSale | Wholesale Markets | Electronics & mobile wholesaler | orders · deals · payments · broadcasts |
| 134 | EasyWholeSale | Wholesale Markets | Fruit & vegetable mandi / commission agent | prices · deals · payments |
| 135 | EasyWholeSale | Wholesale Markets | Grain market / arhti | prices · deals · payments |
| 136 | EasyWholeSale | Wholesale Markets | Hardware & sanitary wholesaler | orders · quotes · deals · payments |
| 137 | EasyLab | Medical and Health | Diagnostic lab | prices · bookings · tracking · payments |
| 138 | EasyCars | Travel and Transportation | Bus / van service | bookings · prices · payments |
| 139 | EasyCars | Travel and Transportation | Rent a car | rentals · prices · payments |
| 140 | EasyEvents | Event Planning and Service | Event planner / decorator | quotes · deals · payments |
| 141 | EasyEvents | Event Planning and Service | Marriage hall / marquee | rentals · prices · payments · deals |
| 142 | EasyEvents | Event Planning and Service | Photographer / videographer | bookings · prices · quotes · payments |
| 143 | EasyEvents | Event Planning and Service | Sound & lighting | rentals · quotes · payments |
| 144 | EasyEvents | Event Planning and Service | Tent & catering equipment rental | rentals · quotes · payments |
| 145 | EasyEvents | Hotel and Lodging | Co-working space | rentals · bookings · prices · payments |
| 146 | EasyEvents | Media and Creators | Music & recording studio | bookings · prices · payments |
| 147 | EasyEvents | Media and Creators | Podcast & video studio | bookings · prices · payments |
| 148 | EasyRealEstate | Professional Services | Property developer / housing society | deals · questions · payments · broadcasts |
| 149 | EasyRealEstate | Professional Services | Real estate agent | deals · questions · bookings |
| 150 | EasyEducation | Education | Academy / tuition centre | questions · prices · payments · broadcasts |
| 151 | EasyEducation | Education | Computer / IT courses | questions · prices · payments · broadcasts |
| 152 | EasyEducation | Education | Daycare / Montessori | questions · prices · payments · broadcasts |
| 153 | EasyEducation | Education | Home tutor | bookings · prices |
| 154 | EasyEducation | Education | Quran teacher / online Quran academy | bookings · staff · prices · payments |
| 155 | EasyEducation | Education | School | questions · payments · broadcasts |
| 156 | EasyEducation | Education | Test preparation (MDCAT, CSS, IELTS) | questions · prices · payments · broadcasts |
| 157 | EasyEducation | Education | Training institute / short courses | questions · prices · payments · broadcasts |
