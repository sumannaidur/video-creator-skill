"""Read-only reconstruction input audit; does not execute or recover source."""
import argparse
import json
import os
from pathlib import Path
import re
import sys

sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cleanup_plan as planner
from cleanup_plan import inv


def audit(project, render_evidence, mappings=None):
    snapshot=inv.inventory(project)
    root=Path(os.path.abspath(project))
    files={f["path"]:f for f in snapshot["files"]}
    blockers=list(snapshot["issues"])+list(snapshot["excluded"])
    if any(Path(p).name.endswith(".lock") for p in files):
        blockers.append({"reason":"writer lock present"})
    rel=inv.portable(render_evidence)
    item=files.get(rel)
    if not item or not any(r["stage"]=="visual-production" and r["source"] in ("ledger.output","ledger.validation") for r in item["references"]):
        raise ValueError("render evidence is not ledger-owned")
    evidence,sha=inv.document(root/rel)
    if sha!=item["sha256"] or evidence.get("failures")!=[] or evidence.get("window"):
        raise ValueError("render evidence changed or is not a successful full render")
    inputs=evidence.get("inputs")
    if not isinstance(inputs,dict) or not inputs or len(inputs)>1000:
        raise ValueError("missing or unsupported renderer input pins")
    mappings={} if mappings is None else mappings
    if not isinstance(mappings,dict) or set(mappings)-set(inputs):
        raise ValueError("unknown input mapping")
    records=[]
    for key,record in sorted(inputs.items()):
        source=record["path"]
        expected=record["sha256"]
        if not isinstance(source,str) or not source or not isinstance(expected,str) or not re.fullmatch("[0-9a-f]{64}",expected):
            raise ValueError("invalid renderer input pin")
        # Never read an arbitrary absolute path from historical evidence.
        # Explicit mappings locate moved source inside this project or installed package.
        target=mappings.get(key)
        scope=None
        relative=None
        if target is not None:
            if not isinstance(target,dict) or target.get("scope") not in ("project","package"):
                raise ValueError("invalid input mapping")
            scope=target["scope"]
            relative=inv.portable(target["path"])
        else:
            p=Path(source)
            for name,base in (("project",root),("package",inv.PACKAGE)):
                if p.is_absolute() and p.is_relative_to(base):
                    scope=name
                    relative=inv.portable(p.relative_to(base).as_posix())
                    break
        status="unresolved"
        actual=None
        try:
            if scope=="project":
                if relative in files:
                    actual=files[relative]["sha256"]
            elif scope=="package":
                p=inv.PACKAGE
                for part in relative.split("/"):
                    p=p/part
                    if inv.linked(p.lstat()):
                        raise ValueError("linked package input")
                actual,_=inv.digest(p)
            if actual is not None:
                status="matched" if actual==expected else "changed"
            elif scope is not None:
                status="missing"
        except (OSError,ValueError):
            status="unsafe-or-missing"
        records.append(dict(key=key,recorded_path=source,scope=scope,path=relative,
                            expected_sha256=expected,actual_sha256=actual,status=status))
        if status!="matched":
            blockers.append(dict(reason="renderer input "+status,key=key))
    for key in ("renderer","topic","timeline","audio"):
        if key not in inputs:
            blockers.append(dict(reason="required renderer input absent",key=key))
    if not isinstance(evidence.get("settings"),dict) or not evidence.get("browser"):
        blockers.append({"reason":"render settings or backend runtime identity missing"})
    ledger,ledger_sha=inv.document(root/"project.json")
    if ledger_sha!=snapshot["ledger_sha256"] or inv.inventory(root)!=snapshot:
        raise ValueError("project changed during source audit")
    return dict(schema="video-creator.reconstruction-audit",version=1,project_id=snapshot["project_id"],
        ledger_sha256=ledger_sha,inventory_sha256=planner.pin(snapshot),render_evidence=dict(path=rel,sha256=sha),
        renderer_inputs=records,settings=evidence.get("settings"),browser=evidence.get("browser"),
        config=ledger.get("config"),recorded_inputs_match=not blockers,blockers=blockers,
        reconstruction_verified=False,cleanup_authorized=False,
        limitations=["Only recorded renderer input pins are checked; transitive imports, external assets, audio specifications, fonts, model and runtime availability require separate review.",
                     "Historical absolute paths are not accessed outside the selected project or installed package.",
                     "No source is copied, executed, restored or regenerated. Matching hashes do not establish reconstruction readiness."])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project")
    p.add_argument("--render-evidence",required=True)
    p.add_argument("--mappings",type=Path)
    a=p.parse_args()
    try:
        mappings=inv.document(a.mappings)[0] if a.mappings else None
        result=audit(a.project,a.render_evidence,mappings)
        print(json.dumps(result,ensure_ascii=True,indent=2))
        return 0 if result["recorded_inputs_match"] else 1
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as exc:
        print("source audit refused: "+str(exc),file=sys.stderr)
        return 1

if __name__=="__main__":
    raise SystemExit(main())
