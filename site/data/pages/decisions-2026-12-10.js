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
</table>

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
