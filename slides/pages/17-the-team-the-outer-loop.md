---
layout: default
outline: 17
tag: 'What a change needs'
clicks: 4
source: '<a href="https://learn.microsoft.com/en-us/training/modules/implement-tools-track-usage-flow/2-understand-inner-loop">Microsoft Learn, understand the inner loop</a>, 2026'
---

# The team: the outer loop

<div style="width: 92%; margin: 0.6rem auto 0">
<Loops icons :outer="Math.min($clicks, 3)" :records="$clicks >= 4" :quiet="$clicks >= 4" :lit="[[], ['decide'], ['check'], ['ship'], ['records']][$clicks]" :on="['outer']">
  <circle v-for="x in [210, 450, 540, 700]" :key="x" :cx="x" cy="240" r="7" style="fill: #b4b2c6" />
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transform: $clicks >= 3 ? 'none' : 'translateX(620px)', transition: 'transform 1.4s, opacity 0.3s' }">
    <rect x="110" y="304" width="96" height="24" rx="4" :style="{ fill: '#fff', stroke: $clicks >= 4 ? '#b4b2c6' : '#543edc', strokeWidth: 1.5 }" />
    <circle cx="120" cy="316" r="3" :style="{ fill: 'none', stroke: $clicks >= 4 ? '#b4b2c6' : '#543edc', strokeWidth: 1.5 }" />
    <text x="164" y="321" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks >= 4 ? '#8a88a3' : '#543edc' }">cancelled</text>
  </g>
</Loops>
</div>

<!--
Now step back from your desk. The cancelled parcel took two weeks, and it went all the way round: the team runs a bigger loop around yours.

[click] That loop starts earlier, at Decide: someone asks for something, and the ticket says what done means. Your whole inner loop is one stop on the way.

[click] When you open a pull request, your change leaves your desk: then review, then CI,

[click] then ship and run, and what you learn from running it, like a cancelled parcel in Fatima's export, goes back to Decide as a new line on the ticket. That's the outer loop: the team's loop, and one round takes days. Think of a new dish on the menu going through the whole kitchen: the chef decides it, a cook works it out at the stove, a second cook tastes it, it crosses the pass, guests eat it, and what they say changes the next menu.

[click] And every stop leaves something behind that anyone can check later without asking you: the ticket, the commits, the pull request with its comments, the green run, the alert log. The design choice lives in the ticket and the commits. That's how a team can trust a change somebody else made.
-->
