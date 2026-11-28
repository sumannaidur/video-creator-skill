import importlib.util
import json
from pathlib import Path
import unittest

here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("fixture",here/"test_cleanup_plan.py")
fixture=importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
spec=importlib.util.spec_from_file_location("audit",here.parent/"reconstruction_audit.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.f=fixture.PlanTests()
        self.f.setUp()
        self.addCleanup(self.f.doCleanups)
        self.root=self.f.root
        self.rel="render/video-evidence.json"
        self.doc=json.loads((self.root/self.rel).read_text())
        self.doc.update(settings={"fps":30},browser="fixture",inputs={})
        for key in ("renderer","topic","timeline","audio"):
            p="source/"+key
            self.f.write(p,key.encode())
            self.doc["inputs"][key]={"path":str(self.root/p),"sha256":self.f.sha(p)}
        self.save()
    def save(self):
        self.f.doc(self.rel,self.doc)
        self.f.ledger["stages"]["visual-production"]["outputs"]=[self.f.filepin(self.rel)]
        self.f.save()
    def audit(self,mappings=None):
        return m.audit(self.root,self.rel,mappings)
    def test_matching_read_only(self):
        before=m.inv.inventory(self.root)
        a=self.audit()
        self.assertTrue(a["recorded_inputs_match"])
        self.assertFalse(a["reconstruction_verified"])
        self.assertFalse(a["cleanup_authorized"])
        self.assertEqual(before,m.inv.inventory(self.root))
    def test_changed_source(self):
        self.f.write("source/topic",b"changed")
        self.assertFalse(self.audit()["recorded_inputs_match"])
    def test_missing_source(self):
        (self.root/"source/topic").unlink()
        self.assertFalse(self.audit()["recorded_inputs_match"])
    def test_relocated_source(self):
        self.doc["inputs"]["topic"]["path"]="Z:/historical/topic"
        self.save()
        self.assertFalse(self.audit()["recorded_inputs_match"])
        self.assertTrue(self.audit({"topic":{"scope":"project","path":"source/topic"}})["recorded_inputs_match"])
    def test_mapping_escape_refused(self):
        with self.assertRaises(ValueError):self.audit({"topic":{"scope":"project","path":"../outside"}})
    def test_unowned_evidence_refused(self):
        self.f.doc("other.json",self.doc)
        with self.assertRaises(ValueError):m.audit(self.root,"other.json")
    def test_package_mapping(self):
        p=Path(m.__file__)
        self.doc["inputs"]["renderer"]={"path":"Z:/old/renderer","sha256":m.inv.digest(p)[0]}
        self.save()
        self.assertTrue(self.audit({"renderer":{"scope":"package","path":"scripts/reconstruction_audit.py"}})["recorded_inputs_match"])

if __name__=="__main__":
    unittest.main(verbosity=2)
