"""Matched-state lower and upper scalar meridians with the genuine four physical borders."""
import argparse
import json
from pathlib import Path
import numpy as np
from material_terminal_envelope_inertia import sweep
from material_terminal_joint_radial_border import JointColumns
from material_terminal_load_budget import prepare,radial_file
from material_terminal_moments import Bank
from material_terminal_wave_energy import digest


def read_weight(path,header,width,rd):
    with path.open("rb") as stream:
        if stream.read(8)!=header:raise ValueError("wrong norm file")
        data=np.fromfile(stream,"<f8").reshape(-1,width)
    if not np.array_equal(data[:,:2],rd[:,:2]) or not np.all(np.isfinite(data)) or np.min(data[:,2:])<0:
        raise ValueError("invalid radial comparison data")
    return data[:,2:]


class PhysicalSource:
    """Real source values against R581's material trial, its two cuts, and its two gauges."""
    def __init__(self,paths,expected,scale):
        if len(paths)!=3 or len(expected)!=3:
            raise ValueError("three signed source arrays and their hashes are required")
        for p,h in zip(paths,expected):
            if digest(p)!=h:raise ValueError("source checksum mismatch")
        self.body,self.cut,self.gauges=[np.load(p,mmap_mode="r",allow_pickle=False) for p in paths]
        if self.body.ndim!=4 or self.body.shape[:3]!=(4119,7,355):
            raise ValueError("expected all material cell loads")
        self.cols=self.body.shape[3]
        if not 1<=self.cols<=8 or self.cut.shape!=(2,355,self.cols) or self.gauges.shape!=(2,self.cols):
            raise ValueError("expected two physical cut loads and the two material gauges")
        if not np.isfinite(scale) or scale<=0 or np.frexp(scale)[0]!=.5:
            raise ValueError("use one common positive dyadic power for source normalization")
        if any(a.dtype!=np.dtype("<f8") or not np.isfinite(a).all() for a in (self.body,self.cut,self.gauges)):
            raise ValueError("source must use finite signed binary64 values")
        self.scale=scale
        self.sha=list(expected)

def run(o):
    if digest(o.clock)!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("different material clock")
    B=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    rd=radial_file(o.radial)
    if digest(o.local) not in ("e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848",
                                "fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff"):
        raise ValueError("different six-column physical tube")
    coeff=np.array([json.loads(line) for line in o.local.read_text().splitlines()])
    if coeff.shape!=(582,8):raise ValueError("incomplete field and parameter columns")
    def table(l,r):return np.max(coeff[(coeff[:,0]<r)&(coeff[:,1]>l),2:],axis=0)
    midreceipt=json.loads(o.midpoint.with_suffix(".json").read_text())
    if digest(o.midpoint)!=midreceipt["sha256"] or midreceipt["minimumTrueZeroCoercivity"]<=.0998:
        raise ValueError("invalid matched midpoint norm certificate")
    H=read_weight(o.midpoint,b"MIDN0001",23,rd).reshape(-1,7,3)*1.125*(1+1e-10)
    aux,weak,res=prepare(B,table,rd)
    floors=np.array([1e-10,1e-10,1e-9])
    K=(aux-floors+1e-21)/1.05*(1+1e-9)
    if np.min(K)<=0:raise ValueError("nonpositive field allowance")
    margin=3e-10
    mu=1e-9 if o.which<0 else 1e-7
    aux=(1.05*K+floors+mu+margin)*(1+1e-9)
    extra=1.6e-7
    cc=8e-6
    weak[0]+=extra**2/mu+cc
    width=max(rd[:,1]-rd[:,0])*(1+1e-11)
    J=np.sqrt(1+(1+1062**2)*(width/11)**2)*(1+1e-11)
    res[0]=(np.sqrt(res[0])+extra*J)**2*(1+1e-11)
    budget=np.r_[2*weak+9*res/.0998,0.,0.]*(1+1e-9)+margin
    z=None
    if o.which<0:
        if digest(o.zero)!="4803043f45da4f3596873e26dcea2c49ad09ee39d129059e1196d4a7953b4308":
            raise ValueError("different matched radial test")
        z=JointColumns(rd,o.trace,o.inside,K,o.scale)
        z.mid=H
        z.s=read_weight(o.zero,b"ZTEST001",4,rd)*1.125*(1+1e-10)
        z.active=[0,0,0]
        z.maximumExcess=0.
    mer=np.r_[rd[:,0],rd[-1,1]]
    print(json.dumps(dict(side=o.which,fieldMaximum=K.max(axis=0).tolist(),
        cut=[.00009,.000017],northMetric=cc,metricReference=extra,
        weightedDirect=weak.tolist(),radialSources=res.tolist(),border=budget.tolist())),flush=True)
    ext=PhysicalSource(o.source_arrays,o.source_hashes,o.source_scale) if o.source_arrays is not None else None
    result=sweep(B,lambda l,r:table(l,r)[:4],o.which,(mer,aux,H),np.array([.00009,.000017+cc]),
                 midpoint_jump=True,signed_subspace=z,checkpoints=o.checkpoints,physical_source=ext)
    if ext is not None:
        result.update(sourceScale=ext.scale,sourceHashes=ext.sha,sourceCount=ext.cols,
                      sourceGauge=(ext.gauges/ext.scale).tolist(),
                      scalarPortOrder="eta,kappa,signed tests if lower,physical source coefficients,center gauge,amplitude gauge")
    if z is not None:
        result.update(testGram=z.G.tolist(),activeRadial=z.active,maximumExcess=z.maximumExcess)
    result.update(referenceField="R497 signed cubics",target="R596",scale=o.scale,border=budget.tolist(),
                  coefficientRadiusSHA=digest(o.local),
                  midpointSha256=digest(o.midpoint),physicalClockSHA=digest(o.clock),
                  omitted="directed endpoint inertia and physical restriction to signed-test span")
    o.out.write_text(json.dumps(result)+"\n")
    print(json.dumps(result),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("clock","head","local","radial","midpoint","out"):
        p.add_argument("--"+name,type=Path,required=True)
    for name in ("bank","low-border","high-border"):
        p.add_argument("--"+name,type=Path,action="append",required=True)
    p.add_argument("--inside",type=Path,action="append")
    p.add_argument("--zero",type=Path)
    p.add_argument("--checkpoints",type=Path)
    p.add_argument("--source-arrays",nargs=3,type=Path,metavar=("BODY","CUT","GAUGE"))
    p.add_argument("--source-hashes",nargs=3,default=[])
    p.add_argument("--source-scale",type=float,default=2.**-38)
    p.add_argument("--trace",type=Path)
    p.add_argument("--which",type=int,choices=(-1,1),required=True)
    p.add_argument("--scale",type=float,default=6.)
    run(p.parse_args())
