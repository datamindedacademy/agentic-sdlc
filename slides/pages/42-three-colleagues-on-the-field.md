---
layout: default
outline: 42
tag: 'Easy to change'
clicks: 3
---

# Three colleagues on the field

<div style="position: relative; width: 80%; margin: 0 auto"><Field grey :cards="[
  { label: 'Wout', icon: 'i-ph-ticket-bold', tone: 'wout', note: 'few decisions, checks only at the end', x: 0.22, y: 0.2 },
  { label: 'Bram', icon: 'i-ph-factory-bold', tone: 'navy', note: 'gates at every step', x: 0.74, y: 0.48 },
  { label: 'You', icon: 'i-ph-users-bold', tone: 'violet', note: 'you decide, it types', x: 0.6, y: 0.8 },
].slice(0, $clicks)" />
<div v-click="2" style="position: absolute; left: 76.2%; top: 56.5%; transform: translateX(-50%); white-space: nowrap; font-size: 0.85rem; line-height: 1.3; text-align: center; background: #ececf0; color: var(--dm-muted); border-radius: 10px; padding: 0.25rem 0.8rem">agent review only<br>no human review</div>
</div>

<style>
:deep(.fd-card.dashed) { max-width: 11rem; }
</style>

<!--
Three colleagues build this tool, and you know the field from the first part: across, checks that run without you; up, decisions made on purpose. Up is what you decided on purpose, across is what checks itself: that's the sentence from the end of the first part, drawn.

[click] Wout, the data team lead: "Paste the spec in, go get a coffee." One prompt per checkpoint, no notes on the desk, no review. Few decisions made on purpose, and the only check comes at the end, when the board scores it. So he sits low and to the left, drawn dashed. Wout's run happens next to yours now, and its row lands on your board.

[click] Bram, the platform engineer: "Agents are fine. Agents without a pipeline aren't." Fixed steps, notes on the desk, automatic checks the agent has to pass at every step, and a second agent, one that didn't write the code, that reviews it. In our measured run no person reviewed the work, so his card carries that chip. He sits to the right. Bram's run is the one we did before the course. Wout runs twice: next to you today, and once in our dry run before the course, alongside Bram.

[click] And you: "I'll sit next to mine." You make the decisions with the agent, it types, and you check each step. High up, and as far right as your own checks reach. Wout and Bram both hand it all over. The difference is what's in place first. That's the trade-off from the start of this part: you pay in minutes, Wout's next colleague pays in erosion, and Bram paid up front, in checks that run on every change. And remember from the first part that it's per change: one team works in all three ways in the same week. Before you start, one bet.

TODO: Positions on the field are a judgement, not a measurement; check them with the exercise's author.
-->
