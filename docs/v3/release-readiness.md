# V3 release readiness — 3.0.0-rc.1

Status: evaluation candidate, not accepted V3 or stable release. Audited baseline 23d604cec1b762a1efe01956cb07902ba427ad9c. The requirements and acceptance documents define targets, not results. Evidence below distinguishes implementations from demonstrations. No new full-suite run or Antigravity test is claimed.

## Requirements traceability

I = implemented capability (validation scope varies); P = partial or instruction-only; O = open/not demonstrated. None of these labels implies release acceptance.

| ID | State | Evidence or outstanding work |
| --- | --- | --- |
| FR-01 | I | SKILL topic-only workflow; preferences default corrected to autonomous in this candidate; explicit and saved overrides preserved. |
| FR-02 | P | Nine single-style backends; mixed-style timeline remains open. |
| FR-03 | P | Topic-specific plans and styles; complete advertising/documentary/story benchmarks open. |
| FR-04 | I | Creative direction and conditional character review. |
| FR-05 | I | Source registry, checkout and immutable versions; distinct production review open. |
| FR-06 | O | Physical 8 GB no-GPU benchmark not run. |
| FR-07 | I | preferences review modes. |
| FR-08 | I | resource probe, budget, guard and batch capture; real hardware limits remain. |
| FR-09 | I | Native portrait, landscape and square fixture renders; actual platform recomposition review open. |
| FR-10 | I | Procedural sound, profiling, gain analysis and mix preflight. |
| FR-11 | P | Inventory, cleanup plan, quarantine, restore and purge; minimal-by-default retention policy not fully integrated. |
| FR-12 | I | delivery_package minimal and editable export; publication separate. |
| FR-13 | P | Contextual lesson workflow; adherence and transfer not assured. |
| FR-14 | P | Knowledge registry and agent review; not automatic model training or auto core edits. |
| FR-15 | P | Topic-specific art direction and reusable source; dedicated saved brand profile capability not established. |
| FR-16 | I | Source asset registry and editable project source. |
| FR-17 | P | Character identity and reuse guidance; distinct production continuity review open. |
| FR-18 | I | Dialogue and multiple voice support; actual native multi-voice review open. |
| FR-19 | I | Capability preflight, creative and resource constraints. |
| FR-20 | I | Scoped budget and stop conditions; agent-executed, not automatic creative enforcement. |
| FR-21 | P | Revision seed and reference-backed migration; general reference-free localized reuse deferred. |
| FR-22 | P | Native formats and platform-specific artwork; automatic timing/narration adaptation not demonstrated. |
| FR-23 | P | External versioned knowledge store; cross-host actual transfer not validated. |
| FR-24 | P | Partial unseen-topic tests; full P040 matrix, owner artistic and low-resource hardware validation open. |
| FR-25 | I | P041.2 evidence-linked creative-plan gate; agent-executed. |
| FR-26 | I | Procedural craftsmanship and adaptive detail guidance; artistry not guaranteed. |
| FR-27 | I | Narrative and creative-direction guides. |
| FR-28 | P | Character rig/performance and dialogue tools; natural expressiveness not established. |
| FR-29 | I | Parameterized source checkout and versioning. |
| FR-30 | I | Immutable contextual lesson records and evidence review. |
| FR-31 | P | World/character continuity guidance; recurring identity and brand benchmark open. |
| FR-32 | I | Resource planning distinguishes artistic intent, hardware and agent effort. |
| FR-33 | P | Multi-shot and up to 600 s preference; complete long-form multi-sequence benchmark open. |
| FR-34 | I | Original procedural source and reuse guidance. |
| FR-35 | I | Research workflow and local artwork; host network access must be available for factual research. |
| FR-36 | P | Technical QA and separate human approval; agent review is not fully machine-enforced. |
| FR-37 | P | Five local voice routes and dialogue; translated-caption production not established. |
| FR-38 | O | Narrated path supported; complete music-led/silent workflow without forced narration not established. |
| FR-39 | P | Resource budgeting implemented; adaptive creative effort guidance and host budget validation incomplete. |
| FR-40 | I | Review candidate and publication separation; compliance requires actual review. |
| FR-41 | I | Original local procedural artwork policy and provenance gates for authorized media. |
| FR-42 | I | Checkpoints, verified recovery and safe cleanup. |

## Acceptance crosswalk

| Criteria | Current status |
| --- | --- |
| AT-01 | Technical candidate produced (ocean tides); fresh V3 host benchmark pending. |
| AT-02, AT-03, AT-06, AT-07, AT-08 | Partial: P041.2 plan pass; P041.3 geometry validated in framed Paper; P041.4 artistic action review partial. |
| AT-04, AT-05 | Registry/versioning implemented; distinct reviewed reuse evidence incomplete. |
| AT-09, AT-10 | Character and dialogue capability; owner-reviewed continuity and multi-voice performance open. |
| AT-11 | Owner Kannada listening checks passed on individual narrations; five-locale native and acoustic review incomplete. |
| AT-12, AT-13 | Open: music-led/silent and unified mixed-style delivery. |
| AT-14, AT-15, AT-16 | Knowledge tools and one measured audio lesson; independent later production and cross-host acceptance open. |
| AT-17 | Synthetic native aspect-ratio rendering passed; real artistic recomposition open. |
| AT-18 | Exact-config reuse demonstrated, reference-backed migration diagnostic; general localized reuse open. |
| AT-19, AT-20 | Open: long-form and actual 8 GB laptop. |
| AT-21, AT-22 | Bounded rendering and recovery measured on reference hardware; further real host validation needed. |
| AT-23, AT-24, AT-25 | Synthetic safe retention lifecycle and packaging; real production minimal retention not established. |
| AT-26, AT-27 | Review candidate and blocker reporting observed; no automatic artistic acceptance. |
| AT-28 | No new mandatory dependency in this candidate. |
| AT-29 | Prior focused regressions passed; full unified rerun pending. |
| AT-30 | NOT PASSED. Owner artistic score for ocean tides 50/100; P041.4 partial; no accepted complete V3 benchmark. |

## Candidate changes and boundaries

Register all top-level regression suites and explicit diagnostic helpers in run_all.py. Change only the unset review-mode default, not saved preferences. Add explicit diagnostic/placeholder evidence guidance. This does not implement the open production pipelines or machine-judge artistic quality. P041.5 standalone construction was not verified in the actual project and is not a reusable core feature. P041.6 and P041.7 remain partially addressed by existing guidance, not validated milestones.

Run repository consistency and all available suites on exact candidate source and extracted package. Missing runtimes are skips, not successes. See [Antigravity evaluation](antigravity.md). No stable release or main merge until the original acceptance gates pass or the owner explicitly approves a revised product scope; even a revised scope cannot waive truthful media, factual, rights or human review status.

## RC.2 quality-upgrade addendum (P042.9 preparation)

The above is the RC.1 baseline audit. RC.2 is a new evaluation candidate, not a stable release or a revised product scope. P042 adds contour profiles, authored transport and radial deformation, expressive stock heads, browser startup diagnostics, structured whole-preview review, marked production-policy enforcement, retained preview outputs and lesson evidence verification. The courtyard diagnostic exercises existing camera/world tools, not a new environment generator. P042.6B actual small-canvas integration run 46253623393 passed both source and package tests, using a deliberately synthetic review declaration. P042.7A and P042.8 CI were still pending when this addendum was prepared. None of the original open features (including mixed styles, silent workflow, translated captions, real 8 GB production, general localized reuse) is marked accepted by these changes. RC.1 Moon production technical success through direct Antigravity execution does not establish native activation; its provisional visual score was 33/80 reviewed points, audio and narration unreviewed. RC.2 unseen-topic complete preview and actual human artistic review remain pending. Keep the original 80/100 threshold and critical gates. No stable release, main merge or publication authorization.
