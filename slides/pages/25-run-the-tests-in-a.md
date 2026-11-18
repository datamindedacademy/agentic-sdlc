---
layout: default
outline: 25
tag: 'Where agents fit'
whatif: true
clicks: 4
source: '<a href="https://code.claude.com/docs/en/best-practices">Anthropic, best practices</a> · <a href="https://newsletter.kentbeck.com/p/genie-wants-to-leap">Kent Beck, 2025</a> · <a href="https://martinfowler.com/articles/tests-as-data.html">Vaccari, 2026</a>'
---

# Run the tests in a hook

<svg class="dg" viewBox="0 0 860 290" style="margin-top: 0.4rem">
  <defs>
    <marker id="arr-25" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>

  <!-- callback: the sticky note and the gate from the CI slide, same geometry, grey, small -->
  <g transform="translate(-58 0) scale(0.68)">
    <path d="M100 190 H520" style="stroke: #b4b2c6; stroke-width: 3" />
    <g transform="rotate(-4 200 70)">
      <rect x="110" y="16" width="170" height="100" rx="3" style="fill: #f2f2f4; stroke: #b4b2c6; stroke-width: 1.5" />
      <text x="195" y="60" text-anchor="middle" style="font-size: 18px; fill: #8a88a3">please run</text>
      <text x="195" y="84" text-anchor="middle" style="font-size: 18px; fill: #8a88a3">the tests</text>
    </g>
    <rect x="464" y="146" width="14" height="88" rx="5" style="fill: #b4b2c6" />
    <text x="471" y="132" text-anchor="middle" style="font-size: 20px; font-weight: 700; fill: #8a88a3">CI</text>
  </g>

  <!-- 1: the inner loop, and the sticky note now lives in the instruction file -->
  <g v-click="1">
    <path d="M480 40 H750 A75 75 0 0 1 750 190 H480 A75 75 0 0 1 480 40 Z" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2.5" />
    <path d="M612 34 L622 40 L612 46 Z" style="fill: #543edc" />
    <path d="M530 184 L520 190 L530 196 Z" style="fill: #543edc" />
    <g style="fill: #fff; stroke: #543edc; stroke-width: 2">
      <rect x="420" y="96" width="90" height="38" rx="5" />
      <rect x="720" y="96" width="90" height="38" rx="5" />
    </g>
    <text x="465" y="121" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">Design</text>
    <text x="765" y="121" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">Write</text>
    <g transform="translate(548 190)">
      <rect x="-7" y="-15" width="50" height="21" rx="10" style="fill: #fff; stroke: #543edc; stroke-width: 1.5" />
      <path d="M0 -5 L3 -2 L8 -9" style="fill: none; stroke: #543edc; stroke-width: 2" />
      <text x="12" y="0" style="font-size: 14px; fill: #543edc">test</text>
    </g>
    <g :class="$clicks >= 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <g transform="rotate(-4 615 106)">
        <rect x="540" y="70" width="150" height="74" rx="3" style="fill: #f2f2f4; stroke: #543edc; stroke-width: 1.5" />
        <text x="615" y="94" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #543edc">instruction file:</text>
        <text x="615" y="114" text-anchor="middle" style="font-size: 15px; fill: #543edc">please run</text>
        <text x="615" y="134" text-anchor="middle" style="font-size: 15px; fill: #543edc">the tests</text>
      </g>
    </g>
  </g>

  <!-- 2: the hook, a gate across the loop at the test pill; its label sits right under it -->
  <g v-click="2">
    <rect x="628" y="162" width="14" height="60" rx="5" style="fill: #080635" />
    <text x="645" y="244" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #080635">hook: tests run when it stops</text>
    <g transform="translate(616 150)">
      <circle r="11" :style="{ fill: $clicks >= 3 ? '#8fdb3d' : '#fc6b51', transition: 'fill 0.4s' }" />
      <path v-if="$clicks < 3" d="M-4 -4 L4 4 M4 -4 L-4 4" style="fill: none; stroke: #fff; stroke-width: 2.5; stroke-linecap: round" />
      <path v-else d="M-5 0 L-1.5 4 L5 -4" style="fill: none; stroke: #fff; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round" />
    </g>
    <text v-if="$clicks < 3" x="634" y="156" style="font-size: 15px; font-weight: 700; fill: #fc6b51">Fri → Mon shows 3</text>
  </g>

  <!-- 3: reads, fixes, tries again -->
  <g v-click="3">
    <Glyph kind="agent" tone="grey" :x="664" :y="190" :s="1.5" />
    <path d="M650 170 C 646 140, 690 138, 684 168" style="fill: none; stroke: #543edc; stroke-width: 2.5" marker-end="url(#arr-25)" />
    <text x="700" y="160" style="font-size: 15px; font-weight: 700; fill: #543edc">reads, fixes,</text>
    <text x="700" y="178" style="font-size: 15px; font-weight: 700; fill: #543edc">tries again</text>
  </g>

  <!-- 4: edits to the examples refused -->
  <g v-click="4">
    <text x="645" y="264" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #080635">· edits to the examples refused</text>
    <path d="M370 232 H404 L412 240 H480 V276 H370 Z" style="fill: #fff; stroke: #080635; stroke-width: 2" />
    <text x="425" y="264" text-anchor="middle" style="font-size: 15px; font-weight: 700">examples</text>
    <Glyph kind="lock" :x="500" :y="256" />
    <path d="M500 210 V238" style="fill: none; stroke: #543edc; stroke-width: 2; stroke-dasharray: 5 4" />
    <path d="M510 218 L518 226 M518 218 L510 226" style="stroke: #8a88a3; stroke-width: 2.5; stroke-linecap: round" />
  </g>

  <!-- the agent: walks past the note, stops against the hook, then passes -->
  <g v-click="1">
    <g class="walker25" :style="{ transform: `translate(${$clicks >= 3 ? 500 : $clicks >= 2 ? 664 : $clicks >= 1 ? 735 : 440}px, ${$clicks >= 2 ? 190 : 40}px)`, transitionDelay: $clicks >= 3 ? '0.8s' : '0s' }">
      <Glyph kind="agent" :s="1.5" />
    </g>
  </g>
</svg>

<style>
.walker25 { transition: transform 1s ease-in-out; }
</style>

<!--
Remember the sticky note and the gate: a rule on a wiki page gets skipped in a busy week, a gate that blocks the merge doesn't.

[click] With an agent, the sticky note is a line in the instruction file: please run the tests before you say done. It follows that most of the time. Anthropic's own docs say a line like that "works most of the time, not every time": whether the agent follows it is still the agent's call.

[click] So move the rule out of the note and into a hook. A hook is a small script that the agent's tool runs at fixed points in its loop, for example every time the agent tries to stop, whatever the model decided. CI runs after you open a pull request, for the whole team; a hook runs at your desk, inside the agent's loop, every time it tries to stop. Here the hook runs Lien's tests when the agent says it's done. Say it made the same slip as before: Friday to Monday shows 3. Red, and it's sent back to work.

[click] It reads the failure, fixes the line, and tries to stop again. Green, and now it may stop. Done is no longer the agent's word; it's the tests' answer. The same docs put it plainly: if something has to happen every time, make it a hook, and keep the instruction file for guidelines.

[click] One more rule belongs in the same gate: edits to the examples are refused. In his newsletter in 2025, Kent Beck wrote about "truly pernicious behavior like deleting assertions from tests, deleting whole tests", and called it "absolutely infuriating & trust destroying". So the hook also blocks any edit to the folder that holds Lien's examples. Matteo Vaccari suggests the same thing: keep the expected values in plain data files, read-only in a way the agent can't bypass, and he warns that hooks aren't foolproof either. The author doesn't get the last word on done. But a hook runs whatever tests you give it. In data, which tests are worth running?
-->
