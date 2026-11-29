# Antigravity evaluation — V3 candidate

Host-specific instructions. RC.1 direct workflow execution and local Mithi discovery were demonstrated by the Moon production; native slash activation and artistic acceptance remain unverified. The P042 quality changes must be tested from a newly built exact package, not the earlier RC.1 installation. Google documentation: https://antigravity.google/docs/skills (workspace skills under .agents/skills, global under ~/.gemini/config/skills, explicit slash invocation). Use a fresh workspace so old releases cannot be selected accidentally. Do not use Claude or Codex.

## Build and install without an agent

After CI succeeds for the exact RC.2 commit, use the `tested-skill-package` Actions artifact from that run (contains the inner skill ZIP and its SHA-256 file), or build the identical version locally from the verified commit. The CI package uses the date 2026-11-29. Never install over the RC.1 workspace.

From a clean candidate checkout in PowerShell (replace the workspace path as needed):
```powershell
git fetch origin
git switch dev
git merge --ff-only origin/dev
git status --short
python tools/check_repository.py
python tools/build_release.py --source skills/video-creator --date 2026-11-29 --out release-v3-rc2
$workspace = 'D:\video-creator-v3-rc2-test'
$dest = Join-Path $workspace '.agents\skills'
if (Test-Path (Join-Path $dest 'video-creator')) { throw 'Choose a fresh workspace; do not overwrite an installed skill' }
New-Item -ItemType Directory -Force $dest | Out-Null
Expand-Archive -LiteralPath .\release-v3-rc2\video-creator-v3.0.0-rc.2.zip -DestinationPath $dest
Get-FileHash .\release-v3-rc2\video-creator-v3.0.0-rc.2.zip -Algorithm SHA256
```
Compare the hash to the builder's .sha256 file. The deterministic builder refuses an existing archive; reuse only a verified exact archive or choose a new output directory. Do not install or replace runtimes. The existing shared preferences, local models and runtime configurations are outside the skill.

## Full regression (no agent credits)

Run from a disposable directory outside the repo or installed package. Set a valid package path:
```powershell
$pkg = 'D:\video-creator-v3-rc2-test\.agents\skills\video-creator'
$work = Join-Path $env:TEMP ('vc-v3-tests-' + [guid]::NewGuid())
New-Item -ItemType Directory $work | Out-Null
Push-Location $work
try {
  python "$pkg\scripts\tests\run_all.py" --list
  if ($LASTEXITCODE -ne 0) { throw 'Registry check failed' }
  python "$pkg\scripts\tests\run_all.py" --only core,node,browser,ffmpeg --json "$work\results.json"
  if ($LASTEXITCODE -ne 0) { throw 'Regression failed' }
} finally { Pop-Location }
```
Review individual skipped checks; run available runtime suites separately with explicit runtime if discovery fails. Runtime suites currently cover Kokoro; Mithi real synthesis and native review need production evidence. Run the same runner against the repo package to check source and extracted distribution. Do not run multiple heavy suites concurrently.

## Native host test

Open the fresh workspace in Antigravity, refresh skill discovery or start a fresh session. Explicitly invoke `/video-creator Create a Paper Explainer about <fresh topic>.` Confirm the displayed skill path and version 3.0.0-rc.2. Record exact checkout commit, package hash, discovered skill path, activation evidence and actual host capabilities. If native slash invocation is unavailable on the selected surface, explicitly load SKILL.md and record direct invocation rather than native success.

Run doctor and preferences checks in the actual Antigravity environment. Choose a language only if necessary; preserve saved settings. No new dependencies or voice substitutions. Use the topic-only prompt without an authored storyboard. If guided review is saved, honor it. Keep the creative and physical review gates and stop on unresolved failures. Only an owner-authorized Full HD export after preflight and complete reviewed preview can count toward release acceptance. Native language, rights and artistic approval stay separate. Do not publish the candidate automatically.

## P042.9 quality benchmark (after candidate CI passes)

Choose a fresh topic at test time. Use only the topic and requested style in the prompt. Do not supply an example scene, desired camera path, asset list, duration or language override unless genuinely requested. Verify the actual loaded SKILL.md and package hash, preserve saved preferences and record the invocation route. The new skill must initialize with --production; an old/unmarked project is not a valid test of the new policy. Test one complete preview first. If continuous playback cannot be reviewed on the host, return that preview as an explicitly incomplete candidate for actual review. No Full HD until the preview review passes and the owner authorizes that render. Preserve source, plan, research, preview, evidence, timings, correction attempts and limitations; do not approve publication. Compare with the Moon audit using the existing 80/100 target and dimensions, without assigning points to unreviewed audio or motion. Report different topics, durations and hosts as confounders rather than a controlled quality gain.
