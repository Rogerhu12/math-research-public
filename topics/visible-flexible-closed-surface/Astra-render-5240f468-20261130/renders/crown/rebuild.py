#!/usr/bin/env python3
"""Reconstruct the registered R373 family at marked material points."""
import argparse
import fcntl
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
import sys

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
flags = Path("/proc/cpuinfo").read_text().lower()
if "avx512f" in flags:
    os.environ["NPY_DISABLE_CPU_FEATURES"] = "AVX512F,AVX512CD,AVX512_KNL,AVX512_KNM,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR"
    os.environ["OPENBLAS_CORETYPE"] = "Zen"
sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parents[2]
SCRIPTS = TOPIC / "scripts"
BASE = "c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d"
BASE_COEF = "3d2731f7418ef866c1a3429dcd56e4c3b8da7c49bea1af7037ab2f997a865587"
DELTA = "97ee90654c9fb86399956ab7e970631eadfc8aa340d5d8247b7eae7e88a61942"
DELTA_COEF = "1aa1cc0d39dbecaefcc85c11790453e2d1f43f88c9183aacbbbab6018810f38e"
TARGET = "a1b9686566539dd1d595ff96608057b969af516f55af9f0efa0e5b16e7da36e0"
spec = importlib.util.spec_from_file_location("r366_mesh", SCRIPTS / "3f95_r262_ascending_torus_meshes.py")
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class Crown(model.Surface):
    def __init__(self, manifest, base, increment):
        if (sha(base), sha(increment)) != (BASE, DELTA):
            raise ValueError("Incorrect physical input archives")
        super().__init__(manifest, base)
        with np.load(increment, allow_pickle=False) as inc:
            self.delta = inc["x"].copy()
            self.delta_space = tuple(inc["space"])
            match = (
                self.identity["coefficient"] == BASE_COEF
                and model.source.digest(self.delta) == DELTA_COEF
                and self.identity["numerical_target"] == str(inc["target_sha"]) == TARGET
                and str(inc["additive_base_field"]) == BASE
                and str(inc["additive_base_coefficient"]) == BASE_COEF
                and self.space == (32, 16) and self.delta_space == (64, 16)
                and self.delta.shape == (63*50,)
                and json.loads(str(inc["modal"])) == self.modal
                and tuple(inc["design"]) == tuple(self.design)
                and float(inc["cut"]) == model.CUTOFF
            )
            if not match:
                raise ValueError("Incompatible base or 64-span increment")

    def bridge(self, material_u, eta):
        # The parent writer includes the entire 960-mode donor, the selected
        # modal recovery and the physical 32-span displacement exactly once.
        parent = super().bridge(material_u, eta)
        ring = np.linspace(0., 1., 33)
        radial, angular = model.fixed.tensor(ring, material_u-eta, *self.delta_space, self.design[3])
        coef = self.delta.reshape(radial[0].shape[1], angular[0].shape[-1])
        displacement = np.einsum("tk,uck->tuc", radial[0] @ coef, angular[0], optimize=True)
        if np.max(np.abs(displacement[[0,-1]])) != 0 or np.max(np.abs(displacement)) == 0:
            raise ValueError("The actual 64-span position or mouth trace is missing")
        return parent + model.old.cylinder(displacement, material_u)


def angular_grid(ports):
    # Keep every labelled square opening and its circumferential material nodes.
    # The change from R366's printer mesh is sampling density only.
    m = model.old.M
    x = np.linspace(-model.old.WIDTH, model.old.WIDTH, m+1)
    labels, starts = [0.], {}
    for i, port in sorted(enumerate(ports), key=lambda v: v[1].u % (2*np.pi)):
        core = port.u % (2*np.pi) + np.arcsin(port.k*x)/port.k
        count = int(np.ceil((core[0] - labels[-1])/.098))
        labels.extend(np.linspace(labels[-1], core[0], count+1)[1:])
        starts[i] = len(labels)-1
        labels.extend(core[1:])
    labels.extend(np.linspace(labels[-1], 2*np.pi, int(np.ceil((2*np.pi-labels[-1])/.098))+1)[1:-1])
    return np.array(labels), None, starts


class MeshWithWires(model.old.Mesh):
    def __init__(self):
        super().__init__()
        self.wires = []
        self.previous = None
        self.strip_index = 0

    def strip(self, lower, upper):
        super().strip(lower, upper)
        if self.previous is None or not np.array_equal(self.previous, lower):
            self.strip_index = 0
        if self.strip_index % 5 == 0:
            self.wires.extend(zip(lower, np.roll(lower, -1)))
        meridians = np.linspace(0, len(lower), 12, endpoint=False).astype(int)
        self.wires.extend(zip(lower[meridians], upper[meridians]))
        self.previous = upper
        self.strip_index += 1


def registered_frame(body, t):
    mesh = MeshWithWires()
    eta = model.PHASE*(1-t)
    u, upper, lower, held, reference = model.central(mesh, body, eta)
    # Central belt rings and meridians use actual topology edges and avoid the two holes.
    n = len(u)
    m = model.old.M
    zcount = 2*9 + m+1
    _, _, start = angular_grid(body.ports)
    used = np.ones((zcount, n), dtype=bool)
    for left in start.values():
        used[10:9+m,left+1:left+m] = False
    indices = np.full(used.shape, -1, dtype=int)
    indices[used] = np.arange(used.sum())
    central_edges = {tuple(sorted((a,b))) for tri in mesh.faces
                     for a,b in ((tri[0],tri[1]), (tri[1],tri[2]), (tri[2],tri[0]))}
    for row in indices[::4]:
        mesh.wires.extend((a,b) for a,b in zip(row,np.roll(row,-1)) if tuple(sorted((a,b))) in central_edges)
    for col in indices[:,::max(1,n//12)].T:
        mesh.wires.extend((a,b) for a,b in zip(col,col[1:]) if tuple(sorted((a,b))) in central_edges)
    sleeve, bridge, crown = body.closing(u, eta)
    reflect = np.array([1.,1.,-1.])
    mesh.seam("upper_central", np.asarray(mesh.vertices)[upper], sleeve[0])
    mesh.seam("lower_central", np.asarray(mesh.vertices)[lower], sleeve[0]*reflect)
    mesh.seam("donor_to_bridge", sleeve[-1], bridge[0])
    mesh.seam("bridge_to_crown", bridge[-1], crown[0])
    mesh.seam("inner_equator", crown[-1], crown[-1]*reflect)
    # Retain all three exact interfaces, the native special donor cuts and the
    # crown/vertical-sleeve join. Every remaining row is an evaluated source ring.
    def rows(a, extra=()):
        ids = np.unique(np.r_[np.arange(0,len(a),2), np.array(extra, int), len(a)-1])
        return a[ids]
    skin = np.concatenate([rows(sleeve, (1,2))[1:], rows(bridge)[1:], rows(crown, (32,))[1:]])
    equator = mesh.points(skin[-1])
    for mult, first in ((np.ones(3), upper), (reflect, lower)):
        loc = first
        for ring in skin[:-1]:
            next_loc = mesh.points(ring*mult)
            mesh.strip(loc, next_loc)
            loc = next_loc
        mesh.strip(loc, equator)
    xyz = model.arms.holding_frame(np.asarray(mesh.vertices),body.ports[1],eta,initial=model.PHASE)
    error = float(np.linalg.norm(xyz[held] - reference,axis=1).max())
    if error >= 1.e-14:
        raise ValueError(("Held arm registration changed", t, error))
    xyz[held] = reference
    mask = np.zeros(len(xyz),bool)
    mask[held] = True
    return xyz, np.asarray(mesh.faces, dtype="<i4"), mask, error, mesh.seams, mesh.wires


def main(args):
    model.old.M = 8
    model.old.grids = angular_grid
    body = Crown(args.manifest, args.base, args.increment)
    times = np.linspace(0.,1.,args.frames)
    if args.frames < 3 or args.frames%2 == 0:
        raise ValueError("Need odd frame count including the middle")
    args.out.mkdir(parents=True,exist_ok=True)
    args.series.parent.mkdir(parents=True,exist_ok=True)
    frames, seam_max, stls = [], {}, []
    held_roundoff = 0.
    for i,t in enumerate(times):
        xyz, raw, mask, error, seams, wires = registered_frame(body,float(t))
        held_roundoff = max(held_roundoff,error)
        for name,value in seams.items():
            seam_max[name] = max(seam_max.get(name,0.),value)
        if i == 0:
            hold_mask = mask
            winding = model.old.orient(raw.copy(),xyz)
            wire_edges = np.unique(np.sort(np.asarray(wires, dtype="<i4"), axis=1), axis=0)
            template = raw
            topology = model.topology(winding,len(xyz))
        elif (not np.array_equal(template,raw) or not np.array_equal(mask,hold_mask)
              or not np.array_equal(frames[0][mask],xyz[mask].astype("<f4"))):
            raise ValueError("Time variation in marked connectivity or held frame")
        frames.append(xyz.astype("<f4"))
        if i in (0,len(times)//2,len(times)-1):
            dest = args.out / ("t"+{0:"0",len(times)//2:"05",len(times)-1:"1"}[i]+".stl")
            stats,rounded = model.stl.write_stl(dest,xyz,winding,str(t))
            with dest.open("r+b") as output:
                output.write(f"R373 complete c4b3+97ee torus; t={t:g}; held material arm".encode().ljust(80,b" "))
            packed = np.dtype([("normal","<f4",(3,)),("p","<f4",(3,3)),("attr","<u2")])
            readback = np.fromfile(dest,dtype=packed,offset=84)
            if not np.array_equal(readback["p"],rounded[winding]):
                raise ValueError("STL readback changed the material surface")
            stats.update(t=float(t),sha256=sha(dest))
            stls.append(stats)
    positions = np.stack(frames)
    nonlinear = np.linalg.norm(positions[len(times)//2]-.5*(positions[0]+positions[-1]),axis=-1)
    if nonlinear.max() < 1.e-4:
        raise ValueError("Lost physical phase dependence")
    np.savez_compressed(args.series,positions=positions,faces=winding.astype("<i4"),
                        hold_mask=hold_mask,times=times,wire_edges=wire_edges)
    report = dict(
        result="R373",run=46353209359,job=141631212721,
        science_commit="77dd03521454f34d2d34e00fef27d042c91b4ff6",
        workflow_commit="dcf609ac71220c645d8d9f03083dfe3a83110b77",
        trigger_commit="fabb16aaa7ac7f12cb1baa6df541826d4bbca32b",
        source_mesh="scripts/3f95_r262_ascending_torus_meshes.py",
        source_mesh_sha256=sha(Path(model.__file__)),source_sampler_sha256=sha(__file__),
        original_source="results/R373-actual-additive-crown-descent-and-complete-strong-geometry.md",
        manifest_sha256=sha(args.manifest),finite_donor_sha256=body.source.payload_sha,
        target_sha256=TARGET,base_archive_sha256=BASE,base_coefficient_sha256=BASE_COEF,
        increment_archive_sha256=DELTA,increment_coefficient_sha256=DELTA_COEF,
        formula="X_original + W_32(c4b3) + W_64(97ee); eta=1.15(1-t)",
        H="The complete second physical arm including the circular base, shoulder, straight, bend, final straight and tip; port index 1, material angle u1=.575+2*pi/3, root radius .233; all circumferential labels chi mod 2*pi.",
        held_diameter_over_D_strict_lower=.38828677,held_over_D_strict_lower=.22137004,
        euclidean_over_D_strict_lower=.06480047,reach_over_D_strict_lower=.03059324,
        gram_upper=.031579263213909484,gram_positive_lower_at_protected_latitude=.025883743200509186,
        certificate_scope="Published R373 continuum bounds. STL and NPZ are finite samplings in the analytic holding frame.",
        frames=len(times),vertices=len(hold_mask),held_vertices=int(hold_mask.sum()),topology=topology,
        largest_seam_position_residual=seam_max,independent_held_max_before_roundoff_fix=held_roundoff,
        maximum_midpoint_to_linear_chord=float(nonlinear.max()),series_sha256=sha(args.series),STL=stls)
    (args.out / "provenance.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")


MANIFEST = "7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e"
DONOR = "5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90"
RECIPE = TOPIC/"notes"/"2026-11-30-3f95-r262-97ee-four-selected-controls.json"


def verify(path, checksum):
    if not path.is_file() or sha(path) != checksum:
        raise ValueError(f"Expected {checksum} at {path}")


def restore_donor(shared):
    donor = shared/"g07fine"
    shared.mkdir(parents=True,exist_ok=True)
    with (shared/"g07fine.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not donor.exists():
            with tempfile.TemporaryDirectory(dir=shared) as stage:
                dest = Path(stage)/"g07fine"
                subprocess.run(["node",SCRIPTS/"3f95_short_arc_gentle_donor.cjs",
                                "gentle07","6144","960","128",dest],check=True)
                verify(dest/"manifest.json", MANIFEST)
                verify(dest/"cartesian-harmonics.f64", DONOR)
                dest.rename(donor)
        verify(donor/"manifest.json", MANIFEST)
        verify(donor/"cartesian-harmonics.f64", DONOR)
    return donor/"manifest.json"


def restore_archives(manifest, work):
    # Historic scalar controls reconstruct original vector directions and SHA-check
    # every accepted step. The optimization search and interval forest are separate.
    work.mkdir(parents=True,exist_ok=True)
    with (work/"replay.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        base = work/"c4b3.npz"
        inc = work/"97ee.npz"
        if base.is_file() and inc.is_file():
            verify(base,BASE)
            verify(inc,DELTA)
            return base, inc
        with tempfile.TemporaryDirectory(dir=work) as name:
            stage = Path(name)
            warm, direct, overlay = (stage/k for k in ("seed","base","increment"))
            def execute(script,*args):
                subprocess.run([sys.executable,"-u",SCRIPTS/script,"--manifest",manifest,*args],check=True)
            execute("3f95_r262_ascending_selected_replay.py","--out",warm)
            execute("3f95_r262_ascending_selected_32.py","--scripts",SCRIPTS,
                    "--warm",warm/"fixed","--out",direct)
            execute("3f95_r262_ascending_tail_continue.py","--warm",warm/"fixed",
                    "--report",direct/"quadratic-receipt.json","--out",overlay,
                    "--replay-recipe",RECIPE,"--steps","0")
            result = json.loads((overlay/"additive-receipt.json").read_bytes())
            p, q = Path(result["base_path"]), overlay/result["history"][-1]["path"]
            verify(p,BASE)
            verify(q,DELTA)
            if result["replayed_steps"] != 4 or result["new_steps"] != 0:
                raise ValueError("Original four accepted 64-span controls were not restored")
            shutil.copyfile(p,base)
            shutil.copyfile(q,inc)
    return base,inc


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, default=HERE)
    cli.add_argument("--frames",type=int,default=17)
    cli.add_argument("--manifest",type=Path,help="Existing authenticated original donor manifest")
    cli.add_argument("--base",type=Path,help="Existing original c4b3 archive")
    cli.add_argument("--increment",type=Path,help="Existing original 97ee overlay archive")
    cli.add_argument("--shared-work",type=Path,default=Path(tempfile.gettempdir())/"astra-render-5240f468")
    args = cli.parse_args()
    if bool(args.base) != bool(args.increment):
        cli.error("--base and --increment must be supplied together")
    args.manifest = args.manifest or restore_donor(args.shared_work)
    if not args.base:
        args.base, args.increment = restore_archives(args.manifest,args.shared_work/"r373")
    args.out = args.output
    args.series = args.out/"geometry.npz"
    main(args)
