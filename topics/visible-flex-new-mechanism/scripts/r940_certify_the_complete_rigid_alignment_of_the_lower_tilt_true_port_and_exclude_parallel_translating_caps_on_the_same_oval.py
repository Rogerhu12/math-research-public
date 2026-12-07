"""Certify the new tilted port's rigid displacement and all rigid parallel-offset ports on this fixed oval."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys
import hard as old
import seed
Q=old.Q
R=old.rational
def separated():
    # The squared stationary cross-sectional radius exceeds this rational bound in every direction.
    rs=F(9547,2000)
    assert F(373,100)*F(391,387)+F(201,200)>rs
    a=F(37,20);H=F(877,200);cos=F(135,377);ss=F(352,377)
    assert cos*cos+ss*ss==1
    eta=F(49,50);w=F(59,400);threshold=F(3017,1000)
    p0=1-(1-cos)*(1+eta)/2
    ph2=ss*ss*(1+eta)/2;pz2=(1-cos)**2*(1-eta*eta)/4
    assert p0*p0+ph2+pz2==1
    c=(1-w)*a*a;zz=c+w*rs*rs;hh=zz+w*(1-w)*H*H
    tau=(threshold/2)**2
    assert min(c,zz,hh)>tau
    Schur=1-c*(p0*p0/(c-tau)+ph2/(hh-tau)+pz2/(zz-tau))
    assert Schur>0
    # The actual second proof uses a centered flat bottom disk and vertical centers, independent of the initial tilt.
    b=F(371,100);height=F(337,100)+2*F(203,200)
    assert (2*b*height)**2>F(43,10)**2*(4*b*b+height*height)
    old.S,old.C=R(352,377),R(135,377)
    hard=old.split_proof(((-Q,Q),),old.hard)
    focus=old.norm(old.B,old.add(old.Z,old.ONE))
    focus=old.norm(old.ONE,old.sub(focus,old.A))
    assert focus[0]>4*Q
    return dict(proper_bound=str(threshold),improper_bound="43/10",weight=str(w),Schur=str(Schur),
      signed_hard_separation="43/20",hard_inside_D="9999/1000",hard_partitions=hard,four_focus_lower_units=focus[0],scale=Q)

def parallel_box(box):
    radius,d=box
    r3=old.product(R(3),radius);r8=old.product(R(8),radius)
    if d[1]<r3[0]:return 0,"identity-and-half-translation"
    fixed=R(9547,2000)
    lower_x=old.sub(old.add(d,fixed),radius)
    if lower_x[0]>r8[1]:return 0,"diameter-horizontal"
    # Same two actual material stations. A near initial chord <2r and a later
    # upper displacement >=6r would imply intrinsic distance both <pi*r and >4r (1ppm is also safe).
    delta=old.sub(R(371,100),d)
    sd=old.sub(old.product(R(4),old.square(radius)),old.square(delta))
    if sd[0]<=0:return 0,None
    v=old.root(sd)
    # Current search boxes respect this strictly, eliminating the low-height alternative of the opposite-ball inequality.
    if v[0]<=radius[1]:return 0,None
    Hlo=old.add(R(203,200),old.add(old.product(R(2),radius),v))
    zm=old.add(R(203,200),old.add(radius,v))
    rest=old.sub(old.square(r8),old.square(zm))
    if rest[1]<0:return 0,"diameter-vertical"
    rhs=old.root(rest)
    amax=old.sub(rhs,lower_x)
    if amax[1]<0:return 0,"diameter-includes-the-upper-rim"
    amax=(0,amax[1])
    # In the half-rotation frame use sin(theta/2)=k * d_s and a horizontal translation tau*d_s.
    k=R(34,1000);t=R(763,1000)
    s=old.product(k,d)
    c=old.root(old.sub(old.ONE,old.square(s)))
    Hmax=old.product(R(9),radius)
    assert old.add(t,old.product(R(68,1000),Hmax))[1]<2*c[0]
    blockbase=old.norm(old.add(t,old.product(R(68,1000),R(203,200))),old.product(R(68,1000),R(983,200)))
    top_x=old.sub(old.sub(old.TWO,t),old.product(R(68,1000),Hlo))
    assert top_x[0]>0
    blockupper=old.norm(top_x,old.product(R(68,1000),amax))
    ratio=(max(blockbase[0],blockupper[0]),max(blockbase[1],blockupper[1]))
    loss=old.sub(r3,old.product(d,ratio))[0]
    return (loss,"explicit-all-phase-proper-alignment") if loss>0 else (0,None)

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    cand=separated()
    bounds=((R(983,1000)[0],R(203,200)[1]),(0,R(438,100)[1]))
    assert old.sub(old.product(R(9),R(203,200)),R(9547,2000))[1]<bounds[1][1]
    leaves=old.split_proof(bounds,parallel_box)
    p=out/'parallel-rigid-translation-complete-dyadic-certificate.jsonl'
    p.write_text(''.join(json.dumps(row,separators=(',',':'))+'\n' for row in leaves))
    h=out/'lower-tilt-hard-ball-enclosures.jsonl'
    h.write_text(''.join(json.dumps(row,separators=(',',':'))+'\n' for row in cand.pop('hard_partitions')))
    angles=seed.np.arange(131)*2*seed.np.pi/131
    grid=seed.np.linspace(seed.a,seed.b,99)
    seed.sine=352/377;seed.cosine=135/377;seed.beta=seed.math.atan2(352,135)
    spec=(.035,.86,.14,.965,1.,0.)
    W=seed.field(grid[:,None],angles[None,:],spec)
    M,N,K,area=seed.geometry(W)
    seed.np.savez_compressed(out/'new-physical-69-degree-port-and-its-two-hard-edges.npz',r=grid,u=angles,six=W,G=M,normal=N,K=K,
        terminal=seed.end,edge_six=W[[0,-1]],sine=seed.sine,cosine=seed.cosine,spec=spec)
    held=seed.measure(spec,127,263,.43)
    counts={k:sum(row[1]==k for row in leaves) for k in set(row[1] for row in leaves)}
    summary=dict(new_input=cand,new_true_field=held,parallel_certificate=dict(leaves=len(leaves),counts=counts,unresolved=0,
       min_explicit_alignment_slack=min(row[2] for row in leaves if row[1].startswith('explicit')),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('NEW_LOWER_TILT_AND_PARALLEL_TRANSLATION_GATE',json.dumps(summary))

if __name__=='__main__':main(Path(sys.argv[1]))
