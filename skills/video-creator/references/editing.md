# Dependency-aware editing (P039.2)

Use a separate revision, never overwrite a completed parent. The read-only analyzer requires a quiescent completed parent with hash-pinned QA, delivery and full-render evidence. Run:

```
python -I scripts/edit_impact.py PROJECT EDIT_REQUEST.json
```

The request is an external JSON object with schema video-creator.edit-request, version 1, parent_inventory_sha256 (canonical SHA-256 of artifact_inventory output using cleanup_plan.pin), qa and render_evidence (project-relative ledger paths), kinds (facts, script, voice, duration, artwork, camera, action, plan, captions, sound, orientation, style, engine, metadata), optional shots (IDs), and shared_or_timing_change (false only when declared by the caller).

The analyzer reports earliest affected stage and downstream stages, upstream reuse candidates, parent pins, and advisory local shot plus adjacent transition frame ranges (half-open, conservatively padded at boundaries). Unknown kinds widen to research. Local visual changes still require full visual regeneration until isolation is independently proven; no frame reuse or mutation authorized. Sound and metadata requests identify downstream-only scope, not a guarantee that encoded packets can be reused. No proposed revision source is executed or compared yet. Existing QA, preflight and ledger safeguards remain authoritative. Keep original files and approvals intact; no publication implied.

## Independent revision creation (P039.3A)

Run python -I scripts/revision.py PARENT REQUEST.json IMPACT.json --destination EXISTING_DIRECTORY --authorize-impact-sha256 DIGEST --confirm-writers-stopped. DIGEST is cleanup_plan.pin of the exact impact JSON. The command re-analyzes the parent, verifies its inventory and copies only the original topic and eligible research/script/narration outputs, declared inputs and known auxiliary dependencies. Reuse requires matching stage fingerprints and passing pinned evidence. The new identity uses the existing project ledger, original effective configuration, fresh approvals and revision.json parent provenance. The initial implementation deliberately stops reuse before creative-plan, so later visual/audio/metadata edits may regenerate more than necessary. No frames, completed delivery or old approval records are imported. Apply new preferences through the existing reconfigure command and validate before continuing. Revision creation is not transactional: a failed fresh revision is preserved and reported, never automatically removed. No parent lock is acquired; callers must stop writers. No semantic proof of relocated embedded paths or cross-config frame reuse is supplied.

## Recorded dependency comparison (P039.3B)

New preflight reports include comparison metadata: full input pins, settings, browser, duration, shot/transition metadata and frame count. Run python -I scripts/revision_compare.py PARENT REVISION --preflight PROJECT_RELATIVE_JSON after creating the revision and passing full preflight. The report validates parent provenance and current revision/package input bytes; external paths are unresolved, never opened. Changed non-topic inputs or render properties block local candidates. A changed topic alone with an explicitly local request may retain advisory ranges, never authorization. All visual frames remain required until independent isolation proof. Old preflight reports without comparison metadata need a fresh preflight. This is a recorded dependency comparison, not complete transitive analysis or proof of pixel equality.
