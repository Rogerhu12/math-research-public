"""Read existing fixed-C fields only. Run from the engineering directory.
Usage: python scripts/fixed_C_same_field_checks_4f20805d.py [original.tar.gz]
The tar is optional if the 55 archived input documents are already restored.
"""
from collections import defaultdict
from pathlib import Path
from hashlib import sha256, sha1
from io import BytesIO
import sys, csv, json, tarfile

if not __debug__:
    raise RuntimeError("Checks require ordinary Python")
R = Path("results")
N = ("total_J", "membrane_J", "bending_J", "quadrature_mid_abs",
     "quadrature_exterior_abs", "quadrature_interior_abs", "maximum_surface_abs")
V = ("U_J", "Um_J", "Ub_J", "mid_abs", "exterior_abs", "interior_abs", "surface_max_abs")
manifest = {}
def sha(b):
    return sha256(b).hexdigest()

def gitblob(b):
    return sha1(b"blob %d\0" % len(b) + b).hexdigest()

def record(f, b=None):
    if b is None:
        b = f.read_bytes()
    name = f.as_posix()
    assert name not in manifest
    manifest[name] = sha(b)
    return b

def rows(b):
    return csv.DictReader(b.decode().splitlines())

def files(ids, pattern):
    for i in ids.split():
        yield from sorted((R/"runs"/i).glob("*/output/"+pattern))

def readvector(p, suffix=""):
    v = tuple(float(p[n+suffix]) for n in N[:6])
    return v+(max(v[-2:]),)

config = record(Path("parameters/six_free_amplitude_sweeps_measured_extrema_and_subgrids_4f20805d.json"))
assert sha(config) == "5e7a54e6c7cdf229b6e28a95cf9f63231672be12ae5d36edaf610f3b701c2440"
base, origin, dx, by_x, papers = {}, set(), {}, defaultdict(list), {}
for body, h, (name, length, digest) in json.loads(config)["paths"]:
    b = record(Path(name))
    assert len(b) == length and sha(b) == digest
    case = body[0] + ('%03d' % round(100*h))
    for row in rows(b):
        a = int(row.get("degree", row.get("angle_deg")))
        i = int(row.get("i", row.get("i_from_full")))
        k = (case, a, i)
        assert k not in base and abs(float(row["C_over_C0"])-(1-i/24)) < 1e-12
        base[k] = tuple(float(row.get(n, row.get(v))) for n,v in zip(N,V))
        assert max(base[k][4:6]) == base[k][6]
        x = dx[k] = row["x_sha256"]
        by_x[x].append(k)
        if case == "H060":
            assert row["dual_rule_stationary"] == "1"
            for g in ("G3", "G5"):
                assert float(row[g+"_full_inf"] or row[g+"_common_tangent_l2_bound"]) <= 2e-5
        if a == i == 0:
            assert not any(base[k])
            origin.add(k)
        elif case != "H060":
            papers[k] = row.get("point_sha256", row.get("source_document_sha256"))
angles = (0,30,45,60,90)
bodies = ("H010","H020","H040","H060","H080","D060")
assert set(base) == {(s,a,i) for s in bodies for a in angles for i in range(25)}
assert len(papers) == len(set(papers.values())) == 620

# Material azimuth at G5. Compare both field and signed original point identity.
angular, labels = {}, {}
for f in files("47197802046 47214967981 47228614340 47232027285 47260661804 47294168700 47307763421",
               "angular_path_fields.csv"):
    for row in rows(record(f)):
        k, = by_x[row["x_sha256"]]
        assert k not in angular and papers[k] == row["original_point_sha256"]
        assert k[1:] == (int(row["alpha_deg"]), int(row["index"]))
        assert all(row[n] == "True" for n in
                   ("original_signed_stationary","even_replay_stationary","combined_stationary"))
        assert max(float(row[n+"_full_grad_inf"]) for n in ("even","combined")) <= 2e-5
        assert readvector(row,"_128") == base[k]
        angular[k] = readvector(row,"_256")
        labels[k] = row["point"]
assert set(angular) == {k for k in papers if 0 < k[2] < 24}

def rel(a, b):
    assert b != 0
    return abs(a-b)/abs(b)

failed = {k for k in angular if rel(base[k][3],angular[k][3]) > .02}
refined = {}
for f in files("47224326225 47235743285 47250893159 47267791095 47299891983",
               "*/membrane_peak.json"):
    if "K81" in f.parent.name:
        continue
    d = json.loads(record(f))
    assert d["complete"]
    for label, p in d["points"].items():
        k, = by_x[p["field"]["x_sha256"]]
        assert labels[k] == label and k not in refined
        assert p["source_G5_sampled_peak"]["coarse"] == angular[k][3]
        refined[k] = [rel(p[n]["coarse"],p[n]["fine"])
                      for n in ("source_G5_sampled_peak","G5_plus_exact_traces")]
assert set(refined) == failed and len(failed) == 33

# Meridian quadrature G3 versus G5. Restore no files, and never change the field.
g3 = {}
def measured(k, x, c, f):
    assert k not in g3 and dx[k] == x and readvector(f) == base[k]
    assert max(float(p["projected_inf"]) for p in (c,f)) <= 2e-5
    g3[k] = readvector(c)

# H150/.6 original fixed curves plus shared L2 full- and zero-amplitude controls.
pairs = defaultdict(dict)
for pattern in ("amplitude_H060_a*L2*csv", "free_shell_H060_original48_L2*csv"):
    for f in sorted(R.glob(pattern)):
        for row in rows(record(f)):
            x = row["node_x_sha256"]
            if x in by_x:
                k, = by_x[x]
                assert k[0] == "H060" and int(row["degree"]) == k[1]
                assert row["rule"] not in pairs[k]
                pairs[k][row["rule"]] = row
for k, d in pairs.items():
    measured(k, d["G3"]["node_x_sha256"], d["G3"], d["G5"])
for f in files("47084885064", "*90_local_result.json"):
    d = json.loads(record(f))
    x = d["field"]["x_sha256"]
    for k in by_x[x]:
        measured(k, x, d["G3"], d["G5"])
assert len(g3) == 124

# H150/.1: the 55 originally archived documents can be read from the signed
# tar stream, or from the usual previously restored files in a full checkout.
catalog = record(R/"source_receipts/completed_intermediate_solver_records_4f20805d.csv")
old = {r["path"]: r for r in rows(catalog) if "h010" in r["path"] and
       r["path"].endswith(("/point_result.json","/connection.json"))}
assert len(old) == 55
cache = {}
if len(sys.argv) == 2:
    b = Path(sys.argv[1]).read_bytes()
    assert len(b) == 576847 and gitblob(b) == "88c41e433adf97e782cad2b5659cb03d7ed113b9"
    assert sha(b) == "47c8af5fe33e898e94be8b161650eeca0b850d7e5b3ad1c8f7b3f995fdf97662"
    with tarfile.open(fileobj=BytesIO(b),mode="r:gz") as archive:
        for m in archive:
            if m.name in old:
                assert m.isfile() and m.name not in cache
                cache[m.name] = archive.extractfile(m).read()
    assert cache.keys() == old.keys()
else:
    assert len(sys.argv) == 1
    cache = {f:Path(f).read_bytes() for f in old}
for name,r in old.items():
    b = cache[name]
    assert len(b) == int(r["original_bytes"]) and gitblob(b) == r["git_blob"]
    assert sha(b) == r["original_sha256"]

runids = ("47136847566 47156224346 47170403207 47191054342 47213375578 "
          "47214967981 47232027285 47238973475 47249054908")
ends = "47304670579 47307763421 47332887695 47341293163"
sources = set(files(runids,"points/*-i*/point_result.json"))
sources.update(files(ends,"points/a*/connection.json"))
sources.update(map(Path,cache))
needed = set(papers.values())
for f in sorted(sources):
    b = cache[f.as_posix()] if f.as_posix() in cache else f.read_bytes()
    if sha(b) not in needed:
        continue
    needed.remove(sha(b))
    record(f,b)
    d = json.loads(b)
    terminal = f.name == "connection.json"
    x = d["actual_corrected_state" if terminal else "field"]["x_sha256"]
    k, = by_x[x]
    assert papers[k] == sha(b) and terminal == (k[2]==24)
    pre = "source_" if terminal else ""
    measured(k,x,d[pre+"G3"],d[pre+"G5"])
assert not needed and g3.keys() == base.keys()-origin

fingerprint = sha(json.dumps(manifest,sort_keys=True,separators=(",",":")).encode())
assert fingerprint == "dee455a7756503400847ee10b5eb23776478215fd72faa69a2753e37e27ba659"

def compare(first, last):
    assert first.keys() == last.keys()
    error = {}
    for j,n in enumerate(N):
        pairs = [(rel(first[k][j],last[k][j]),k) for k in last if k not in origin]
        worst,k = max(pairs)
        error[n] = [sum(x > .02 for x,_ in pairs),100*worst,k]
    increments = []
    for k in last:
        s,a,i = k
        prev = (s,a,i-1)
        if prev not in last:
            continue
        x,y = [u[k][0]-u[prev][0] for u in (first,last)]
        up = a == 0 or (a == 30 and i > 12)
        assert min(x,y) > 0 if up else max(x,y) < 0
        increments.append((rel(x,y),k,abs(y)))
    high,k,_ = max(increments)
    low,z = min((v,k) for _,k,v in increments)
    return dict(nonzero_rows=len(pairs), errors=error, steps=len(increments),
                rise_steps=sum(a==0 or (a==30 and i>12) for _,(_,a,i),_ in increments),
                sign_changes_between_rules=0, max_step_change_pct=[100*high,k],
                minimum_abs_fine_step_J=[low,z])

# This second axis only covers the 23 interior samples of each of 25 paths.
def subset(d, keep):
    return {k:v for k,v in d.items() if keep(k)}

coarse = dict(g3)
coarse.update({k:base[k] for k in origin})
g = compare(coarse,base)
a = compare(subset(base,angular.__contains__), angular)
h = compare(subset(coarse,lambda k:k[0]=="H060"),subset(base,lambda k:k[0]=="H060"))
peaks = [100*max(a) for a in zip(*refined.values())]
assert g["steps"] == 720 and a["steps"] == 550 and max(peaks) < 2
assert not any(r[0] for r in g["errors"].values())
assert sum(r[0] for r in a["errors"].values()) == len(refined)

print(json.dumps(dict(scope="L2/F15 fixed fields. Same control, same coefficient vector.",
    csv_source=json.loads(config)["source"], inputs=len(manifest), path_sha256_map_sha256=fingerprint,
    key="case, degrees, index from full (step uses second index)",
    errors_key="count over 2%, largest relative difference in %, key",
    analytic_natural_origins=len(origin), G3_to_G5=g, H060_G3_to_G5_subset=h,
    G5_128_to_256=a, mid_256_to_512=dict(fields=len(refined),
    max_pct_sampled_and_with_traces=peaks)),separators=(",",":")))
