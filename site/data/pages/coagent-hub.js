Docs.page({
  id: "coagent-hub", group: "Understand it", icon: "🧩", title: "CoAgent as the hub: apps, skills and reports",
  summary: "How one account with many WhatsApp numbers and many apps sees every app, agent, staff member and customer in CoAgent; the skills each trade needs; and all 157 trades with their app.",
  body: `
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
<tr><td><b>SaudaSulf</b></td><td>42</td><td>Answer from knowledge, Price list, Payment proof, Take orders, Book appointments, Quotes, Deals / sales pipeline, Order / job status, Intake questions, Broadcasts</td></tr>
<tr><td><b>KhanaPeena</b></td><td>8</td><td>Answer from knowledge, Payment proof, Take orders, Book appointments, Quotes, Deals / sales pipeline, Order / job status, Broadcasts</td></tr>
<tr><td><b>DawaDaru</b></td><td>12</td><td>Answer from knowledge, Price list, Payment proof, Take orders, Book appointments, Quotes, Order / job status, Intake questions, Staff assignment, Broadcasts</td></tr>
<tr><td><b>SajDhaj</b></td><td>11</td><td>Answer from knowledge, Price list, Payment proof, Book appointments, Deals / sales pipeline, Staff assignment, Broadcasts</td></tr>
<tr><td><b>IlmHunar</b></td><td>9</td><td>Answer from knowledge, Price list, Payment proof, Book appointments, Intake questions, Staff assignment, Broadcasts</td></tr>
<tr><td><b>SairSapata</b></td><td>10</td><td>Answer from knowledge, Price list, Payment proof, Book appointments, Quotes, Deals / sales pipeline, Rentals / stays, Intake questions</td></tr>
<tr><td><b>KaamKaaj</b></td><td>23</td><td>Answer from knowledge, Price list, Payment proof, Take orders, Book appointments, Quotes, Deals / sales pipeline, Rentals / stays, Tickets, Order / job status, Field reports, Broadcasts</td></tr>
<tr><td><b>HaqHisab</b></td><td>5</td><td>Answer from knowledge, Price list, Payment proof, Book appointments, Quotes, Deals / sales pipeline, Order / job status, Intake questions</td></tr>
<tr><td><b>SalahMashwara</b></td><td>9</td><td>Answer from knowledge, Price list, Payment proof, Book appointments, Quotes, Deals / sales pipeline, Order / job status, Intake questions, Broadcasts</td></tr>
<tr><td><b>LenDen</b></td><td>5</td><td>Answer from knowledge, Price list, Quotes, Deals / sales pipeline, Tickets, Intake questions</td></tr>
<tr><td><b>ThokMandi</b></td><td>8</td><td>Answer from knowledge, Price list, Payment proof, Take orders, Quotes, Deals / sales pipeline, Broadcasts</td></tr>
<tr><td><b>KaarKhana</b></td><td>6</td><td>Answer from knowledge, Payment proof, Take orders, Quotes, Deals / sales pipeline, Order / job status, Intake questions, Field reports</td></tr>
<tr><td><b>KhetKhalyan</b></td><td>5</td><td>Answer from knowledge, Payment proof, Take orders, Deals / sales pipeline, Intake questions, Field reports, Broadcasts</td></tr>
<tr><td><b>KhidmatKhalq</b></td><td>4</td><td>Answer from knowledge, Price list, Payment proof, Book appointments, Tickets, Broadcasts</td></tr>
</table>
<p>Skill counts across all 157 trades: answers 157, payment proof 108, orders 63, price list 56, bookings 50, quotes 44, deals 44, broadcasts 39, status 27, intake questions 24, staff assignment 11, tickets 8, rentals 8, field reports 7.</p>

<h2>All trades and their app</h2>
<p>157 trades in 22 sectors (the same list as <a href="#/page/sectors-and-trades">Sectors and trades</a>). The app column is the main app for the sector; a trade that belongs to a different app shows it in brackets. <b>This mapping is a proposal</b> for Mussawir to confirm; once agreed it fills each app's trade list in the database.</p>
<table>
<tr><th>Sector</th><th>Main app</th><th>Trades</th></tr>
<tr><td><b>Food and Grocery</b><br><small>12 trades</small></td><td>SaudaSulf</td><td>Karyana / general store; Supermarket / mart; Fruit &amp; vegetable shop; Meat &amp; poultry shop; Milk shop / dairy; Bakery &amp; sweets; Wholesale / distributor <i>(ThokMandi)</i>; Water delivery; Dry fruits &amp; spices; Flour mill / chakki; LPG cylinder dealer; Frozen foods</td></tr>
<tr><td><b>Restaurant</b><br><small>8 trades</small></td><td>KhanaPeena</td><td>Restaurant (delivery &amp; takeaway); Fast food / pizza; Café; Home kitchen / tiffin service; Catering; Tea stall / dhaba; BBQ &amp; karahi; Ice cream &amp; juice shop</td></tr>
<tr><td><b>Medical and Health</b><br><small>16 trades</small></td><td>DawaDaru</td><td>General clinic; Dental clinic; Specialist / hospital OPD; Diagnostic lab; Pharmacy <i>(SaudaSulf)</i>; Physiotherapy; Eye clinic / optician; Veterinary clinic; Home nursing / care; Gym / fitness <i>(SajDhaj)</i>; Homeopathic / hakeem; Nutritionist / dietitian; Psychologist / counsellor; Hair &amp; skin clinic; Medical equipment supplier <i>(SaudaSulf)</i>; Medical store (wholesale) <i>(ThokMandi)</i></td></tr>
<tr><td><b>Beauty, Spa and Salon</b><br><small>5 trades</small></td><td>SajDhaj</td><td>Beauty salon / parlour; Barber shop; Bridal makeup; Spa; Nail &amp; lash studio</td></tr>
<tr><td><b>Shopping and Retail</b><br><small>19 trades</small></td><td>SaudaSulf</td><td>Mobile phone shop; Electronics &amp; appliances; Furniture; Hardware &amp; building materials; Cosmetics &amp; perfumes; Books &amp; stationery; Online store (COD); Computer &amp; laptop shop; Mobile &amp; electronics repair <i>(KaamKaaj)</i>; Optical shop; Toys &amp; gifts; Sports goods; Paint shop; Sanitary &amp; tiles; Carpets &amp; rugs; Crockery &amp; kitchenware; Solar &amp; UPS / inverter dealer; Pet shop; Florist</td></tr>
<tr><td><b>Clothing and Apparel</b><br><small>7 trades</small></td><td>SaudaSulf</td><td>Clothing / boutique; Tailor <i>(KaamKaaj)</i>; Shoes &amp; bags; Jewellery; Cloth / fabric house; Cobbler / shoe repair <i>(KaamKaaj)</i>; Embroidery &amp; stitching unit <i>(KaamKaaj)</i></td></tr>
<tr><td><b>Automotive</b><br><small>8 trades</small></td><td>KaamKaaj</td><td>Car workshop / mechanic; Car showroom / dealer <i>(SaudaSulf)</i>; Spare parts <i>(SaudaSulf)</i>; Car wash / detailing; Motorcycle dealer &amp; workshop; Tyre &amp; battery shop <i>(SaudaSulf)</i>; Rickshaw / loader dealer <i>(SaudaSulf)</i>; Petrol pump / CNG station <i>(SaudaSulf)</i></td></tr>
<tr><td><b>Education</b><br><small>9 trades</small></td><td>IlmHunar</td><td>School; Academy / tuition centre; Home tutor; Driving school; Training institute / short courses; Quran teacher / online Quran academy; Daycare / Montessori; Test preparation (MDCAT, CSS, IELTS); Computer / IT courses</td></tr>
<tr><td><b>Finance and Banking</b><br><small>5 trades</small></td><td>LenDen</td><td>Bank branch; Insurance agent; Microfinance; Money exchange; Easypaisa / JazzCash agent</td></tr>
<tr><td><b>Hotel and Lodging</b><br><small>4 trades</small></td><td>SairSapata</td><td>Hotel / guest house; Hostel; Co-working space; Farmhouse / resort rental</td></tr>
<tr><td><b>Travel and Transportation</b><br><small>5 trades</small></td><td>SairSapata</td><td>Travel agency / Umrah &amp; Hajj; Rent a car; Bus / van service; Courier &amp; cargo <i>(KaamKaaj)</i>; Transport / trucking company <i>(KaarKhana)</i></td></tr>
<tr><td><b>Event Planning and Service</b><br><small>6 trades</small></td><td>SairSapata</td><td>Marriage hall / marquee; Event planner / decorator <i>(KaamKaaj)</i>; Photographer / videographer <i>(KaamKaaj)</i>; Mehndi &amp; henna artist <i>(SajDhaj)</i>; Tent &amp; catering equipment rental; Sound &amp; lighting <i>(KaamKaaj)</i></td></tr>
<tr><td><b>Professional Services</b><br><small>14 trades</small></td><td>SalahMashwara</td><td>Real estate agent; Property developer / housing society; Lawyer <i>(HaqHisab)</i>; Accountant / tax consultant <i>(HaqHisab)</i>; Software / IT services; Printing &amp; advertising <i>(KaamKaaj)</i>; Internet / cable provider <i>(KaamKaaj)</i>; Security services <i>(KaamKaaj)</i>; Construction contractor <i>(KaamKaaj)</i>; Architect / interior designer <i>(HaqHisab)</i>; Visa &amp; immigration consultant <i>(HaqHisab)</i>; Recruitment / manpower agency; Digital marketing agency; Translation &amp; documents <i>(HaqHisab)</i></td></tr>
<tr><td><b>Home Services</b><br><small>8 trades</small></td><td>KaamKaaj</td><td>Home services (plumber, electrician, AC); Cleaning / pest control; Laundry / dry cleaning; Carpenter / furniture repair; Painter / house renovation; Movers &amp; packers; Water tank &amp; sewer cleaning; CCTV &amp; security systems installer</td></tr>
<tr><td><b>Entertainment</b><br><small>4 trades</small></td><td>SajDhaj</td><td>Gaming zone / play area; Cinema / events tickets; Sports ground / futsal &amp; cricket; Snooker &amp; games club</td></tr>
<tr><td><b>Public Service</b><br><small>1 trades</small></td><td>KhidmatKhalq</td><td>Public office / helpline</td></tr>
<tr><td><b>Non-profit</b><br><small>2 trades</small></td><td>KhidmatKhalq</td><td>Charity / NGO; Mosque / madrasa</td></tr>
<tr><td><b>Industry and Trade (B2B)</b><br><small>5 trades</small></td><td>KaarKhana</td><td>Factory / manufacturer; Exporter; Importer / trading house; Textile / garment unit; Packaging &amp; printing supplier</td></tr>
<tr><td><b>Agriculture and Livestock</b><br><small>5 trades</small></td><td>KhetKhalyan</td><td>Agriculture / farm supplies; Seed &amp; fertiliser dealer; Tractor &amp; machinery dealer; Livestock / dairy farm; Poultry farm</td></tr>
<tr><td><b>Wholesale Markets</b><br><small>6 trades</small></td><td>ThokMandi</td><td>Grain market / arhti; Fruit &amp; vegetable mandi / commission agent; Cloth wholesaler; Electronics &amp; mobile wholesaler; Cosmetics &amp; general items wholesaler; Hardware &amp; sanitary wholesaler</td></tr>
<tr><td><b>Media and Creators</b><br><small>4 trades</small></td><td>SalahMashwara</td><td>Content creator / influencer; Podcast &amp; video studio; Music &amp; recording studio; Local newspaper / magazine</td></tr>
<tr><td><b>Religious Services</b><br><small>4 trades</small></td><td>KhidmatKhalq</td><td>Ziyarat / religious tours <i>(SairSapata)</i>; Qurbani service (ijtimai qurbani) <i>(SaudaSulf)</i>; Nikah khawan / marriage registrar; Islamic books &amp; prayer items <i>(SaudaSulf)</i></td></tr>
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
`
});
