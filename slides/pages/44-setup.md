---
layout: default
outline: 44
tag: 'Setup'
clicks: 3
---

# Setup

<div style="position: absolute; top: 0.2rem; right: 0; display: flex; align-items: center; gap: 0.4rem; color: var(--dm-purple); font-weight: 700; font-size: 1.2rem">
<svg viewBox="0 0 40 40" style="width: 2.4rem; height: 2.4rem"><circle cx="20" cy="22" r="15" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2.5"/><path d="M20 22 V7 A15 15 0 0 1 35 22 Z" style="fill:#543edc"/><path d="M16 3 H24" style="stroke:#543edc;stroke-width:2.5;stroke-linecap:round"/></svg>15 min
</div>

<div class="lead">Open the course environment · log in</div>

<div class="mt-8" style="transition: opacity 0.3s" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
<div class="mb-4" style="font-size: 0.95rem; color: var(--dm-muted)"><span style="font-family: ui-monospace, Menlo, monospace">/workspaces/agentic-sdlc</span> · always from the repo root</div>
<div class="g2" style="gap: 2rem; align-items: start">
  <div style="border-radius: 8px; overflow: hidden; background: #080635">
    <div style="background: #1d1a4d; color: #fff; font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; padding: 0.4rem 0.9rem">1 · agent</div>
    <div v-show="$clicks >= 3" style="padding: 1rem 1rem; font-family: ui-monospace, Menlo, monospace; font-size: 1.05rem; color: #fff">
      <div style="white-space: pre"><span style="color: #b3a7f2">$ </span><span style="color: #b4b2c6">&lt;start your agent&gt;</span>  <span style="color: #8a88a3"># README</span></div>
      <div class="mt-4"><span style="background: #543edc; color: #fff; border-radius: 999px; padding: 0.2rem 0.75rem; font-family: 'DM Sans', sans-serif; font-weight: 700; font-size: 0.85rem">fresh session every checkpoint</span></div>
    </div>
  </div>
  <div style="border-radius: 8px; overflow: hidden; background: #080635">
    <div style="background: #1d1a4d; color: #fff; font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; padding: 0.4rem 0.9rem">2 · make</div>
    <div v-show="$clicks >= 2" style="padding: 1rem 1rem; font-family: ui-monospace, Menlo, monospace; font-size: 1.05rem; color: #fff; line-height: 1.7">
      <div style="white-space: pre"><span style="color: #b3a7f2">$ </span>make doctor  <span style="color: #8a88a3"># model answers</span></div>
      <div style="white-space: pre"><span style="color: #b3a7f2">$ </span>make oneshot <span style="color: #8a88a3"># Wout's run</span></div>
    </div>
  </div>
</div>
</div>

<!--
Setup, fifteen minutes. Open the Codespace, a ready-made coding environment in your browser. For the model, log in with your Claude subscription, or add the key I give you as a secret: a setting in your account that hands the key to the environment, outside your code. The README walks you through each way.

[click] Open two terminals, and keep both at the root of the repo, the folder with the Makefile. Start the agent anywhere else and the course's helpers, and the guard that keeps later checkpoints out of reach, don't load. Terminal one is for the agent. Terminal two is for make: make runs a short named command from the Makefile, so you type one word instead of a long command.

[click] In terminal two, two commands. make doctor checks that your model answers. make oneshot starts Wout's run in the background; leave it alone from there.

[click] In terminal one, start your agent with its command from the README; for Claude Code that's claude. One habit for the whole exercise: a fresh session for every checkpoint. A fresh session is a new conversation that starts from zero: it remembers nothing from the last checkpoint, so it only knows the current one. Stuck? Hand up, and the README's last section has the usual fixes. While you set up, one question: what will your agent know when it starts?

TODO: Final commands and login options once the exercise is frozen (README currently lists subscription login, an OpenRouter key and a subscription token; OpenCode and Copilot CLI also work). README section 4 (Set up) and section 9 (When something's off).
-->
