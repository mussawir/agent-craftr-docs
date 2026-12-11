# CoAgent data entry screens by app

Proposal, 11 Dec 2026. Not yet confirmed. Mockups: `data-entry-screens.html`.

All 14 apps share **27 screens**. Each kind of data has a **list** screen and an **add / edit** screen. An app shows only the sets it needs, renamed in its trade's words. Every set row below is **2 screens**.

## Always on in every app (5 screens)

| Screen | What it shows or asks |
|---|---|
| Opening hours (1) | Hours per day, breaks such as Friday prayer, one-off closures and holidays, "Agent takes orders when closed" switch |
| Knowledge list | Filter: Notes, Photos, Audio, Video, Files. Each entry: text, "AI text" mark, "Send to customers" mark, times used |
| Knowledge add / edit | Text, optional file (image, audio, video, PDF), AI transcript or description switch, Send to customers switch. If the text has prices or times, CoAgent offers to move them to a table |
| Teach the agent | Photo, Speak, Type, Forward. Questions the agent could not answer, with an Answer button. Counts of what the agent knows |
| Check before saving | Lines read from a photo or voice note, each with the table it goes to. Unclear lines are never saved. Owner taps Save |

## Shared rules

- **Categories** are one tree: a subcategory is a category with a parent. Same screen for both.
- **Variations live inside the product or service.** Each variation has its own price, stock or duration. Up to two options, such as size and colour.
- **Add-on groups** are made once and attached to many items or sections.
- **Bundles** can mix products and services, with one price and a shown saving.
- Every list has search, a filter by category, and a ＋ button. Every form has Urdu name, photos and a "Show to customers" switch where it applies.

---

## 1. SaudaSulf, retail and supplies (13 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Tree of main and sub, product count, hidden mark | Name, Urdu name, inside (parent), photo, order, show to customers |
| Products | Photo, name, category, price from, stock, out-of-stock filter, barcode scan to find | Name, Urdu name, category, brand, photos, description, unit (kg, pack, piece), variations (size, colour, weight) each with price, sale price, stock, barcode; track stock switch, low-stock alert, available now |
| Deals | Name, number of items, price, saving, dates, active or ended | Name, items with quantity (a product or one variation), deal price, valid dates and days, limit per customer, photo |
| Delivery areas | Area, fee, free above, time, delivering now | Area, other spellings, fee, free above, minimum order, delivery time, delivering now |

## 2. KhanaPeena, restaurants and food (17 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Menu sections | Tree such as Burgers › Beef, Chicken; item count; serving times | Name, Urdu name, inside, photo, order, served from–to (breakfast 8–11) |
| Menu items | Photo, name, section, price from, quick "available now" switch | Name, section, photos, description, sizes (Regular, Large) with prices, add-on groups attached, tags (spicy, new, bestseller), prep time, available for delivery, takeaway, dine-in |
| Add-ons | Group, required or optional, picks, used on how many items | Group name, customer must choose, pick min and max, choices with extra price, sold-out per choice, attach to items or whole sections |
| Combos and deals | Name, contents, price, days and hours | Name, slots ("any 1 from Burgers") or fixed items, quantity, price, valid days and hours (lunch deal 12–4), photo |
| Delivery areas | Same as SaudaSulf | Same as SaudaSulf, time includes prep |
| Tables | Table, seats, hall or rooftop, free or booked now | Name or number, seats, area, can be reserved, minimum and maximum party size |

## 3. DawaDaru, healthcare (15 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Departments | Name, services count, doctors count | Name, Urdu name, photo, order |
| Services and fees | Consultation, tests, procedures with fee and time | Name, department, fee, duration, follow-up fee and within how many days, needs a doctor, preparation (fasting 10 hours), video consult switch, home sample switch and fee |
| Doctors | Photo, name, speciality, on today, fee | Name, photo, speciality, qualifications, PMDC number, services, weekly hours per day, slot length, patients per day, days off, fee override, languages |
| Test packages | Name, tests count, price, saving | Name, tests included, price, preparation, report ready in |
| Booking questions | Forms and where each is used | Questions: patient name, age, gender, problem, first visit, phone. Type and required for each |

## 4. SajDhaj, beauty and fitness (17 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Hair, Skin, Nails, Gym | Name, Urdu name, photo, order |
| Services | Name, price from, time | Name, category, variations (short or long hair, men or women) with price and time, senior stylist extra price, at home switch and fee |
| Extras | Group, choices, used on | Name (hair wash, keratin upgrade), extra price, extra time, attach to services |
| Staff | Photo, name, level, on today | Name, photo, services they do, level (junior, senior), weekly hours, breaks, days off |
| Packages and memberships | Name, contents or period, price | Bridal package: services and price. Membership: price, valid days, sessions count, freeze allowed |
| Classes | Day view: class, time, trainer, seats left | Title, repeats (days), time, room, trainer, seats, members only switch |

## 5. IlmHunar, education (15 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Programs | Matric, O Levels, Quran, short courses | Name, Urdu name, photo, order |
| Courses and fees | Name, monthly fee, duration, seats left | Name, program, class level, admission fee, monthly fee, duration in months, on campus or online, seats, sibling discount |
| Teachers | Photo, name, subjects | Name, photo, subjects, qualifications, weekly hours, demo class available |
| Batches | Day view: batch, time, teacher, seats | Course, days, time, room or online link, teacher, seats, start and end date |
| Admission form | Forms | Student name, guardian name, class, previous school, B-form number, phone, documents photo |

## 6. SairSapata, travel and stays (19 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Rooms, Vehicles, Halls, Tours | Name, photo, order |
| Rooms and vehicles | Name, how many, rate, booked tonight | Type (room, vehicle, hall), how many, guests or seats, rate per night or day, weekend and season rates, check-in and check-out time, amenities, photos, blocked dates, extras attached, advance percent |
| Tours | Name, days, price per person | Name, duration, price per person, pickup city, included and not included, minimum group |
| Extras | Extra bed, breakfast, driver stay | Name, price per night, day or person, attach to rooms or tours |
| Tour packages | Name, contents, price | Rooms nights, tour, vehicle, price per person or couple, valid dates |
| Departures | Route, date, time, seats left | Route, date or weekdays, time, vehicle, seats, fare, pickup point |
| Booking questions | Forms | Guests, CNIC, arrival time, special requests |

## 7. KaamKaaj, repairs and field services (15 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | AC, plumbing, electric | Name, photo, order |
| Services and rates | Name, rate, rate type | Name, category, rate type (fixed, per hour, after inspection), visit fee, parts charged extra note, warranty days, usual time |
| Technicians | Name, skills, on duty | Name, photo, skills, areas, weekly hours, jobs per day, phone |
| Job questions | Forms | What is wrong, brand and model, photo or video, address, best time |
| Service areas | Area, visit fee extra, travel time | Area, other spellings, extra visit fee, travel time, available |

## 8. HaqHisab, lawyers and professionals (13 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Practice areas | Family, property, corporate, tax | Name, Urdu name, order |
| Services and fees | Name, fee, fee type | Name, practice area, fee type (fixed, per hearing, hourly, monthly retainer), consultation fee, documents needed |
| Lawyers | Photo, name, practice areas | Name, photo, practice areas, bar licence number, courts, consultation hours, fee override, languages |
| Case intake | Forms | Matter type, other party name (conflict check), court and city, next hearing date, documents upload |

## 9. SalahMashwara, agencies, property and media (15 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | For sale, For rent, Commercial, Ad services | Name, order |
| Listings | Photo, title, price or rent, size, status | Purpose (sale, rent), type (house, flat, plot, shop), society and area, size (marla, kanal, sq ft), price or rent, beds, baths, photos and video, status (available, under offer, sold), owner contact (private), agent |
| Services | Name, price, per | Name (property management, ad campaign, video shoot), price, per month or project, turnaround |
| Agents | Name, areas, listings count | Name, photo, areas covered, visit hours, phone |
| Enquiry questions | Forms | Buy or rent, budget, area, size, when to visit |

## 10. LenDen, financial services (13 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Loans, insurance, exchange, investment | Name, order |
| Products and plans | Name, rate, amount range | Name, category, profit rate or premium, minimum and maximum amount, tenure, eligibility, documents needed, Shariah compliant tag |
| Today's rates | Currency and gold buy and sell, updated time | Item, buy rate, sell rate, rate by amount slab |
| Application questions | Forms | CNIC, income, employer, amount, tenure, documents |

## 11. ThokMandi, wholesale (15 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Tree with product count | Name, inside, order |
| Products and units | Name, brand, units, stock | Name, brand, category, units (bag 50 kg, carton of 24, dozen) each with price and stock, pieces per pack, minimum order quantity |
| Rates and bulk tiers | Today's rate board, tiers, buyer groups | Daily rate per item; quantity tiers with price; buyer groups (shops, distributors) with discount and credit allowed |
| Lot deals | Lot, contents, price, until | Name, items and quantities, price, available until |
| Delivery areas | Area, fee per load, route days | Area, fee per load, minimum order, delivery days (Tue, Fri) |

## 12. KaarKhana, industry and B2B (13 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Tree with product count | Name, inside, order |
| Products and specs | Name, model, MOQ, price or "on quote" | Name, model, spec table (size, material, grade), unit, minimum order, lead time, price or on quote, catalogue PDF, certifications |
| Price tiers | Product, slabs, valid till | Quantity slabs and price, buyer group price, valid till |
| Quote request | Forms | Product, specs, quantity, delivery city, needed by, company name, NTN, drawing upload |

## 13. KhetKhalyan, agriculture and livestock (13 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Grains, vegetables, fruit, livestock, seed and fertiliser | Name, Urdu name, order |
| Produce and livestock | Photo, name, quantity, price | Produce: variety, unit (maund 40 kg, kg), price, quantity, ready date, photos. Animal: breed, age, weight, teeth, gender, tag number, price, video |
| Mandi rates | Item, today's rate, change | Item, unit, rate, market name |
| Delivery areas | Area, fee, days | Same as SaudaSulf |

## 14. KhidmatKhalq, community and religious services (15 screens)

| Set (trade name) | List shows | Add / edit asks |
|---|---|---|
| Categories | Religious, welfare, education, funeral | Name, Urdu name, order |
| Services | Name, fee or free | Name, fee, free or donation, needs appointment, documents |
| Jamaat and events | Today: prayer times, events | Prayer: daily time with season changes, Jumma time. Event: title, date, time, place, speaker, registration and seats |
| People | Name, role, available | Name, role (imam, volunteer, counsellor), availability |
| Request questions | Forms | Help needed, name, area, urgency, details |

---

## Totals

| Screens | Apps |
|---|---|
| 13 | SaudaSulf, HaqHisab, LenDen, KaarKhana, KhetKhalyan |
| 15 | DawaDaru, IlmHunar, KaamKaaj, SalahMashwara, ThokMandi, KhidmatKhalq |
| 17 | KhanaPeena, SajDhaj |
| 19 | SairSapata |

**Built once: 27 screens.** Trade names and extra fields are configuration on the same screens, not new screens.
