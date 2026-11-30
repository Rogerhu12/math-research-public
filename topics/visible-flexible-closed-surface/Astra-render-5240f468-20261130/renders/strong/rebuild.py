#!/usr/bin/env python3
"""Sample the 46337706569 long-arm physical family, with all six original control hashes checked."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
REPO = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
SCRIPTS = "topics/visible-flexible-closed-surface/scripts"
SCIENCE = "9325f0563c7193430c038175ebf45067763282dd"
DISPLAY = "068ed5d2d6d9115d6171cd64f847c46d95da9504"
LEGACY = "efc44bdf86c736c2e2bda2fa280f9c7bf6d07681"
FRAME5 = "5af3e872febdb09ffb46b7f09d2ad3fe2a5ce09b"
HASH = {
    "collar": "c70fd90c0a60114876312acc6626fb5c2d48af2966abd2e0562cecec0d1a787b",
    "port": "f674e6be985619a836711763c6b39e5d6bd62a2ec23cf8b7b05d4e92f9d20247",
    "frozen": "2d9f977409cb05cb7c4e91ac0dccdb6b7476e13b1af783653e4e46ea27c2938c",
    "seed": "91bc3583175add44c3d8f9b0fe975349cb9bd7f270565e853489f17cf0c443f2",
    "core": "967c466ac9e715f3ba7b71a4e08c3f63226e630808ff7f9c94ce4a613665d43a",
    "background": "9a75c90d23f151f1676b9ffea12a6da62874b24b03757b6dbed6b7182141038b",
    "chart": "758295b6c54cf30c531eb2c1daca3bb446fea4c6d0c64235cce1af59be5faea1",
    "coarse_zero": "b33e9dcb1124cc98600036aac4940bc466b8542e51870bbfdb39110f0a6d9e63",
    "ancestor": "282bafa5a242cc41cd4b4b6f6ea45a19d56cd6cdb4482569806b45b484e7d47a",
    "fine_origin": "1d79735829ecdf4b26448cf3b757695d25a0b16de1e50e82a206f2df13ccefc9",
    "physical": "b02ccbaa1406977ae113346c0a226e5ff16d886ec9f94032d44182392866a0d4",
}
DISK = (
    "1088e72efd4c0c430a03fd3d4dae6b7875a8b227b3ae725f6f6028a6bf2c76cf",
    "710dde81e7a0ec3af7576982b5cd9a29f0113a54aad66e2ebc7fa152c0b3f419",
    "cbadcc30117c70c2ed0e24b657862e7251697873adb4eba2e888e23ac1f6a6de",
    "3f158878465cd8b9b5782115a57e3ca3caaec0f6ab605e85a98fcf6a92a1d468",
)
for k in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[k] = "1"


def digest(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def check(path, role):
    actual = digest(path)
    if actual != HASH[role]:
        raise ValueError(f"{role} has SHA-256 {actual}, expected {HASH[role]}")
    return Path(path)


def module(name, directory):
    spec = importlib.util.spec_from_file_location(name, directory / (name + ".py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def source(work):
    for revision in (SCIENCE, DISPLAY, LEGACY, FRAME5):
        check_commit = subprocess.run(["git", "-C", str(REPO), "cat-file", "-e", revision+"^{commit}"],
                                      stderr=subprocess.DEVNULL)
        if check_commit.returncode:
            subprocess.run(["git", "-C", str(REPO), "fetch", "--filter=blob:none", "--depth=1",
                            "origin", revision], check=True)
    archive = work / "src"
    scripts = archive / SCRIPTS
    if not scripts.is_dir():
        archive.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryFile() as fp:
            subprocess.run(["git", "-C", str(REPO), "archive", SCIENCE, SCRIPTS], stdout=fp, check=True)
            fp.seek(0)
            with tarfile.open(fileobj=fp) as tf:
                tf.extractall(archive, filter="data")
    for rev, name, dest in (
        (LEGACY, "3f95_short_curvature_bridge.py", work / "legacy.py"),
        (FRAME5, "3f95_strong_99958_frame.py", work / "frame5.py"),
        (DISPLAY, "3f95_strong_reduced_arm_meshes.py", scripts / "3f95_strong_reduced_arm_meshes.py"),
    ):
        dest.write_bytes(subprocess.check_output(["git", "-C", str(REPO), "show", f"{rev}:{SCRIPTS}/{name}"]))
    return scripts



def calibrate(scripts, work):
    """Select an arithmetic backend by the two original physical input hashes."""
    env = os.environ.copy()
    base = work / "prefix"
    base.mkdir(exist_ok=True)
    # A prior successful probe records only numerical-library switches. The
    # child still verifies source, material and all accepted position hashes.
    options = [{}]
    no512 = "AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL"
    glibc = "glibc.cpu.hwcaps=-AVX512F,-AVX512VL,-AVX512BW,-AVX512DQ,-AVX512CD"
    for blas in ("Haswell","Zen",""):
        update = dict(NPY_DISABLE_CPU_FEATURES=no512,GLIBC_TUNABLES=glibc)
        if blas:
            update["OPENBLAS_CORETYPE"] = blas
        options.append(update)
    fingerprint = work / "backend.json"
    if fingerprint.is_file() and (base/"k617-level6144.npz").exists():
        check(base/"k617-level6144.npz","collar")
        selected = json.loads(fingerprint.read_text())
    else:
        for switches in options:
            with tempfile.TemporaryDirectory(prefix="arithmetic-",dir=work) as d:
                trial = Path(d)
                conf = {**env,**switches}
                collar = trial/"k617-level6144.npz"
                print("Probe the original collar and port with",switches or "native CPU",flush=True)
                subprocess.run([sys.executable,str(scripts/"3f95_strong_material_collar.py"),
                                "--angular-primitive","--levels","6144","--out",str(collar.with_suffix(".json"))],
                               env=conf,check=True)
                if digest(collar)!=HASH["collar"]:
                    print("Different collar identity:",digest(collar),flush=True)
                    continue
                subprocess.run([sys.executable,str(scripts/"3f95_r329_m15_port_replay.py"),"--new-candidate",
                                "--work",str(trial/"disk")],env=conf,check=True,stdout=subprocess.DEVNULL)
                if digest(trial/"disk/d3-port-m15.json") != HASH["port"]:
                    print("Different disk mouth:",digest(trial/"disk/d3-port-m15.json"),flush=True)
                    continue
                selected = switches
                shutil.move(collar,base/collar.name)
                fingerprint.write_text(json.dumps(selected)+"\n")
                break
        else:
            raise RuntimeError("This host did not reproduce the 7763 arithmetic after testing native and AVX2 backends")
    os.execve(sys.executable,[sys.executable,str(__file__),*sys.argv[1:]],
              {**env,**selected,"STRONG_B02_ARITHMETIC":"1"})


def registers():
    data = json.loads((HERE / "controls.json").read_text())
    if data["source_job"] != 141581772703 or len(data["stages"]) != 6:
        raise ValueError("Unexpected original control log")
    def hexadecimal(short):
        if "0x" in short:
            return short
        frac, sep, exp = short.partition("@")
        sign = "-" if frac.startswith("-") else ""
        return sign + "0x1." + frac.removeprefix("-") + "p" + (exp if sep else "-1")
    rows = []
    for j, r in enumerate(data["stages"]):
        cuts = []
        for line in r["cuts"].splitlines():
            signed, c, s = line.split()
            ix = int(signed)
            cuts.append([abs(ix), 1 if ix > 0 else -1, hexadecimal(c), hexadecimal(s)])
        dual = []
        for line in r["dual"].splitlines():
            idx, weight = line.split()
            dual.append([int(idx), hexadecimal(weight)])
        packet = {k:r[k] for k in ("smoothing", "base", "scale", "trust", "alpha", "direction_SHA256")}
        packet.update(version=1, kernel=data["kernel"], cuts=cuts, dual=dual)
        row = {k:r[k] for k in ("level", "previous", "position", "geometry", "peaks", "external_alpha_hex")}
        row.update(chart=HASH["chart"], frozen=HASH["frozen"], frozen_spatial_group=HASH["background"],
                   basis_source=data["kernel"], source=data["source"], full_space_controls=packet,
                   exact_nest_parent=None if j < 2 else HASH["ancestor"])
        rows.append(row)
    return rows


def rebuild(inputs, scripts, work, S):
    import numpy as np
    result = {}
    rows = registers()
    def consume(a):
        paths = {k:check(getattr(a,k), k).resolve() for k in ("collar","port","frozen","seed","core")}
        a.background = check(a.overlay, "background")
        controls = work / "physical-controls"
        controls.mkdir(exist_ok=True)
        a.chart = controls / "actual-identity-chart.npz"
        with a.chart.open("wb") as f:
            np.savez_compressed(f, C=np.zeros((11,13)), cap=.72, L=1.23, spans=12, modes=6,
                                physicalSHA=HASH["background"], frozenSHA=HASH["frozen"], sourceSHA=digest(S.__file__))
        check(a.chart, "chart")
        S.prod.verify_disk(a.port)
        a.physical = controls / "original-zero.npz"
        if not a.physical.exists():
            S.full.create(a.background, a.chart, a.physical)
        check(a.physical, "coarse_zero")
        ancestor = None
        for count, stage in ((96, rows[:2]), (192, rows[2:])):
            if count == 192:
                ancestor = check(a.physical, "ancestor")
                a.physical = controls / "exactly-nested.npz"
                if not a.physical.exists():
                    S.nest.create(ancestor, a.chart, 1.23, a.physical)
                check(a.physical, "fine_origin")
            child_dir = controls / f"W{count}"
            existing = child_dir / f"green-replay-{len(stage)}.npz"
            if existing.is_file() and digest(existing) == stage[-1]["position"]:
                a.physical = existing
                continue
            a.nest_parent = ancestor
            a.rational_bounds = S.nest.validate(a.physical, ancestor, 1.23)
            F = S.actual_field(a)
            observer = S.prod.independent_observer(F)
            a.physical = S.green.recover_chain(S, observer, a.physical, stage, child_dir, ancestor)
            peaks, _ = observer.scores(S.legacy.components(observer.V, observer.U))
            if max(abs(np.asarray(peaks) - stage[-1]["peaks"])) > 4e-13:
                raise ArithmeticError("Independent material-grid observation changed")
            del F, observer
        check(a.physical, "physical")
        paths.update(physical=a.physical, chart=a.chart, background=a.background, ancestor=ancestor)
        result.update({k:str(Path(p).resolve()) for k,p in paths.items()})
        inputs.write_text(json.dumps(result, indent=2) + "\n")
    S.prod.canon.main = consume
    S.prod.canon.production(SimpleNamespace(work=work/"prefix", frame_source=work/"frame5.py",
                                          legacy_source=work/"legacy.py", continuation_steps=0))
    if not result:
        raise ValueError("Original R327 prefix did not return a field")


def material_grid(old, ports):
    """A conforming, coarser material sampling of the unchanged two arm holes."""
    import numpy as np
    v = np.linspace(-old.WIDTH, old.WIDTH, old.M + 1)
    u = [0.]
    port_nodes = {}
    for i, p in sorted(enumerate(ports), key=lambda row:row[1].u % old.TAU):
        core = p.u % old.TAU + np.arcsin(p.k*v)/p.k
        n = math.ceil((core[0]-u[-1])/.12)
        u.extend(np.linspace(u[-1], core[0], n+1)[1:])
        port_nodes[i] = len(u)-1
        u.extend(core[1:])
    n = math.ceil((old.TAU-u[-1])/.12)
    u.extend(np.linspace(u[-1], old.TAU, n+1)[1:-1])
    z = np.r_[[-.350,-.335,-.315,-.29,-.265], v, [.265,.29,.315,.335,.350]]
    return np.array(u), z, port_nodes


def retained(rings, step):
    import numpy as np
    return rings[np.unique(np.r_[np.arange(0,len(rings),step),len(rings)-1])]


def sample(scripts, inputs, out, frames, S):
    import numpy as np
    paths = {k:check(v,k) for k,v in json.loads(inputs.read_text()).items()}
    ancestor = paths.pop("ancestor")
    a = SimpleNamespace(**paths)
    F = S.actual_field(a)
    S.nest.validate(a.physical, ancestor, F.L)
    old = module("3f95_r338_closed_meshes", scripts)
    geometry = module("3f95_strong_reduced_arm_meshes", scripts)
    arms = old.load("arm_impl", "2ecf-r299-actual-thick-arms-and-tapered-central-belt-v3.py")
    body = old.load("belt_impl", "2ecf-r327-k617-0350-complete-physical-belt.py")
    ep = old.load("port_impl", "3f95_short_exact_port.py")
    # The source loader checks all FOUR native arrays. Use the R329 M15 tensors
    # authenticated by this run, including its own exact r=27/20 outer two-jet.
    old.ARRAYS = DISK
    disk = old.Disk(a.port.parent / "d3fine.json", a.port.parent / "d3m15.npz", ep)
    F.ends.rc = np.stack([disk.port[:,c,n//3] for c,n in F.ends.rm], axis=1)
    geo = F.mat.NormalCurve()
    ports,specs = body.setup(arms,F.mat,None,.617,np.pi/3,.350)
    if specs != ((1.45,1.15,"short"),(1.45,1.05,"short")):
        raise ValueError("The original long-arm lengths changed")
    with np.load(a.collar, allow_pickle=False) as z:
        sleeve = F.br.upper.Collar(geo, z["mesh"], z["deltaSpectrum"])
    old.M = 8
    old.grids = lambda p: material_grid(old,p)
    times = np.linspace(0.,1.,frames)
    positions = []
    maximum_seam = maximum_grip = 0.
    for i, t in enumerate(times):
        phase = old.PHASE * (1.-t)
        mesh = old.Mesh()
        u, top, bottom, held, ref = old.central(mesh,arms,body,geo,ports,specs,phase)
        collar,bridge,cap,pole = geometry.surface_rings(S,F,sleeve,disk,ancestor,u-phase)
        mesh.seam("collar/bridge",collar[-1],bridge[0])
        mesh.seam("bridge/disk",bridge[-1],cap[0])
        exterior = np.concatenate((retained(collar,2),retained(bridge,3)[1:],retained(cap,3)[1:]))
        rotated = arms.rotation(exterior,phase)
        pole = arms.rotation(pole,phase)
        for sense, rim in ((1,top),(-1,bottom)):
            sign = np.array([1.,1.,sense])
            mesh.seam(f"belt/collar {sense}",np.asarray(mesh.vertices)[rim],rotated[0]*sign)
            for row in rotated[1:]:
                ring = mesh.points(row*sign)
                mesh.strip(rim,ring)
                rim = ring
            mesh.fan(rim,mesh.points(pole*sign)[0])
        v = arms.holding_frame(np.asarray(mesh.vertices),ports[1],phase,initial=old.PHASE)
        grip_error = float(np.max(np.linalg.norm(v[held]-ref,axis=1)))
        if grip_error >= 1e-14:
            raise ValueError("Second-arm material labels moved")
        maximum_grip = max(maximum_grip,grip_error)
        maximum_seam = max(maximum_seam,max(mesh.seams.values()))
        v[held] = ref
        if i == 0:
            original_faces = np.asarray(mesh.faces,dtype=np.int32)
            faces = old.orient(original_faces.copy(),v)
            mask = np.zeros(len(v),bool)
            mask[held] = True
        elif (not np.array_equal(original_faces,np.asarray(mesh.faces)) or
              not np.array_equal(np.flatnonzero(mask),np.sort(held)) or
              not np.array_equal(positions[0][mask],v[mask].astype(np.float32))):
            raise ValueError("Phase changed connectivity, material mask or held points")
        positions.append(v.astype(np.float32))
        print(f"sample {i+1}/{frames}: {len(v)} vertices, {len(faces)} faces",flush=True)
    positions = np.stack(positions)
    if not np.isfinite(positions).all() or np.allclose(positions[0],positions[-1]):
        raise ArithmeticError("Nonfinite or stationary family")
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out / "mesh.npz", positions=positions, faces=faces, hold_mask=mask, times=times)
    report = dict(label="Strong main branch / original R327 long arms", run=46337706569, job=141581772703,
        scientific_commit=SCIENCE, mesh_helper_commit=DISPLAY,
        source_paths=[SCRIPTS+"/"+name for name in ("3f95_strong_99958_replay.py","3f95_strong_99958_sobolev_continuation.py",
                      "3f95_strong_99958_green_controls.py","3f95_strong_99958_exact_nesting.py",
                      "3f95_strong_material_warp.py","3f95_r338_closed_meshes.py","3f95_strong_reduced_arm_meshes.py",
                      "2ecf-r327-k617-0350-complete-physical-belt.py","2ecf-r299-actual-thick-arms-and-tapered-central-belt-v3.py")],
        scientific_notes=["topics/visible-flexible-closed-surface/notes/2026-11-30-3f95-strong-six-complete-positions-on-2d9f.md",
                          "topics/visible-flexible-closed-surface/results/R340-complete-initial-diameter-and-relative-thickness-budget.md"],
        legacy_source=LEGACY, first_five_source=FRAME5, physical_inputs=HASH, native_disk_array_sha256=DISK,
        original_geometry_sha256="085cea1b88d41abc9f7f8ec785bee52d64c1bf7e37abc124d8db9026e7f09c14",
        original_gram_sha256="a604b172422d5ec55dc83340f33d0f5714f26859d70856bac125698edc77f2c1",
        model="Two M15-filled crowns, reversible reflected copies over R327 belt, collar, bridge, and two bent rigid arms with terminal arclengths 1.15 and 1.05.",
        phase="eta=1.035*(1-t). Each raw position uses the original material label and its rotated shift u-eta. The prescribed port-2 frame maps that arm to its initial pose.",
        H="Entire second solid arm's boundary surface from its planar circular root through the rounded terminal pole. In arms.points use port index 1, all five meridian pieces in arms.surface_rings(1,'short',1.45,.24,1.05) and all angular chi modulo 2*pi.",
        initial_diameter_upper=3.759, held_hausdorff_lower=.7733594, held_over_D_strict_lower=.20573,
        grip_diameter_over_D_strict_lower=.38828, euclidean_quotient_over_D_strict_lower=.06079,
        full_gram_bridge_interval=[.0003273960925193954,.005879770096416683],
        complete_gram_interval=[.0003273960925193954,.005879770096416683],
        rationale_complete_gram="Bridge dominates. Its certified upper and lower enclosure is over the continuous annulus. The R327 belt and rigid arms have invariant Gram, the source collar upper is 1.030e-7, the M15 disk upper is 4.334e-12.",
        gram_norm="Supremum over all material sites and phases of the spectral norm of g^(-1/2)(DF^T DF-g)g^(-1/2), including shear. Five sampled grid maximum 0.0003249880267306088.",
        any_fixed_metric_lower=.0003245451685850763, mesh_display_only=True, time_count=frames,
        vertices=len(mask), triangles=len(faces), gripped_vertices=int(mask.sum()), maximum_independent_grip_error=maximum_grip,
        maximum_seam_error=maximum_seam, topology="Single connected orientable closed triangulation. Two faces per edge, one cycle per vertex link.",
        output_sha256=digest(out / "mesh.npz"), control_file_sha256=digest(HERE / "controls.json"))
    (out / "provenance.json").write_text(json.dumps(report,indent=2)+"\n")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--frames",type=int,default=17)
    p.add_argument("--work",type=Path)
    p.add_argument("--inputs",type=Path,help="Optional already reconstructed and hash-checked local path manifest")
    args = p.parse_args()
    if args.frames < 3 or args.frames % 2 != 1:
        raise ValueError("Choose an odd number of frames >=3 to include the exact midpoint")
    if args.work is None:
        args.work = Path(os.environ.get("STRONG_B02_WORK") or tempfile.mkdtemp(prefix="strong-b02-"))
        os.environ["STRONG_B02_WORK"] = str(args.work)
    work = args.work.resolve()
    work.mkdir(exist_ok=True,parents=True)
    scripts = source(work)
    manifest = args.inputs or work / "input-paths.json"
    if not manifest.is_file() and not os.environ.get("STRONG_B02_ARITHMETIC"):
        calibrate(scripts,work)
    S = module("3f95_strong_99958_sobolev_continuation",scripts)
    if not manifest.is_file():
        if args.inputs:
            raise ValueError("Missing requested existing physical manifest")
        rebuild(manifest, scripts, work, S)
    sample(scripts, manifest,args.output.resolve(),args.frames,S)


if __name__ == "__main__":
    main()
