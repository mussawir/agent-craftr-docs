Docs.page({
  id: "decisions-2026-12-10", group: "Understand it", icon: "📱", title: "Decisions 10 Dec 2026: mobile first",
  summary: "What the morning discussion settled: the owner runs the business from the phone, skills replace separate agents, key facts live in tables, and the CoAgent home adapts to one or many businesses.",
  body: `
<p>This page records what the team settled in the morning discussion on 10 December 2026. It says how the whole ecosystem will be built, and what changes next in CoAgent and SaudaSulf.</p>

<div class="callout"><b>In one sentence</b>The business owner runs everything from the phone. The web dashboard still gets built, but the mobile apps come first.</div>

<h2>What we decided</h2>
<table>
<tr><th>#</th><th>Decision</th><th>What it means for the build</th></tr>
<tr><td>1</td><td><b>Mobile first.</b> The tenant (the person running the business) manages almost everything from the phone, not a laptop or PC.</td><td>Every owner task needs a phone screen first: setup, knowledge, staff, payments, reports. The web dashboard follows and can do more, but never something the phone can't.</td></tr>
<tr><td>2</td><td><b>Three kinds of people:</b> the tenant (owner), the tenant's staff, and the customers.</td><td>The owner sees everything; staff see their own businesses and work, with the owner's permission for anything more (for example, teaching the agent); customers use WhatsApp or the trade app, never CoAgent.</td></tr>
<tr><td>3</td><td><b>Skills replace separate agents.</b> One agent per number, with skills switched on by the trade.</td><td>No new agent for each job. A trade gets its skills from its workflow list (orders, bookings, quotes, complaints…), and a paid app adds the full version of a skill.</td></tr>
<tr><td>4</td><td><b>Key facts go in tables, not embeddings.</b> Prices, schedules, timetables, appointments, complaints and other exact facts are stored as database rows.</td><td>The agent reads exact answers from tables ("Rs 450", "open till 9", "your appointment is at 4:30"). Embeddings are only for free text in the knowledge base (KB), where a near answer is good enough.</td></tr>
<tr><td>5</td><td><b>Intelligence fills the gaps.</b> When the agent can't answer well, it is caught and fixed.</td><td>Questions it couldn't answer go to the owner to teach; it hands over to a person when it should, and steps in when no one answers.</td></tr>
<tr><td>6</td><td><b>CoAgent stays simple.</b> It shows one WhatsApp Business number, or several numbers on the same business.</td><td>Numbers are shown as a list under the business. Each number's agent and KB are set up from the phone.</td></tr>
<tr><td>7</td><td><b>Adding knowledge (KB) from the phone.</b></td><td>Type, speak, photo of a price list or menu, or forward a WhatsApp message. Exact facts found in it are saved to the tables in decision 4.</td></tr>
<tr><td>8</td><td><b>The home screen adapts:</b> one business or many.</td><td>See below.</td></tr>
<tr><td>9</td><td><b>Devices:</b> the phone connects to thermal receipt printers for shops, and to other devices used in daily work.</td><td>Bluetooth printing first (already started for SaudaSulf). Other devices (barcode scanners, cash drawers, scales) to be listed per trade.</td></tr>
</table>

<h2>The CoAgent home screen</h2>
<table>
<tr><th>The owner has</th><th>Home shows</th></tr>
<tr><td><b>One business</b></td><td>Straight to what matters today: important messages, then the trade's main work (orders, appointments, bookings, jobs, files… by the trade, one of 157), then money and anything waiting.</td></tr>
<tr><td><b>Several numbers, one business</b></td><td>The same home, with a number filter at the top (All numbers · 0300… · 0321…).</td></tr>
<tr><td><b>Several businesses or trades</b></td><td>One card per business with today's numbers and what's waiting. Tapping a card opens that business's own home. A business switcher stays at the top.</td></tr>
</table>
<pre>
One business                    Several businesses
┌──────────────────────────┐    ┌──────────────────────────┐
│ Raza Store         Today │    │ Raza Group         Today │
│ 3 messages need you      │    │ ┌ Raza Store ──────────┐ │
│ 12 orders · 4 to deliver │    │ │ 12 orders · 3 waiting│ │
│ Rs 18,400 in · 2 proofs  │    │ └──────────────────────┘ │
│ Waiting: 2 payments      │    │ ┌ Raza Clinic ─────────┐ │
└──────────────────────────┘    │ │ 9 appointments · 1 ! │ │
                                │ └──────────────────────┘ │
                                └──────────────────────────┘
</pre>
<p>How each of the 14 business apps feeds these cards is on <a href="#/page/coagent-hub">CoAgent as the hub</a>.</p>

<h2>Confirmed later the same day (from the mockups)</h2>
<p>Mockups: <code>mockups/coagent/home-by-trade.html</code> and <code>mockups/coagent/knowledge-leads-orders.html</code>.</p>
<table>
<tr><th>#</th><th>Decision</th></tr>
<tr><td>10</td><td><b>Two trades on one number share one combined Orders list</b>, each order tagged by trade (from the catalogue or menu its items come from), with trade chips to filter. Each trade keeps its own stages.</td></tr>
<tr><td>11</td><td><b>Home for several businesses:</b> "Needs you" across all businesses on top, then one card per business; tap to open its own home; the name at the top switches.</td></tr>
<tr><td>12</td><td><b>Every new number is a lead</b>, with its source. The agent asks the trade's intake questions. The first order or booking makes it a customer. <b>No reply for one day moves it to Follow up.</b></td></tr>
<tr><td>13</td><td><b>An order is accepted only by a person, and only after the customer confirms the items and the address.</b> A new customer sends a location pin; a repeat customer confirms the saved address. <b>Pickup and dine-in skip the address.</b> The confirmation goes out on WhatsApp with the delivery time.</td></tr>
<tr><td>14</td><td><b>Knowledge from a photo or voice:</b> exact facts are saved to tables only after the owner checks them; unclear lines are never saved. Staff changes wait for the owner's OK.</td></tr>
<tr><td>15</td><td><b>No khata or credit in CoAgent</b> (11 Dec). Khata, udhaar and credit live in SaudaSulf and the other trade apps. CoAgent only links to them.</td></tr>
</table>

<h2>Data entry screens: by kind of data, not by trade (11 Dec)</h2>
<p>Inventory, doctors' availability, a restaurant menu and the rest are part of the <b>knowledge</b> the agent uses. They are stored as <b>database rows</b>, not embeddings, so replies are exact. Each kind of data gets one <b>list</b> and one <b>add / edit</b> screen, and every trade reuses them in its own words. The trade's workflows decide which of these a business sees.</p>
<table>
<tr><th>#</th><th>Kind of data</th><th>Trades call it</th><th>Main fields</th></tr>
<tr><td>1</td><td><b>Things for sale</b></td><td>Inventory, products, menu, medicines, stock</td><td>Name, category, price, stock or "available now", options and add-ons (size, spice), photos</td></tr>
<tr><td>2</td><td><b>Services and fees</b></td><td>Services, fee list, rate list, consultation fee</td><td>Name, price, per (visit, month, hour), duration</td></tr>
<tr><td>3</td><td><b>People and their availability</b></td><td>Doctors, stylists, teachers, technicians, lawyers</td><td>Name, role, weekly hours, slot length, days off</td></tr>
<tr><td>4</td><td><b>Opening hours and closures</b></td><td>Timings, holidays</td><td>Hours per day, breaks, one-off closures</td></tr>
<tr><td>5</td><td><b>Delivery areas</b></td><td>Areas, zones</td><td>Area, other spellings, fee, free above, minimum order, time</td></tr>
<tr><td>6</td><td><b>Timetable</b></td><td>Classes, departures, batches, jamaat times</td><td>Title, weekday or date, time, place, person, seats</td></tr>
<tr><td>7</td><td><b>Rooms and rentals</b></td><td>Rooms, halls, vehicles, equipment</td><td>Name, rate per night or day, capacity, booked dates</td></tr>
<tr><td>8</td><td><b>Questions the agent asks</b></td><td>Booking form, quote form, complaint form</td><td>The questions, in order, and which are required</td></tr>
<tr><td>9</td><td><b>Knowledge (KB)</b></td><td>About us, policies, answers, photos, voice notes, videos</td><td>Text, plus an optional image, audio, video or file</td></tr>
</table>
<p><b>Count:</b> 9 kinds of data × (list + add/edit) = <b>18 screens</b>, plus the <b>Teach the agent</b> hub and the <b>Check before saving</b> screen for photo or voice imports = <b>20 screens</b> for all 157 trades. Examples: a karyana store sees 1, 4, 5 and 9; a clinic sees 2, 3, 4, 8 and 9; a restaurant sees 1 (as Menu), 4, 5 and 9; a school sees 2 (as Fees), 3, 6 and 9; a hotel sees 7, 2, 4 and 9.</p>

<h2>The knowledge base (KB) with images, audio and video (11 Dec)</h2>
<table>
<tr><th>Rule</th><th>What it means</th></tr>
<tr><td><b>Every KB entry is text, with an optional file</b></td><td>The file (image, audio, video, PDF) is stored as it is and is never replaced. The <b>text</b> attached to it is what goes into the embeddings. The text is how the agent finds the file.</td></tr>
<tr><td><b>The text can come from four places</b></td><td>1. The owner types it. 2. The owner speaks it (the voice note becomes text). 3. Optionally, the audio, or the sound of a video, is turned into text. 4. Optionally, the AI describes the image, or frames of the video, and adds to the text. The owner can switch 3 and 4 on or off per entry and edit the result.</td></tr>
<tr><td><b>Sending the file back</b></td><td>A customer asks; the question matches the entry's text; if the entry is marked <b>Send to customers</b>, the agent replies and sends the image, audio, video or file on WhatsApp or in the app. Unmarked files are used only to answer.</td></tr>
<tr><td><b>Exact facts stay out of the KB</b></td><td>If the text has prices, times or fees, CoAgent offers to move them to the tables above, so the agent never quotes a price from embeddings.</td></tr>
<tr><td><b>KB list</b></td><td>Filter by Notes, Photos, Audio, Video, Files. Each entry shows its text, "AI text" if the AI wrote part of it, "Send to customers", and how many times it was used.</td></tr>
</table>
<p>Today the backend has a start: product and service media with a short caption (200 characters), and KB files with a "send to customers" switch. Still to build: longer text on every media entry, that text going into the embeddings, optional AI transcripts and descriptions, and the agent sending the matched file.</p>

<h2>What happens next</h2>
<table>
<tr><th>Step</th><th>Work</th></tr>
<tr><td>1</td><td>Change the CoAgent screens to match: the adaptive home, numbers under a business, KB from the phone, and staff permissions. Mockups first (see the CoAgent mockups for owner and staff), then the app.</td></tr>
<tr><td>2</td><td>Define the fact tables (prices, schedules, timetables, appointments, complaints) and how the agent reads them.</td></tr>
<tr><td>3</td><td>Plan how SaudaSulf is developed on top of this: the shop's phone-only day, from orders to printing receipts.</td></tr>
<tr><td>4</td><td>List the devices per trade beyond the receipt printer.</td></tr>
</table>
`
});
