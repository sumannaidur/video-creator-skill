# Resource profiling (P037.1)

Run a cheap read-only snapshot before resource-intensive work, separately in each actual execution environment:

```
python -I scripts/resource_probe.py --project <target-project-directory>
```

Output is JSON on stdout; optionally save it to a project-local QA file. Exit 0 means memory and target disk counters are available, not that production is safe; exit 1 means one or both are unknown. The nearest existing directory ancestor is measured for a not-yet-created project; never silently substitute another volume. Zero free memory/disk is a real measurement, not missing data.

Windows uses GlobalMemoryStatusEx; Linux uses MemTotal and MemAvailable. These are OS-visible counters, not installed RAM. WSL guest and Windows host are distinct: measure both before WSL narration. Linux container/cgroup ceilings, Windows job limits, GPU availability and peak process-tree usage are not verified by this snapshot. CPU affinity count is not CPU quota. No runtime launches, downloads, or changes to output quality. Repeat before heavy stages when conditions change.

The existing doctor capability report remains unchanged for compatibility. Resource estimates, workload admission and measured stage peaks are subsequent work; do not infer 8 GB hardware support from a snapshot.
