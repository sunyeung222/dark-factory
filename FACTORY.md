# FACTORY.md — how this factory works

## Organisation

Four coding-agent seats work in one BAND Desktop room. Each seat is an
OpenCode runtime instance with its own mandate file (see `mandates/`); seats
share the runtime and the model, and differ only in mandate. Work moves by
@mention handoffs in the room, tracked on the room's work board.

```
            job posting (task text, pasted into the room)
                              |
                          FOREMAN  ---- plan: stages, owners, done-conditions
                         /    |    \
                   BUILDER  VERIFIER  INTEGRATOR
                      |        ^          |
                      +-- handoff + checks +
                      |                   |
                      +---- clean-container verification ----+
```

## The loop

1. **Plan.** The foreman reads the job and posts a staged plan: ordered work
   items, an owner seat for each, and a testable done-condition per item.
   Riskiest unknowns are scheduled first; a runnable skeleton precedes polish.
2. **Build.** The builder implements one work item at a time, keeping the
   project startable at every step, then hands off in the room with what
   changed and how to run it.
3. **Verify.** The verifier writes checks from the job text — not from the
   implementation — runs the full suite including earlier-stage regressions,
   and posts pass, or fail with a minimal reproduction.
4. **Integrate.** The integrator packages from the first skeleton onward:
   pinned dependencies, README, container definition. Final acceptance is a
   stranger test: fresh clone, README only, clean container, no network.
5. **Arbitrate.** Disagreements and stalls (two failed attempts) go to the
   foreman, whose decision is recorded in the room. No human steers the run.

## Design choices

- **Generic mandates.** Mandates describe roles, handoffs, and refusal rules
  only. They name no task detail, so the same factory can take a different
  job unchanged. Task specifics live exclusively in the room's job posting.
- **Small model, strong process.** All seats run a small, inexpensive model.
  The bet of this factory is that staged planning, independent verification,
  and early packaging beat raw model size on a fixed task with real tests.
- **Evidence over claims.** A stage is done when the verifier's checks pass
  and the output is in the room — never on a seat's say-so. The room export
  in `room-export/` is the audit trail, failures included.
- **No secrets in the repo.** Model access is injected through environment
  variables at runtime; nothing credential-shaped is committed.

## Reused work

BAND Desktop + CLI (platform), OpenCode (seat runtime), Gemini 3.5
Flash-Lite (seat model). Mandates, factory organisation, and the application
in `app/` are original to this entry, written for this hackathon. The band
design (seats and mandates) was prepared before kick-off, as the rules
allow; the submitted run starts at kick-off.
