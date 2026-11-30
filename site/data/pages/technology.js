Docs.page({
  id: "technology", group: "Understand it", icon: "🚀", title: "How we build: modern AI and the road to launch",
  summary: "The technology we use, how our AI agents are put together, how they compare with current AI practice, and the steps that finish the project.",
  body: `
<p>This page is for everyone on the team. It explains <b>what we build with</b>, <b>how our AI agents work</b>, <b>where we stand against today's AI practice</b>, and <b>the steps that finish AgentCraftr</b>. Details live in <a href="#/page/ai-architecture">AI architecture: where we stand</a> and <a href="#/page/ecosystem">The ecosystem</a>.</p>

<div class="callout"><b>Our rule in one line</b>The AI proposes; our code decides and acts. The model never writes to the database, never moves money and never messages a customer on its own.</div>

<h2>1. What we build with</h2>
<table>
<tr><th>Part</th><th>Technology</th><th>Why</th></tr>
<tr><td>Backend</td><td>Python, FastAPI, one PostgreSQL database (<code>agentcraftr_db</code>)</td><td>One source of truth for every app and every business</td></tr>
<tr><td>App data</td><td>One schema per app: <code>public</code> (shared), <code>saudasulf</code>, ten trade-app schemas, <code>docs</code></td><td>Each app grows on its own without touching the others</td></tr>
<tr><td>Phone apps</td><td>Flutter (Android and iPhone): CoAgent, SaudaSulf, then the trade apps</td><td>One codebase per app for both stores</td></tr>
<tr><td>Web</td><td>React + Material UI: website, business dashboard, admin (with team Docs)</td><td>Fast to build, easy to keep consistent</td></tr>
<tr><td>Messaging</td><td>WhatsApp Cloud API (Meta)</td><td>Where every customer arrives</td></tr>
<tr><td>AI models</td><td>OpenAI today, through our <b>model router</b>: our account, the business's own key, or a self-hosted model</td><td>We are never locked to one AI company; cost is metered per business</td></tr>
<tr><td>How we develop</td><td>Claude Code as a development partner; Alembic migrations; tests before deploy; team Docs in the admin</td><td>Small team, high output, written decisions</td></tr>
</table>

<h2>2. How our AI agents are put together</h2>
<p>Today's AI practice uses four building blocks. Here is each one in our system.</p>
<table>
<tr><th>Building block</th><th>What it means</th><th>In AgentCraftr</th></tr>
<tr><td><b>System prompt</b></td><td>The agent's identity and rules, sent with every message</td><td>The business's persona and its trade's guardrails. Kept short, because we pay for it on every WhatsApp message</td></tr>
<tr><td><b>Skills</b></td><td>Step-by-step procedures, loaded only when a conversation needs them</td><td>Our trade workflows (orders, bookings, quotes, complaints, enquiries). Today partly: catalog, prices and booking details are added only when they apply</td></tr>
<tr><td><b>Tools</b></td><td>Narrow, safe actions the AI can call for live facts</td><td>"Ask your business" has 6 read-only tools, each limited to one business. The WhatsApp agent gets its own next</td></tr>
<tr><td><b>Subagents</b></td><td>A separate worker with its own memory, permissions or cheaper model</td><td>Not needed yet. Later for routing, summarising long chats, or heavy lookups</td></tr>
</table>
<p><b>MCP</b> (Model Context Protocol) is the standard way outside AI apps such as Claude or ChatGPT plug into a system. We don't need it inside our own code. We will offer an <b>AgentCraftr MCP server</b> so a business owner can ask their own AI about their business.</p>

<h2>3. Where we stand</h2>
<table>
<tr><th>Area</th><th>Status</th></tr>
<tr><td>Business rules in code, each business sealed off, roles, audit log, trade guardrails</td><td>✅ Strong</td></tr>
<tr><td>Model router with fallback and per-business cost metering</td><td>✅ Good</td></tr>
<tr><td>"Ask your business" tool agent (read-only, capped rounds, links from real records)</td><td>✅ Matches current best practice</td></tr>
<tr><td>Human handover with a recorded reason</td><td>✅ Our human-approval step</td></tr>
<tr><td>WhatsApp agent: safe, but cannot look anything up live ("where is my order?")</td><td>🟡 Next</td></tr>
<tr><td>Protection against duplicate records when a message arrives twice</td><td>🟡 Only in a few places</td></tr>
<tr><td>MCP server for outside AI apps</td><td>⏳ Later</td></tr>
</table>

<h2>4. The road to finish</h2>
<table>
<tr><th>Stage</th><th>Work</th><th>Result</th></tr>
<tr><td><b>A. Launch what is built</b></td><td>Deploy pending work; Firebase notifications; CoAgent and SaudaSulf in the stores</td><td>Real businesses on the live number</td></tr>
<tr><td><b>B. CoAgent for every trade</b></td><td>Main work tab by trade, the trade's own words, one card design, Enquiries, Complaints, Leads pipeline, job stages, announcements (T1 to T8 in <a href="#/page/coagent">CoAgent</a>)</td><td>Clinics, lawyers, schools and banks feel CoAgent is theirs</td></tr>
<tr><td><b>C. A smarter WhatsApp agent</b></td><td>Read-only tools (order status, free slots, booking / job / complaint status); one shared tool list for both agents; no duplicate records on retries</td><td>Customers get real answers, not "someone will reply"</td></tr>
<tr><td><b>D. Lean prompts as we grow</b></td><td>Each trade workflow becomes a skill: a one-line description always present, its steps loaded only when needed</td><td>Replies stay fast and cheap as the 12 apps add workflows</td></tr>
<tr><td><b>E. The trade apps</b></td><td>Build the 10 remaining apps on their schemas, one at a time, under the "one home per record" rule</td><td>The full ecosystem</td></tr>
<tr><td><b>F. Open to outside AI</b></td><td>AgentCraftr MCP server, read-only first</td><td>Owners ask Claude or ChatGPT about their own business</td></tr>
</table>

<h2>5. Rules every team member follows</h2>
<ul>
<li>Business rules live in code, never only in a prompt.</li>
<li>The AI proposes; a service checks the business, the role and the state, then acts.</li>
<li>Tools do one clear job (<code>order_status</code>), never raw database access.</li>
<li>Numbers and links people see come from real records, not from the AI's wording.</li>
<li>Messaging a customer, moving money or deleting always needs a person.</li>
<li>Every decision is written in Docs, with its date.</li>
</ul>

<div class="callout"><b>Coming in our own workflow</b>Shared Claude Code skills in each repo (<code>.claude/skills/</code>): deploy-backend, new-migration, add-a-trade-module, so every developer follows the same steps.</div>
`
});
