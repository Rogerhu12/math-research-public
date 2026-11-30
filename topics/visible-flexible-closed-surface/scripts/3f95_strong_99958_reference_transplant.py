"""Test and transfer the actual frozen-reference spline controls into the outer strong bridge."""
from fractions import Fraction as Q
import hashlib
from pathlib import Path

import numpy as np


def array_sha(x):
    return hashlib.sha256(np.ascontiguousarray(x).view(np.uint8)).hexdigest()


def lift(nest,state,n,m):
    L,n0,m0,C=state
    if n<n0 or m<m0 or C.shape!=(n0-1,3*m0+2):
        raise ValueError("The active position cannot contain every source radial knot and angular channel")
    old,goal=nest.full_knots(n0),nest.full_knots(n)
    missing=sorted(set(goal)-set(old))
    if set(old)-set(goal):
        raise ValueError("The actual binary coarse knots are not contained in the active physical space")
    zero=np.zeros(C.shape[1],dtype=object)+Q(0)
    co=[zero]*3+[np.array([Q(float(v)) for v in row],dtype=object) for row in C]+[zero]*3
    for t in missing:
        old,co=nest.rational_insert(old,co,t)
    if old!=goal or len(co)!=n+5 or np.any(co[:3]) or np.any(co[-3:]):
        raise ArithmeticError("Exact clamped physical insertion failed")
    out=np.zeros((n-1,3*m+2),dtype=object)+Q(0)
    out[:,:C.shape[1]]=co[3:-3]
    return out


def prepare(S,D):
    F=D.F
    if F.L!=F.seed[0] or F.L!=F.frozen[0] or F.cap!=1. or list(F.meta["window"])!=[0.,1.]:
        raise ValueError("A common physical length and the full current support are required")
    with np.load(F.o.seed,allow_pickle=False) as x,np.load(F.o.frozen,allow_pickle=False) as y:
        for name in ("collarSHA","portSHA","length"):
            if not np.array_equal(x[name],y[name]):
                raise ValueError("The two positions have different generating end data")
        if str(x["collarSHA"])!=F.ids[0] or str(x["portSHA"])!=str(F.meta["effectiveMouthSHA"]):
            raise ValueError("The displayed common mouth or collar is not the source of these two positions")
    rk,lift1=F.ends.incoming_modes(80)
    if tuple(np.shape(lift1))!=(3,len(rk)) or np.shape(F.ends.core.spectrum[-1])!=(3,3073,3):
        raise ValueError("The complete physical entrance is missing")
    # Regenerate two independent physical trace observers using the checked
    # common end source. Only the free clamped tensor may differ between states.
    warp=S.module("3f95_strong_material_warp")
    angle=np.pi*(2*np.arange(29)+.31)/(3*29)
    first=warp.rp.Replay(F.br,F.ends,angle)
    second=warp.rp.Replay(F.br,F.ends,angle)
    if (not np.array_equal(first.desc,second.desc) or not np.array_equal(first.dc,second.dc) or
        not np.array_equal(first.left,second.left) or not np.array_equal(first.right,second.right)):
        raise ArithmeticError("A native or Hermite generating endpoint differs")
    L=F.L
    frequencies=np.array(first.desc)[:,1]
    rates=.68*L*frequencies
    def physical_generators(observer):
        v,w,a=observer.dc
        # The outer Hermite seeds plus the compact exact native residuals
        # are the identical arrays used by Replay.jets for these two states.
        incoming=np.stack((v,L*w+rates*v,L*L*a+2*rates*L*w+rates*rates*v))
        right=((-L)**np.arange(3))[:,None]*F.ends.rc
        return [incoming,right,observer.left,observer.right]
    generators=physical_generators(first)
    if any(not np.array_equal(a,b) for a,b in zip(generators,physical_generators(second))):
        raise ArithmeticError("The actual physical Hermite functions differ")
    keys=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    t=np.array([0.,.032,.084,.128,.741,.833,.9821476091476091,1.])
    a=first.jets(F.frozen,t,keys);b=second.jets(F.seed,t,keys)
    cmp=0.;ends_error=0.
    for (r,q),v,w in zip(keys,a,b):
        expected=[]
        for _,n0,m0,c0 in (F.frozen,F.seed):
            expected.append(np.einsum("ij,ucj->iuc",F.br.radial(t,n0,r)@c0/F.L**r,
                                      F.br.angular(S.full.desc(m0),angle,q)))
        cmp=max(cmp,float(np.max(abs((v-w)-(expected[0]-expected[1])))))
        ends_error=max(ends_error,float(np.max(abs((v-w)[[0,-1]]))))
    if cmp>4e-11 or ends_error>4e-11:
        raise ArithmeticError(("The two literal fields differ by more than their clamped coefficient tensors",cmp,ends_error))
    D.reference_difference=lift(S.nest,F.frozen,F.nw,F.M)-lift(S.nest,F.seed,F.nw,F.M)
    return dict(actual_seed=F.ids[3],actual_frozen=F.ids[2],source_spaces=[list(F.seed[1:3]),list(F.frozen[1:3])],
                common_collar=F.ids[0],common_effective_mouth=str(F.meta["effectiveMouthSHA"]),length=L,
                complete_native_spectrum=array_sha(F.ends.core.spectrum[-1]),mode_descriptor=array_sha(np.asarray(rk,dtype="<i8")),
                physical_generators=[array_sha(x) for x in generators],sixjet_difference_fixture=cmp,seam_difference=ends_error)


def packet(start,width,mode):
    return dict(kind="reference-transplant",start=str(start),width=str(width),mode=mode,
                source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


def direction(S,D,info):
    if info["source"]!=hashlib.sha256(Path(__file__).read_bytes()).hexdigest():
        raise ValueError("The recorded true reference-transfer rule has changed")
    F=D.F
    start=Q(info["start"]);width=Q(info["width"])
    mode=info["mode"]
    if start<Q(.72) or width<=0 or start+width>1 or mode not in ("all","mean","ripple"):
        raise ValueError("Unsupported physical exterior window")
    knots=S.nest.full_knots(F.nw)
    desc=S.full.desc(F.M)
    C=np.zeros_like(F.W)
    W=D.outer_current_coefficients
    for i in range(len(C)):
        left=knots[i+3]
        if left<=start:
            continue
        v=min(Q(1),(left-start)/width)
        weight=v**3*(10-15*v+6*v*v)
        for j,(_,freq) in enumerate(desc):
            if (mode=="mean" and freq!=0) or (mode=="ripple" and freq==0):continue
            C[i,j]=float(weight*(D.reference_difference[i,j]-Q(float(W[i,j]))))
    return C


def decomposition(S,D,q,ix):
    F=D.F
    i=ix[int(np.argmax(S.kernel.wall(q[ix])))]
    hot_t,hot_u=float(D.t[i]),float(D.u[i])
    rings=np.unique(np.array([hot_t,.7721683991683992,.8802765072765073,.9821476091476091]))
    angles=np.unique(np.r_[2*np.pi*np.arange(360)/360,hot_u])
    if F.cc>float(min(rings)):
        raise ValueError("The current material chart can change these outer comparison coordinates")
    first,second=F.rp.Replay(F.br,F.ends,angles).jets(F.frozen,rings,[(1,0),(0,1)])
    e,g=F.target(rings).T
    t=np.repeat(rings,len(angles));u=np.tile(angles,len(rings))
    # At subsequent levels the Field's origin is still fixed. Substitute the
    # actual selected coefficient tensor for this same location query.
    V,U=F.original_jets(t,u)
    change=D.outer_current_coefficients-F.W
    if np.any(change):
        dv,dw=S.full.paired(F.br,([0.,1.],F.M,change),t,u,((1,0),(0,1)),F.L)
        V+=dv;U+=dw
    shape=(len(rings),len(angles),3)
    def forms(v,w):
        A=v.reshape(shape)/np.sqrt(e)[:,None,None];B=w.reshape(shape)/np.sqrt(g)[:,None,None]
        return np.stack((np.sum(A*A,axis=-1)-1,np.sum(A*B,axis=-1),np.sum(B*B,axis=-1)-1),axis=-1)
    raw,frozen=forms(V,U),forms(first,second)
    out=[]
    for j,t in enumerate(rings):
        k=int(np.argmax(S.kernel.wall(raw[j])))
        h12=frozen[j,k];actual=raw[j,k];diff=actual-h12
        mean_sample=angles!=hot_u if len(angles)==361 else np.ones(len(angles),bool)
        out.append(dict(t=float(t),peak_u=float(angles[k]),actual_peak=float(S.kernel.wall(actual[None,:])[0]),
                        original_reference_peak=float(S.kernel.wall(frozen[j]).max()),actual_at_peak=actual.tolist(),
                        reference_at_same_peak=h12.tolist(),actual_minus_reference_at_peak=diff.tolist(),
                        actual_ring_mean=np.mean(raw[j,mean_sample],axis=0).tolist(),
                        frozen_ring_mean=np.mean(frozen[j,mean_sample],axis=0).tolist()))
    return out


def fixture(S):
    from types import SimpleNamespace as NS
    L=1.23;n=96;m=2;rows=3*m+2
    seed=(L,24,1,4e-5*np.sin(.41+np.arange(23*5).reshape(23,5)*.32))
    frozen=(L,12,2,6e-5*np.cos(.12+np.arange(11*rows).reshape(11,-1)*.31))
    W=3e-6*np.sin(.18*np.arange(95*rows).reshape(95,-1))
    F=NS(nw=n,M=m,W=W)
    D=NS(F=F,outer_current_coefficients=W,reference_difference=lift(S.nest,frozen,n,m)-lift(S.nest,seed,n,m))
    p=packet(Q(.72),Q(1,16),"all")
    delta=direction(S,D,p)
    br=S.module("3f95_short_bridge")
    hit=np.array([.921,.956,.9821476091476091,.999])
    protected=np.array([.203,.63,.719,.72])
    u=np.array([.17,1.24,2.18,5.21])
    mx=0.;mi=0.
    for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        s=S.full.paired(br,([0.,1.],seed[2],seed[3]),hit,u,[(a,b)],L)[0]
        f=S.full.paired(br,([0.,1.],frozen[2],frozen[3]),hit,u,[(a,b)],L)[0]
        d=S.full.paired(br,([0.,1.],m,W+delta),hit,u,[(a,b)],L)[0]
        j=S.full.paired(br,([0.,1.],m,delta),protected,u,[(a,b)],L)[0]
        mx=max(mx,float(abs(s+d-f).max()));mi=max(mi,float(abs(j).max()))
    if mx>2e-12 or mi!=0:
        raise ArithmeticError(("The true reference transplant changed its protected or copied position",mx,mi))
    return dict(retained_inner_six_jet=mi,rounded_outer_six_jet_difference=mx,
                above_active_smoothing=.921,coarse_spans=[12,24],full_spans=96,physical_columns=rows)
