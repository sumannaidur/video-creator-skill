# Resource profiling (P037.1)

Run a cheap read-only snapshot before resource-intensive work, separately in each actual execution environment:

```
python -I scripts/resource_probe.py --project <target-project-directory>
```

Output is JSON on stdout; optionally save it to a project-local QA file. Exit 0 means memory and target disk counters are available, not that production is safe; exit 1 means one or both are unknown. The nearest existing directory ancestor is measured for a not-yet-created project; never silently substitute another volume. Zero free memory/disk is a real measurement, not missing data.

Windows uses GlobalMemoryStatusEx; Linux uses MemTotal and MemAvailable. These are OS-visible counters, not installed RAM. WSL guest and Windows host are distinct: measure both before WSL narration. Linux container/cgroup ceilings, Windows job limits, GPU availability and peak process-tree usage are not verified by this snapshot. CPU affinity count is not CPU quota. No runtime launches, downloads, or changes to output quality. Repeat before heavy stages when conditions change.

The existing doctor capability report remains unchanged for compatibility. Resource estimates, workload admission and measured stage peaks are subsequent work; do not infer 8 GB hardware support from a snapshot.


## Advisory workload budget (P037.2)

Save a fresh snapshot as UTF-8 JSON, then pass the exact output dimensions and frame count of the intended range:

```
python -I scripts/resource_budget.py <snapshot.json> --width 1920 --height 1080 --frames 1800
```

The renderer's existing checkpoint estimate is reused: 1.5 times pending frames times estimated frame bytes, plus 0.2 times total range frames times estimated frame bytes, plus 64 MiB. Default frame estimate is half a byte per output pixel; pass --frame-bytes only with representative measured JPEG size. Pass --pending only for verified compatible checkpoint frames. The estimate is not a guaranteed bound.

Initial advisory reserves are 1 GiB available RAM and 2 GiB free disk; override in bytes with --memory-reserve and --disk-reserve when justified. These are proposed planning values, not validated safety thresholds. Supply --measured-peak only for comparable measured incremental memory demand above idle, not total installed RAM or a single process RSS. A 25% margin is added. Supply --extra-disk for all additional expected disk demand, including audio, source, reports and other temporary artifacts. Without these estimates, capacity remains unknown unless already insufficient. Status estimated-fit is conditional arithmetic, not permission to render. CLI exit 0 means report generated; inspect status. No quality setting is changed.

Measure again before heavy work. Preserve snapshot and assumptions with the project; do not treat Windows and WSL free memory as additive. Admission rules and stage peak measurements remain separate work.
