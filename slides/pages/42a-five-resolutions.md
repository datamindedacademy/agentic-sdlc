---
layout: default
outline: 42a
tag: 'The exercise'
clicks: 1
---

# Five resolutions before you start

<div class="res42a">
  <div v-for="r in [['Outcomes', 'output'], ['Understanding', 'speed'], ['Our own thinking', 'a model’s first draft'], ['Better work', 'easier work'], ['Improving the system', 'patching the output']]" :key="r[0]" class="row42a">
    <span class="win42a">{{ r[0] }}</span><span class="over42a">over</span><span class="lose42a">{{ r[1] }}</span>
  </div>
</div>

<div class="slop42a" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
  <div class="cap42a">SLOP</div>
  <div style="font-size: 1.25rem; font-weight: 700; color: var(--dm-navy); line-height: 1.35">Work that takes longer to review than it took to make.</div>
  <div style="margin-top: 0.5rem; color: var(--dm-muted)">Hand it to a colleague and you've dropped a slop bomb.</div>
</div>

<div style="position: absolute; bottom: 1.2rem; left: 3.5rem; font-size: 0.75rem; color: #8a88a3">After Dex Horthy's resolutions, gist.github.com/dexhorthy</div>

<style>
.res42a { margin-top: 1.6rem; display: flex; flex-direction: column; gap: 0.7rem; width: 58%; }
.row42a { display: grid; grid-template-columns: 15rem 3rem 1fr; align-items: baseline; font-size: 1.3rem; }
.win42a { font-weight: 700; color: #543edc; }
.over42a { font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; color: #8a88a3; }
.lose42a { color: #8a88a3; }
.slop42a { position: absolute; right: 3rem; top: 9rem; width: 30%; padding: 1.1rem 1.3rem; border-left: 4px solid #543edc; background: #faf9ff; border-radius: 0 8px 8px 0; transition: opacity 0.4s; }
.cap42a { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); margin-bottom: 0.4rem; }
</style>

<!--
Before we start the exercise, five resolutions. Read them left to right: the left side is what we pick, the right side is what an agent makes easy. Outcomes over output. Understanding over speed. Our own thinking over a model's first draft. Better work over easier work. Improving the system over patching the output.

The world moves fast, and none of us has this figured out. We're each relearning what we will and won't accept, and there's no single right answer. The point of these is our human role: using AI safely and responsibly, in a way that creates value and still holds up in a few years.

[click] And one word for what we're trying to avoid: slop. Slop is work that takes longer to review than it took to make. An agent makes a thousand lines in a minute; if your colleague needs an hour to check them, you didn't save time, you moved it to them. That's a slop bomb. Keep that in mind this afternoon: the board measures how easy your code is to change, and the explain test checks whether you can still review your own.

Source: Dex Horthy, resolutions gist, https://gist.github.com/dexhorthy/4cc96f01be5b1208519e75dad250a948 (the five lines and the "none of us has this figured out" paragraph). The slop definition and "slop bomb" are the speaker's own framing.
-->
