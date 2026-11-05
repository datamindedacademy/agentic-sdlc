---
layout: default
outline: 48
tag: Debrief
---

# The review found a bug <span class="dm-accent">the hidden tests missed</span>

<!--
My favourite result.

[click] At checkpoint 3 the fresh reviewer didn't just read the code, it probed it. It set up a user and a post, ran a backfill that changed the user's id, and got exit code 0, committed. The post was left pointing at a user that no longer exists.

[click] The cause: foreign keys were switched off for the whole migration and only checked on one side.

[click] And the hidden tests, the benchmark's own, were all still green.

[click] The fix is one check before commit. That's the data engineer's nightmare in one example: green tests, wrong data. This is where the control comes from.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.3fr 1fr"><div v-click><div class="panel big"><div class="panel-h"><span>reviewer probe</span><span class="tag">CHECKPOINT 3</span></div>

```text
posts.user_id → users.id  ON UPDATE CASCADE
users: (1, ...)   posts: (1, 1)

$ migrate backfill_data users.id = 99
exit 0 · committed

users: (99, ...)   posts: (1, 1)   ← orphaned
PRAGMA foreign_key_check → 1 violation
```

</div></div><div class="flex flex-col gap-4"><div v-click class="tb c"><div class="cap">THE FINDING</div><h3>Parent-side integrity never checked</h3><p>FKs off for the whole migration; only the child side checked.</p></div><div v-click class="tb "><div class="cap">THE HIDDEN TESTS</div><h3>Still all green</h3><p>84 of 86 passing. Nothing looked at this.</p></div><div v-click class="tb v"><div class="cap">THE FIX</div><h3>One check before COMMIT</h3><p><code>foreign_key_check</code> before commit, plus a test.</p></div></div></div>
