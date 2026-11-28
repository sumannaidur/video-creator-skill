# Character performance review

Required for visible character actions in every applicable style and project, including reused assets. Not required for scenes without characters or deliberately abstract icons with no anatomical action. Record why not applicable. Respect the intended stylization and viewpoint rather than imposing one universal anatomy. This is an agent-executed production gate using existing local tools, not an automated anatomy recognizer or physics engine.

## Before artwork

- Establish facing, projection, near/far limbs, body proportions and joint locations. Define neck/shoulder/hip attachments, elbow/knee bend directions, wrist/ankle orientation and the actual visible hand grip and shoe sole. Front-view joint offsets are not automatically suitable for a side-view walk.
- Design key poses for anticipation, contact, action, release and recovery. For walking include support, passing, swing and stop. For sitting, show the actual seat and supported pelvis; for standing, avoid a seated-looking pose unless intended. Place the support surface, target object and body in one coordinate system.
- Determine which hand is active, what the free hand does, where weight is supported, which limbs occlude others, and which contacts are intentional. Author reachable targets and body positioning before detailed clothing or decoration. Keep the approved identity and reference look unless the requested change concerns appearance.
- Use existing rig, IK, gait, contact, attachment, performance and contour helpers when appropriate. They are mathematical building blocks, not evidence of correct anatomy. Choose joint directions and authored angle limits appropriate to character and view; do not force a target by stretching limbs or silently flipping bends.

## Validate actual anatomy and contact

For each action, sample every output frame time and critical boundaries (including immediately before/after pickup, foot plant and release); use finer sampling when needed for rapid interactions. Record sample rate and scope. Use project-local checks on the current source, with stated units and tolerances.

- Check finite geometry, preserved segment lengths, reachability, intended joint angle ranges and bend signs, continuous positions and orientations, and deterministic reseeking.
- Check actual drawn grip and sole geometry against rig anchors. A hand shape or shoe can extend beyond its mathematical anchor; confirm the visible handle is inside the grasp and shoe sole meets the support, including stroke thickness where relevant. Test actual tool tip against the independent mechanism target, and both sides of the attachment handover. A target defined from the same evaluated point is not independent evidence.
- Check joint-to-art offsets and shared seams: shoulders to torso, upper/lower limb joins, cuffs to hands, hips to trousers, ankles to shoes. Verify that contour generation succeeds AND that silhouette, depth order and overlapping geometry remain plausible. Draw legs behind the jacket hem where appropriate; do not draw all limbs over all body parts by default.
- Check ground-relative stance drift, swing clearance and support changes; examine root motion and body lean relative to supporting feet. A projected support span may serve as a diagnostic proxy, not proof of physical balance. Check object/body penetration using authored collision proxies or visual inspection; distinguish deliberate occlusion from penetration. Unsupported checks remain unreviewed, not passed.

## Render and correct without waiting for user feedback

Render a representative full-body hero pose and contact pose at adequate inspection size within the existing budget. Inspect the full low-resolution motion preview, including the actual action transitions and close framing. Use a temporary diagnostic joint/anchor overlay or enlarged crops of existing frames when useful; do not include diagnostics in the delivered film. Look for misplaced hands/feet, twisted wrists, reversed knees, disconnected shoulders/hips, clothing covering contact points, foot sliding, floating, clipping, interpenetration, stiff or implausible posture and unreadable action. A valid SVG path, zero IK error or a static contact sheet is not enough.

If a material defect is visible, identify the cause (pose/target, rig/view, artwork offset, layer order, scene staging or timing), fix that cause autonomously within the approved correction budget, then repeat affected numerical checks and inspect corrected motion. Do not just recolor the character or hide the limb with a cut. Do not ask the user to diagnose routine defects. If corrections are exhausted, motion cannot be inspected, or a critical defect remains, stop before final production with an explicitly labeled review candidate and a precise recovery action. Never claim visual acceptance from uninspected or stale frames. Respect guided approval points and separate human review.

## Evidence

Retain a project-local character-action review (for example qa/character-action-review.md or JSON) with source revision/hash, preview identity, action/time ranges, intended poses and anchors, numeric results and tolerances, actual visual observations, defects, root causes, corrections, recheck outcome and remaining limitations. Record each applicable check as passed, failed or unreviewed, with reasons for any not-applicable item. Numerical and visual results are separate. A critical failed or unreviewed item blocks the agent's character-action gate. This does not approve the asset or the film for publication.

For future productions apply the same gate even without a user reminder. Reuse the general lesson, not the clockmaker's exact geometry: identity resemblance and correct physical placement are independent requirements. Record project-specific lessons for later reviewed source reuse; do not silently modify installed package code or promote unreviewed assets.
