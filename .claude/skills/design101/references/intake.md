# Intake

Before designing anything, pin down **exactly** what is being built. "A cinema app" could be ticket booking, snack pre-ordering, a streaming watchlist, a film club or a cinema chain's marketing site. Each of those is a different product with a different first screen.

## Rules

1. **Never ask open, vague questions** ("What do you want?", "Any preferences?"). Every question offers **concrete options**: 3–4 specific choices, each with a one-line description. The free-text "Other" is always there automatically.
2. **Put the recommended option first** and mark it "(Recommended)". Base the recommendation on what the user already said.
3. **Skip what is already known.** If the request says "an iOS ticket-booking app for an indie cinema", don't ask the platform or the sub-type. Ask only what's missing.
4. **At most 3 rounds, at most 4 questions per round.** Simple requests may need one round.
5. **The last question is always the personal one:** "Anything else that would make this feel like yours?" with options (see Round 3). It catches the detail that makes the design personal.
6. **Use the `AskUserQuestion` tool when it exists** (Claude Code). Otherwise, ask in chat as a numbered list with lettered options (A/B/C/D) and say "reply like `1B 2A 3C`, or type anything."
7. **If the user says "just build it" or "you decide",** stop asking. Pick the recommended option for each open question; where none is marked, choose what best fits the product signal: the domain table's first entry for sub-type and core action, and the audience that best fits that sub-type (an arthouse fits film buffs, a multiplex fits families). Brand: invent a short, ownable name tied to the product's place or story (a building, a street, a material), never -ify/-ly/-io filler. State the picks in one short line, and build.
8. After intake, write a **brief** (below) and show it in 4–8 lines before building. Don't wait for approval unless something is ambiguous.

## Round 1: What exactly?

Ask what's missing from these four:

**Q1. Sub-type: "What kind of [domain] product is this?"** Options come from the domain table below.

**Q2. Surface: "What are we making?"**
- Website: a landing page or small site that sells or explains the product
- Website with a working flow (Recommended when the core action is a transaction): a site where people also do the core action (book, buy, order, sign up) right on the page
- Web app: the actual product UI (dashboard, tool, flows)
- Mobile app (iOS-first): screens for the app itself

(If they need a site AND app screens, take both in sequence: site first.) **Building a website with a flow as one file:** the flow lives inline as its own section or a bottom sheet/drawer on the same page. Checkout is a step inside that section, not a separate page.

**Q3. Core action: "What's the one thing a user must be able to do?"** Domain-specific options (table).

**Q4. Audience: "Who is it for?"** Domain-specific options (table), for example "Students on a budget", "Families planning a weekend", "Film buffs", "Cinema staff".

## Round 2: How should it feel?

**Q1. Direction: "Which look fits?"** Offer the **3 best-matching directions** from `directions.md` (use its "Choosing a direction" table), plus a 4th wildcard that is plausible but different. Describe each one concretely in one line and, when the tool supports previews, attach a small ASCII sketch. Examples:
- *Ember Signal*: near-black, one warm ember glow, huge tight headline, grainy dusk photography
- *Night Blue*: navy to electric blue sky, serif headline, one warm yellow button
- *Quiet Utility*: calm off-white, black pill buttons, huge numbers, iOS-grade lists
- *Painted Horizon*: one big painted scene, quiet serif headline, film grain

**Q2. Light or dark?**
- Light (Recommended if Quiet/Landscape/Tactile/Terminal-cream)
- Dark (Recommended if Ember/Night)
- Light site, dark app
- Both themes

**Q3. Accent: "Pick the accent color."** Offer 3 options from the chosen direction's palette, named and with hex ("Ember orange #F15606", "Signal yellow #F8C24E", "Cobalt #1E5BD8", "No accent, all ink"). Never offer purple, violet, indigo, pink or magenta. If the user asks for one, explain the rule once and offer the nearest allowed alternative (deep blue, cobalt, ember, oxblood).

**Q4. Scope (multi-select): "Which pages or screens should I make?"** Domain-specific, for example for cinema booking: "Home / now showing", "Film detail + showtimes", "Seat picker", "Checkout + ticket". Recommend 3–5.

## Round 3: Make it yours

**Q1. Brand: "Do you have a name and logo?"**
- Suggest 3 names for me (Recommended if they gave none)
- I'll give the name (and logo/assets)
- Name only, design a simple wordmark
- Keep it unnamed for now

**Q2. Content: "What content should I use?"**
- Realistic content written for this product (Recommended): real-feeling names, prices, times, places
- I'll paste my real copy and data
- Mix: my headline, you write the rest

**Q3. Signature: "Pick one signature moment."** Offer 3 domain-specific ideas from the table (the "one memorable thing"). For cinema booking: "Seat map that lights up like a theater going dark", "Ticket that tears off when you pay", "Showtimes as a film-strip timeline".

**Q4. Personal: "Anything else that would make this feel like yours?"**
- No, build it
- Yes: a reference site or app I love (type it)
- Yes: something about my audience, city or story (type it)
- Yes: a must-have or a never-do (type it)

## Domain table

Each row gives sub-types (Q1), core actions (Q3), audiences (Q4), signature ideas (R3 Q3) and default directions.

| Domain | Sub-types | Core actions | Audiences | Signature ideas | Directions |
|---|---|---|---|---|---|
| **Cinema / movies** | Ticket + seat booking · Snack & food pre-order to seat · Streaming / watchlist tracker · Film club & reviews · Cinema chain marketing site · Indie arthouse programme | Book seats for a showtime · Order snacks to seat · Track what to watch · Rate and discuss | Students · Families · Film buffs · Date-night couples | Seat map that dims like a theater · Tear-off ticket on payment · Showtime film-strip timeline · Poster wall that parallaxes like a lobby | 4 Ember, 5 Night, 1 Quiet (app) |
| **Food / restaurant** | Restaurant website + menu · Delivery app · Table reservations · Meal-prep subscription · Recipe app · Cloud kitchen ordering | Order food · Book a table · Browse menu · Plan meals | Locals · Office lunchers · Families · Health-focused | Menu as a printed-paper card · Live kitchen ticket rail · Plate that fills as you add items | 2 Painted, 9 Playful, 8 Tactile |
| **Fintech / banking** | Neobank app · Send/transfer flow · Investing / portfolio · Budgeting tracker · Invoicing / billing · Crypto wallet · Fintech infra (B2B) site | Send money · Track spending · Invest · Get paid | Freelancers · Young professionals · SMBs · Developers | Coin that lands on success · Tick-meter allocations · Torn-paper "money" headline · Rule-chain builder | 1 Quiet, 8 Tactile, 4 Ember (infra) |
| **Travel** | Trip planner (AI) · Hotel / stay booking · Flight search · Travel journal · Tour operator site · Visa / docs helper | Plan a trip · Book a stay · Save places | Solo travellers · Couples · Families · Digital nomads | Inline photo pills in the headline · Dashed flight path to itinerary · Live "right now" city clock footer | 2 Painted, 3 Landscape |
| **Fitness / health** | Activity tracker · Workout plans · Gym / class booking · Nutrition / calories · Sleep & recovery · Clinic / telehealth site | Log a workout · Book a class · Track progress | Beginners · Runners · Lifters · Patients | Map with an inline-icon summary sentence · Capsule progress bars · Big stats over a photo | 1 Quiet, 4 Ember (dark), 5 Night (sleep) |
| **Productivity / focus** | Screen-time blocker · Task manager · Notes / docs · Calendar / scheduling · Habit tracker · Pomodoro | Start a focus session · Capture a task · Schedule | Students · Makers · Teams · ADHD-friendly | Tick-ring timer · Breathing intercept screen · Blurred quick-action menu | 1 Quiet, 10 Operator |
| **AI / agents (B2B)** | Agent platform site · Workflow automation · AI meeting notes · Support agent · Coding agent · Internal AI console | Describe a task to the agent · Connect apps · Review runs | Ops leads · Founders · Engineers · Support teams | Real agent composer as the hero · Product sinking into a landscape · Agent tree with achievement chips | 3 Landscape, 4 Ember, 6 Terminal |
| **SaaS analytics / CRM** | CRM · Analytics dashboard · SEO tool · Sales outreach · HR platform · Project management | See the key metric · Manage pipeline · Report | Sales teams · Marketers · Managers | Hatched bars with one lit bar · Classical duotone imagery · Dot-row "promises to pay" | 3 Landscape, 7 Classical, 10 Operator |
| **Dev tools** | API / SDK site · Hosting / infra · Observability · Docs site · CLI tool · Open-source library | Install / integrate · Read docs · Deploy | Backend devs · Frontend devs · Platform teams | Code block + event log · ASCII landscape hero · `// 001` step cards | 6 Terminal, 4 Ember |
| **E-commerce / retail** | Single-product store · Fashion shop · Marketplace · Subscription box · Furniture / home · Beauty | Buy · Browse collection · Subscribe | Gift buyers · Enthusiasts · Bargain hunters | Product as a 3D object on a desk · Swatch picker as huge type · Unboxing scroll | 8 Tactile, 2 Painted |
| **Real estate / home** | Listings site · Rental app · Agent portfolio · Property management · Interior design studio | Find a place · Book a viewing · Pay rent | Renters · Buyers · Landlords | Window-light shadows over listings · Floor-plan line art · Neighbourhood painted map | 2 Painted, 8 Tactile |
| **Education** | Course platform · Language learning · Tutoring marketplace · School / university site · Kids learning | Start a lesson · Book a tutor · Track progress | Kids · Students · Adult learners | Wrapping language chips over a sky · Streak as a tick ring · Mascot that reacts | 9 Playful, 2 Painted, 1 Quiet |
| **Events / nightlife** | Event ticketing · Festival site · Club / venue · Conference site · RSVP app | Buy a ticket · RSVP · See the lineup | Fans · Professionals · Friends groups | Lineup as giant condensed display type · Ticket stub tear · Ember glow stage | 4 Ember, 9 Playful |
| **Music / audio** | Streaming app · Artist site · Podcast app · Music-making tool · Label site | Play · Follow artist · Release | Listeners · Artists · Producers | Waveform as hero art · Charge-bar equalizer · Vinyl object | 4 Ember, 5 Night |
| **Social / community** | Community app · Creator platform · Dating · Messaging · Forum | Post · Join · Match | Creators · Hobbyists · Locals | Persona cards with voices · Live status microcopy · Mascot system | 9 Playful, 1 Quiet |
| **Health / care** | Clinic booking · Mental health app · Pharmacy · Emergency / safety · Care coordination | Book an appointment · Check in · Get help | Patients · Caregivers · Residents | Hold-to-confirm alert · Breathing ring · Calm painted scene | 1 Quiet, 2 Painted |
| **Weather / outdoors** | Weather app · Hiking / trails · Surf / ski conditions · Outdoor gear | Check conditions · Plan a route | Commuters · Hikers · Surfers | Pixel rain you can get wet in · Dither sky dissolve · Live condition line | 5 Night, 2 Painted |
| **Logistics / mobility** | Driver / trucker app · Delivery tracking · Fleet dashboard · Ride booking · Parking | Track a delivery · Log a trip · Book a ride | Drivers · Dispatchers · Fleet managers | Before (pencil sketch) vs after (color) · Road scene footer · Live map card | 9 Playful, 10 Operator |
| **Energy / climate** | Battery / grid software · Solar installer site · Carbon tracker · EV charging | See capacity · Book an install · Track impact | Grid operators · Homeowners · Fleet owners | Charge-bar hero · Live fleet status | 4 Ember (green variant), 3 Landscape |
| **Portfolio / agency** | Designer portfolio · Studio / agency site · Freelancer one-pager · Photographer | See work · Get in touch | Clients · Recruiters | Giant wordmark footer · Case-study photo collage · Live "right now" meta | 6 Terminal, 2 Painted, 7 Classical |
| **Home / household / flatshare** | Bill & rent splitting · Chore rota · Shared shopping list · Household admin (contracts, meters) · Home services booking | Settle up · Add a bill · See who's paid | Flatmates · Couples · Families · Landlords | Month ring that closes as shares land · One-payment netting · Calm review sheet | 1 Quiet, 8 Tactile |
| **Legal / gov / insurance** | Insurance quote · Legal services · Gov service · Claims app | Get a quote · File a claim · Book advice | Individuals · SMBs | Calm key–value review sheet · Duotone engraving imagery | 7 Classical, 1 Quiet |

If a domain is missing, build the options the same way: 4–6 **concrete product types** that people actually confuse, plus core actions phrased as verbs. Under "you decide", use the closest row's defaults and adapt them to the product.

## Brief (write after intake)

```
Product:    Indie cinema ticket + seat booking, iOS app (4 screens)
For:        Students and film buffs in Manchester
Core action:Pick a showtime and seats in under 30 seconds
Direction:  4 Ember Signal (dark), accent Ember orange #F15606
Type:       Funnel Display (display) + Hanken Grotesk (UI)
Signature:  Seat map dims like house lights when you confirm
Content:    Realistic: real-feeling films, times, prices in GBP
Screens:    Now showing · Film + showtimes · Seat picker · Ticket
```
