# Dependency-aware editing (P039.2)

Use a separate revision, never overwrite a completed parent. The read-only analyzer requires a quiescent completed parent with hash-pinned QA, delivery and full-render evidence. Run:

```
python -I scripts/edit_impact.py PROJECT EDIT_REQUEST.json
```

The request is an external JSON object with schema video-creator.edit-request, version 1, parent_inventory_sha256 (canonical SHA-256 of artifact_inventory output using cleanup_plan.pin), qa and render_evidence (project-relative ledger paths), kinds (facts, script, voice, duration, artwork, camera, action, plan, captions, sound, orientation, style, engine, metadata), optional shots (IDs), and shared_or_timing_change (false only when declared by the caller).

The analyzer reports earliest affected stage and downstream stages, upstream reuse candidates, parent pins, and advisory local shot plus adjacent transition frame ranges (half-open, conservatively padded at boundaries). Unknown kinds widen to research. Local visual changes still require full visual regeneration until isolation is independently proven; no frame reuse or mutation authorized. Sound and metadata requests identify downstream-only scope, not a guarantee that encoded packets can be reused. No proposed revision source is executed or compared yet. Existing QA, preflight and ledger safeguards remain authoritative. Keep original files and approvals intact; no publication implied.
