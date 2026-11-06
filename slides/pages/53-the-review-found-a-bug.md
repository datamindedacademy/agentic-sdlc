---
layout: default
outline: 53
tag: Debrief
clicks: 4
source: 'Our dry run, checkpoint 3 review'
---

# The review found a bug no hidden test caught

<!--
My favourite result. [click] At checkpoint 3 the workshop's fresh reviewer didn't only read the code, it probed it. A user and a post, then a backfill that changes the user's id. Exit code 0, committed. The post now points at a user that doesn't exist. [click] The cause: the post should have followed its user to id 99. That's what the cascade is for. But SQLite needs foreign keys off to rebuild a table, and the tool kept them off for the whole migration. So nothing moved and nothing complained. Its own check only looked at posts, not at users whose id changed. [click] None of the hidden tests caught it. [click] The fix step added one check before commit, and a test that pins it. Still 84 of 86. Green tests, wrong data: the data engineer's nightmare in one example.

Checked 2026-11-06: with only the fix line removed (`_require_no_new_violations` in runner.py), the reviewer's probe exits 0 and leaves an orphaned post, and the hidden tests still give 84/86 with the same two failures. So no hidden test detects this bug.

Sources: structured-sonnet/logs/cp3-REVIEW.md and cp3-fix.json, branch dry-run/oneshot-vs-workflow; theory-slides page 48-review-found-bug.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.3fr 1fr">
<div v-click>
<div class="panel big"><div class="panel-h"><span>reviewer probe</span><span class="tag">CHECKPOINT 3</span></div>

```text
posts.user_id -> users.id  ON UPDATE CASCADE
users: id 1          posts: user_id 1

backfill_data  users.id = 99
  exit 0, committed

users: id 99         posts: user_id 1   <- orphaned
PRAGMA foreign_key_check: violation
```

</div>
</div>
<div class="flex flex-col gap-4">
  <div v-click class="tb c auto"><div class="cap">THE CAUSE</div><h3>Foreign keys off, so the post didn't follow</h3></div>
  <div v-click class="tb v auto"><div class="cap">THE HIDDEN TESTS</div><h3>No hidden test caught it</h3></div>
  <div v-click class="tb auto"><div class="cap">THE FIX</div><h3>One check before commit, and a test</h3></div>
</div>
</div>
