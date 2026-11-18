---
layout: default
outline: 48
tag: 'The exercise'
clicks: 4
---

# Three colleagues, and your bet

<div class="fw48" :class="{ small: $clicks >= 4, 'dg-dim': $clicks >= 4 }"><Field grey :cards="[
  { label: 'Wout', icon: 'i-ph-ticket-bold', tone: 'wout', note: 'little written down, checks only at the end', x: 0.22, y: 0.2 },
  { label: 'Bram', icon: 'i-ph-factory-bold', tone: 'navy', note: 'gates at every step', x: 0.74, y: 0.48 },
  { label: 'You', icon: 'i-ph-users-bold', tone: 'violet', note: 'you decide, it types', x: 0.6, y: 0.8 },
].slice(0, Math.min($clicks, 3)).map(c => $clicks >= 4 ? { ...c, note: undefined } : c)" />
<div class="chip48" :style="{ opacity: $clicks >= 2 && $clicks < 4 ? 1 : 0 }">agent review only<br>no human review</div>
</div>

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
.fw48 { position: relative; width: 70%; margin: 0 auto; transition: all 0.5s; }
.fw48.small { width: 52%; margin-left: 0; }
.chip48 { position: absolute; left: 76.2%; top: 56.5%; transform: translateX(-50%); white-space: nowrap; font-size: 0.85rem; line-height: 1.3; text-align: center; background: #ececf0; color: var(--dm-muted); border-radius: 10px; padding: 0.25rem 0.8rem; transition: opacity 0.3s; }
.bet48 { position: absolute; right: 0; top: 5.6rem; width: 42%; transition: opacity 0.4s; }
.cap48 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.bc48 { flex: 1; background: #fff; border: 2px solid; border-radius: 8px; padding: 0.6rem 0.5rem 0.8rem; box-shadow: 0 2px 6px rgba(8, 6, 53, 0.08); }
.rk48 { width: 2.6rem; height: 2.6rem; margin: 0.6rem auto 0; border: 2px dashed #b4b2c6; border-radius: 6px; }
:deep(.fd-card.dashed) { max-width: 11rem; }
</style>

<!--
Three colleagues build this tool, and you know the field from this morning: across, checks that run without you; up, how well it's written down. That's the sentence of the day, drawn.

[click] Wout, the data team lead: "Paste the spec in, go get a coffee." One prompt per checkpoint, no notes on the desk, no review. Little is written down, and the only check comes at the end, when the board scores it. So he sits low and to the left, drawn dashed. Wout's run happens next to yours now, and its row lands on your board.

[click] Bram, the platform engineer: "Agents are fine. Agents without a pipeline aren't." Fixed steps, an instruction file on the desk, automatic checks the agent has to pass at every step, and a second agent with a clean desk that reviews the work. In our measured run no person reviewed it, so his card carries that chip. He sits to the right. Bram's run comes from our dry run before the course; Wout ran there too, alongside him.

[click] And you: "I'll sit next to mine." You make the decisions with the agent and write them down, it types, and you check each step. High up, and as far right as your own checks reach. Wout and Bram both hand the writing over; only Bram's run checks it. That's the trade-off from the start of this part: you pay in minutes, Wout's next colleague pays in erosion, and Bram paid up front, in checks that run on every change. And remember from this morning that it's per change: one team works in all three ways in the same week.

[click] Before you start, a bet, on paper. After three checkpoints, whose code would you rather inherit: Wout's, Bram's, or your own? Write your ranking down. Hands up: who has their own first? Bram's? Wout's? I'm writing the room's answers on the whiteboard, and we come back to them in the debrief. Now, let's get your machine ready.

VERIFY: positions on the field are a judgement, not a measurement; check them with the exercise's author. The Bram quote, the Wout coffee line and "Wout runs twice" are persona text; confirm they match the dry run.
-->
