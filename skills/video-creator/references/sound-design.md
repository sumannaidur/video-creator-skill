# Sound design and mixing

**Narration comes first.** Music and effects support comprehension and never compete with speech.

## Decisions (yours)

- **Music:** choose whether to use it, its mood and its level. Prefer a quiet bed that is ducked under speech. If no licensed or original music is available, leave it out and say so.
- **Effects:** use them sparingly, tied to visual events that already exist (transitions, reveals, the resolution). Keep short taps 20 dB or more below speech. Avoid effects on stressed words.
- **Shape:** fade the bed in at the opening, fade it out at the end, and keep an optional subtle resolve cue.

## Assets and provenance

Use only assets with known rights: original procedural audio generated with FFmpeg, or licensed files whose license and source appear in the asset manifest. The mixer refuses any file whose hash is not in the manifest.

## Tools (packaged)

Every path in a spec is relative to the spec file. Outputs and generated assets must live in the project, **outside** the Skill package. Existing outputs are kept unless you pass `--overwrite`.

```
python scripts/audio/make_procedural_assets.py <project>/audio/assets [--music-seconds 70] [--overwrite]
python scripts/audio/mix_audio.py <project>/audio/mix-spec.json [--overwrite]
python scripts/audio/mix_audio.py --check-sync <narration.wav> <mix.wav> [<bed.wav>]
```

## Mix spec

```json
{
  "narration": "../narration/narration.wav",
  "manifest": "assets/assets-manifest.json",
  "music": {"file": "assets/music-pad.wav", "gain_db": 2, "fade_in": 1.5, "fade_out": 2.5,
            "duck": {"threshold": 0.03, "ratio": 8, "attack_ms": 30, "release_ms": 600}},
  "sfx": [{"file": "assets/pop.wav", "at": 4.375, "gain_db": -22, "why": "reveal"}],
  "loudness": {"integrated_lufs": -16, "true_peak_db": -1.5},
  "intelligibility_min_lu": 12,
  "output": "mix.wav",
  "video": {"input": "../renders/preview/video.mp4", "output": "../renders/preview/video-mixed.mp4"}
}
```

- **Optional sections:** `music`, `sfx` and `video` are optional. Leave out `music` and `sfx` for a narration-only mix; it is still loudness-normalized, peak-limited and sync-checked.
- **Narration:** never altered, only mixed.
- **Provenance:** every music or effects file must match a manifest entry by SHA-256, and that entry must carry a license. Otherwise the mix is refused.
- **Outputs:** `<output>` (48 kHz stereo PCM16), `<output>.bed.wav` (music and effects only, used for validation), `<output>.evidence.json`, and the muxed MP4 when `video` is set. The video stream is copied, never re-encoded or truncated. If the render ends up to a frame after the narration, the audio tail is padded with silence.

## Checks (thresholds unchanged from P013)

The mixer refuses to report success unless all of these hold:

- Integrated loudness is within 1 LU of the target (default −16 LUFS).
- True peak is at or below the limit (default −1.5 dBTP).
- Speech is at least the minimum separation above the bed (default 12 LU).
- Narration sync, measured by subtracting the bed stem and cross-correlating the envelope with the narration: lag ≤ 2 ms and correlation ≥ 0.95.
- Duration equals the narration's.
- When muxing, the video stream is unchanged and the file fully decodes.

The limiter has latency compensation on (`latency=1`); without it P013 measured a 5 ms shift. The mix is measurement-equivalent across runs but **not bit-identical**, because the FFmpeg graph isn't bit-reproducible.

These are technical measurements. They do not establish human intelligibility or musical quality; a human listening check is still required.

## Environmental ambience and spatial positioning (P035.3)

Generate optional original beds with `make_procedural_assets.py <out_dir> --music-seconds 70 --ambience-seconds 70` (0.1–600 seconds). The four new synthetic assets are room-tone, wind, rain and machine-hum; their manifest hashes and commands establish procedural provenance, not realistic field recordings. Choose only sources the scene needs.

Add an optional `ambience` list to the mix spec, e.g. `[{"file":"assets/wind.wav","start":0,"end":8,"gain_db":-24,"fade_in":0.3,"fade_out":0.5,"positions":[[0,-0.6,2],[4,0,1],[8,0.6,2]]}]`. Each source begins at its own audio sample zero. Start/end are absolute narration seconds rounded to 48 kHz samples; position keys are source-local seconds, pan (-1 left to +1 right), distance (relative units 1–100). First key must start at zero; keys interpolate linearly, last holds. Defaults: full duration, -24 dB, centered at distance 1, short fades. Sources are folded to mono, then equal-power panned and attenuated by inverse distance. No looping, resampling of narration beyond the existing mixer, propagation delay, Doppler, HRTF, reflections or automatic camera coupling. Author listener-relative positions from scene state; do not claim 3D acoustics. Sources must cover the requested interval and pass existing provenance checks. All ambience is included in the bed stem, separation, loudness and sync validation. Evidence records authored positions and sample intervals. Listening review remains mandatory.

## Action-synchronized Foley (P035.4)

Generate optional original one-shots with `make_procedural_assets.py <out_dir> --foley`. Six procedural sounds: step-wood, step-stone, cloth-rustle, wood-impact, metal-contact and gear-click. Choose appropriate sounds for the actual action and material; these are stylized synthetic sounds, not field recordings.

Derive events from the same pure scene state that drives animation (e.g. a foot changing from swing to planted, a grasp attachment transition, a mechanism crossing a tooth boundary). Use analytical boundaries when available; otherwise report sampling resolution and verify the visible contact. Do not trigger every planted frame or independently guess event timestamps. Export the action source hash and events into the mix spec, for example `{"foley":{"schema":"video-creator.foley","version":1,"source_sha256":"<64 hex characters>","sample_rate":24000,"events":[{"id":"step-1","sample":24001,"action":"foot plant","material":"wood","file":"assets/step-wood.wav","gain_db":-24,"pan":-0.3,"distance":1}]}}`. Up to 64 unique events per mix, nonnegative integer samples on the narration clock. Onsets round to the nearest 48 kHz output sample. Gain -80..0 dB, pan -1..1, distance 1..100. One-shots may overlap and are trimmed at narration end; repeated assets share a decoded input. Foley requires a hashed/licensed manifest entry of kind foley. Existing narration, loudness, sync and bed separation gates apply unchanged. Evidence records the supplied source hash and resolved events; the mixer validates hash syntax, not actual scene bytes or event causality. Verify source hash and action contact correspondence in the production review. No automatic collision detector, duration-dependent friction synthesis, or general-purpose event extractor is implemented. Listening and rendered contact synchronization remain review gates.

## Narrative-driven original score (P035.5)

When music serves the story, author an original score rather than always choosing the legacy pad. Use `python scripts/audio/compose_music.py <score.json> <new asset directory>`; no models or downloads. The score v1 contract is `{"schema":"video-creator.score","version":1,"seconds":12,"sections":[{"start":0,"end":12,"intent":"curiosity to discovery","intensity":0.4,"notes":[{"at":0,"duration":3,"instrument":"pad","midi":60,"velocity":0.5,"pan":0}]}]}`. Sections use absolute seconds, notes use section-local seconds. Sections must be ordered and nonoverlapping; gaps are silent. Choose original harmony, motif, bass, rhythm, rests and a resolved ending in response to the narrative; intent is descriptive, not an automatic emotion classifier. Four synthetic instruments (pad, bass, pluck, pulse), MIDI pitch 24–96, velocity/intensity 0–1, pan -1..1. Shape energy with notes, section intensity and envelopes. Bounds: 1–600 seconds, 64 sections, 4096 notes, 2400 summed note-seconds; one-second render blocks keep PCM working memory bounded. Output is stereo PCM16 at 48 kHz, deterministic on the same runtime, with copied source and hash-bearing manifest. Silent or clipped scores are refused; existing outputs never overwritten. Use a new asset directory for each revision. If also using ambience/Foley, explicitly merge their verified manifest entries into a project-local manifest (preserve hashes/licenses; mixer matches hashes, not filenames). Use the existing music ducking, fade, loudness and intelligibility checks. The composer does not automatically infer musical intent, orchestrate, perform adaptive gain correction or guarantee aesthetic quality. Listen to the whole score with dialogue and correct weak transitions or masking within budget.
