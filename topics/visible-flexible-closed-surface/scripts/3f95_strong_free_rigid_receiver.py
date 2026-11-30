"""Open the receiver's axial position and rotation while keeping the complete f09b material metric."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("phase",HERE/"3f95_strong_true_phase_position_jacobians.py")
J=importlib.util.module_from_spec(sp);sp.loader.exec_module(J)
X,C,T=J.X,J.C,J.T
TURN=lambda v:T.turn(v)


def velocity_basis(n,t,L):
    knots=np.r_[np.zeros(6),np.arange(1,n)/n,np.ones(6)]
    b=BSpline(knots,np.eye(n+5)[:,3:-3],5)
    return L*(b.antiderivative()(t)-b.antiderivative()(0.)),b(t),b(t,nu=1)/L


def temporal(values):
    # Nonphysical positive-h continuation may be chosen freely.
    # Reflect axial shift evenly and axial angle oddly.
    m=len(values)-1
    seq=np.stack(values+[values[i]*np.array([1.,-1.]) for i in range(m-1,0,-1)])
    fx=np.fft.rfft(seq,axis=0)/(2*m)
    out={}
    for k in range(1,m+1):
        out[3*k,"cos"]=(1. if k==m else 2.)*fx[k].real
        out[3*k,"sin"]=(2.*fx[k].imag if k<m else np.zeros_like(fx[k].real))
    eps=max(np.max(abs(evaluate(out,-np.pi*j/(3*m))-v)) for j,v in enumerate(values))
    if eps>2e-13*max(1.,float(np.max(abs(seq)))):raise ArithmeticError(("Temporal screw interpolation",eps))
    return out


def evaluate(table,h):
    return sum((-2*np.sin(k*h/2)**2 if p=="cos" else np.sin(k*h))*v for (k,p),v in table.items())


def cache(data,groups,t,u,six=False):
    raw=C.S.complete(data,t,u)
    if six:return raw,C.increments(data,groups,t,u,six=True) if groups else {}
    save={}
    for n,m,cs in groups:
        sh=C.evaluation_shapes(n,m,t,u,data.L)
        for key,c in cs.items():
            pos=sh.synth(sh.radial(c,0))
            jets=(pos,*sh.jets(c))
            if key not in save:save[key]=jets
            else:
                for old,new in zip(save[key],jets,strict=True):old+=new
    return raw[:3],save


def actual(raw,table,h):
    if not table:return raw
    return tuple(a+b for a,b in zip(raw,C.times(table,h),strict=True))


def transform(jets,values):
    # Orthogonal head rotation cancels in Gram, norms, axial support,
    # curvature and all central diameter tests. Work in that rotated frame.
    P,V,U,A,B,D=jets
    (z,angle),(w,b),(ws,bs)=values
    zz=np.zeros_like(P);zz[:,:,2]=1.
    ex=lambda x:x[:,None,None]
    jp=TURN(P);j2=TURN(jp)
    return (P+ex(z)*zz,V+ex(b)*jp+ex(w)*zz,U,
            A+2*ex(b)*TURN(V)+ex(bs)*jp+ex(b*b)*j2+ex(ws)*zz,B+ex(b)*TURN(U),D)


def fit(data,groups,n,jmax,power):
    nu=6*jmax*4
    t=np.unique(np.r_[np.linspace(0.,1.,2*n+1),np.linspace(.00003,.27,83),T.HOT])
    u=2*np.pi*(np.arange(nu)+.283)/nu
    base,store=cache(data,groups,t,u)
    B=velocity_basis(n,t,data.L)[1]
    v0,w0=base[1:]
    times=[np.zeros((n-1,2))]
    for j in range(1,jmax+1):
        shift=j*(nu//(6*jmax));h=-j*np.pi/(3*jmax)
        p,v,w=actual(base,store,h)
        tv,tw=np.roll(v0,shift,1),np.roll(w0,shift,1)
        c,d,a,b,f=X.coordinates(v,w,tv,tw)
        r=np.stack([T.dot(c,c)-1,np.sqrt(2.)*T.dot(c,d),T.dot(d,d)-1],axis=-1)
        peak=T.spectrum(r[:,:,0],r[:,:,1]/np.sqrt(2.),r[:,:,2])
        weight=1.+power*(peak/max(float(peak.max()),1e-20))**4
        zp=np.zeros_like(p);zp[:,:,2]=1.
        rows=[]
        for direction in (zp,TURN(p)):
            da=direction/a[...,None];db=-(f/b)[...,None]*direction
            rows.append(np.stack([2*T.dot(c,da),np.sqrt(2.)*(T.dot(da,d)+T.dot(c,db)),2*T.dot(d,db)],axis=-1))
        jac=np.stack(rows,axis=-1)
        H=np.einsum("tukj,tukl,tu->tjl",jac,jac,weight,optimize=True)
        rhs=-np.einsum("tukj,tuk,tu->tj",jac,r,weight,optimize=True)
        K=np.einsum("ti,tjl,tk->ijkl",B,H,B,optimize=True).reshape(2*(n-1),2*(n-1))
        rr=(B.T@rhs).ravel()
        K.flat[::len(K)+1]+=max(float(K.diagonal().max())*3e-8,1e-18)
        coeff=solve((K+K.T)/2,rr,assume_a="pos").reshape(n-1,2)
        times.append(coeff)
    return temporal(times)


class Observe:
    def __init__(self,data,groups,m,n):
        self.m=m;self.raw,self.cache=cache(data,groups,m.t,m.u)
        self.basis=velocity_basis(n,m.t,data.L)
    def scan(self,table,factors):
        m=self.m
        out={a:[-1.,None] for a in factors}
        maximum_angular=0.;max_motion=[0.,0.]
        for h,j in m.phase:
            p,v,w=actual(self.raw,self.cache,h)
            tv,tw=m.endpoint if j is None else (np.roll(m.v,j,1),np.roll(m.w,j,1))
            coeff=evaluate(table,h)
            z,rot=(self.basis[0][-1]@coeff).tolist()
            max_motion=np.maximum(max_motion,np.abs([z,rot])).tolist()
            wz,wt=(self.basis[1]@coeff).T
            dv=wt[:,None,None]*TURN(p);dv[:,:,2]+=wz[:,None]
            maximum_angular=max(maximum_angular,float(np.max(np.abs(T.dot(w,w)/T.dot(tw,tw)-1))))
            for a in factors:
                c,d,*_=X.coordinates(v+a*dv,w,tv,tw)
                peak=T.spectrum(T.dot(c,c)-1,T.dot(c,d),T.dot(d,d)-1)
                ij=np.unravel_index(peak.argmax(),peak.shape)
                if peak[ij]>out[a][0]:out[a]=[float(peak[ij]),[float(m.t[ij[0]]),float(m.u[ij[1]]),float(h+T.ETA0)]]
        return out,maximum_angular,max_motion


def bounds(table,n,L):
    # Nonnegative open B-splines have exact integrals (knot_{i+6}-knot_i)/6.
    # Nextafter brackets all scalar magnitudes and each contribution.
    knot=np.r_[np.zeros(6),np.arange(1,n)/n,np.ones(6)]
    upper=np.nextafter(np.nextafter((knot[9:9+n-1]-knot[3:3+n-1]),np.inf)*L,np.inf)
    upper=np.nextafter(upper/6,np.inf)
    val=np.zeros(2)
    for (_,parity),co in table.items():
        factor=2. if parity=="cos" else 1.
        for k,w in enumerate(upper):
            val=np.nextafter(val+np.nextafter(np.nextafter(w*abs(co[k]),np.inf)*factor,np.inf),np.inf)
    return val


def geometry(data,groups,table):
    t=np.unique(np.r_[0.,1.,T.HOT,np.linspace(0,1,151),np.linspace(.00003,.24,82)])
    u=2*np.pi*(np.arange(270)+.263)/270
    raw,co=cache(data,groups,t,u,True)
    n=len(next(iter(table.values())))+1
    bts=velocity_basis(n,t,data.L)
    rec=dict(K=0.,area=np.inf,support=np.inf,norm=0.,mixed=0.,height=np.inf)
    for h,j in C.phases(len(u),2):
        v=evaluate(table,h)
        p,V,U,A,B,D=transform(actual(raw,co,h),[(s@v).T for s in bts])
        normal=-np.cross(V,U)
        area=np.linalg.norm(normal,axis=-1);normal/=area[...,None]
        E,F,G=T.dot(V,V),T.dot(V,U),T.dot(U,U)
        l,m,nn=T.dot(normal,A),T.dot(normal,B),T.dot(normal,D)
        av=(G*l-2*F*m+E*nn)/(2*area**2)
        K=abs(av)+np.sqrt(np.maximum(0.,av**2-(l*nn-m*m)/area**2))
        rec["K"]=max(rec["K"],float(K.max()))
        rec["area"]=min(rec["area"],float(area.min()))
        rec["support"]=min(rec["support"],float(T.dot(p,normal).min()))
        rec["height"]=min(rec["height"],float(p[:,:,2].min()))
        rec["norm"]=max(rec["norm"],float(np.linalg.norm(p,axis=-1).max()))
        rec["mixed"]=max(rec["mixed"],float(np.hypot(np.hypot(p[:,:,0],p[:,:,1])+2.197,abs(p[:,:,2])+.233).max()))
    ok=rec["K"]<9.52 and rec["area"]>.05 and rec["support"]>.115 and rec["norm"]<1.737 and rec["mixed"]<3.590 and rec["height"]>.348
    return bool(ok),rec


def selected_groups(o,data):
    if o.bare_prefix:return [],[]
    terminal=None
    for line in o.physical_log.read_text().splitlines():
        at=line.find("{")
        if at<0:continue
        try:r=json.loads(line[at:])
        except ValueError:continue
        if not isinstance(r,dict):continue
        if r.get("stage")=="actual-phase-resolved-complete-f7-result":
            if r["metric"]!=X.COMPLETE or r["bridge_metric"]!=X.METRIC:raise ValueError("Different full initial material problem")
            terminal=r["physical_groups"]
        if r.get("stage")=="actual-f7-exchange-terminal":
            if r["metric"]!=X.METRIC or r["complete_metric"]!=X.COMPLETE:raise ValueError("Different exchange material problem")
            terminal=r["position_groups"]
    if not terminal or terminal[-1]!=o.expect:raise ValueError("Actual parent does not match terminal field")
    packet=o.work/"verified-group-order.jsonl"
    packet.write_text(json.dumps(dict(stage="actual-f7-exchange-terminal",metric=X.METRIC,complete_metric=X.COMPLETE,position_groups=terminal))+"\n")
    from types import SimpleNamespace
    return J.current_groups(SimpleNamespace(physical_log=packet,directories=o.directories))


def run(o):
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(None,o.prefix);X.fixed_identity(data,o.prefix)
    groups,ids=selected_groups(o,data)
    plans=[]
    spatial,phase=o.spans,o.phases
    for power in (5.,42.,180.):
        table=fit(data,groups,spatial,phase,power)
        plans.append((power,table))
    scales=(0.,.015625,.0625,.125,.25,.5,.75,1.,1.5)
    scores=[[] for _ in plans];movements=[[] for _ in plans];floors=[]
    for m in X.grids(data,True):
        observer=Observe(data,groups,m,spatial)
        for i,(p,table) in enumerate(plans):
            rows,floor,movement=observer.scan(table,scales)
            scores[i].append(rows);movements[i].append(movement)
        floors.append(floor)
        del observer
    parent=[v[0.][0] for v in scores[0]]
    T.emit("true-complete-angular-Gram-submatrix-invariant-under-latitude-screws",complete_metric=X.COMPLETE,
           parent_groups=ids,all_original=parent,all_marked_angular_lower_samples=floors,
           shifts_and_axial_angles=[v for v in movements])
    proposals=[]
    for i,(power,table) in enumerate(plans):
        for alpha in scales[1:]:
            actual=[v[alpha][0] for v in scores[i]]
            if all(a<b-2e-14 for a,b in zip(actual,parent,strict=True)):
                proposals.append((max(actual),i,alpha,actual))
    for _,i,alpha,computed in sorted(proposals):
        power,table=plans[i];trial={key:alpha*v for key,v in table.items()}
        upper=bounds(trial,spatial,data.L)
        if upper[0]>.01:continue
        ok,limits=geometry(data,groups,trial)
        if not ok:continue
        repeat=[]
        for m in X.grids(data,True):
            o1=Observe(data,groups,m,spatial)
            zz,_,_=o1.scan(trial,(1.,));repeat.append(zz[1.][0]);del o1
        if max(abs(x-y) for x,y in zip(computed,repeat,strict=True))>2e-12 or not all(x<y-2e-14 for x,y in zip(repeat,parent,strict=True)):
            raise ArithmeticError("Round-trip receiver pose differs")
        file=o.work/"physical-screw-and-receiver.npz"
        with file.open("xb") as fp:np.savez(fp,**{f"{k}_{p}":c for (k,p),c in trial.items()})
        T.emit("actual-same-g0-bridge-and-axially-moved-receiver",complete_metric=X.COMPLETE,prior_position_groups=ids,
               physical_screw=T.sha(file),profile_spans=spatial,phase_nodes=phase,power=power,alpha_hex=float(alpha).hex(),
               baseline=parent,after=repeat,physical_bridge_geometry_samples=limits,
               all_phase_cap_translation_and_rotation_bounds=upper.tolist(),
               complementary_Gram="each whole receiver acted on by a phase-dependent rigid motion; original R382 complementary metric bound retained")
        return
    T.emit("no-new-whole-field-in-sampled-receiver-pose-rays",complete_metric=X.COMPLETE,prior_position_groups=ids,
           marked_angular_lower_samples=floors,baseline=parent,
           best_by_proposal=[min(max(q[s][0] for q in block) for s in scales[1:]) for block in scores])


def fixture():
    data=T.Synthetic()
    n=24;t=np.array([0.,.041,.31,.729,.98,1.]);L=data.L
    rng=np.random.default_rng(384);Jp=7
    vals=[np.zeros((n-1,2))]+[rng.normal(size=(n-1,2))*.001 for _ in range(Jp)]
    table=temporal(vals)
    h=-.358;co=evaluate(table,h)
    B=velocity_basis(n,t,L)
    sample=[(x@co).T for x in B]
    if np.max(abs(sample[0][:,0]))>1e-14 or max(np.max(abs(x[:,[0,-1]])) for x in sample[1:])>1e-14 or np.max(abs(evaluate(table,0)))!=0:
        raise ArithmeticError("Wrong pose clamp or reference phase")
    upper=bounds(table,n,L)
    if any(np.any(abs(B[0][-1]@evaluate(table,h))>upper+1e-14) for h in np.linspace(-T.ETA0,0.,31)):
        raise ArithmeticError("Incomplete receiver motion bound")
    def rotate(v,a):
        c,s=np.cos(a),np.sin(a)
        return np.stack((c*v[...,0]-s*v[...,1],s*v[...,0]+c*v[...,1],v[...,2]),axis=-1)
    # Explicit analytic test surface in a fixed Cartesian frame.
    def child(t,u):
        b=velocity_basis(n,np.array([t]),L)[0][0]@co
        r=1+.1*t+.02*t*t
        p=np.array([r*np.cos(u),r*np.sin(u),.2*t+.3*t*t+.04*np.sin(2*u)])
        out=rotate(p,b[1]);out[2]+=b[0];return out
    x=.307;y=.592;r=1+.1*x+.02*x*x;dr=(.1+.04*x)/L;dd=.04/L**2
    c,s=np.cos(y),np.sin(y)
    P=[r*c,r*s,.2*x+.3*x*x+.04*np.sin(2*y)]
    V=[dr*c,dr*s,(.2+.6*x)/L];U=[-r*s,r*c,.08*np.cos(2*y)]
    A=[dd*c,dd*s,.6/L**2];M=[-dr*s,dr*c,0.];D=[-r*c,-r*s,-.16*np.sin(2*y)]
    sv=[(b@co).T for b in velocity_basis(n,np.array([x]),L)]
    jets=transform([np.array(v)[None,None,:] for v in (P,V,U,A,M,D)],sv)
    jets=[rotate(v[0,0],sv[0][1,0]) for v in jets]
    eps=3e-5;dk=eps/L
    fd=[child(x,y),(child(x+dk,y)-child(x-dk,y))/(2*eps),
        (child(x,y+eps)-child(x,y-eps))/(2*eps),(child(x+dk,y)+child(x-dk,y)-2*child(x,y))/eps**2,
        (child(x+dk,y+eps)-child(x+dk,y-eps)-child(x-dk,y+eps)+child(x-dk,y-eps))/(4*eps**2),
        (child(x,y+eps)+child(x,y-eps)-2*child(x,y))/eps**2]
    err=[float(np.max(abs(v-w))) for v,w in zip(jets,fd,strict=True)]
    if max(err[:3])>3e-8 or max(err[3:])>3e-6:raise ArithmeticError(("Explicit Cartesian screw 0/1/2 jets differ",err))
    T.emit("exact-two-jet-clamp-and-rigid-cap-motion-fixture",actual_six_jet_fd_error=err,
           amplitude_and_turn_bounds=upper.tolist(),affine_pose_at_origin=sample[0][:,0].tolist())


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fixture",action="store_true");p.add_argument("--bare-prefix",action="store_true")
    for k in ("prefix","work","physical-log"):p.add_argument("--"+k,type=Path)
    p.add_argument("--directories",type=Path,nargs="+");p.add_argument("--expect")
    p.add_argument("--spans",type=int,default=64);p.add_argument("--phases",type=int,default=18);o=p.parse_args()
    if o.fixture:fixture()
    elif o.prefix and o.work and (o.bare_prefix or all((o.expect,o.physical_log,o.directories))):run(o)
    else:p.error("Supply the real f7 seven-file prefix and actual chosen temporal position")
