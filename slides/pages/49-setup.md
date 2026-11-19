---
layout: default
outline: 49
tag: 'Setup'
clicks: 3
---

# Setup

<div class="flex items-center gap-2" style="position: absolute; top: 0.2rem; right: 0; color: var(--dm-purple); font-weight: 700; font-size: 1.2rem">
  <div class="i-ph-timer-bold text-3xl" /> 12 minutes
</div>

<div class="lead">Workspace open · log in</div>

<div class="mt-8" style="transition: opacity 0.3s" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
<div class="mb-4" style="font-size: 0.95rem; color: var(--dm-muted)"><span style="font-family: ui-monospace, Menlo, monospace">/workspaces/agentic-sdlc</span> · always from the repo root</div>
<div class="g2" style="gap: 2rem" :style="{ alignItems: $clicks >= 3 ? 'stretch' : 'start' }">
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
      <div style="white-space: pre"><span style="color: #b3a7f2">$ </span>make start   <span style="color: #8a88a3"># checkpoint 1</span></div>
      <div style="white-space: pre"><span style="color: #b3a7f2">$ </span>make oneshot <span style="color: #8a88a3"># Wout's run</span></div>
    </div>
  </div>
</div>
</div>

<!--
Setup, twelve minutes. Your Codespace, the ready-made coding workspace in your browser, has been building since the break; if it isn't open yet, open it now. For the model, log in with your Claude subscription, or add the key I give you as a secret: a setting in your account that hands the key to the environment, outside your code. The README walks you through each way.

[click] Open two terminals, and keep both at the root of the repo, the folder with the Makefile. Start the agent anywhere else and the course's helpers, and the guard that keeps later checkpoints out of reach, don't load. Terminal one is for the agent. Terminal two is for make: make runs a short named command from the Makefile, so you type one word instead of a long command.

[click] In terminal two, three commands. make doctor checks that your model answers. make start creates your exercise folder and hands out the first checkpoint. make oneshot starts Wout's run in the background; leave it alone from there.

[click] In terminal one, start your agent with its command from the README; for Claude Code that's claude. One habit for the whole exercise: a fresh session for every checkpoint. A fresh session is a new conversation that starts from zero: it remembers nothing from the last checkpoint, so it only knows the current one. Stuck? Hand up, and the README's last section has the usual fixes. Once you're set up, one more picture: the loop you'll run at every checkpoint.

Source: GitHub Docs, Codespaces secrets, https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces. README section 4 (Set up) and section 9 (When something's off).

TODO: 12 minutes assumes people started the Codespace at the end of the break slide; if org Codespace access and the model login don't allow that, setup needs its full 15. Final commands and login options once the exercise is frozen (README lists subscription login, an OpenRouter key and a subscription token; OpenCode and Copilot CLI also work).
-->
