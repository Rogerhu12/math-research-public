"""Complete byte audit of the finished R836 source and its R825 originals."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import stat
import struct
import time
import zipfile

from completed_artifact_prefetch_20261128 import plain, receive, require, space

TOP = Path("topics/visible-flex-new-mechanism")
REQUEST = TOP / "computations/request-r836-all-height-columns-and-eliminated-world-coordinates-20261129.json"
PARENT = TOP / "computations/r825-original7996-complete-native-receipt-20261129.json"
SOURCE = dict(run_id=46226498228, job_id=141232642420, head_sha="42a27564b8835259c6989c46a02312024883b287",
              naturally_completed_at="2026-11-29T05:08:08Z", expected_conclusion="success",
              artifact_id=15296448044, artifact_bytes=5467058172,
              artifact_sha256="d835afa66c108cf383f922a53f9bc896848487fe3376c234dcc941a3971e6ac1")
FP = "3c74d28cd0f54e5ee50e061fff48e8fdfb03f7201d0ab9529defec5914de4d72"
FINAL_SHA = "195eb1a354e7d35e5fe156be598785c53bff7e0907751e207355b4b9814f7bc6"
PREFIX = "original-r825/"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def packed(value):
    return json.dumps(value, ensure_ascii=True, allow_nan=False, separators=(",", ":")).encode()


def write(path, value):
    path.write_bytes(plain(value).encode() + b"\n")


def read_members(z, out):
    index = {}
    for info in z.infolist():
        name = info.filename
        path = PurePosixPath(name)
        require(name not in index and not path.is_absolute() and ".." not in path.parts
                and "\\" not in name and "\x00" not in name and path.as_posix()==name.rstrip("/")
                and stat.S_IFMT(info.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
                "unexpected source ZIP member")
        directory = info.is_dir()
        put = not directory and not name.endswith(".npz")
        sink = None
        if put:
            target = out / "native-documents" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            sink = target.open("xb")
        h = hashlib.sha256()
        n = 0
        try:
            with z.open(info) as stream:
                while True:
                    data = stream.read(1<<20)
                    if not data:
                        break
                    n += len(data)
                    h.update(data)
                    if sink is not None:
                        sink.write(data)
        finally:
            if sink is not None:
                sink.close()
        require(n == info.file_size, "incomplete original ZIP member")
        index[name]=dict(bytes=n, crc32=info.CRC,
                         **({"directory":True} if directory else {"sha256":h.hexdigest()}))
    return index


def journal(path, identity, index, arrays, keys):
    seconds = []
    rows = {}
    for line in path.read_bytes().splitlines():
        item = json.loads(line)
        k, v, dt = item["key"], item["data"], item["seconds"]
        require(item["fingerprint"]==identity and k not in keys and math.isfinite(dt) and dt>=0,
                "misidentified, duplicated or invalid scientific receipt")
        keys.add(k)
        rows[k] = v
        seconds.append(dt)
        if isinstance(v,dict) and v.get("kind")=="npz":
            member = "a_" + digest(k.encode()) + ".npz"
            require(v["name"]==member and member not in arrays and
                    (v["bytes"],v["sha256"])==(index[member]["bytes"],index[member]["sha256"]),
                    "different original paid NPZ for "+k)
            arrays.add(member)
    return rows, sum(seconds)


def check_original(out, source):
    old = json.loads(PARENT.read_bytes())["original"]
    cfg = json.loads(REQUEST.read_bytes())
    original_cfg = json.loads(Path(cfg["common_parameters"]["configuration"]).read_bytes())
    require(len(cfg["source_sha256"])==134 and digest(packed(dict(sources=cfg["source_sha256"],
            configuration=original_cfg,parent=cfg["selected_parent"],material=old["documents"],
            full_original_request=cfg["original_R825_request"])))==FP,"different complete scientific request")
    path = out/"native-documents"
    raw = (path/"final.json").read_bytes()
    require(len(raw)==301325 and digest(raw)==FINAL_SHA,"natural native endpoint differs from original stdout payload")
    final = json.loads(raw)
    require(final["kind"]=="terminal" and final["next"] is None and final["error"] is None and
            final["fingerprint"]==FP and final["accepted"]==0 and final["last_accepted"] is None and
            final["actual"]["frozen"] is None and final["selected_parent"]==cfg["selected_parent"] and
            final["selected_parent"]["accepted_key"] is None, "different R836 terminal or acceptance status")
    require((final["paid_units"],final["new_units"],final["all_columns"],final["full_outer_spectra"],
             final["full_horizontal_spectra"],final["inherited_units"])==(14309,14309,983,7,134,7996),
            "different original number of scientific units")
    oi = json.loads((path/PREFIX/"all-source-member-identities.json").read_bytes())
    require(digest(plain(oi).encode())==old["inventory_sha256"],"changed archived original R825 index")
    for name,spec in oi.items():
        if spec.get("directory"):
            continue
        destination = name if name.endswith(".npz") else PREFIX+name
        require(source[destination]["bytes"]==spec["bytes"] and source[destination]["sha256"]==spec["sha256"],
                "missing or changed original R825 object "+name)
    for name in ("units.jsonl","final.json"):
        doc=source[PREFIX+name]
        require((doc["bytes"],doc["sha256"])==(old["documents"][name]["bytes"],old["documents"][name]["sha256"]),
                "different inherited native endpoints")
    origprefix = (path/PREFIX/"first-failed-962"/"units.jsonl").read_bytes()
    with (path/PREFIX/"units.jsonl").open("rb") as oldlog:
        require(len(origprefix.splitlines())==962 and oldlog.read(len(origprefix))==origprefix and
                digest(origprefix)==old["original_962_literal_sha256"],"lost original 962 literal prefix")
    arrays, keys = set(), set()
    oldrows, oldfee = journal(path/PREFIX/"units.jsonl",old["identity"],source,arrays,keys)
    own, fee = journal(path/"units.jsonl",FP,source,arrays,keys)
    require(len(oldrows)==7996 and len(own)==14309 and oldfee==final["inherited_science_seconds"]
            and fee==final["new_science_seconds"] and fee==643.4845739380023 and
            arrays=={n for n in source if n.endswith(".npz")},"different paid arrays/cost union")
    columns=sum(isinstance(v,dict) and v.get("kind")=="accepted_column" for v in own.values())
    hs=sum(k.endswith("_horizontal_full_spectrum") for k in own)
    ospec=sum(k.endswith("_full_spectrum") and "_horizontal_" not in k for k in own)
    require((columns,hs,ospec)==(983,134,7) and not any(k.endswith("_accepted") for k in own),
            "changed complete spectra, signed columns or accepted units")
    history=final["actual"]["history"]
    expected=[(0,4,0.,44,36),(0,4,.125,44,36),(0,4,.375,44,36),(0,4,.625,44,36),
              (0,4,.875,44,36),(0,4,1.,44,36),(1,5,1.,229,221),(2,6,1.,534,526)]
    require(len(history)==len(expected),"different R836 station count")
    selected=[]
    for row, expected_row in zip(history,expected,strict=True):
        stage,depth,level,dimension,nc=expected_row
        require((row["stage"],row["depth"],row["level"],row["height_dimension"],
                 row["horizontal_columns_per_coordinate"])==expected_row and row["accepted"]==[],
                "changed declared physical station")
        station=(0 if stage else (0.,.125,.375,.625,.875,1.).index(level))
        ident=digest(b"\0"*(8*dimension))
        tag=f"r836_s{stage}_d{depth}_l{station}_{level.hex()}_state_{ident}"
        names=("horizontal_position_and_raw_flux","whole_physical_pair","horizontal_full_spectrum")
        named={s:own[tag+"_"+s] for s in names}
        require(all(v["kind"]=="npz" and v["name"] in arrays for v in named.values()),
                "unavailable actual unaccepted initial field")
        selected.append(dict(stage=stage,depth=depth,level=level,q_f64le=ident,dimension=dimension,
                horizontal_coefficients_per_coordinate=nc,source_tag=tag,paid=named,
                status=row["status"],zero_accepted=True))
    ah=final["actual"]["final_height"]
    xy=final["actual"]["final_horizontal"]
    require(len(ah)==534 and all(v==0 for v in ah) and len(xy)==526 and
            all(len(c)==2 and all(math.isfinite(x) for x in c) for c in xy),"different R836 final representation")
    cost_groups={}
    for line in (path/"units.jsonl").read_bytes().splitlines():
        rec=json.loads(line);parts=rec["key"].split("_")
        group="_".join(parts[:2]);v=cost_groups.setdefault(group,[0,0.])
        v[0]+=1;v[1]+=rec["seconds"]
    return dict(original_parent=cfg["selected_parent"],source_stage_initials=selected,
                classification="zero R836 acceptances, complete actual initial horizontal optima",
                final_height_f64le=digest(struct.pack("<534d",*ah)),
                final_horizontal_f64le=digest(b"".join(struct.pack("<2d",*c) for c in xy)),
                identity=FP,new_units=len(own),inherited_units=len(oldrows),new_seconds=fee,
                inherited_seconds=oldfee,allocation_wall=final["wall_seconds"],complete_outer_columns=columns,
                horizontal_full_spectra=hs,outer_full_spectra=ospec,unit_cost_groups=cost_groups,
                original_r825_member_count=len(oi),original_literal_failed_units=962,typed_arrays=len(arrays),
                accepted=0,next=None,source_terminal="terminal",frozen=None)


def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    require(os.environ.get("GITHUB_ACTIONS")=="true" and
            os.environ.get("GITHUB_REPOSITORY","").lower()=="rogerhu12/math-research-public",
            "public byte-only receiver")
    start=time.monotonic()
    a.out.mkdir(parents=True,exist_ok=False)
    space(a.out,SOURCE["artifact_bytes"]+512*1024**2)
    archive=a.out/"original-complete.zip";receipt=receive(SOURCE,archive)
    with zipfile.ZipFile(archive) as z:
        inventory=read_members(z,a.out)
    result=check_original(a.out,inventory)
    write(a.out/"native-member-index.json",inventory)
    result.update(source=SOURCE,strong_etag=receipt["strong_etag"],member_count=len(inventory),
                  uncompressed_bytes=sum(v["bytes"] for v in inventory.values()),
                  inventory_sha256=digest(plain(inventory).encode()),
                  documents={k:v for k,v in inventory.items() if not k.endswith(".npz") and not v.get("directory")},
                  administrative_seconds=time.monotonic()-start,new_scientific_evaluations=0,old_log_reads=0)
    write(a.out/"complete-r836-paid-native-provider.json",result)
    print("R836_COMPLETE_NATIVE",plain(result),flush=True)


if __name__=="__main__":
    main()
