---
layout: default
outline: 42a
tag: 'The exercise'
clicks: 1
---

# Before we start

<div v-if="$clicks < 1" style="margin-top: 2.6rem">
  <div class="cap42a">FIVE RESOLUTIONS</div>
  <div class="res42a">
    <p v-for="r in [['Outcomes', 'output'], ['Understanding', 'speed'], ['Our own thinking', 'a model’s first draft'], ['Better work', 'easier work'], ['Improving the system', 'patching the output']]" :key="r[0]"><b>{{ r[0] }}</b> over {{ r[1] }}</p>
  </div>
  <div class="src42a">After Dex Horthy’s resolutions for working with AI</div>
</div>

<div v-else style="margin-top: 3.4rem; max-width: 62%">
  <div class="cap42a">SLOP</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Work that takes longer to review than it took to make.</p>
  <p style="font-size: 1.25rem; margin-top: 1.4rem; color: var(--dm-navy)">Hand it to a colleague, and you’ve dropped a slop bomb.</p>
</div>

<style>
.cap42a { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.res42a { margin-top: 0.8rem; }
.res42a p { margin: 0.55rem 0 0; font-size: 1.6rem; line-height: 1.3; color: #8a88a3; }
.res42a b { color: var(--dm-navy); }
.src42a { margin-top: 1.6rem; font-size: 0.8rem; color: #8a88a3; }
</style>

<!--
Before we start the exercise, five resolutions. Read them left to right: the left side is what we pick, the right side is what an agent makes easy. Outcomes over output. Understanding over speed. Our own thinking over a model's first draft. Better work over easier work. Improving the system over patching the output.

The world moves fast, and none of us has this figured out. We're each relearning what we will and won't accept, and there's no single right answer. The point of these is our human role: using AI safely and responsibly, in a way that creates value and still holds up in a few years.

[click] And one word for what we're trying to avoid: slop. Slop is work that takes longer to review than it took to make. An agent makes a thousand lines in a minute; if your colleague needs an hour to check them, you didn't save time, you moved it to them. That's a slop bomb. Keep that in mind this afternoon: the board measures how easy your code is to change, and the explain test checks whether you can still review your own.

Source: Dex Horthy, resolutions gist, https://gist.github.com/dexhorthy/4cc96f01be5b1208519e75dad250a948 (the five lines and the "none of us has this figured out" paragraph). The slop definition and "slop bomb" are the speaker's own framing.
-->
