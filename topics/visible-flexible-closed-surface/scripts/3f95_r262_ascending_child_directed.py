"""Enclose actual dyadic modal-spline children on the same continuous ascending-crown target."""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
from types import SimpleNamespace

HERE=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
base=load("3f95_r262_ascending_crown_directed")
import numpy as np
from mpmath import iv
F,I,G,L=base.F,base.I,base.G,base.L
core=base.core
nested=load("3f95_short_arc_nested_level")
PARENT=base.PARENT
COEF="b08d6736c7d859fd42e439d029c605f1335fb1c3bc8657b88c0091763fc28071"
ARCHIVE="ef4ace5203db8b066a7314ee1041829638e2a5d7a8d18d8b93d64557a033714b"
DEG=5
def bpair(x):return x[...,0],x[...,1]
def midpoint(a,b):return F.mul(F.pt(.5),F.add(a,b))
def split(z):
    cur=z;left=[];right=[]
    while cur[0].shape[0]>1:
        left.append((cur[0][0],cur[1][0]));right.append((cur[0][-1],cur[1][-1]))
        cur=midpoint((cur[0][:-1],cur[1][:-1]),(cur[0][1:],cur[1][1:]))
    c=(cur[0][0],cur[1][0])
    return F.stk([*left,c]),F.stk([c,*right[::-1]])
def subcells(z,depth):
    if depth==0:return [z]
    a,b=split(z);return subcells(a,depth-1)+subcells(b,depth-1)
def bern(q,n=5):
    return [sum(Q(math.comb(i,j),math.comb(n,j))*q[j] for j in range(i+1)) for i in range(n+1)]

def exact_radial_tables(native):
    """Exact multipliers are combined before conversion, preserving high-mode cancellations at zero."""
    lo,hi=native;nm=961
    qlo=np.zeros((3,3,nm));qhi=qlo.copy()
    for axis in range(3):
        v=(lo[:,0:3*nm:3,axis,int(axis==1)],hi[:,0:3*nm:3,axis,int(axis==1)])
        factors=np.full(nm,-2. if axis==1 else 2.);factors[0]=0. if axis==1 else 1.
        qlo[:,axis],qhi[:,axis]=F.mul(v,F.pt(factors))
    # Pull the exact unit circle out of Gamma before interval evaluation.
    qlo[0,0,0],qhi[0,0,0]=F.add((qlo[0,0,0],qhi[0,0,0]),F.pt(1.))
    weights=np.empty((3,6,3,nm,2));rate=Q(.9)
    for m in range(nm):
        d=rate*max(0,3*m-12)
        for j in range(3):
            poly=[sum(Q(core.HERMITE[k][n])*L**k*math.comb(k,j)*d**(k-j) for k in range(j,3)) for n in range(6)]
            for a in range(3):
                weights[a,:,j,m,:]=[base.box(v) for v in bern(poly)]
                poly=[(n+1)*poly[n+1]/L-d*poly[n] if n<5 else -d*poly[n] for n in range(6)]
    answer=[]
    for i in range(6):
        v=F.pt(np.zeros((3,3,nm)))
        for j in range(3):
            w=bpair(weights[:,i,j]);w=(w[0][:,None,:],w[1][:,None,:])
            v=F.add(v,F.mul(w,(qlo[j][None,:,:],qhi[j][None,:,:])))
        answer.append(v)
    return F.stk(answer)

def spline_value(knots,p,ctrl,t):
    k=len(ctrl)-1 if t==knots[-1] else bisect_right(knots,t)-1
    rows=[list(r) for r in ctrl[k-p:k+1]]
    for lev in range(1,p+1):
        for j in range(p,lev-1,-1):
            pos=k-p+j;v=(t-knots[pos])/(knots[pos+p-lev+1]-knots[pos])
            rows[j]=[(1-v)*b+v*c for b,c in zip(rows[j-1],rows[j])]
    return rows[p]
def solve_small(A,Y):
    M=[a+y for a,y in zip(A,Y)];n=len(A)
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i]);M[i],M[j]=M[j],M[i]
        d=M[i][i];M[i]=[v/d for v in M[i]]
        for j in range(n):
            if j!=i:
                d=M[j][i];M[j]=[x-d*y for x,y in zip(M[j],M[i])]
    return [row[n:] for row in M]

def spline_tables(x,shape=(8,8)):
    n,m=shape;desc=[(axis,k) for k in range(m+1) for axis in range(3) if k or axis!=1]
    width=len(desc);zero=[Q(0)]*width
    ctrl=[list(zero) for _ in range(3)]+[list(map(nested.rational,v)) for v in x.reshape(n-1,width)]+[list(zero) for _ in range(3)]
    knots=nested.knot_vector(n)
    result=np.zeros((n,6,3,3,m+1,2))
    for a in range(3):
        p=5-a;points=[Q(j,p) for j in range(p+1)]
        A=[[math.comb(p,k)*s**k*(1-s)**(p-k) for k in range(p+1)] for s in points]
        for seg in range(n):
            Y=[spline_value(knots,p,ctrl,(seg+s)/n) for s in points]
            controls=solve_small(A,Y)
            while len(controls)<6:
                deg=len(controls)
                controls=[controls[0]]+[[(Q(i,deg)*ll+(1-Q(i,deg))*rr) for ll,rr in zip(controls[i-1],controls[i])]
                                        for i in range(1,deg)]+[controls[-1]]
            for i,y in enumerate(controls):
                for (ax,k),v in zip(desc,y):result[seg,i,a,ax,k]=base.box(v/L**a)
        if a<2:knots,ctrl=nested.lower_derivative(knots,ctrl,p)
    return [bpair(z) for z in result]

def power_vector(baseval,nu):
    index=np.maximum(0,np.arange(nu)-4);ans=F.pt(np.ones(nu));b=baseval
    while np.any(index):
        prod=F.mul(ans,b)
        ans=(np.where(index&1,prod[0],ans[0]),np.where(index&1,prod[1],ans[1]))
        b=F.mul(b,b);index>>=1
    return ans

def angles(c,df,phase,nu,centers_only=False):
    """All positive frequencies at the half-cell phase, with the true angular derivative factor three."""
    nm=c[0].shape[-1];v=np.zeros((3,nm+1,3,2,2))
    for ax in range(3):
        fac=np.full(nm,-.5 if ax==1 else .5);fac[0]=0. if ax==1 else 1.
        low,high=F.mul((c[0][:,ax,:],c[1][:,ax,:]),F.pt(fac))
        v[:,:nm,ax,int(ax==1),0]=low;v[:,:nm,ax,int(ax==1),1]=high
    center,r=F.physical_spectra(bpair(v),df,phase)
    p=[F.mul(F.pt(float(3**b)),(F.lo(center[b,:,:,:nu]-r[b,:,:,:nu]),F.hi(center[b,:,:,:nu]+r[b,:,:,:nu]))) for b in range(5)]
    def d(a,ax,b):return p[b][0][a,ax],p[b][1][a,ax]
    freqs=3*np.arange(nm,dtype=np.int64)
    mag=F.hi(np.sum(np.maximum(abs(c[0]),abs(c[1])),axis=1)*(1+1e-12))
    delta=F.ivbox(iv.pi/(6*nu))[1];ab=core.upper(Q(delta)**2/2);ac=core.upper(Q(delta)**3/6)
    out={}
    for a in range(3):
        for b in range(3):
            def derivative(j):
                z=[d(a,ax,j+b) for ax in range(3)]
                if b==1:z[0],z[1]=F.sub(z[0],d(a,1,j)),F.add(z[1],d(a,0,j))
                if b==2:z[0],z[1]=F.sub(F.sub(z[0],F.mul(F.pt(2.),d(a,1,j+1))),d(a,0,j)),F.sub(F.add(z[1],F.mul(F.pt(2.),d(a,0,j+1))),d(a,1,j))
                return z
            vals,sl,acc=[derivative(j) for j in range(3)]
            if centers_only:
                out[a,b]=vals
                continue
            wt=F.hi(((freqs+1)**b*freqs**3).astype(float))
            bd=F.hi(float(np.sum(F.hi(mag[a]*wt)))*(1+2e-12)+1e-280)
            out[a,b]=[base.grow(q,F.hi(F.hi(F.hi(delta*base.mag(d1))+F.hi(ab*base.mag(d2)))+F.hi(ac*bd)))
                      for q,d1,d2 in zip(vals,sl,acc)]
    return out

def true_frame(path,nu,centers_only=False):
    tab=json.loads(path.read_text());delta=F.ivbox(iv.pi/(6*nu))[1]
    if tab["tau"]!=1 or tab["kernel_blob"]!="2d4d847c4b9566bc7816ad15f932be2bdaab72d5" or len(tab["rows"])!=nu:
        raise ValueError("Unrecognized frame table")
    out={}
    for b,lim in enumerate((2.11,4.63,153.)):
        v=[]
        for ax in range(3):
            bounds=np.empty((2,nu))
            for k,row in enumerate(tab["rows"]):
                if row["query"]!={"pi":[2*k+1,6*nu]}:raise ValueError("Wrong frame grid")
                lo,hi=row["jets"][b][ax];bounds[:,k]=float(lo),float(hi)
            values=F.lo(bounds[0]),F.hi(bounds[1])
            if not centers_only:values=base.grow(values,F.hi(delta*lim))
            v.append(values if ax<2 else F.pt(np.zeros(nu)))
        out[b]=v
    return out

def physical(c,spl,right,gamma,df,phase,nu,l,h,centers_only=False):
    bound=(np.min(c[0],axis=0),np.max(c[1],axis=0));nm=bound[0].shape[-1]
    k=base.exact_iv(3*Q(.9)*L);e=iv.exp(-k*iv.mpf([base.exact_iv(l).a,base.exact_iv(l+h).b]))
    coeff=F.mul(bound,power_vector(F.ivbox(e),nm))
    rr=(np.min(spl[0],axis=0),np.max(spl[1],axis=0))
    count=rr[0].shape[-1]
    c0=F.add((coeff[0][:,:,:count],coeff[1][:,:,:count]),rr)
    coeff[0][:,:,:count],coeff[1][:,:,:count]=c0
    for a in range(3):
        wr=[base.chart_range([Q(v)*L**(j-a) for v in core.derivative(core.HERMITE[j+3],a)],l,h) for j in range(3)]
        for ax in (0,2):
            z=(coeff[0][a,ax,0],coeff[1][a,ax,0])
            for j in range(3):z=F.add(z,F.mul(wr[j],right[j,0][ax]))
            coeff[0][a,ax,0],coeff[1][a,ax,0]=z
    jets=angles(coeff,df,phase,nu,centers_only)
    for a,b in base.PAIRS:
        wt=base.chart_range([Q(v)/L**a for v in core.derivative(core.HERMITE[0],a)],l,h)
        const=[(1.,0.,0.),(0.,1.,0.),(-1.,0.,0.)][b]
        jets[a,b]=[F.add(z,F.mul(wt,F.sub(g,F.pt(x)))) for z,g,x in zip(jets[a,b],gamma[b],const)]
    return jets

def relative(jets,target,lower=False):
    V,U=jets[1,0],jets[0,1];e,g=target
    x=F.sub(F.div(I.normsq(V),e),F.pt(1.));z=F.sub(F.div(I.normsq(U),g),F.pt(1.))
    y=F.div(I.dot(V,U),I.iroot(F.mul(e,g)))
    if not lower:
        row=F.hi(np.maximum(base.mag(x),base.mag(z))+base.mag(y))
        av=F.mul(F.pt(.5),F.add(x,z));di=F.mul(F.pt(.5),F.sub(x,z))
        spectral=F.hi(base.mag(av)+I.iroot(F.add(I.square(di),I.square(y)))[1])
        return float(np.max(np.minimum(row,spectral)))
    # A point in each angular cell and every real ray direction in the
    # list are valid witnesses. Interval endpoints only lower the result.
    av=F.mul(F.pt(.5),F.add(x,z))
    di=F.mul(F.pt(.5),F.sub(x,z))
    # For the actual symmetric two-by-two matrix, the absolute eigenvalue
    # maximum is |trace/2|+hypot((x-z)/2,y). Each term is enclosed below.
    ab=np.maximum(0.,np.maximum(av[0],-av[1]))
    rad=I.iroot(F.add(I.square(di),I.square(y)))
    ans=float(np.max(F.lo(ab+rad[0])))
    for q in range(-10,11):
        for p in (1,3,7):
            v=F.div(F.add(F.add(F.mul(F.pt(p*p),x),F.mul(F.pt(2*p*q),y)),F.mul(F.pt(q*q),z)),F.pt(p*p+q*q))
            ans=max(ans,float(np.max(np.maximum(v[0],-v[1]))))
    return ans

def material_circle_spread(jets):
    """Pointwise lower bound for any angle-independent re-marking of this latitude.

    All angle-independent native chart Jacobians transform a fixed material
    metric into one common positive matrix on this circle. For a true fixed
    native vector d each strain d^T I(u)d must lie between (1±eps) times the
    same number. Two genuine angles give eps >= (H-L)/(H+L).
    """
    V,U=jets[1,0],jets[0,1]
    winner=dict(lower=0.,direction=None,high_index=None,low_index=None)
    for p,q in [(0,1),(1,0)]+[(a,b) for a in (1,3,7) for b in range(-10,11) if b]:
        strain=I.normsq([F.add(F.mul(F.pt(float(p)),v),F.mul(F.pt(float(q)),u))
                         for v,u in zip(V,U,strict=True)])
        high=int(np.argmax(strain[0]));low=int(np.argmin(strain[1]))
        H=float(strain[0][high]);L0=float(strain[1][low])
        if H<=L0 or L0<=0:continue
        hr,lr=F.pt(H),F.pt(L0)
        bound=float(F.div(F.sub(hr,lr),F.add(hr,lr))[0])
        if bound>winner["lower"]:
            winner=dict(lower=bound,direction=[p,q],high_index=high,low_index=low,
                        directed_high_point=H,directed_low_point=L0)
    return winner


def field_data(path):
    with np.load(path,allow_pickle=False) as z:
        x=z["x"].copy();md=json.loads(str(z["modal"]));shape=tuple(map(int,z["space"]))
        if shape not in ((8,8),(16,12),(32,16),(64,16)):
            raise ValueError("Unknown spline space")
        n,m=shape
        coeff=hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()
        observer=str(z["target_sha"])
        if (observer!=PARENT or tuple(z["design"])!=(1.05,1.25,.07,float(L),0.) or
            float(z["cut"])!=float(base.CUT) or md["amplitude"]!=1 or md["decay"]!=.9 or
            md["fraction"]!=1 or md["threshold"]!=12 or not np.isfinite(x).all() or
            x.dtype!=np.dtype("float64") or x.shape!=((n-1)*(3*m+2),)):
            raise ValueError("Different physical design, modal rule, target label, or coefficient shape")
        return x,shape,coeff,observer,(shape==(8,8) and coeff==COEF)


def complete_spline_tables(path,x,shape,base_path=None):
    """Compose the actual binary64 fields in interval Bernstein form on common cells."""
    spans=shape[0]
    tables=spline_tables(x,shape)
    with np.load(path,allow_pickle=False) as z:
        attached="additive_base_field" in z or "additive_base_coefficient" in z
        if spans!=64:
            if attached:raise ValueError("Unexpected additive ancestry on a plain position")
            return tables,None
        end=Q(str(z["physical_support_end"])) if "physical_support_end" in z else Q(15,16)
        if end not in (Q(15,16),Q(1)):raise ValueError("Unknown actual position support end")
        if not attached or base_path is None:
            raise ValueError("A 64-span increment requires its actual 32-span base position")
        base_x,old_shape,base_coef,_,_=field_data(base_path)
        base_sha=F.sha(base_path)
        if (old_shape!=(32,16) or str(z["additive_base_field"])!=base_sha or
            str(z["additive_base_coefficient"])!=base_coef):
            raise ValueError("The additive base archive or its coefficient payload differs")
        with np.load(base_path,allow_pickle=False) as p:
            for key in ("source","cut","design","modal","target_sha"):
                if not np.array_equal(z[key],p[key]):raise ValueError("Mixed physical source or frozen metric")
            if "additive_base_field" in p or "additive_base_coefficient" in p:
                raise ValueError("The retained 32-span parent is not a plain physical field")
    knots=nested.knot_vector(spans)
    controls=x.reshape(spans-1,-1)
    forbidden=[i for i in range(spans-1) if knots[i+9]>end]
    if np.any(controls[forbidden]):
        raise ValueError("An active increment crosses the protected late segment")
    original=spline_tables(base_x,old_shape)
    halves=[part for segment in original for part in split(segment)]
    combined=[F.add(a,b) for a,b in zip(halves,tables,strict=True)]
    comparisons=check_additive_controls(base_x,x,combined)
    return combined,dict(
        field=base_sha,coefficient=base_coef,base_space=old_shape,additive_space=shape,
        support_end=str(end),unchanged_outer_radial_control_rows=len(forbidden),
        exact_scalar_comparisons=comparisons)

def check_additive_controls(original,increment,combined):
    """Compare the composed Bernstein ranges with independent literal dyadic de Boor data."""
    modes=16
    harmonic=[(axis,k) for k in range(modes+1) for axis in range(3) if k or axis!=1]
    sources=[]
    for spans,x in ((32,original),(64,increment)):
        zero=[Q(0)]*len(harmonic)
        c=[zero[:],zero[:],zero[:]]+[list(map(nested.rational,v)) for v in x.reshape(spans-1,-1)]+[zero[:],zero[:],zero[:]]
        sources.append((nested.knot_vector(spans),c))
    points=(Q(0),Q(27,200),Q(9,25),Q(16,25),Q(87,100),Q(15,16),Q(63,64),Q(1))
    comparisons=0
    for order in range(3):
        for t in points:
            seg=min(63,int(64*t))
            lo,hi=evaluate_control(combined[seg],64*t-seg)
            parts=[spline_value(ks,5-order,cs,t) for ks,cs in sources]
            for j,(axis,k) in enumerate(harmonic):
                value=(parts[0][j]+parts[1][j])/L**order
                if not Q(float(lo[0,order,axis,k]))<=value<=Q(float(hi[0,order,axis,k])):
                    raise ArithmeticError(("True additive coefficient escaped the directed interval",order,t,axis,k))
                comparisons+=1
        if order<2:sources=[nested.lower_derivative(ks,cs,5-order) for ks,cs in sources]
    return comparisons


def evaluate_control(c,t):
    if not 0<=t<=1:raise ValueError("Outside Bernstein segment")
    one=base.box(1-t);v=base.box(t)
    while c[0].shape[0]>1:
        c=F.add(F.mul(one,(c[0][:-1],c[1][:-1])),F.mul(v,(c[0][1:],c[1][1:])))
    return c

def go(o):
    nu=o.angles
    if nu<512 or nu&(nu-1) or not 5<=o.max_depth<=14:raise ValueError("Bad angular or radial grid")
    x,shape,coeff,observer,historical=field_data(o.field)
    if not historical and not o.allow_recomputed_child:
        raise ValueError("Supply --allow-recomputed-child for an independently identified field")
    if o.expected_field and F.sha(o.field)!=o.expected_field:raise ValueError("Unexpected archive digest")
    if o.expected_coefficient and coeff!=o.expected_coefficient:raise ValueError("Unexpected coefficient digest")
    if not historical:print(json.dumps(dict(stage="independent_recomputed_crown_child",space=shape,coefficient=coeff,observer=observer)),flush=True)
    raw,_,idx=base.coefficients(o.manifest);right=base.crown();gamma=true_frame(o.frame,nu)
    df=F.DirectedDFT(2*nu);phase=df.phase(962,1,2*nu)
    l0,h0=raw;rs=np.zeros((3,3,961,2))
    for ax in range(3):
        fac=np.full(961,-2. if ax==1 else 2.);fac[0]=0. if ax==1 else 1.
        lo,hi=F.mul((l0[:,::3,ax,int(ax==1)],h0[:,::3,ax,int(ax==1)]),F.pt(fac))
        rs[:,ax,:,0],rs[:,ax,:,1]=lo,hi
    left=angles(bpair(rs),df,phase,nu)
    for b in range(3):
        left[0,b]=[F.add(z,g) for z,g in zip(left[0,b],gamma[b])]
    ids=[]
    for j,v in enumerate((np.arange(181)+.5)*np.pi/(3*181)):
        k=(2*j+1)*nu//362
        # A reference exactly at a dyadic cell boundary is admitted on
        # either side; both closed cells are enclosed before averaging.
        if not F.ivbox(iv.pi*k/(3*nu))[1]<v<F.ivbox(iv.pi*(k+1)/(3*nu))[0]:
            if (2*j+1)*nu%362!=0:raise ArithmeticError("Reference direction")
            # A literal floating midpoint and its mathematical pi-multiple
            # are enclosed by the union of adjacent cells.
            for a in range(3):
              for b in range(3):
                for q in left[a,b]:
                    lo=min(q[0][k-1],q[0][k]);hi=max(q[1][k-1],q[1][k]);q[0][k],q[1][k]=lo,hi
        ids.append(k)
    ref,refs=left,ids
    centers=None;correlated=None;kernel=SimpleNamespace(F=F,I=I,true_frame=true_frame,base=base)
    if o.reference_frame:
        correlated=load("3f95_r262_ascending_centered_gram")
        ref=correlated.exact_references(kernel,bpair(rs),o.reference_frame);refs=np.arange(181)
        centers=true_frame(o.frame,nu,True)
    t0=Q(.5059230769230769)
    parent=base.physical(left,right,t0,Q(0))
    target0=base.metric_boxes(base.physical(ref,right,t0,Q(0)),refs,t0,Q(0))
    witness=relative(parent,target0,lower=True)
    bare_witness=witness
    effective=min(o.goal,.99*witness)
    print(json.dumps(dict(stage="ascending_parent_directed_lower",witness=witness,working_goal=effective)),flush=True)
    cv=exact_radial_tables(raw);sv,additive=complete_spline_tables(o.field,x,shape,getattr(o,"additive_base_field",None))
    prior=None
    comparisons=[]
    if o.parent_field:
        parent_x,p_shape,pc,_,_=field_data(o.parent_field)
        parent_sha=F.sha(o.parent_field)
        if getattr(o,"expected_parent_field",None):
            if (parent_sha,pc)!=(o.expected_parent_field,getattr(o,"expected_parent_coefficient",None)):
                raise ValueError("The independently specified physical parent differs")
        elif parent_sha not in (ARCHIVE,"d3e20f1267d0152ed419de4f4a0f5839afbcc180baedb8f3cb187040a95af6be"):
            raise ValueError("An independently recomputed parent needs its archive and coefficient SHA")
        pp,_=complete_spline_tables(o.parent_field,parent_x,p_shape,getattr(o,"additive_base_field",None));cg=centers if centers is not None else true_frame(o.frame,nu,True)
        lower=0.
        probes=(.665734693877551,.6722612612612612,.6737552447552447,.6738045977011494)
        if getattr(o,"parent_probe_t",None):
            probes=tuple(dict.fromkeys((*probes,*o.parent_probe_t)))
        measured=[]
        for q in probes:
            if not 0<=q<=1:raise ValueError("A parent witness must lie in the physical interval")
            t=Q(q);i=min(int(t*p_shape[0]),p_shape[0]-1)
            pt=physical(evaluate_control(cv,t),evaluate_control(pp[i],t*p_shape[0]-i),
                        right,cg,df,phase,nu,t,Q(0),True)
            target=base.metric_boxes(base.physical(ref,right,t,Q(0)),refs,t,Q(0))
            value=relative(pt,target,lower=True)
            measured.append(dict(t_hex=float(q).hex(),lower=value))
            lower=max(lower,value)
        for q in dict.fromkeys(getattr(o,"compare_latitude",None) or []):
            if not 0<=q<=1:raise ValueError("A marked outer latitude is outside the material annulus")
            t=Q(q)
            field=evaluate_control(cv,t)
            pi=min(int(t*p_shape[0]),p_shape[0]-1);ci=min(int(t*shape[0]),shape[0]-1)
            parent_slice=evaluate_control(pp[pi],t*p_shape[0]-pi)
            child_slice=evaluate_control(sv[ci],t*shape[0]-ci)
            target=base.metric_boxes(base.physical(ref,right,t,Q(0)),refs,t,Q(0))
            pp0=physical(field,parent_slice,right,cg,df,phase,nu,t,Q(0),True)
            cp0=physical(field,child_slice,right,cg,df,phase,nu,t,Q(0),True)
            difference=[F.sub(c,p) for c,p in zip(cp0[0,0],pp0[0,0],strict=True)]
            moved=float(np.max(I.iroot(I.normsq(difference))[0]))
            pa=physical(field,parent_slice,right,gamma,df,phase,nu,t,Q(0))
            ca=physical(field,child_slice,right,gamma,df,phase,nu,t,Q(0))
            pu,cu=relative(pa,target),relative(ca,target)
            coarse=(pu,cu)
            # At each displayed interior circle the exact target is the
            # 181-angle mean. Only the angular part of the certified MVT is used.
            if correlated and t*L>=Q(".0002") and (1-t)*L>=Q(".0002"):
                reference=base.physical(ref,right,t,Q(0))
                half_angle=F.ivbox(iv.pi/(6*nu))[1]
                pu=min(pu,correlated.centered(kernel,pa,pp0,reference,target,target,0.,half_angle))
                cu=min(cu,correlated.centered(kernel,ca,cp0,reference,target,target,0.,half_angle))
            pl,cl=relative(pp0,target,True),relative(cp0,target,True)
            comparisons.append(dict(t_hex=float(q).hex(),same_angle_position_displacement_lower=moved,
                                    parent_lower=pl,child_lower=cl,raw_circle_uppers=coarse,
                                    whole_parent_circle_upper=pu,whole_child_circle_upper=cu,
                                    strict_circle_decrease=cu<pl,
                                    parent_angle_independent_chart_floor=material_circle_spread(pp0),
                                    child_angle_independent_chart_floor=material_circle_spread(cp0)))
        if comparisons:print(json.dumps(dict(stage="directed_same_material_latitudes",parent=parent_sha,child=F.sha(o.field),circles=comparisons)),flush=True)
        prior=dict(field=parent_sha,coefficient=pc,space=p_shape,witness=lower,
                   directed_point_witnesses=measured)
        if o.require_parent_decrease:effective=min(effective,math.nextafter(lower,-math.inf))
        print(json.dumps(dict(stage="actual_nested_parent_lower",parent=prior,working_goal=effective)),flush=True)
    totals=dict(boxes=0,leaves=0,failed=0,maximum_depth=0,metric_failed=0,geometry_failed=0,gram=0.,W=9.,rho=9.,z=9.,area=9.,sylvester=9.,norm=0.,mixed=0.)
    first=[]
    usage=dict(evaluations=0,improved=0,saved=0)
    du=F.ivbox(iv.pi/(6*nu))[1]
    def visit(t,depth,c,sp):
        l=Q(t,2**depth);h=Q(1,2**depth)
        if depth>=6:
            j=physical(c,sp,right,gamma,df,phase,nu,l,h)
            old=base.physical(ref,right,l,h)
            tar=base.metric_boxes(old,refs,l,h)
            gr=relative(j,tar);m=G.raw_measure(j,8.69)
            if (correlated and gr>=effective and m["raw_K_Sylvester_min"]>0 and
                    l*L>=Q(".0002") and (1-l-h)*L>=Q(".0002")):
                tm=l+h/2
                pnt=physical(evaluate_control(c,Q(1,2)),evaluate_control(sp,Q(1,2)),right,centers,
                             df,phase,nu,tm,Q(0),True)
                gt=base.metric_boxes(base.physical(ref,right,tm,Q(0)),refs,tm,Q(0))
                bound=correlated.centered(kernel,j,pnt,old,gt,tar,base.box(h*L/2)[1],du)
                usage["evaluations"]+=1;usage["improved"]+=int(bound<gr)
                usage["saved"]+=int(bound<effective);gr=min(gr,bound)
            P=j[0,0];nn=I.cross(j[0,1],j[1,0]);rho=I.iroot(I.add(I.square(P[0]),I.square(P[1])))
            wh=F.add(F.mul(F.sub(F.pt(1.),F.div(base.box(base.R),rho)),I.add(F.mul(P[0],nn[0]),F.mul(P[1],nn[1]))),
                     F.mul(G.vertical_flow(P[2]),nn[2]));ww=F.div(wh,I.iroot(I.normsq(nn)))
            row=dict(gram=gr,W=float(ww[0].min()),rho=float(rho[0].min()),z=m["z"],area=m["area"],
                     sylvester=m["raw_K_Sylvester_min"],norm=m["norm"],mixed=m["mixed"])
            geom_ok=(row["W"]>.115001 and row["rho"]>.415001 and row["z"]>.348001 and
                row["norm"]<1.879499 and row["mixed"]<3.758999 and row["sylvester"]>0 and row["area"]>0)
            ok=gr<effective and geom_ok
            if ok or depth==o.max_depth:
                totals["boxes"]+=nu;totals["leaves"]+=1;totals["maximum_depth"]=max(totals["maximum_depth"],depth)
                totals["metric_failed"]+=int(not gr<effective);totals["geometry_failed"]+=int(not geom_ok)
                if not ok:
                    totals["failed"]+=1
                    if len(first)<12:first.append([t,depth,row])
                for k,v in row.items():totals[k]=(max if k in ("gram","norm","mixed") else min)(totals[k],v)
                return
        ca,cb=split(c);sa,sb=split(sp)
        visit(2*t,depth+1,ca,sa);visit(2*t+1,depth+1,cb,sb)
    start=shape[0].bit_length()-1
    cv_pieces=subcells(cv,start)
    if len(cv_pieces)!=len(sv):raise ValueError("Radial coverage differs")
    for t,(cv0,sv0) in enumerate(zip(cv_pieces,sv)):
        visit(t,start,cv0,sv0)
        print(json.dumps(dict(stage="directed_crown_child_segment",segment=t,leaves=totals["leaves"],failures=totals["failed"],peak=totals["gram"])),flush=True)
    out=dict(source=F.sha(Path(__file__)),kernel=F.sha(Path(base.__file__)),historical_numerical_parent=PARENT,observer_target=observer,historical_coefficients_and_target=historical,coefficient=coeff,field=F.sha(o.field),
             numerical_archive_equal=F.sha(o.field)==ARCHIVE,halfsector_angular=nu,source_span=idx,frame=F.sha(o.frame),
             parent_lower=bare_witness,actual_space=shape,additive_position=additive,nested_parent=prior,marked_latitudes=comparisons,reference_frame=F.sha(o.reference_frame) if o.reference_frame else None,
             correlated_source=F.sha(Path(correlated.__file__)) if correlated else None,correlated_usage=usage,goal=effective,failed_examples=first,summary=totals,
             strict_against_actual_nested_parent=(not totals["failed"] and totals["gram"]<prior["witness"]) if prior is not None else None,
             strict_same_target_decrease=(not totals["failed"] and totals["gram"]<witness))
    o.out.write_text(json.dumps(out,allow_nan=False)+"\n")
    print(json.dumps(dict(out,receipt=F.sha(o.out)),allow_nan=False),flush=True)
    if not out["strict_same_target_decrease"]:raise ArithmeticError("The strict continuous target comparison was not proved")
    if o.require_parent_decrease and not out["strict_against_actual_nested_parent"]:
        raise ArithmeticError("The strict whole-field improvement over the specified physical parent was not proved")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","frame","field","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--angles",type=int,default=2048);p.add_argument("--max-depth",type=int,default=11)
    p.add_argument("--goal",type=float,default=.056);p.add_argument("--allow-recomputed-child",action="store_true")
    p.add_argument("--reference-frame",type=Path,help="Directed R351 frame at the 181 exact reference angles")
    p.add_argument("--additive-base-field",type=Path,help="The exact retained 32-span position beneath a 64-span independent correction")
    p.add_argument("--parent-field",type=Path)
    p.add_argument("--expected-parent-field");p.add_argument("--expected-parent-coefficient")
    p.add_argument("--parent-probe-t",type=float,action="append",help="Add a true physical radial point for the independently directed parent lower bound")
    p.add_argument("--compare-latitude",type=float,action="append",help="Enclose both complete circles and a same-material displacement at a prescribed radial coordinate")
    p.add_argument("--expected-field");p.add_argument("--expected-coefficient")
    p.add_argument("--require-parent-decrease",action="store_true")
    opts=p.parse_args()
    if opts.require_parent_decrease and not opts.parent_field:p.error("A real parent archive is required")
    if bool(opts.expected_parent_field)!=bool(opts.expected_parent_coefficient):
        p.error("Specify both parent archive and coefficient SHA values")
    if (opts.expected_parent_field or opts.parent_probe_t or opts.compare_latitude) and not opts.parent_field:
        p.error("Parent checks and point witnesses require the physical archive")
    go(opts)
