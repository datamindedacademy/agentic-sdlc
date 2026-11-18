---
layout: default
outline: 36
tag: 'Spec-driven development'
whatif: true
clicks: 5
---

# What a spec is

<svg class="dg" viewBox="0 0 860 344" style="margin-top: 0">
  <g :class="$clicks >= 5 ? 'dg-dim' : ''">
    <!-- Lien's ticket from the Decide step, grey, with the stamp -->
    <rect x="40" y="10" width="320" height="254" rx="6" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2"/>
    <text x="62" y="40" style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; fill: #8a88a3">TICKET</text>
    <g transform="rotate(-8 195 33)">
      <rect x="146" y="16" width="98" height="34" rx="4" style="fill: #fff; fill-opacity: 0.85; stroke: #543edc; stroke-width: 2.5"/>
      <text x="195" y="40" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size: 20px; font-weight: 700; letter-spacing: 0.1em; fill: #543edc">spec</text>
    </g>
    <path d="M40 58 H360" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4"/>
    <text v-for="(l, i) in ['Goal: working days late', 'Context: delivery table', 'Keep: existing columns']" :key="l" x="62" :y="88 + i * 30" style="font-size: 17px; fill: #8a88a3">{{ l }}</text>
    <text x="62" y="178" :style="{ fontSize: '17px', fontWeight: $clicks === 1 ? 700 : 400, fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Done when: Fri → Mon shows 1</text>
    <text x="62" y="208" :style="{ fontSize: '17px', fontWeight: $clicks === 2 ? 700 : 400, fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Leave out: cancelled</text>
    <!-- 4: a sixth, non-functional row -->
    <g v-click="4">
      <rect x="52" y="220" width="296" height="30" rx="4" :style="{ fill: 'none', stroke: $clicks === 4 ? '#543edc' : '#b4b2c6', strokeWidth: 2, strokeDasharray: '6 4' }"/>
      <text x="62" y="241" :style="{ fontSize: '17px', fontWeight: $clicks === 4 ? 700 : 400, fill: $clicks === 4 ? '#543edc' : '#8a88a3' }">Ready by: 07:00</text>
    </g>
    <!-- labels on the right, one per click -->
    <g v-click="1">
      <path d="M360 173 H392" :style="{ stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
      <text x="402" y="179" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">what it must do</text>
    </g>
    <g v-click="2">
      <path d="M360 203 H392" :style="{ stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
      <text x="402" y="209" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">what can go wrong</text>
    </g>
    <g v-click="4">
      <path d="M360 235 H392" :style="{ stroke: $clicks === 4 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
      <text x="402" y="241" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 4 ? '#543edc' : '#8a88a3' }">how well it runs</text>
    </g>
    <!-- 3: the shared table's header row is the contract -->
    <g v-click="3">
      <g transform="translate(40 274)">
        <rect x="0" y="0" width="320" height="66" rx="6" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2"/>
        <path d="M0 22 V6 A6 6 0 0 1 6 0 H314 A6 6 0 0 1 320 6 V22 Z" style="fill: #080635"/>
        <text x="160" y="16" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #fff">shared table</text>
        <path d="M107 22 V66 M213 22 V66" style="stroke: #b4b2c6; stroke-width: 1.5"/>
        <g text-anchor="middle" style="font-size: 14px; font-family: ui-monospace, Menlo, monospace; fill: #080635">
          <text x="53" y="41">promised</text>
          <text x="160" y="41">delivered</text>
          <text x="266" y="41">days_late</text>
        </g>
        <path d="M24 56 H84 M130 56 H190 M236 56 H296" style="stroke: #ebeaf3; stroke-width: 6"/>
        <rect x="3" y="24" width="314" height="25" rx="3" :style="{ fill: 'none', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2.5, transition: 'stroke 0.3s' }"/>
      </g>
      <g>
        <path d="M360 310 H392" :style="{ stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
        <text x="402" y="306" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">contract:</text>
        <text x="402" y="329" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">what the readers rely on</text>
      </g>
    </g>
  </g>
  <!-- 5: the alert from the failed load has a spec too -->
  <g v-click="5">
    <rect x="630" y="40" width="224" height="250" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
    <g transform="translate(656 67)" style="fill: none; stroke: #543edc; stroke-width: 2">
      <path d="M-9 6 H9 L6.5 3 V-2.5 A6.5 6.5 0 0 0 -6.5 -2.5 V3 Z" style="fill: #543edc"/>
      <path d="M-2.5 10 H2.5"/>
    </g>
    <text x="676" y="73" style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; fill: #543edc">ALERT</text>
    <path d="M630 88 H854" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4"/>
    <text x="648" y="118" style="font-size: 16px; font-weight: 700">Done when:</text>
    <text x="648" y="142" style="font-size: 16px">no rows by 07:00</text>
    <text x="648" y="166" style="font-size: 16px">pings the team</text>
    <path d="M630 186 H854" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4"/>
    <g transform="translate(659 213)">
      <circle r="11" style="fill: #8fdb3d"/>
      <path d="M-5 0 L-1.5 4 L5 -4" style="fill: none; stroke: #fff; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round"/>
    </g>
    <text x="678" y="219" style="font-size: 16px; font-weight: 700">Check:</text>
    <text x="648" y="248" style="font-size: 15px">skip one load in staging,</text>
    <text x="648" y="271" style="font-size: 15px">the alert fires</text>
  </g>
</svg>

<!--
Remember Lien's ticket? Goal, context, what to keep, done when, and the line it grew two weeks later: leave out cancelled. That ticket was a spec all along. A spec is the written-down part of a change: what you decided that the code alone doesn't say. Look at what's on it.

[click] Done when: what the change must do. Friday to Monday shows 1.

[click] Leave out cancelled: a failure mode, something that can go wrong and what to do when it does. Fatima found that one; a spec is where you write it down so nobody has to find it twice.

[click] The shared table's header row, promised, delivered, days_late: a contract, what the three readers rely on. Change a column there and you break someone else's report, as Fatima's date-column change showed that Tuesday.

[click] And how well it has to run, not only what it does: days_late is ready by seven in the morning. People call that a non-functional requirement.

[click] Spec thinking doesn't stop at code. The alert from the week-long failed load has a spec too, and it guards that same seven o'clock: done when no rows by seven in the morning pings the team. And it has a check: in staging, a copy of the warehouse for trying things out, skip one night's load, and the alert has to fire. The same parts every time, and one more question: how do we know it works? Hold on to that question; it's where this part ends. So that's what we mean by a spec. Ask around, though, and you'll hear five different things.
-->
