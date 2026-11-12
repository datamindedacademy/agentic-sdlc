---
layout: default
outline: 25
tag: 'Where agents fit'
clicks: 2
---

# Check: tests got cheap too

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.4rem">
  <defs><marker id="arr-24" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>

  <!-- Lien's change, from the first part -->
  <rect x="10" y="20" width="200" height="70" rx="8" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2" />
  <text x="110" y="50" text-anchor="middle" style="font-size: 17px; font-weight: 700; font-family: ui-monospace, Menlo, monospace; fill: #8a88a3">days_late</text>
  <text x="110" y="74" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">Lien's change</text>

  <!-- the test list: two tests you wrote, then the agent's -->
  <rect x="290" y="10" width="330" rx="6" :style="{ height: ($clicks >= 1 ? 280 : 122) + 'px', fill: '#fff', stroke: '#080635', strokeWidth: 2, transition: 'height 0.9s ease-out' }" />
  <text x="310" y="38" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #8a88a3">TESTS</text>
  <g v-for="(t, i) in [
      { l: 'never below zero', c: 0 }, { l: 'Fri → Mon shows 1', c: 0 },
      { l: 'weekend order', c: 1 }, { l: 'same-day delivery', c: 1 }, { l: 'missing delivery date', c: 1 }, { l: 'cancelled parcel', c: 1 },
    ]" :key="i" :style="{ opacity: $clicks >= t.c ? 1 : 0, transition: `opacity 0.3s ${t.c ? 0.3 + (i - 2) * 0.15 : 0}s` }">
    <circle cx="322" :cy="66 + i * 33" r="10" style="fill: #8fdb3d" />
    <path :d="`M317 ${66 + i * 33} L321 ${70 + i * 33} L328 ${62 + i * 33}`" style="fill: none; stroke: #080635; stroke-width: 2" />
    <text x="342" :y="72 + i * 33" :style="{ fontSize: '17px', fontWeight: 700, fill: t.c && $clicks === 1 ? '#543edc' : t.c ? '#8a88a3' : '#080635' }">{{ t.l }}</text>
  </g>
  <text v-if="$clicks >= 1" x="342" y="270" style="font-size: 15px; font-style: italic; fill: #8a88a3">… and dozens more</text>

  <!-- the counter: two, then dozens -->
  <text x="660" y="90" :style="{ fontSize: '52px', fontWeight: 700, fill: $clicks >= 1 ? '#8a88a3' : '#080635', transition: 'fill 0.3s' }">2</text>
  <g v-click="1">
    <g :class="$clicks >= 2 ? 'dg-dim' : ''">
      <text x="700" y="84" style="font-size: 32px; font-weight: 700; fill: #543edc">→ dozens</text>
      <text x="660" y="120" style="font-size: 15px; fill: #8a88a3">tests, in a minute</text>
      <!-- the coding agent writes them -->
      <Glyph kind="agent" :x="110" :y="190" :s="1.8" />
      <text x="110" y="240" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #543edc">coding agent</text>
      <path d="M144 190 H282" style="stroke: #543edc; stroke-width: 2" marker-end="url(#arr-24)" />
      <text x="212" y="178" text-anchor="middle" style="font-size: 15px; fill: #543edc">writes</text>
      <!-- our own run (cut-down lines): twelve cases in one edit, all green first time -->
      <rect x="652" y="146" width="206" height="112" rx="6" style="fill: #080635" />
      <g style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; fill: #fff">
        <text x="664" y="168" style="fill: #fff">before: 2 tests</text>
        <text x="664" y="188" style="fill: #fff">● Edit test_days_late.py</text>
        <text x="664" y="206" style="fill: #8fdb3d">+ 12 cases</text>
        <text x="664" y="226" style="fill: #fff">$ uvx pytest -q</text>
        <text x="664" y="246" style="fill: #8fdb3d">14 passed in 0.01s</text>
      </g>
      <text x="652" y="276" style="font-size: 11px; fill: #8a88a3">Our run of a coding agent, Nov 2026</text>
    </g>
  </g>
</svg>

<div v-click="2" class="font-bold" style="margin-top: 0.6rem; font-size: 1.5rem; color: var(--dm-purple)">Cheap thermometers. Are they measuring the right thing?</div>

<!--
Check. Here something really changed: writing tests got cheap too. Remember Lien's two thermometers: days_late is never below zero, and Friday to Monday shows 1. You wrote those two yourself, and each one took some thought.

[click] Ask an agent for tests and you get dozens, in a minute: a weekend order, a same-day delivery, a missing delivery date, a cancelled parcel. And it runs them itself, every time it changes the code. Zending's platform team saw the same with the data chatbot they built: a handful of tests became dozens. In our own run, an agent added twelve cases in one edit, and all fourteen tests passed the first time: it never saw one fail.

[click] Tests went from a chore to almost free: you can put a thermometer in every pan. But a thermometer only helps if it measures the dish that was ordered. Are they measuring the right thing?
-->
