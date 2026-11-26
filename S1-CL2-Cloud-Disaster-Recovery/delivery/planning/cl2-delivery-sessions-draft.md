# S1-CL2 Cloud Disaster Recovery — session scaffold (DRAFT)

**Status:** DRAFT working scaffold, 2026-09-09. First-pass mapping of *time available* against *time
needed* for the Term 2 2026 intake. Nothing here is locked in. Produced before CL3's equivalent; the two
will be reconciled and consolidated into one timetable once CL3 is mapped.

## Structure

- **Term 2 begins the week of Mon 5 October 2026**; all teaching and assessment is planned to complete by
  **Fri 27 November 2026** — **8 teaching weeks**.
- **3 sessions/week × 3h = 24 sessions / 72 hours** in the planned term:
  **Thursday AM (9am–12pm)**, **Thursday PM (1pm–4pm)**, **Friday AM (9am–12pm)**.
- **Two further weeks are held as EMERGENCY CONTINGENCY** — w/c **30 Nov** and w/c **7 Dec** (6 sessions
  / 18h). These are **not part of the plan and are not expected to be used.** They exist only for a
  serious disruption. The intent is to finish by 27 November with contingency to spare.
- **No public holidays fall on any Thursday or Friday session**, in the teaching weeks or the emergency
  weeks. AFL Grand Final Friday is 25 Sep 2026 (before term); Melbourne Cup is Tue 3 Nov 2026 (a
  Tuesday); the Christmas holidays fall after the last emergency session. All 30 slots are live.
- **No onboarding session.** CL2 starts mid-semester with a cohort already onboarded in CL1, so the
  institutional orientation is not repeated; the scenario context is introduced inside Topic 1.
- **One topic per session.** Some topics will run short and some long — that is expected, and is what
  the in-term contingency sessions absorb.

## The allocation

| Block | Sessions | Hours |
|---|---|---|
| Teaching topics T1–T9, one per session | 9 | 27 |
| **AT1** — Design, DR Plan, Presentation (2 weeks) | 6 | 18 |
| **AT2** — Microservice + IaC build (2 weeks) | 6 | 18 |
| **Contingency** (within the term) | 3 | 9 |
| **Total planned** | **24** | **72** |
| *Emergency contingency (held, not planned)* | *6* | *18* |

The cluster falls into **four blocks of two weeks**, alternating teach → assess, which mirrors the
assessment plan's two phases (Design & Plan, then Implement).

## Session map

| # | Week | Date | Day | Session | Activity | Content |
|---|---|---|---|---|---|---|
| S1 | 1 | Thu 8 Oct | Thu | AM | teach | **T1** — Web-scale architecture design |
| S2 | 1 | Thu 8 Oct | Thu | PM | teach | **T2** — Microservice & serverless design |
| S3 | 1 | Fri 9 Oct | Fri | AM | teach | **T3** — DR: requirements & impact analysis |
| S4 | 2 | Thu 15 Oct | Thu | AM | teach | **T4** — DR: strategy & plan |
| S5 | 2 | Thu 15 Oct | Thu | PM | teach | **T5** — Presenting for approval |
| S6 | 2 | Fri 16 Oct | Fri | AM | contingency | **C1** — catch-up before AT1 |
| S7 | 3 | Thu 22 Oct | Thu | AM | assessment | **AT1 Part A** — Design |
| S8 | 3 | Thu 22 Oct | Thu | PM | assessment | **AT1 Part A** — Design |
| S9 | 3 | Fri 23 Oct | Fri | AM | assessment | **AT1 Part B** — DR Plan |
| S10 | 4 | Thu 29 Oct | Thu | AM | assessment | **AT1 Part B** — DR Plan |
| S11 | 4 | Thu 29 Oct | Thu | PM | assessment | **AT1 Part C** — Presentation + verbal questions |
| S12 | 4 | Fri 30 Oct | Fri | AM | assessment | **AT1 Part C** — Presentation + verbal questions |
| S13 | 5 | Thu 5 Nov | Thu | AM | teach | **T6** — IaC: fundamentals & provided templates |
| S14 | 5 | Thu 5 Nov | Thu | PM | teach | **T7** — Building the microservice with your own IaC |
| S15 | 5 | Fri 6 Nov | Fri | AM | teach | **T8** — Monitoring & alarms |
| S16 | 6 | Thu 12 Nov | Thu | AM | teach | **T9** — Documenting, teardown & sign-off |
| S17 | 6 | Thu 12 Nov | Thu | PM | contingency | **C2** — catch-up before AT2 |
| S18 | 6 | Fri 13 Nov | Fri | AM | contingency | **C3** — catch-up before AT2 |
| S19 | 7 | Thu 19 Nov | Thu | AM | assessment | **AT2** — build (tasks 1–10) |
| S20 | 7 | Thu 19 Nov | Thu | PM | assessment | **AT2** — build (tasks 1–10) |
| S21 | 7 | Fri 20 Nov | Fri | AM | assessment | **AT2** — build (tasks 11–18) |
| S22 | 8 | Thu 26 Nov | Thu | AM | assessment | **AT2** — build (tasks 11–18) |
| S23 | 8 | Thu 26 Nov | Thu | PM | assessment | **AT2** — monitoring, docs (tasks 19–22) |
| S24 | 8 | **Fri 27 Nov** | Fri | AM | assessment | **AT2** — teardown, sign-off, written questions |

**↑ The cluster is planned to complete here, Friday 27 November. ↑**

### Emergency contingency — held in reserve, not planned

Available only if a serious disruption prevents completion by 27 November. **The plan does not use
these sessions and does not expect to.**

| # | Week | Date | Day | Session |
|---|---|---|---|---|
| E1 | EC1 | Thu 3 Dec | Thu | AM |
| E2 | EC1 | Thu 3 Dec | Thu | PM |
| E3 | EC1 | Fri 4 Dec | Fri | AM |
| E4 | EC2 | Thu 10 Dec | Thu | AM |
| E5 | EC2 | Thu 10 Dec | Thu | PM |
| E6 | EC2 | Fri 11 Dec | Fri | AM |

*Week commencing 14 December is not available.*

## Sequencing notes

- **T1–T5 rehearse AT1 task-for-task; T6–T9 rehearse AT2 task-for-task.** Each topic's slide plan was
  drafted from a specific range of the practice workbook, so a student finishing T5 has practised all 43
  AT1 tasks and finishing T9 has practised all 22 AT2 tasks. Practice is inside the teaching sessions —
  33 `[EX]` exercises across the nine topics — so there are no separate practice sessions.
- **AT1 must complete before T6 starts.** AT1 Part C is the design-approval gate and AT2 builds the
  design signed off there; running T6 before the approval breaks the scenario logic. The block structure
  enforces this.
- **T5 (Presenting for approval) sits immediately before the AT1 block** — it is the direct rehearsal
  for Part C.
- **Contingency is placed at the end of each teaching block**, immediately before the assessment it
  feeds. If topics run long they spill into C1 / C2 / C3 and the assessment still starts on schedule.
- **AT2 completes on the final day of the planned term**, satisfying the frame's convention that the
  final assessment lands immediately before the buffer — here, the emergency weeks.

## Open questions / TBDs

- `[TBD — needs discussion: cohort size]` — AT1 Part C is an individual presentation with verbal
  contextual questioning, so its session count scales with headcount. Two sessions (S11–S12) suits
  roughly 12–16 students at 15–20 min each. A larger cohort needs a third, taken from C1.
- `[TBD — needs discussion: contingency placement]` — C2 and C3 currently sit before AT2 (protecting the
  AT2 start date). The alternative is moving them to the end of week 8 as an in-term resit/catch-up
  buffer, which would push AT2 earlier. Trade-off: protect the assessment start, or hold in-term resit
  capacity rather than relying on the emergency weeks.
- `[TBD — needs discussion: AT internal split]` — the session-by-session split within the AT1 and AT2
  blocks is a first estimate. Whether AT2's build is supervised end-to-end in class or students finish in
  their own time will move these.
- Online/classroom mode per session is not yet assigned (a prerequisite for the formal delivery plan).

## Next step

Map CL3 the same way, then reconcile: if one cluster needs more time than it has and the other needs
less, slots can be traded between them before consolidating into a single timetable.
