---
theme: ./theme
title: Slide patterns
layout: default
tag: Patterns
---

# One question is never <span class="dm-accent">one call</span>

<!--
Pattern 1: a diagram that builds up. Click state 01 shows only what the first sentence mentions (the message and the agent). Each row appears on its own click, when the speaker mentions it, and stays, because the rows add up to one picture. Use this the first time any diagram is shown. Inline SVG with the .dg classes from theme/styles/dm-components.css. Arrow marker ids must be unique per slide: arr-NN with the outline number.

[click] Reasoning: N LLM calls in the tool loop.

[click] Retrieval: three calls.

[click] Vision: one sub-agent per page.

[click] So 100 users are not 100 requests.
-->

<svg class="dg" viewBox="0 0 860 280">
  <defs>
    <marker id="arr-p1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <circle cx="50" cy="140" r="7" fill="#080635"/>
  <text x="50" y="166" text-anchor="middle" class="dg-note">1 user message</text>
  <path d="M60 140 H178" class="dg-line" marker-end="url(#arr-p1)"/>
  <g class="dg-solid">
    <rect x="182" y="114" width="130" height="52" rx="3"/>
    <text x="196" y="133" class="dg-cap">ORCHESTRATOR</text>
    <text x="196" y="153" style="font-size:15px;font-weight:700">Knowledge agent</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 60, 378 60" class="dg-line-soft"/>
    <text x="388" y="48" class="dg-cap">REASONING</text>
    <text x="470" y="48" class="dg-note">LLM · tool-call loop</text>
    <rect x="388" y="56" width="18" height="18" class="dg-block"/>
    <rect x="412" y="56" width="18" height="18" class="dg-block"/>
    <rect x="436" y="56" width="18" height="18" class="dg-block"/>
    <rect x="460" y="56" width="18" height="18" class="dg-block"/>
    <rect x="484" y="56" width="18" height="18" class="dg-block-soft"/>
    <text x="514" y="72" style="font-size:20px;font-weight:700;font-style:italic">× N</text>
  </g>
  <g v-click>
    <path d="M312 140 H378" class="dg-line-soft"/>
    <text x="388" y="128" class="dg-cap">RETRIEVAL</text>
    <text x="470" y="128" class="dg-note">search index · documents + metadata</text>
    <rect x="388" y="136" width="18" height="18" class="dg-block"/>
    <rect x="412" y="136" width="18" height="18" class="dg-block"/>
    <rect x="436" y="136" width="18" height="18" class="dg-block"/>
    <text x="466" y="152" style="font-size:20px;font-weight:700;font-style:italic">× 3</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 220, 378 220" class="dg-line-soft"/>
    <text x="388" y="208" class="dg-cap">VISION</text>
    <text x="470" y="208" class="dg-note">one throwaway sub-agent per page</text>
    <rect x="388" y="216" width="18" height="18" class="dg-block"/>
    <rect x="412" y="216" width="18" height="18" class="dg-block"/>
    <rect x="436" y="216" width="18" height="18" class="dg-block"/>
    <rect x="460" y="216" width="18" height="18" class="dg-block"/>
    <rect x="484" y="216" width="18" height="18" class="dg-block"/>
    <rect x="508" y="216" width="18" height="18" class="dg-block-soft"/>
    <rect x="532" y="216" width="18" height="18" class="dg-block-soft"/>
    <rect x="556" y="216" width="18" height="18" class="dg-block-soft"/>
    <text x="586" y="232" style="font-size:20px;font-weight:700;font-style:italic">× N</text>
  </g>
</svg>

<div v-click class="mt-2">
<DmBanner tone="authentic">100 users ≠ 100 requests</DmBanner>
</div>


---
layout: default
tag: Patterns
practice: true
---

# Every hop checks <span class="dm-accent">who's calling</span>

<!--
Pattern 2: a diagram the audience has already seen built returns as grey context, and only the new elements appear on top. Only use this when the same diagram was built earlier with pattern 1 (slide 20 reuses slide 10, slide 9 reuses slide 3). The geometry is the one of slide 10, copied as is: same boxes, same coordinates, same marker style. Everything that was built before sits inside one dg-dim group. The keys (dg-key) are drawn after that group, so they stay full strength; they appear one by one and stay (they add up). The caption under the diagram follows the clicks through $clicks (v-switch would add its own clicks), so only the current hop is explained. On outline slide 10, the first time this diagram is shown, build it group by group with pattern 1 and no keys.

[click] The user signs in with their company identity.

[click] The gateway checks the token.

[click] The agent calls retrieval with its own key plus the user's token.

[click] The policy engine decides what this user may see.
-->

<svg class="dg" viewBox="0 60 860 280">
  <defs>
    <marker id="arr-p2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-dim">
  <g>
    <g transform="translate(22 108)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="22" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
    <g class="dg-group"><rect x="44" y="70" width="380" height="96" rx="6"/></g>
    <text x="54" y="88" class="dg-cap">ENTRYPOINT</text>
    <g class="dg-node">
      <rect x="54" y="100" width="100" height="40" rx="3"/>
      <text x="104" y="125" text-anchor="middle" style="font-size:14px">Chat client</text>
      <rect x="184" y="100" width="100" height="40" rx="3"/>
      <text x="234" y="117" text-anchor="middle" style="font-size:14px">API</text>
      <text x="234" y="133" text-anchor="middle" style="font-size:14px">gateway</text>
      <rect x="304" y="100" width="110" height="40" rx="3"/>
      <text x="359" y="117" text-anchor="middle" style="font-size:13px">Web application</text>
      <text x="359" y="133" text-anchor="middle" style="font-size:13px">firewall</text>
    </g>
    <path d="M36 112 H52" class="dg-line" marker-end="url(#arr-p2)"/>
    <path d="M154 120 H182" class="dg-line" marker-end="url(#arr-p2)"/>
    <path d="M284 120 H302" class="dg-line" marker-end="url(#arr-p2)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="70" width="276" height="86" rx="6"/></g>
    <text x="452" y="88" class="dg-cap">ORCHESTRATION</text>
    <g class="dg-solid">
      <rect x="452" y="100" width="256" height="40" rx="3"/>
      <text x="580" y="125" text-anchor="middle" style="font-size:14px">Agent orchestration</text>
    </g>
    <g class="dg-group"><rect x="736" y="70" width="124" height="86" rx="6"/></g>
    <text x="746" y="88" class="dg-cap">LLM</text>
    <g class="dg-node">
      <rect x="746" y="100" width="104" height="40" rx="3"/>
      <text x="798" y="125" text-anchor="middle" style="font-size:14px">LLM</text>
    </g>
    <path d="M414 120 H450" class="dg-line" marker-end="url(#arr-p2)"/>
    <path d="M708 120 H744" class="dg-line" marker-start="url(#arr-p2)" marker-end="url(#arr-p2)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="176" width="276" height="76" rx="6"/></g>
    <text x="452" y="194" class="dg-cap">TOOLS AND ACTIONS</text>
    <g class="dg-node">
      <rect x="452" y="204" width="256" height="38" rx="3"/>
      <text x="580" y="228" text-anchor="middle" style="font-size:14px">Retrieval API</text>
    </g>
    <path d="M660 140 V202" class="dg-line" marker-end="url(#arr-p2)"/>
    <g class="dg-node">
      <rect x="746" y="196" width="104" height="44" rx="3"/>
      <text x="798" y="215" text-anchor="middle" style="font-size:14px">Policy</text>
      <text x="798" y="231" text-anchor="middle" style="font-size:14px">engine</text>
    </g>
    <path d="M708 223 H744" class="dg-line" marker-start="url(#arr-p2)" marker-end="url(#arr-p2)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="272" width="276" height="62" rx="6"/></g>
    <text x="452" y="289" class="dg-cap">INTERNAL KNOWLEDGE</text>
    <g class="dg-node">
      <rect x="452" y="296" width="256" height="30" rx="3"/>
      <text x="580" y="316" text-anchor="middle" style="font-size:14px">Data</text>
    </g>
    <path d="M660 242 V294" class="dg-line" marker-end="url(#arr-p2)"/>
    <g class="dg-group"><rect x="184" y="272" width="240" height="62" rx="6"/></g>
    <text x="194" y="289" class="dg-cap">MONITORING</text>
    <g class="dg-node">
      <rect x="194" y="296" width="220" height="30" rx="3"/>
      <text x="304" y="316" text-anchor="middle" style="font-size:14px">Tracing</text>
    </g>
    <path d="M442 134 H433 V311 H416" class="dg-line" fill="none" marker-end="url(#arr-p2)"/>
  </g>
  </g>
  <!-- keys: one per click, they stay, drawn outside the dimmed group -->
  <g v-click class="dg-key" transform="translate(44 98)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(234 90)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(660 170)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(746 196)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
</svg>

<div class="text-sm text-center mt-1" style="color: var(--dm-muted); min-height: 1.4rem">
{{ ["", "User signs in with a company identity", "The gateway checks the token", "The agent sends its own key plus the user&#39;s token", "The policy engine decides what this user may see"][$clicks] }}
</div>

---
layout: default
tag: Patterns
---

# Three levers <span class="dm-accent">cut the bill</span>

<!--
Pattern 3: separate points. Each point appears when the speaker mentions it, and the earlier ones dim once the next one appears. The v-click sits on the outer element and the $clicks dimming on the inner one: never both on the same element. dg-dim is the only dimming class in the deck.

[click] Caching: repeated input costs a fraction.

[click] Smaller models: a mini model reads slide images.

[click] Fewer turns: one tool instead of a skill chain.
-->

<div class="grid grid-cols-3 gap-6 mt-10">
  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="i-ph-database-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Caching</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Repeated input at ~0.1× price</div>
  </div></div>
  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="i-ph-arrows-down-up-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Smaller models</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Mini model for slide images</div>
  </div></div>
  <div v-click><div class="text-center">
    <div class="i-ph-arrows-clockwise-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Fewer turns</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">One tool instead of a skill chain</div>
  </div></div>
</div>

---
layout: default
tag: Patterns
practice: true
---

# When the path never changes, <span class="dm-accent">make it code</span>


<!--
Pattern 4: numbers. At most two Stat per slide, each on its own click. A v-mark draws attention to the one phrase that matters at the moment it is said.

[click] Tokens per question: from about 40 thousand to about one thousand.

[click] Time to answer: from a minute and a half to 20 seconds.

[click] Skills to discover the path, tools once it's stable.
-->

<div class="grid grid-cols-2 gap-16 mt-10 px-16">
  <div v-click><Stat value="40k → 1k" label="tokens per question" /></div>
  <div v-click><Stat value="1m30s → 20s" label="time to answer" /></div>
</div>

<div v-click class="mt-10 text-center">
Skills to discover the path, <span v-mark.underline.purple="3">tools once it's stable</span>
</div>

---
layout: default
tag: Patterns
clicks: 4
---

# Remember: <span class="dm-accent">access</span>

<!--
Pattern 9, the remember slide. It closes a section. The small cap "REMEMBER", one sentence at statement size, and three chips that appear one per click. On the last click the body swaps for the anchor (the change map, `<Loops>`, in the state the outline names; props in pattern 14): the v-if on $clicks hides the sentence and chips and shows the map, so the transition to the next section is one picture. The chips use v-click on clicks 1 to 3; the swap is click 4, so set clicks: 4 in the frontmatter. Do not put v-click inside the map branch.

In Part 2 the checkpoint slides of sections F, G and H use the cap, sentence and chips as their top half, with the task under them, and no swap.

[click] first chip.

[click] second chip.

[click] third chip.

[click] the body swaps for the anchor: insiders are done, outsiders × power come next.
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Identity travels with every call, the systems around the agent check it, and the agent never decides.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Who is calling</div><div style="color: var(--dm-muted)">→ a token on every call</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">What they may see</div><div style="color: var(--dm-muted)">→ the policy engine decides</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">What the agent may do</div><div style="color: var(--dm-muted)">→ limits in the API, a human for the big ones</div></div>
  </div>
</div>
<div v-else style="margin-top: 3rem"><Loops :lit="['inner']" :on="['outer']" /></div>

---
layout: default
tag: Patterns
practice: true
---

# One person, <span class="dm-accent">one glyph</span>

<!--
Pattern 10, the user glyph. Every person in a diagram is this one shape: a head and shoulders in navy (#080635), with the word "User" under it in dg-note. Never draw a stick figure and never use another icon for a person. In new drawings use the component, `<Glyph kind="head" :x :y />` (pattern 18), which draws the same shape. It is defined once, here, and copied as is: only the translate moves it. The glyph is 24 wide and about 26 high, centred on the point you translate to. Put the label 26 below the glyph centre, at the same x, with text-anchor="middle". Slide 10 uses it at translate(22 108) with the label at y=134.

<g transform="translate(22 108)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
<text x="22" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>

An arrow into the first box starts 14 right of the glyph centre: <path d="M36 108 H52" class="dg-line" marker-end="url(#arr-NN)"/>.
-->

<svg class="dg" viewBox="0 0 860 200" style="max-height: 14rem">
  <defs>
    <marker id="arr-p10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g transform="translate(60 90) scale(3)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="60" y="160" text-anchor="middle" class="dg-note" style="font-size:16px">User (shown at 3×)</text>
  <path d="M120 90 H190" class="dg-line" marker-end="url(#arr-p10)"/>
  <g class="dg-node"><rect x="196" y="62" width="150" height="56" rx="3"/><text x="271" y="96" text-anchor="middle" style="font-size:15px">Chat client</text></g>
</svg>

---
layout: default
tag: Patterns
clicks: 2
---

# The goal: <span class="dm-accent">what and at what cost</span>

<!--
Pattern 11, the goal slide. It opens every section. Before the first click only the title and, when the outline says so, a small opener (a callback picture in grey, the change map in the corner). Click 1: the small cap "GOAL" and one sentence at statement size. Click 2: the small cap "TRADE-OFF" and one line at body size. Nothing else: no bullets, no icons. The change map sits small in the top-right corner from arrival (`<Loops corner />`, absolutely positioned, 36% wide; add `:lit` for the part this section is about). Keep the goal and trade-off at max-width 55% so they clear it. When the outline gives an opener that dims, wrap it in a div with :class="{ 'dg-dim': $clicks >= 1 }".

[click] the goal.

[click] the trade-off.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Know how many users it holds, at a speed they accept, before they show up.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">More capacity, a bigger bill: size it for the load you expect.</p>
</div>

---
layout: default
tag: Patterns
---

# A real incident: <span class="dm-accent">DmEvidence</span>

<!--
Pattern 13, the evidence card. A real incident as a screenshot from public/incidents/, cropped to its headline, slightly tilted, with no label line under it: the screenshot speaks for itself. The screenshot shows vendor names as published; that is the one allowed exception to the names rule. Props: src (the path under public, e.g. /incidents/40-amazon-q.png), tilt (degrees, default -1.2), height (the crop, default 19rem). Slides 23, 30, 32 and 35 show it alone in state 01 and replace it on click 1 (v-if="$clicks < 1"); slide 28 opens with it and dims it on click 1; slide 13 stacks three, one per click, each absolutely positioned with its own small offset and tilt (for example -2, 1, -0.5 degrees) so the earlier ones peek out. The source URL goes in the speaker notes and the outline, never on the card.
-->

<DmEvidence src="/incidents/40-amazon-q.png" />

---
layout: default
tag: Patterns
clicks: 2
---

# The change map: <span class="dm-accent">Loops</span>

<!--
Pattern 14, the change map (`components/Loops.vue`), the anchor of the day. One geometry: five steps (Decide, Design, Write, Check, Ship and run) on a version-control baseline, the inner loop around Design and Write, the outer loop round everything. Props switch what shows and what is lit, so drive them from $clicks.

Props: `show` (steps drawn, 0-5, default 5), `inner` (0 none, 1 the loop, 2 the test tick moves onto it and review and CI re-centre in Check; default 2), `outer` (0-3 segments, default 3), `records` (the trail under the baseline: ticket, commits, pull request, green run, alert log), `icons` (one picture over each step, for the build), `ring` (a lit step is a violet outline instead of a violet fill), `markers` (who works where, see below), `agent` (1: "you" is struck and you step out, and the page puts the agent on Write with `markers: { write: 'agent' }`; 2: also "minutes" becomes "seconds"), `zoom` (a lens on the inner loop), `frame` (a dashed box round the inner loop), `field` (the field strip under the map), `blank` (no text), `quiet` (fades the "version control" caption, so a later layer such as the records reads alone), `corner` (blank and cropped, for the goal slide).

States: every part is grey by default. `lit` names the parts in violet (look here); `on` names the parts in their own colour (steps navy, inner violet, outer navy, markers natural). Part names: decide, design, write, check, ship, steps (all five plus the baseline), inner, outer, records, markers, field, all.

Markers: `{ decide: 'head', write: 'agent', check: ['agent', 'head'], ship: 'lock' }`. Kinds: head, agent, lock, slot (an empty dashed square, to fill in later). Several on one step sit side by side. A marker can be `{ k: 'agent', lit: true, label: 'review agent' }`.

Page drawings: anything between the tags is drawn inside the map's SVG, so v-click works on it. Coordinates (viewBox 884 x 340): step centres x 80, 250, 370, 615, 796, boxes y 130-170; markers y 70; inner loop x 180-480, y 105-195; baseline y 240; records y 262-286; outer loop return y 316; the field strip y 352-442.

[click] the inner loop lights.

[click] the agent takes your place on it.
-->

<Loops :lit="$clicks >= 1 ? ['inner'] : []" :on="['outer']" :agent="$clicks >= 2 ? 1 : 0" :markers="$clicks >= 2 ? { write: 'agent', check: ['agent', 'head'] } : { check: ['agent', 'head'] }">
  <g v-click="2"><rect x="560" y="186" width="44" height="30" rx="3" style="fill:#fff;stroke:#543edc;stroke-width:1.5"/></g>
</Loops>

---
layout: default
tag: Patterns
clicks: 5
---

# The stairs: <span class="dm-accent">Stairs</span>

<!--
Pattern 15, the two staircases (`components/Stairs.vue`).

`variant="habits"`: the opening stair, six habits from "I checked the output myself" to "Something alerts me when it breaks". Props: `show` (steps drawn, default 6; reveal one per click with :show="$clicks + 1"), `active` (the step in violet, 1-6), `tone` (grey or navy; navy adds the FOUNDATIONS cap), `heads` (a person on each step), `climb` ([from, to]: a violet path up the steps), `leap` (a grey arc from step 1 to the top, crossed out).

`variant="agents"`: the agent staircase, Suggests, Does a task, Works alone, and the top step grey with no label. Props: `show` (default 4), `active` (1-4), `grey` (all steps soft grey), `dates` (the years over steps 1-3), `glyphs` (who works on each step), `factory` (label the top step "Factory").

`variant="both"`: the foundations stair small and navy beside the agent staircase, with grey labels under the six bars (by hand, versioned, test, review, CI, alerts); the agent steps sit level with bars 3 to 6. Props: `show`, `active`, `grey`, `ask` (a grey "?" on the top agent step), `floor` (the dotted line at the top of bar 5, CI, level with "Works alone"; the top agent step fades), `who` (0-4 cells of the "Who checks" row), `cut` (cells from this index on dim). Bars are 38 wide at x = i * 47, heights 40 + i * 36, base y 330.

All slabs are light: soft grey, light navy with a navy outline, or light violet with a violet outline for the active step.

Each SVG has a slot for page drawings (viewBox 860 wide; habits steps are 130 wide at x = i * 146, base y 340).

[click] each click adds a step and lights it.
-->

<Stairs variant="habits" heads :show="$clicks + 1" :active="$clicks + 1" />

---
layout: default
tag: Patterns
clicks: 3
---

# The field: <span class="dm-accent">Field</span>

<!--
Pattern 16, the field (`components/Field.vue`): how far you can hand over depends on two dials. Across: "checks that run without you". Up: "how well it's written down". The shading darkens toward the top right, labelled "hand over more". No borders.

Props: `axes` (0-2, for the axis-by-axis build), `shade` (default true, grey to navy), `stair` (grey step labels along the across axis, by hand to alerts; no bars), `ends` (grey end labels on the vertical axis: nobody decided, written down), `lit` (axes in violet: ['x'], ['y'] or both), `thumb` (the small version: its own type sizes, both axis labels and "hand over more" stay readable at a quarter of the width), `cardW` (one width for every card), `grey` (the field and axes in grey, so the cards carry the colour), `cards` (a list of `{ label, x, y, tone, dashed, icon, note, chip }`). x and y run 0 to 1 from the bottom-left corner. tone: violet (default), navy, grey, or wout (a dashed light violet border). `dashed: true` gives any tone a dashed border (the grey spec-as-source card on 40). icon is a Phosphor class like i-ph-ticket-bold; note is a short second line; chip a grey pill under it.

Build cards by click with .slice(0, $clicks), and recolour by click by making tone depend on $clicks. Full size, use one geometry on every slide: a wrapper `width: 76%; margin: 0.6rem auto 0`. Anything between the tags is drawn inside the SVG (viewBox 860 x 400, plot x 130-840, y 10-340).

[click] across.

[click] up.

[click] the shading.
-->

<div style="width: 80%; margin: 0 auto"><Field :axes="Math.min($clicks, 2)" :shade="$clicks >= 3" :cards="$clicks >= 3 ? [{ label: 'rename a column', x: 0.82, y: 0.82 }] : []" /></div>

---
layout: default
tag: Patterns
clicks: 5
---

# The checklist: <span class="dm-accent">Checklist</span>

<!--
Pattern 17, the hand-over checklist (`components/Checklist.vue`): four questions, each with a small pill (written down, checks, checks, risk; Q4 is "Is a mistake small and easy to undo?", its pill dashed because the field holds risk constant), and the rule "More yeses: you can hand over more. A person still decides what ships."

Props: `show` (rows filled in, 0-4; the rest are empty grey slots, so the shape is there from the start), `active` (the rows in violet, e.g. [2]), `tone` (grey or navy for the other filled rows), `rule` (show the rule line), `reserve` (keep the rule's space before it shows), `bare` (the small version beside the field: Q1 to Q4 with their pill words, and a short form of each question under its pill), `tag` (a small violet tag after one row's question, e.g. `{ row: 2, text: 'invest here first' }`). Sizes are in em: put it in a div with a smaller font-size (e.g. 12px) to use it small beside the field.

[click] each click fills a row and lights it; the last click adds the rule.
-->

<div style="width: 70%; margin: 0 auto"><Checklist tone="navy" :show="Math.min($clicks, 4)" :active="$clicks <= 4 ? [$clicks] : []" :rule="$clicks >= 5" /></div>

---
layout: default
tag: Patterns
---

# Head and agent: <span class="dm-accent">Glyph</span>

<!--
Pattern 18, the glyphs (`components/Glyph.vue`), used inside any SVG, including the slots of Loops and Stairs. A person is always the head glyph; the agent is always the rounded square with two eyes.

Props: `kind` (head, agent, lock, slot), `x`, `y` (the centre), `s` (scale, default 1; the glyph is about 24 wide), `tone` (violet, navy or grey; default agent violet, head and lock navy, slot grey). v-click works on it.
-->

<svg class="dg" viewBox="0 0 860 200" style="max-height: 14rem">
  <Glyph kind="head" :x="160" :y="100" :s="2" />
  <Glyph kind="agent" :x="340" :y="100" :s="2" />
  <Glyph kind="lock" :x="520" :y="100" :s="2" />
  <Glyph kind="slot" :x="700" :y="100" :s="2" />
</svg>
