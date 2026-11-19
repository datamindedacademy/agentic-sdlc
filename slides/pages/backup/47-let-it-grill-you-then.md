---
layout: default
outline: 47
tag: 'The agent''s desk'
clicks: 3
---

# Let it grill you, then write the decisions down

<svg class="dg" viewBox="0 0 860 310" style="margin-top: 1.6rem">
  <defs>
    <marker id="arr-60" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:#543edc"/></marker>
  </defs>
  <!-- callback: the four-line ticket from the interview, grey -->
  <g :class="{ 'dg-dim': $clicks >= 1 }">
    <rect x="6" y="14" width="250" height="148" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:2"/>
    <text x="22" y="40" class="dg-cap" style="fill:#8a88a3;font-size:13px">TICKET</text>
    <text x="22" y="70" style="font-size:15px;fill:#8a88a3">Goal: working days late</text>
    <text x="22" y="94" style="font-size:15px;fill:#8a88a3">Context: delivery table</text>
    <text x="22" y="118" style="font-size:15px;fill:#8a88a3">Keep: existing columns</text>
    <text x="22" y="142" style="font-size:15px;fill:#8a88a3">Done when: Fri → Mon shows 1</text>
    <text x="131" y="186" text-anchor="middle" style="font-size:14px;fill:#8a88a3">earlier · Lien's ticket</text>
  </g>
  <!-- question 1 -->
  <g v-click="1">
    <g :class="{ 'dg-dim': $clicks === 2 }">
      <Glyph kind="agent" :x="300" :y="54" :s="1.5" />
      <path d="M332 46 L346 40 L346 58 Z" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2;stroke-linejoin:round"/>
      <rect x="344" y="14" width="352" height="104" rx="12" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2"/>
      <rect x="342" y="42" width="6" height="16" style="fill:#f3f1fd"/>
      <text x="364" y="46" style="font-size:18px;font-weight:700;fill:#543edc">Where do new operations live?</text>
      <text x="364" y="76" class="dg-cap" style="font-size:13px">RECOMMENDED</text>
      <text x="364" y="102" style="font-size:16px;fill:#080635">Own module, in the handler table.</text>
    </g>
  </g>
  <!-- question 2 -->
  <g v-click="2">
    <Glyph kind="agent" :x="300" :y="186" :s="1.5" />
    <path d="M332 178 L346 172 L346 190 Z" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2;stroke-linejoin:round"/>
    <rect x="344" y="146" width="352" height="104" rx="12" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2"/>
    <rect x="342" y="174" width="6" height="16" style="fill:#f3f1fd"/>
    <text x="364" y="178" style="font-size:18px;font-weight:700;fill:#543edc">Operation on a missing column?</text>
    <text x="364" y="208" class="dg-cap" style="font-size:13px">RECOMMENDED</text>
    <text x="364" y="234" style="font-size:16px;fill:#080635">Reject it. Note the spec departure.</text>
    <!-- you decide -->
    <Glyph kind="head" :x="676" :y="284" :s="1.4" />
    <text x="652" y="290" text-anchor="end" style="font-size:16px;font-weight:700;fill:#080635">decides</text>
  </g>
  <!-- the answers land in files -->
  <g v-click="3">
    <path d="M702 14 H712 V250 H702" style="fill:none;stroke:#543edc;stroke-width:2.5;stroke-linejoin:round"/>
    <path d="M712 132 C 732 132, 730 96, 750 96" class="dg-line" style="stroke:#543edc;stroke-width:2;fill:none" marker-end="url(#arr-60)"/>
    <path d="M712 132 C 738 132, 740 238, 764 238" class="dg-line" style="stroke:#543edc;stroke-width:1.5;fill:none" marker-end="url(#arr-60)"/>
    <path d="M756 52 H800 L818 70 V134 H756 Z" style="fill:#fff;stroke:#543edc;stroke-width:2.5;stroke-linejoin:round"/>
    <path d="M800 52 V70 H818" style="fill:none;stroke:#543edc;stroke-width:2"/>
    <path d="M768 88 H806 M768 100 H806 M768 112 H794" style="stroke:#543edc;stroke-width:2"/>
    <text x="787" y="160" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#543edc">decisions</text>
    <text x="787" y="180" text-anchor="middle" style="font-size:14px;fill:#543edc;font-family:ui-monospace,Menlo,monospace">docs/adr</text>
    <path d="M770 214 H796 L808 226 V262 H770 Z" style="fill:#fff;stroke:#543edc;stroke-width:2;stroke-linejoin:round"/>
    <path d="M796 214 V226 H808" style="fill:none;stroke:#543edc;stroke-width:1.5"/>
    <text x="789" y="284" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#543edc">glossary</text>
  </g>
</svg>

<!--
Earlier you saw that an agent can interview you before a change, like a good waiter who asks how you want it cooked before the kitchen starts. Remember why: the agent's calendar-days version passed every check and was still wrong, because it never asked whether Lien meant calendar or working days. Now the order is your tool's spec, and the interview has a name: grilling. Before any code, the agent asks you one question at a time, each with a recommended answer, until no decision is left open. Here's a real round from our dry run.

[click] Where do new operations live? An operation is one kind of schema change the tool can apply, like adding a column; the handler table is the list that tells the tool which code runs each one, like the table of small handlers you saw in version B. Recommended: in a module of their own, registered in the existing table of handlers.

[click] And where the spec contradicts itself, an operation on a column that doesn't exist? Recommended: reject it, and write down that you departed from the spec. You take the recommendation or overrule it. Either way, you decided, not the agent.

[click] Then the answers go into files. In your repo, each decision becomes a short record, an architecture decision record or ADR, in docs/adr, and the words you agreed on go into a glossary. The next session starts from those files and doesn't have to guess. That's two things on the desk. The third is the loop itself.
-->
