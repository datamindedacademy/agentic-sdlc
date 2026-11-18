---
layout: default
outline: 58
tag: 'Who reviews'
practice: true
clicks: 3
source: 'Our dry run, Nov 2026, one run each'
---

# A review is a list of claims, and you decide

<div v-if="$clicks < 3" style="width: 84%; margin: 3.5rem auto 0; border: 1.5px solid var(--dm-lilac); border-radius: 8px; overflow: hidden; background: #fff">
  <div style="padding: 0.5rem 1.2rem; background: var(--dm-surface); font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; letter-spacing: 0.08em; color: var(--dm-muted)">REVIEW.md · checkpoint 1</div>
  <div style="padding: 1rem 1.2rem 1.2rem; font-family: ui-monospace, Menlo, monospace; font-size: 1.1rem; line-height: 1.45">
    <div class="rv" :class="{ on: $clicks === 1, off: $clicks === 2 }"><span><b>1.</b> Unhashable <code>type</code> crashes with a traceback.</span><span v-click="1"><span class="stamp" :class="{ done: $clicks >= 2 }">fix now · + test</span></span></div>
    <div class="rv" :class="{ on: $clicks === 1, off: $clicks === 2 }"><span><b>2.</b> Oversized <code>version</code> crashes with a traceback.</span><span v-click="1"><span class="stamp" :class="{ done: $clicks >= 2 }">fix now · + test</span></span></div>
    <div class="rv" :class="{ on: $clicks === 2, off: $clicks === 1 }"><span><b>3.</b> <code>drop_column</code> can generate invalid SQL.</span><span v-click="2" style="display: inline-flex; gap: 0.5rem"><span class="stamp">fix now</span><span class="stamp">reject its fix</span></span></div>
  </div>
</div>
<div v-if="$clicks === 2" class="ovr"><b>overreach:</b> right bug, wrong fix</div>

<div v-else-if="$clicks >= 3" style="width: 84%; margin: 3.5rem auto 0; font-size: 1.15rem">
  <Checklist :show="4" :active="[3]" />
</div>

<style>
.rv { display: flex; align-items: center; justify-content: space-between; gap: 1rem; min-height: 3.2rem; padding: 0.45rem 0.6rem; border-radius: 6px; border-left: 4px solid transparent; transition: all 0.3s; color: var(--dm-navy); }
.rv.on { background: var(--dm-authentic); border-left-color: var(--dm-purple); }
.rv.off, .rv.off code { color: #b4b2c6; }
.rv code { font-size: 0.95em; }
.stamp { display: inline-block; white-space: nowrap; padding: 0.2rem 0.8rem; border-radius: 999px; border: 2px solid var(--dm-purple); color: var(--dm-purple); font-family: 'DM Sans', Arial, sans-serif; font-size: 0.95rem; font-weight: 700; background: #fff; transition: all 0.3s; }
.stamp.done { border-color: #b4b2c6; color: #b4b2c6; }
.ovr { width: 84%; margin: 0.8rem auto 0; text-align: right; font-size: 1.05rem; color: var(--dm-navy); }
</style>

<!--
A real review from Bram's run in our dry run, checkpoint 1. Every finding is a claim, and for each one you decide: fix it now, or reject it with a reason. That's triage.

[click] Fix now: the tool crashed on a bad column type, and on an oversized version number. A traceback is the wall of error text Python prints when it crashes; the tool should have said that type isn't allowed. Both fixed, each with a test.

[click] Finding three is a real bug: dropping a column could write SQL that fails. But the fix the reviewer suggested wouldn't work, because the table it relied on stays empty until the first insert. So the bug got fixed another way, and its fix was rejected, with the reason written down. That's what overreach looks like: a good finding with a confident fix that's wrong. Take every comment as written and you'd ship code that looks fixed and isn't. The second cook is right that it's too salty, and wrong that lemon fixes it. In Bram's run the fix step made this call on its own. In yours, you make it: it's still your plate.

[click] That's the third question: the undo was one yes, a fresh reviewer is another. Is the check independent of whoever wrote the code? The hidden tests and a person who didn't write it are yeses too. And a person still decides what ships: that's the triage you just did.

TODO: Keep finding 16 (the foreign-key check) off the slide; it gives away the reveal in the debrief.
-->
