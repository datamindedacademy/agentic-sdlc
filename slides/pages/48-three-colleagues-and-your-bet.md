---
layout: default
outline: 48
tag: 'The exercise'
clicks: 4
---

# Three colleagues, and your bet

<div v-if="$clicks < 4" class="t48">
  <div></div><div class="hd48">types</div><div class="hd48">decides the design</div><div class="hd48">checks it</div><div class="hd48">where you see it</div>
  <template v-for="(r, i) in rows48" :key="r.n">
    <div class="who48" :style="{ color: r.col, opacity: $clicks > i ? 1 : 0 }"><span :class="r.i" style="font-size: 1.6rem"></span><div><div style="font-size: 1.2rem">{{ r.n }}</div><div class="role48">{{ r.role }}</div></div></div>
    <div v-for="(c, j) in r.cells" :key="j" class="c48" :class="{ mono48: i === 2 && j === 0 }" :style="{ opacity: $clicks > i ? 1 : 0, borderColor: r.col }"><span v-html="c"></span></div>
  </template>
</div>

<div v-else class="fw48"><Field grey :cards="[
  { label: 'Wout', icon: 'i-ph-ticket-bold', tone: 'wout', x: 0.22, y: 0.2 },
  { label: 'Bram', icon: 'i-ph-factory-bold', tone: 'navy', x: 0.74, y: 0.48 },
  { label: 'You', icon: 'i-ph-users-bold', tone: 'violet', x: 0.6, y: 0.8 },
]" />
</div>

<script setup>
const rows48 = [
  { n: 'Wout', role: 'data team lead', i: 'i-ph-ticket-bold', col: '#7b74b8', cells: ['pastes the spec <span class="i-ph-coffee-bold" style="display: inline-block; vertical-align: -0.15em"></span>', 'the agent', 'nothing, until the board', '<b>live</b>: his row on your board'] },
  { n: 'Bram', role: 'platform engineer', i: 'i-ph-factory-bold', col: '#080635', cells: ['starts a fixed pipeline', 'the agent', 'automatic checks, a second agent<div class="nh48">no human review</div>', '<b>recorded</b>: in the debrief'] },
  { n: 'You', role: 'data engineer', i: 'i-ph-users-bold', col: '#543edc', cells: ['@explain @grill @implement', '<b>you</b>', '<b>you</b>, every step', 'your row'] },
]
</script>

<div class="bet48" :style="{ opacity: $clicks >= 4 ? 1 : 0 }">
  <div class="cap48">ON PAPER</div>
  <div style="font-size: 1.5rem; line-height: 1.3; font-weight: 700; color: var(--dm-navy); margin-top: 0.4rem">Whose code would you rather inherit?</div>
  <div class="flex gap-4" style="margin-top: 1.6rem">
    <div v-for="c in [{ n: 'Wout', i: 'i-ph-ticket-bold', col: '#7b74b8', r: -2, y: 0 }, { n: 'Bram', i: 'i-ph-factory-bold', col: '#080635', r: 1.5, y: 1.1 }, { n: 'You', i: 'i-ph-users-bold', col: '#543edc', r: -1, y: 0.4 }]" :key="c.n" class="bc48" :style="{ transform: `translateY(${c.y}rem) rotate(${c.r}deg)`, borderColor: c.col }">
      <div class="flex items-center justify-center gap-2 font-bold" :style="{ color: c.col, fontSize: '1.05rem' }"><span :class="c.i"></span>{{ c.n }}</div>
      <div class="rk48"></div>
    </div>
  </div>
</div>

<style>
.fw48 { position: relative; width: 52%; }
.t48 { display: grid; grid-template-columns: 9.5rem repeat(4, 1fr); gap: 0.6rem 0.8rem; margin-top: 1.2rem; align-content: start; }
.hd48 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.1em; text-transform: uppercase; color: var(--dm-purple); border-bottom: 2px solid var(--dm-lavender); padding-bottom: 0.3rem; }
.who48 { display: flex; align-items: center; gap: 0.6rem; font-weight: 700; transition: opacity 0.3s; }
.role48 { font-size: 0.8rem; font-weight: 400; color: #8a88a3; }
.c48 { display: flex; flex-direction: column; justify-content: center; border-left: 3px solid; background: #f7f7fa; border-radius: 0 6px 6px 0; padding: 0.45rem 0.7rem; font-size: 0.95rem; line-height: 1.35; color: var(--dm-navy); transition: opacity 0.3s; }
:deep(.c48 b) { color: inherit; }
.mono48 { font-family: ui-monospace, Menlo, monospace; font-size: 0.9rem; color: #543edc; }
:deep(.nh48) { margin-top: 0.3rem; width: fit-content; font-size: 0.75rem; background: #ececf0; color: var(--dm-muted); border-radius: 8px; padding: 0.1rem 0.5rem; }
.bet48 { position: absolute; right: 2.5rem; top: 5.6rem; width: 42%; transition: opacity 0.4s; }
.cap48 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.bc48 { flex: 1; background: #fff; border: 2px solid; border-radius: 8px; padding: 0.6rem 0.5rem 0.8rem; box-shadow: 0 2px 6px rgba(8, 6, 53, 0.08); }
.rk48 { width: 2.6rem; height: 2.6rem; margin: 0.6rem auto 0; border: 2px dashed #b4b2c6; border-radius: 6px; }
:deep(.fd-card.dashed) { max-width: 11rem; }
</style>

<!--
Three colleagues build this same tool with an agent. Read each row the same way: what they type, who decides the design, what checks the work, and where you'll see the result.

[click] Wout, the data team lead: "Paste the spec in, go get a coffee." He pastes the spec, and the agent decides everything. Nothing checks it until the board scores it. Wout runs live, next to you: make oneshot starts his agent, and his row lands on your board.

[click] Bram, the platform engineer: "Agents are fine. Agents without a pipeline aren't." He starts a fixed pipeline. The agent still decides the design, but it has to pass automatic checks at every step, and a second agent with a clean desk reviews the work. No person reviewed it in our run. Bram ran before the course, in our dry run; you see his result in the debrief.

[click] And you: "I'll sit next to mine." You run the loop you'll see in a minute: explain, grill, implement. You decide the design in the grilling, the agent types, and you check each step. That's your row.

[click] Put them on the field from this morning: across, checks that run without you; up, how well it's written down. Wout low and left, Bram to the right, you high up. You pay in minutes, Wout's next colleague pays in erosion, and Bram paid up front, in checks. And it's per change: one team works in all three ways in the same week.

Now, before you start, a bet, on paper. After three checkpoints, whose code would you rather inherit: Wout's, Bram's, or your own? Write your ranking down. Hands up: who has their own first? Bram's? Wout's? I'm writing the room's answers on the whiteboard, and we come back to them in the debrief. Now, let's get your machine ready.

VERIFY: positions on the field are a judgement, not a measurement; check them with the exercise's author. The Bram quote, the Wout coffee line and "Wout runs twice" are persona text; confirm they match the dry run.
-->
