"""P036.2 immutable knowledge storage tests."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec=importlib.util.spec_from_file_location("knowledge",Path(__file__).resolve().parents[1]/"knowledge.py")
k=importlib.util.module_from_spec(spec); spec.loader.exec_module(k)


def fixture():
    return dict(schema="video-creator.lesson",schema_version=1,id="audio.stem",version="1.0.0",
                stage="sound",kind="failure",observation="Synthetic fixture level differs.",
                cause="Master gain",cause_status="hypothesis",correction="Compare raw graph",
                outcome=None,applicability={"required":["audio.spatial"],"excludes":[],"tags":["mix"]},
                evidence=[dict(project_id="fixture",artifact="qa/mix.json",sha256="a"*64,
                               kind="measurement",summary="Synthetic test reference")],
                limitations="Fixture only; no human review.",supersedes=None)


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.registry=k.Registry(Path(self.tmp.name)/"knowledge")

    def test_roundtrip_and_pin(self):
        r=fixture()
        out=self.registry.add(r)
        self.assertEqual(out["record"],r)
        self.assertEqual(out["status"],"candidate")
        self.assertFalse(out["evidence_verified"])
        self.assertEqual(self.registry.show(r["id"],r["version"],out["sha256"]),out)
        with self.assertRaisesRegex(k.LessonError,"digest"):
            self.registry.show(r["id"],r["version"],"0"*64)

    def test_immutable(self):
        r=fixture(); self.registry.add(r)
        with self.assertRaisesRegex(k.LessonError,"immutable"):
            self.registry.add(r|{"observation":"changed"})
        self.assertEqual(self.registry.show(r["id"],r["version"])["record"],r)

    def test_revision_and_stale_writer(self):
        r=fixture(); self.registry.add(r)
        next=r|{"version":"1.1.0","supersedes":k.pin(r)}
        self.registry.add(next)
        with self.assertRaisesRegex(k.LessonError,"stale"):
            self.registry.add(r|{"version":"2.0.0","supersedes":k.pin(r)})
        self.assertEqual(len(self.registry.chain(r["id"])),2)

    def test_schema_and_context(self):
        for changes in ({"schema_version":True},{"extra":1},{"stage":"bad"},
                        {"cause":None},{"id":"../bad"},{"version":"01.0.0"},
                        {"applicability":{"required":["mix"],"excludes":["mix"],"tags":[]}}):
            with self.subTest(changes=changes), self.assertRaises(k.LessonError):
                k.validate(fixture()|changes)

    def test_evidence_path(self):
        for path in ("../a","/a","C:/a","a\\b","a//b","a/NUL.txt","a/b."):
            r=fixture(); r["evidence"][0]["artifact"]=path
            with self.subTest(path=path), self.assertRaises(k.LessonError):
                k.validate(r)

    def test_bounds_and_duplicate_json(self):
        r=fixture(); r["observation"]="x"*2001
        with self.assertRaises(k.LessonError): k.validate(r)
        r=fixture(); r["evidence"]*=17
        with self.assertRaises(k.LessonError): k.validate(r)
        with self.assertRaisesRegex(k.LessonError,"duplicate"):
            k.parse(b'{"id":"a","id":"b"}')

    def test_lock_and_corruption(self):
        r=fixture(); self.registry.add(r)
        with self.registry.writer():
            with self.assertRaisesRegex(k.LessonError,"writer"):
                self.registry.add(r)
        path=self.registry.path(r["id"],r["version"])
        path.write_bytes(path.read_bytes()+b" ")
        with self.assertRaisesRegex(k.LessonError,"noncanonical"):
            self.registry.show(r["id"],r["version"])

    def test_storage_boundary(self):
        with self.assertRaises(k.LessonError): k.Registry(k.PACKAGE/"knowledge")
        project=Path(self.tmp.name)/"project"; project.mkdir()
        (project/"project.json").write_text("{}")
        with self.assertRaises(k.LessonError): k.Registry(project/"knowledge")


    def supported(self,record):
        out=self.registry.add(record)
        return self.registry.review(record["id"],record["version"],out["sha256"],"supported","fixture reviewer","fixture evidence","not human review")

    def test_context_review_and_exclusions(self):
        r=fixture()|{"cause_status":"supported"}
        r["applicability"]["excludes"]=["audio.silent"]
        self.supported(r)
        self.assertEqual(len(self.registry.search(["audio.spatial"],"sound")["matches"]),1)
        for ctx in ([],["audio.spatial","audio.silent"]):
            self.assertEqual(self.registry.search(ctx)["matches"],[])
        self.assertEqual(self.registry.search(["audio.spatial"],"script")["matches"],[])

    def test_candidate_and_hypothesis(self):
        r=fixture(); out=self.registry.add(r)
        self.assertEqual(self.registry.search(["audio.spatial"])["matches"],[])
        self.assertEqual(len(self.registry.search(["audio.spatial"],include_candidates=True)["matches"]),1)
        with self.assertRaisesRegex(k.LessonError,"hypothesis"):
            self.registry.review(r["id"],r["version"],out["sha256"],"supported","fixture","evidence","limits")

    def test_revision_and_withdrawal(self):
        r=fixture()|{"cause_status":"supported"}
        old=self.supported(r)
        new=r|{"version":"2.0.0","supersedes":k.pin(r)}
        out=self.registry.add(new)
        ctx=["audio.spatial"]
        self.assertEqual(self.registry.search(ctx)["matches"][0]["record"]["version"],"1.0.0")
        reviewed=self.registry.review(new["id"],new["version"],out["sha256"],"supported","fixture","evidence","limits")
        self.assertEqual(self.registry.search(ctx)["matches"][0]["record"]["version"],"2.0.0")
        with self.assertRaisesRegex(k.LessonError,"stale"):
            self.registry.review(new["id"],new["version"],out["sha256"],"withdrawn","fixture","evidence","limits")
        self.registry.review(new["id"],new["version"],out["sha256"],"withdrawn","fixture","evidence","limits",reviewed["review"]["sha256"])
        self.assertEqual(self.registry.search(ctx)["matches"],[])

    def test_review_corruption(self):
        r=fixture()|{"cause_status":"supported"}
        self.supported(r)
        path=next(self.registry.root.glob("*.review-*.json"))
        path.write_bytes(path.read_bytes()+b" ")
        with self.assertRaises(k.LessonError):
            self.registry.search(["audio.spatial"])

    def test_review_files_do_not_pollute_revision_scan(self):
        r=fixture()|{"id":"audio.review-stem","cause_status":"supported"}
        reviewed=self.supported(r)
        self.assertEqual(len(self.registry.chain(r["id"])),1)
        self.assertEqual(self.registry.show(r["id"],r["version"]),reviewed)
        self.assertEqual(self.registry.search(["audio.spatial"])["matches"][0]["record"],r)
        new=r|{"version":"1.1.0","supersedes":k.pin(r)}
        self.registry.add(new)
        self.assertEqual(len(self.registry.chain(r["id"])),2)
        self.assertEqual(self.registry.search(["audio.spatial"])["matches"][0]["record"],r)

if __name__=="__main__":
    unittest.main(verbosity=2)
