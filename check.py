"""Run from this directory with the HercuLabels revision in README on PYTHONPATH."""
import hashlib
import json
from pathlib import Path
import numpy as np
from PIL import Image
import pyarrow.parquet as pq
from herculabel import canvas, catalogue, contribute, records

def load(p):
    return json.loads(Path(p).read_text())

def main():
    cat=load(Path(catalogue.__file__).with_name("catalogue.json"))
    zone=load("zone.json")
    scroll=zone["scroll"]
    cat["volumes"][scroll]=load("volume.json")
    cat["zones"]=[z for z in cat["zones"] if z["id"]!=zone["id"]]+[zone]
    cat["files"]=[f for f in cat["files"] if f["zone"]!=zone["id"]]
    errors=catalogue.catalogue_problems(cat)
    if errors:
        raise ValueError(errors)
    total=0
    by_canvas={}
    for p in sorted(Path("3d").rglob("*.parquet")):
        name=p.stem
        print(name,flush=True)
        folder=Path("2d")/p.parent.relative_to("3d")/name
        ink,known=[np.asarray(Image.open(folder/f)) for f in ("ink.png","vouched.png")]
        if not np.array_equal(ink,known):
            raise ValueError(name)
        rows=canvas.convert_canvas(ink,known,folder/"surface",cat,scroll,name,zone["id"],"hand_strokes")
        t,problems=contribute.prepare(cat,rows)
        stored=pq.read_table(p)
        if problems or records.check(cat,stored) or not t.equals(stored) or any(t["prize_3d"].to_pylist()):
            raise ValueError((name,problems))
        cat["files"].append(dict(path=p.as_posix(),zone=zone["id"],rows=len(t),prize_3d_rows=0,
                                 sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
        total+=len(t)
        by_canvas[name]=Path("letters")/p.parent/(name+".letters.parquet")
    letters,problems=contribute.prepare_letters(cat,load("boxes.json"),Path("."))
    if problems:
        raise ValueError(problems)
    import pyarrow.compute as pc
    for name,p in by_canvas.items():
        subset=letters.filter(pc.equal(letters["canvas"],name))
        if len(subset) and not subset.equals(pq.read_table(p)):
            raise ValueError(name)
    if (len(by_canvas),total,len(letters))!=(95, sum(m["rows"] for m in load("manifest.json")), 251):
        raise ValueError("Unexpected totals")
    assert letters.equals(pq.read_table(Path("letters")/(zone["id"]+".parquet")))
    print("Validated",len(by_canvas),total,len(letters))

if __name__=="__main__":
    main()
