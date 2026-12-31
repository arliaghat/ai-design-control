from pathlib import Path
import runpy
import json
from copy import deepcopy

root = Path(__file__).resolve().parents[1]
check = runpy.run_path(str(root / "scripts/validate-traceability.py"))["validate"]
sample = json.loads((root / "examples/trace.json").read_text())
assert not check(sample)
assert not check(dict(phase=1, records=sample["records"][:2]))
for i, field, value in [(5,"rationale"," "), (5,"sr","SR-099"), (4,"units",[]),
                        (4,"sources",["RCM-001"]), (7,"class","Reliability"),
                        (7,"risks",["R-000"]), (1,"sources",["VOC-000"])]:
    case = deepcopy(sample)
    case["records"][i][field] = value
    assert check(case), field
assert check(dict(phase=2, records=sample["records"] * 2))
assert check(dict(phase=3, records=[]))
print("11 checks passed")
