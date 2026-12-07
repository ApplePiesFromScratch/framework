"""The Eastern Carrier Library — 21 carriers in 6 sections, every
formal claim priced, every source quoted in its own tongue."""
from .chinese import CARRIERS as _CH
from .indic import CARRIERS as _IN

_by_id = {c["id"]: c for c in _CH + _IN}

SECTIONS = [
    ("道家 Daoist", [_by_id[i] for i in range(1, 9)]),
    ("易·五行 Change & Phase", [_by_id[i] for i in (9, 10)]),
    ("名家·墨家 Names & Mohists", [_by_id[i] for i in (11, 12)]),
    ("中觀 Madhyamaka", [_by_id[i] for i in range(13, 18)]),
    ("量論 Pramāṇa", [_by_id[18]]),
    ("अनेकान्त Jain Anekānta", [_by_id[i] for i in (19, 20, 21)]),
]

ALL = [c for _, cs in SECTIONS for c in cs]
