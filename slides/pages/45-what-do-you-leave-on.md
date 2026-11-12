---
layout: default
outline: 45
tag: 'The agent''s desk'
clicks: 3
---

# What do you leave on the agent's desk?

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>

<div class="g58">
<div>
  <div class="col58">
    <div class="who58">
      <svg viewBox="0 0 90 90" style="width: 4.4rem"><Glyph kind="agent" :x="45" :y="45" :s="3" tone="grey" /></svg>
      <div class="lbl58">new colleague</div>
    </div>
    <div class="tags58">
      <div v-for="(t, i) in [
          { icon: 'i-ph-lightning-bold', label: 'fast, well read' },
          { icon: 'i-ph-moon-bold', label: 'knows only its desk' },
          { icon: 'i-ph-check-circle-bold', label: 'stops when it looks done' },
          { icon: 'i-ph-chat-circle-dots-bold', label: 'asks only if told to' },
        ]" :key="i" class="tag58" :class="{ on: i === 1 && $clicks >= 1, 'dg-dim': i !== 1 && $clicks >= 1 }">
        <span :class="t.icon" class="ic58" />{{ t.label }}
      </div>
    </div>
  </div>
  <svg class="dg" viewBox="0 0 480 172" style="width: 100%; margin-top: 1.4rem">
    <path d="M50 20 H430 L470 110 H10 Z" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:2" />
    <rect x="10" y="110" width="460" height="12" rx="2" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2" />
    <rect x="34" y="122" width="12" height="46" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2" />
    <rect x="434" y="122" width="12" height="46" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2" />
    <g v-for="(s, i) in [{ x: 58, l: ['instruction', 'file'] }, { x: 182, l: ['decisions'] }, { x: 306, l: ['a loop you', 'can check'] }]" :key="i">
      <rect :x="s.x" y="38" width="116" height="64" rx="5" :style="$clicks >= 2 ? 'fill:#f3f1fd;stroke:#543edc;stroke-width:2;transition:all 0.4s' : 'fill:none;stroke:#b4b2c6;stroke-width:1.5;stroke-dasharray:5 4;transition:all 0.4s'" />
      <text v-for="(t, j) in s.l" :key="j" :x="s.x + 58" :y="(s.l.length === 1 ? 77 : 66) + j * 22" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: 700, fill: '#543edc', opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.4s' }">{{ t }}</text>
    </g>
  </svg>
</div>
<div class="txt58">
  <div v-click="2">
    <div class="cap58">GOAL</div>
    <p class="goal58">Give the agent the decisions it needs, and a loop where every step leaves something you can check.</p>
  </div>
  <div v-click="3" style="margin-top: 1.3rem">
    <div class="cap58">TRADE-OFF</div>
    <p class="trade58">More on the desk can make the agent worse. A short note you wrote beats a long one it generated.</p>
  </div>
</div>
</div>

<style>
.g58 { display: grid; grid-template-columns: 0.9fr 1.1fr; gap: 2rem; margin-top: 1.4rem; align-items: start; }
.col58 { display: flex; align-items: center; gap: 1.2rem; }
.who58 { display: flex; flex-direction: column; align-items: center; }
.lbl58 { font-size: 14px; color: #8a88a3; font-weight: 700; margin-top: 0.3rem; white-space: nowrap; }
.tags58 { display: flex; flex-direction: column; align-items: flex-start; gap: 0.4rem; }
.tag58 { display: flex; align-items: center; gap: 0.5rem; font-size: 15px; font-weight: 700; white-space: nowrap; color: #8a88a3; background: var(--dm-surface); border-left: 4px solid #b4b2c6; border-radius: 4px; padding: 0.3rem 0.8rem; transition: all 0.4s; }
.ic58 { font-size: 1.2rem; flex: none; color: #8a88a3; transition: color 0.4s; }
.tag58.on { color: var(--dm-navy); border-left-color: #543edc; }
.tag58.on .ic58 { color: #543edc; }
.txt58 { padding-top: 4.8rem; }
.cap58 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.goal58 { font-weight: 700; font-size: 1.7rem; line-height: 1.3; margin-top: 0.4rem; color: var(--dm-navy); }
.trade58 { font-size: 1.05rem; line-height: 1.4; margin-top: 0.4rem; color: var(--dm-navy); }
</style>

<!--
Remember the new colleague from the first part?

[click] It forgets everything each night. What it knows when it starts is what's on its desk, like the notes the closing cook leaves for the morning shift. Leave the desk empty and it guesses what you meant, and a guess can pass every check, like the agent's calendar-days version earlier.

[click] So the goal of this part: give the agent the decisions it needs, and a loop where every step leaves something you can check. Three things on the desk, then: an instruction file, your decisions, and a loop you can check.

[click] The trade-off: more on the desk can make the agent worse. A short note you wrote beats a long one it generated. Start with the note that's on the desk every single morning.
-->
