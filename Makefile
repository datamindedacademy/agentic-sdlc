TRACK ?= db
export TRACK HARNESS MODEL ONESHOT_HARNESS ONESHOT_MODEL ONESHOT_PROMPT CHECKPOINTS

.PHONY: help doctor start next score oneshot reset board status check superpowers egm pstack speckit arete

help:
	@python3 course/course.py

doctor:  ## check model access (OPENROUTER_API_KEY or your own login) with a one-line prompt
	@python3 course/course.py doctor

start:   ## set up exercise/$(TRACK)/ and hand out checkpoint 1
	@python3 course/course.py start

next:    ## hand out the next checkpoint (score first)
	@python3 course/course.py next

score:   ## hidden tests + erosion/verbosity for your run and the one-shot run
	@python3 course/course.py score

oneshot: ## one-shot baseline in the background (ONESHOT_HARNESS, ONESHOT_MODEL, CHECKPOINTS)
	@python3 course/course.py oneshot

reset:   ## throw away exercise/$(TRACK)/ and its progress
	@python3 course/course.py reset

board:
	@python3 course/course.py board

status:
	@python3 course/course.py status

check:   ## what CI runs: lint + your own tests
	@[ -d exercise ] || { echo "no exercise/ yet: run make start"; exit 0; }; uvx ruff check exercise
	@[ -d exercise ] || exit 0; for d in exercise/*/; do [ -d "$$d/tests" ] || continue; echo "== $$d"; (cd $$d && uvx pytest tests -q) ; rc=$$?; [ $$rc -eq 0 ] || [ $$rc -eq 5 ] || exit $$rc; done

superpowers egm pstack speckit arete:  ## install another flow for this project (default: Matt Pocock's skills, already here)
	@python3 course/course.py flow $@
