# The Zending story

### Thirty-eight depots, thirty-eight databases, and one bet

You build the same tool in every checkpoint of this exercise. The story explains why it exists and who's waiting for it. Each checkpoint comes with a new act (`exercise/<track>/specs/act_N.md`), handed out together with the spec. Read the act first, then the spec: the act tells you what matters, the spec is the contract the hidden tests check.

---

## The company

**Zending** is a Ghent parcel-delivery scale-up. 38 depots, 900 drivers, about 120,000 parcels a day.

Every depot runs a small box with a **SQLite database**. The drivers' handheld scanners write into it all day: parcels in, parcels out, routes, delivery windows. A local database is on purpose: half the depots sit on industrial estates where the internet drops several times a day, and a scanner that can't scan stops a whole van. Every night each depot syncs to the data warehouse at HQ, where the data team builds everything from route planning to invoicing.

Changing the depot schema is the weak spot. Today somebody SSHes into each box and runs `sqlite3` by hand, working from a wiki page. Last month the Mechelen box got the same script twice, Hasselt never got it at all, and the warehouse load failed for a week before anyone found out why.

## The people

- **You.** Data engineer, three weeks into the job. You have a coding agent and a repo with an `AGENTS.md`, a few skills and a CI pipeline.
- **Wout.** Data team lead. Pragmatic, impatient, and convinced that agents turned this kind of tool into a one-prompt job. *"Paste the spec in, go get a coffee."*
- **Lien.** Head of depot operations. Not technical, very precise, and the first to hear when a depot can't scan. She's the one who sends the requests.
- **Fatima.** Finance controller. Matches every invoice to parcels and routes. If the numbers don't add up, she will find it, and she will find you.
- **Bram.** Platform engineer, on call this month. Appears on a Friday evening. Nobody is happy about why.

## The bet

On your first day with the tool, Wout makes you an offer.

> **Wout:** "Tell you what. I'll paste each spec into an agent, one prompt, no fiddling, and let it run. You do your thing with your design docs and your reviews. Friday we look at whose version we'd rather maintain."

That's `make oneshot`: Wout's agent, running in the background on the same spec. `make score` puts both versions on the board after every checkpoint. The hidden tests are the depot's acceptance tests. Erosion, verbosity and churn are what the person who maintains the tool after you inherits.

Whoever wins, the depots need the tool. Lien's first message is already in.
