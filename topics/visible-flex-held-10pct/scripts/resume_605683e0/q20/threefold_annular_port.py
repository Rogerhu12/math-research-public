"""Complete physical threefold annulus and oscillatory microtail operator at a nearby 24-height cut."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

from regular_cap_darboux import digest,write
from threefold_micro_binding import read_physical_packet
from threefold_regular_cap import R,W

HERE=Path(__file__).resolve().parent

def one(root,name):
    found=list(Path(root).rglob(name))
    if len(found)!=1:raise ValueError(f"Expected one {name} below {root}")
    return found[0]

def script(name,*args):
    subprocess.run([sys.executable,"-u",HERE/name,*map(str,args)],check=True)

class NativeMicroShooting:
    """Reuses an installed, pristine chord tree and executable; only the full physical field changes."""
    def __init__(self,original_artifact,prepared,warm_manifest=None,refined_graph=None):
        self.original=Path(original_artifact).resolve()
        self.first_manifest=Path(warm_manifest).resolve() if warm_manifest else None
        self.refined=Path(refined_graph).resolve() if refined_graph else None
        self.prepared=Path(prepared).resolve()
        if not (self.prepared/"frozen_flow_batch").is_file() or not (self.prepared/"chord-source/scripts/950f-tail-stage-port-v3.mjs").is_file():
            raise ValueError("Provide the source installation directly before original.instrument")
    def __call__(self,design,annulus,previous,destination):
        destination.mkdir()
        shutil.copytree(self.prepared/"chord-source",destination/"chord-source",symlinks=True)
        (destination/"frozen_flow_batch").symlink_to(self.prepared/"frozen_flow_batch")
        manifest=previous.parent/"native-manifest.json"
        if not manifest.is_file():manifest=self.first_manifest
        if manifest is None:raise ValueError("The first legacy seed requires its published native manifest")
        grid=["--refined-graph",self.refined] if self.refined else []
        script("threefold_micro_native.py","--original",self.original,"--design",design,"--annulus",annulus,
               "--warm",previous,"--warm-manifest",manifest,"--work",destination,*grid)
        return destination/"events/full-return/packet.json.gz"

class MicroAnnularDN:
    """Evaluate the same fixed metric; evaluate() verifies all 24 physical first and second trace differences."""
    def __init__(self,design,disk,annular_seed,native_seed,native_call,work):
        self.design,self.disk=Path(design).resolve(),Path(disk).resolve()
        self.annulus=Path(annular_seed).resolve();self.packet=Path(native_seed).resolve()
        self.native=native_call;self.work=Path(work).resolve();self.work.mkdir(exist_ok=True,parents=True)
        df=one(self.design,"microtail-linear-design.json");d=json.loads(df.read_bytes())
        self.connector=digest(df)
        if d["r_outer"]!=.000003 or d["r_inner"]!=3e-7:raise ValueError("Wrong fixed physical microtail")
        read_physical_packet(self.packet,d,self.connector)
        af=self.annulus/"annulus-2.npz";report=json.loads((self.annulus/"annulus-return.json").read_bytes())
        if report["connector_sha256"]!=self.connector or report["stages"][-1]["field_sha256"]!=digest(af):
            raise ValueError("The annular restart and genuine inner response must share the fixed connector")
        self.number=0
    def evaluate(self,height,*,rounds=4):
        H=np.asarray(height,dtype=float)
        M=len(H)
        if M not in (24,32) or H.shape!=(M,) or not np.isfinite(H).all():raise ValueError("Expected 24 or 32 physical cosine heights")
        self.number+=1;call=self.work/f"physical-request-{self.number:03d}";call.mkdir()
        hp=call/"physical-height.json";write(hp,H.tolist())
        ann=self.annulus;packet=self.packet
        for iteration in range(1,rounds+1):
            out=call/f"annulus-{iteration}";before=packet
            script("threefold_micro_annulus.py","--radial-normalization","--design",self.design,"--disk",self.disk,
                   "--height",hp,"--restart",ann/"annulus-2.npz","--packet",before,"--out",out)
            packet=self.native(self.design,out,before,call/f"native-{iteration}");ann=out
            checks=call/f"interface-{iteration}.json"
            script("threefold_micro_crosscheck.py","--disk",self.disk,"--design",self.design,"--annulus",ann,"--packet",packet,"--out",checks)
            c=json.loads(checks.read_bytes())
            if (c["physical_scale_slope_delta"]>1e-12 or c["relative_active_slope_delta"]>1e-7
                    or c["physical_scale_second_delta"]>1e-10 or c["relative_active_second_delta"]>1e-6):
                continue
            out_dn=ann/"full-DN"
            script("threefold_annulus_dn.py","--design",self.design,"--disk",self.disk,"--annulus",ann,
                   "--packet",before,"--matched-packet",packet,"--out",out_dn)
            derivative=json.loads((out_dn/"return.json").read_bytes());f=out_dn/"full-outer-dn.npz"
            if derivative["full_file"]!=digest(f) or derivative["native_packet_sha256"]!=digest(packet):
                raise ValueError("Different final two-sided derivative")
            with np.load(f) as v:
                if not np.array_equal(v["outer_H"],H):raise ValueError("Wrong outer height")
                first=v["slope"].copy();second=v["second"].copy();J=v["physical_DN"].copy()
            if J.shape!=(3*M+2,M) or not np.isfinite(J).all():raise ValueError("Incomplete whole-tail tangent")
            jets=dict(radius=R,backgroundSlope=W,backgroundSecond=-7*W/R,height=H.tolist(),
                      slope=first[1:].tolist(),second=second[1:].tolist(),meanSlopeCorrection=float(first[0]),
                      meanSecondCorrection=float(second[0]),meanSlope=float(W+first[0]),meanSecond=float(-7*W/R+second[0]))
            response=dict(converged=True,jets=jets,heightJetJacobian=J.ravel().tolist(),
                          source=dict(connector=self.connector,annulus=digest(ann/"annulus-2.npz"),native_packet=digest(packet),
                                      derivative=digest(f)),interface=c,
                          scope="Finite complete physical annulus plus original nonlinear microtail on the explicitly bound angular grid")
            write(call/"return.json",response)
            self.annulus,self.packet=ann,packet
            return response
        raise RuntimeError("Same-metric physical interface did not meet its trace tolerances; all actual fields were retained")
