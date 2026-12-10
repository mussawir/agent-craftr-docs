Docs.page({
  id: "mobile-work-plan", group: "Understand it", icon: "🗂️", title: "CoAgent mobile: what we decided and who builds what",
  summary: "The work from the 10–11 December discussions, split into parts the team can take: home, data entry, exact facts, knowledge with media, leads and CRM, marketing, orders, the agent's rules and devices.",
  body: `
<p>This page turns the decisions of 10 and 11 December into work for the team. Each part says what to build, the rules it must keep, where the mockups and designs are, and what already exists. Owners are left blank to assign.</p>

<div class="callout"><b>The rule behind everything</b>Mobile first. The business owner runs almost everything from the phone. The web dashboard is still built, but never has something the phone can't do. Background: <a href="#/page/decisions-2026-12-10">Decisions 10 Dec 2026</a>.</div>

<h2>The parts of the work</h2>
<table>
<tr><th>#</th><th>Part</th><th>Team</th><th>Status</th><th>Owner</th></tr>
<tr><td>1</td><td>Home screen by trade (one business, many numbers, many businesses)</td><td>Mobile + Backend</td><td>Mockup done</td><td></td></tr>
<tr><td>2</td><td>Data entry screens (20 screens for all trades)</td><td>Mobile + Backend</td><td>Planned</td><td></td></tr>
<tr><td>3</td><td>Exact facts in tables: hours, closures, delivery areas, timetable, imports from photo or voice</td><td>Backend</td><td>Design and plan approved; not started</td><td></td></tr>
<tr><td>4</td><td>Knowledge base (KB) with images, audio and video</td><td>Backend + Mobile</td><td>Rules agreed; needs a design</td><td></td></tr>
<tr><td>5</td><td>New contacts as leads, and the CRM on the phone</td><td>Mobile + Backend</td><td>Mockup done; CRM exists on the web</td><td></td></tr>
<tr><td>6</td><td>Marketing from the phone</td><td>Mobile + Backend</td><td>Mockup done; broadcasts and templates exist on the web</td><td></td></tr>
<tr><td>7</td><td>Accepting orders after the address is confirmed</td><td>Backend + Mobile</td><td>Mockup done</td><td></td></tr>
<tr><td>8</td><td>The agent's answer rules (what it says when it doesn't know)</td><td>Backend</td><td>Agreed; part of part 3</td><td></td></tr>
<tr><td>9</td><td>Devices: thermal printer first, then others per trade</td><td>Mobile</td><td>Bluetooth printing started for SaudaSulf</td><td></td></tr>
</table>
<p>Mockups: <code>mockups/coagent/home-by-trade.html</code> (home, several businesses, leads, CRM, marketing) and <code>mockups/coagent/knowledge-leads-orders.html</code> (teach the agent, leads, address before accept).</p>

<h2>1. Home screen by trade</h2>
<ul>
<li>Every home has four parts: <b>Needs you</b> (only a person can do it; longest waiting first), the <b>main work card</b>, <b>Messages</b>, <b>Money</b>.</li>
<li>The trade's workflows pick one of 9 cards: Orders, Appointments, Bookings with dates, Jobs, Enquiries, Quotes, Files / cases, Complaints, Requests. At most 3 cards; the rest under More.</li>
<li>Two trades on one number: one combined list, each item tagged by trade, with trade chips. Several numbers: number chips. Several businesses: "Needs you" across all, then one card per business, and a switcher at the top.</li>
<li>Exists today: one main trade plus extra trades per business (<code>extra_business_type_ids</code>); features are the union of the trades' presets.</li>
</ul>

<h2>2. Data entry screens: by kind of data, not by trade</h2>
<p>Nine kinds of data, each with a list and an add/edit screen (18), plus <b>Teach the agent</b> and <b>Check before saving</b> = <b>20 screens</b>. The trade decides which kinds a business sees and what they are called.</p>
<table>
<tr><th>Kind</th><th>Called</th><th>Stored as</th></tr>
<tr><td>Things for sale</td><td>Inventory, products, menu, medicines</td><td>Rows (SaudaSulf products, catalogue)</td></tr>
<tr><td>Services and fees</td><td>Fee list, rate list</td><td>Rows (<code>item_prices</code>)</td></tr>
<tr><td>People and availability</td><td>Doctors, stylists, teachers</td><td>Rows (booking staff with hours)</td></tr>
<tr><td>Hours and closures</td><td>Timings, holidays</td><td>Rows (new, part 3)</td></tr>
<tr><td>Delivery areas</td><td>Areas, zones</td><td>Rows (new, part 3)</td></tr>
<tr><td>Timetable</td><td>Classes, departures, jamaat times</td><td>Rows (new, part 3)</td></tr>
<tr><td>Rooms and rentals</td><td>Rooms, halls, vehicles</td><td>Rows (rentals)</td></tr>
<tr><td>Questions the agent asks</td><td>Booking, quote, complaint forms</td><td>Rows (request questions)</td></tr>
<tr><td>Knowledge (KB)</td><td>About us, policies, photos, voice, video</td><td>Text in embeddings + the file kept as is (part 4)</td></tr>
</table>

<h2>3. Exact facts in tables</h2>
<ul>
<li>Prices, hours, closures, delivery areas, timetables and fees are database rows, never embeddings, so the agent's answers are exact.</li>
<li>Fill them from the phone: photo, voice, typed text or a forwarded message → draft rows → the owner checks → saved. Unclear lines can't be saved. The photo, audio or video is kept.</li>
<li>Only the owner and admins can import for now (no staff "teach" permission yet).</li>
<li>Design: <code>agentcraftr-backend/docs/superpowers/specs/2026-12-10-fact-tables-design.md</code>. Plan (6 tasks): <code>agentcraftr-backend/docs/superpowers/plans/2026-12-11-fact-tables.md</code>. Building was paused on 11 Dec; a partial start of Task 1 is kept in a git stash in the backend repo, not committed.</li>
</ul>

<h2>4. Knowledge base with images, audio and video</h2>
<ul>
<li>Every KB entry is text, with an optional file. The file is stored as it is; the <b>text</b> goes into the embeddings and is how the agent finds the file.</li>
<li>The text comes from the owner (typed or spoken), and optionally from a transcript of the audio or video and an AI description of the image or video frames. The owner can switch these on or off and edit them.</li>
<li>If an entry is marked <b>Send to customers</b>, the agent sends the matched image, audio, video or file with its reply.</li>
<li>Prices, times and fees found in KB text are offered to move into the tables (part 3).</li>
<li>Exists today: media on products and services with a 200-character caption; KB files with a "send to customers" switch. Needs its own design before building.</li>
</ul>

<h2>5. New contacts as leads, and the CRM on the phone</h2>
<table>
<tr><th>Rule</th><th>What it means</th></tr>
<tr><td>Every new number is a lead</td><td>A number the business has never seen becomes a lead at once, with its source: WhatsApp, shop QR, broadcast reply, Facebook or Instagram lead ad.</td></tr>
<tr><td>The agent fills the lead</td><td>It greets, asks the name and the trade's intake questions, and writes what it learned on the lead card.</td></tr>
<tr><td>Stages are worked out, never typed</td><td>Lead → Customer (first purchase) → Repeat (2+) → Inactive (no purchase in 60 days). The first order or booking turns a lead into a customer.</td></tr>
<tr><td>Follow up</td><td>A lead with no reply for one day moves to Follow up. A lead can be assigned to a staff member with a follow-up time; the person gets a push when it's due.</td></tr>
<tr><td>Agreed to offers, or not</td><td>Each contact shows whether they agreed to offers (opted in), weren't asked yet, or said STOP. STOP always wins. See <a href="#/page/consent">Offers and consent</a>.</td></tr>
<tr><td>Staff see their own</td><td>Staff see leads of their businesses; with the owner's choice, only the ones assigned to them.</td></tr>
</table>
<p><b>What the owner can do in the CRM from the phone:</b></p>
<ul>
<li>See one list of customers and leads, filtered by stage, follow-up due, agreed to offers, area, tag, owner.</li>
<li>Open one person: stage, money paid, orders, tags, notes, follow-ups, deals, and one timeline across all apps.</li>
<li>Chat, call, add a note, add a tag, set a follow-up, assign to staff, start a deal and move it along (New, Talking, Visit, Proposal, Won, Lost).</li>
<li>Get pushed when a follow-up is due or a lead has waited too long.</li>
<li><b>No khata or credit in CoAgent</b> (decided 11 Dec). Khata, udhaar and credit live in SaudaSulf and the other trade apps; the customer page only shows an "Open in SaudaSulf" link when the business uses it.</li>
</ul>
<p>Exists today: the full CRM on the web (list, profile, stages, notes, follow-ups, own fields, deals, khata, AI notes, lead ads). CoAgent has the customer list, one customer and follow-ups. Its khata screens move out to SaudaSulf and the trade apps. <b>To build on the phone:</b> lead filters and sources, agreed-to-offers status, tags, deals, assign, the cross-app timeline.</p>

<h2>6. Marketing from the phone</h2>
<p>WhatsApp's rules shape everything: free replies are allowed for <b>24 hours</b> after the customer's last message. After that, only <b>message templates approved by Meta</b> can be sent, and Meta charges for marketing templates. Offers go only to people who agreed.</p>
<table>
<tr><th>Option</th><th>What it does</th><th>Exists today</th></tr>
<tr><td><b>Send an offer</b> (broadcast)</td><td>Pick a group (stage, tag, area, leads who didn't order, inactive 60 days), pick an approved template, see who is left out and the rough cost, send now or schedule</td><td>Web</td></tr>
<tr><td><b>Message templates</b></td><td>Write a template on the phone, submit it to Meta, see Approved / Pending / Rejected</td><td>Web (synced from Meta)</td></tr>
<tr><td><b>Automatic messages</b></td><td>Welcome a new lead; remind leads who didn't order; bring back customers inactive for 60 days</td><td>Web (automations)</td></tr>
<tr><td><b>Replies within 24 hours</b></td><td>Free text to anyone who messaged in the last 24 hours, no template needed</td><td>Yes (chats)</td></tr>
<tr><td><b>Shop QR and link</b></td><td>A QR for the counter and a WhatsApp link to share; scans arrive as leads with source "Shop QR"</td><td>Web</td></tr>
<tr><td><b>Status and social posts</b></td><td>Ready-made images of an offer for the owner to post on WhatsApp Status or social media</td><td>Admin social tools only; for tenants to build</td></tr>
<tr><td><b>Facebook and Instagram lead ads</b></td><td>Leads from ads arrive in Customers with their source</td><td>Web</td></tr>
<tr><td><b>Results</b></td><td>For each offer: sent, delivered, read, replied, orders that followed</td><td>Partly (delivery and read status)</td></tr>
</table>
<p><b>To build on the phone:</b> all of the above as screens in More › Marketing; asking new leads once "want our offers?" (if the owner switches it on); the left-out count before sending.</p>

<h2>7. Accepting orders</h2>
<ul>
<li>The AI collects an order but never accepts it. A person accepts it, only after the customer confirms the items <b>and</b> the address.</li>
<li>New customer: sends a location pin. Repeat customer: confirms "same as last time?". Pickup and dine-in skip the address.</li>
<li>Address in a listed delivery area: deliver. A new address outside the areas: the customer waits, the chat goes to the owner or staff, who reply yes or no.</li>
<li>On accept, the customer gets the confirmation on WhatsApp with the total and delivery time.</li>
</ul>

<h2>8. The agent's answer rules</h2>
<table>
<tr><th>Situation</th><th>The agent</th></tr>
<tr><td>Product not in the price list or catalogue</td><td>Says "we don't have it"</td></tr>
<tr><td>Listed area or a confirmed address in one</td><td>Says yes, we deliver</td></tr>
<tr><td>New address outside the areas</td><td>"The shop will confirm", and hands the chat to a person</td></tr>
<tr><td>Doesn't know, or isn't sure (a strike, a road closure, a special request)</td><td>Doesn't guess: "a person will reply shortly", and hands the chat to the owner or staff</td></tr>
</table>
<p>Orders come first, then prices, then appointments. Never lose a customer over a missing fact. Questions the agent couldn't answer go to the owner's <b>"The agent couldn't answer"</b> list, so the owner can teach it.</p>

<h2>9. Devices</h2>
<ul>
<li>Bluetooth thermal receipt printer first (started for SaudaSulf).</li>
<li>Then list per trade: barcode scanner, cash drawer, weighing scale, label printer.</li>
</ul>

<h2>Order to build in</h2>
<ol>
<li>Part 3 (exact facts) and part 8 (answer rules): everything else reads from them.</li>
<li>Parts 1 and 7 (home and orders): the owner's daily screen.</li>
<li>Part 2 (data entry screens), starting with things for sale, services and fees, people and availability.</li>
<li>Parts 5 and 6 (leads, CRM, marketing on the phone).</li>
<li>Part 4 (KB with media), after its design.</li>
<li>Part 9 (devices beyond the printer).</li>
</ol>
`
});
