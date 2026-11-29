"""Local normal-frame BVP controls in actual nonzero clamped physical XYZ splines."""
import argparse, importlib.util, json, os
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from scipy.optimize import linprog
from scipy.ndimage import gaussian_filter
S=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("normal_bvp",S/"normal_bvp.py");F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
N=F.N;P=F.P
s1=importlib.util.spec_from_file_location("G0",S/"normal_shape.py");G=importlib.util.module_from_spec(s1);s1.loader.exec_module(G)
def actual_directions(D,o):
    n=o.output_spans;cap=D.wide[0][1];half=np.pi/3
    t=np.unique(np.r_[np.linspace(0,cap,2*n+1),np.linspace(0,.04,37),.005016632016632016,.08817671517671517,.3542889812889813]);u=(np.arange(o.angles)+.5)*half/o.angles
    Q=F.NormalSystem(D,t,u,o.spans,o.modes);R=D.br.radial(t/cap,n,0)
    Dplus=np.linalg.solve(R.T@R+2e-8*np.eye(R.shape[1]),R.T);desc=np.array(N.dsc(D.wide[1]));k=desc[:,1];comp=desc[:,0]
    trig=np.cos(u[:,None]*k-(comp==1)*np.pi/2)*(1+(k>0))/len(u);angco=np.empty((len(t),len(comp)))
    def projection(z):
        for j in range(3):angco[:,comp==j]=z[:,:,j]@trig[:,comp==j]
        return Dplus@angco
    # Zero two derivatives outside each of the two physical end circles via the actual target splines.
    # Each subdomain contributes linked and unlinked components of the intrinsic PDE direction.
    e,f,g=np.moveaxis(Q.q,2,0);err=abs(e+g)/2+np.hypot((e-g)/2,f/np.sqrt(2))
    tmask=np.c_[np.ones(len(t)),np.exp(-(t/.06)**2),np.exp(-((t-.11)/.09)**2),np.exp(-((t-.24)/.11)**2),np.exp(-((t-.39)/.12)**2),np.exp(-((t-.56)/.13)**2)]
    cols=[];labels=[]
    for power in (0,6):
        x,info=Q.solve(np.sqrt(.025+(err/err.max())**power),o.iters)
        a,_,_,b,_,_=Q.fields(x);v=Q.q+Q.unscreen(x)
        c0=-Q.gain[:,:,0]*np.sum(v*Q.k,axis=-1)
        # Smooth the scalar speed while keeping the actual spatially varying normal in its entirety.
        for idx,(name,vec) in enumerate((("tangent",a[:,:,None]*Q.V+b[:,:,None]*Q.U),("normal",c0[:,:,None]*Q.n),("smooth-normal",gaussian_filter(c0,(2,3),mode="reflect")[:,:,None]*Q.n))):
            co=projection(vec)
            for j in range(tmask.shape[1]):
                if j==0:cc=co
                else:cc=projection(tmask[:,j,None,None]*vec)
                cols.append(cc);labels.append((power,name,j))
        N.emit("normal-bvp-basis-produced",power=power,lsmr=info,columns=len(cols))
    return np.stack(cols),labels
def run(o):
    D=P.Data(o);D0=D.wide;n=o.output_spans;M=D.wide[1];O=N.lift(D,n);cap=D.wide[0][1];half=np.pi/3
    u0=np.unique(np.r_[0,half, (np.arange(191)+.317)*half/191,.1021126243,.3607154,.3985659,.34809856,.4214])
    t0=np.unique(np.r_[0,cap,(np.arange(471)+.413)*cap/471,np.linspace(0,cap,n+1),.005016632016632016,.025806652806652806,.08817671517671517,.11728274428274428,.14846777546777545,.3542889812889813])
    u1=np.unique(np.r_[0,half,(np.arange(169)+.713)*half/169,.46165010,.2220129,.34809856])
    t1=np.unique(np.r_[0,cap,(np.arange(431)+.611)*cap/431,np.linspace(0,.14,69),.005016632016632016,.025806652806652806,.08817671517671517,.11728274428274428,.14846777546777545,.3542889812889813])
    grids=[N.Grid(D,t,u,n) for t,u in [(t0,u0),(t1,u1)]]
    dirs,lab=actual_directions(D,o);C=np.zeros_like(O);weights=np.zeros(len(dirs));first=[g.observe(C)[0] for g in grids]
    geom=G.Geom(D,n); barrier=max(8.825,geom.peak(geom.X)[0]+.0005)
    if barrier>=8.84:raise ValueError(("Actual predecessor already breaches 8.84",barrier))
    N.emit("real-curvature-injection",base=geom.peak(geom.X),threshold=barrier)
    for step in range(o.steps):
        state=[g.observe(C) for g in grids];current=max(s[0] for s in state);basis=[(g.V+v,g.U+w) for g in grids for v,w in [g.delta(C)]]
        sites=[g.sites(s[2],current) for g,s in zip(grids,state)];best=None
        gj=G.axpy(geom.X,geom.delta(C),1);hc=geom.sites(gj);
        for it in range(6):
            q=[g.cuts(h,dirs,*b) for g,h,b in zip(grids,sites,basis)];A=np.vstack([a for a,b in q]);b=np.concatenate([b for a,b in q])
            sc=np.minimum(3.,current/np.maximum(abs(A).max(axis=0),1e-8))
            K,k0=geom.cuts(gj,hc,dirs); ka=np.c_[K*sc,np.zeros(len(k0))];rhs=barrier-k0
            lp=linprog(np.r_[np.zeros(len(dirs)),1],A_ub=np.r_[np.c_[A*sc/current,-np.ones(len(b))],ka],b_ub=np.r_[-b/current,rhs],bounds=[(-1.5,1.5)]*len(dirs)+[(0,1.000001)],method="highs")
            if not lp.success:break
            dx=lp.x[:-1]*sc;dC=np.tensordot(dx,dirs,1);goal=lp.x[-1]*current
            # Large undamped normal speed may wrinkle a neighboring cell; sample entire actual quadratic ray.
            def score(alpha):return [g.observe(C+alpha*dC) for g in grids]
            raw=score(1.);gd=geom.delta(dC);raw_geo=G.axpy(gj,gd,1.);hc=list(dict.fromkeys(hc+geom.sites(raw_geo,barrier-.08,150)))
            from scipy.optimize import minimize_scalar
            def objective(alpha):return max(r[0]/s[0] for r,s in zip(score(alpha),state))
            res=minimize_scalar(objective,bounds=(0,.65),method="bounded",options=dict(xatol=2e-7,maxiter=28))
            for alpha in (float(res.x),.65*float(res.x),.35*float(res.x),.12*float(res.x),1.,.35,.025,.004,.001):
                rr=score(alpha);peaks=[z[0] for z in rr]
                if all(p<s[0]-1e-12 for p,s in zip(peaks,state)) and (best is None or max(peaks)<max(best[0])) and geom.peak(G.axpy(gj,gd,alpha))[0]<=barrier:best=peaks,alpha*dx,alpha*dC
            off=0
            for j,(g,h,r) in enumerate(zip(grids,sites,raw)):
                ll=len(h);dual=-np.asarray(lp.ineqlin.marginals[off:off+ll]);sl=np.asarray(lp.ineqlin.residual[off:off+ll]);off+=ll
                keep=np.unique(np.r_[np.flatnonzero(dual>1e-9),np.argsort(sl)[:120]])
                sites[j]=list(dict.fromkeys([h[v] for v in keep]+g.sites(r[2],goal)))
            N.emit("normal-bvp-actual-exchange",step=step,index=it,goal=goal,guide=[z[:2] for z in raw],line=[float(res.x),float(res.fun)],original_shape=geom.peak(gj),raw_shape=geom.peak(raw_geo),shape_witness=len(hc),best=best[0] if best else None)
            if max(z[0] for z in raw)<1.0001*goal:break
        if not best:break
        weights+=best[1];C+=best[2];N.emit("normal-bvp-position-accepted",step=step+1,baseline=first,accepted=best[0],maxchange=float(abs(C).max()),actual_shape=geom.peak(G.axpy(geom.X,geom.delta(C),1.)))
    if not np.any(C):return
    with np.load(o.overlay) as old:tag=str(old["effectiveMouthSHA"])
    with o.out.open("xb") as f:np.savez_compressed(f,overlapC=O+C,window=D.wide[0],modes=M,seedSHA=D.ids[3],frozenSHA=D.ids[2],previousSHA=D.ids[4],effectiveMouthSHA=tag,sourceSHA=P.st.digest(Path(__file__)),previousOverlaySHA=D.ids[5])
    N.emit("normal-bvp-actual-complete-physical-output",sha=P.st.digest(o.out),small_control=weights.tolist(),labels=lab)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    for n in ("collar","port","frozen","seed","core","overlay","native","out"):p.add_argument(n,type=Path)
    p.add_argument("--spans",type=int,default=32);p.add_argument("--modes",type=int,default=18);p.add_argument("--output-spans",type=int,default=192)
    p.add_argument("--angles",type=int,default=249);p.add_argument("--iters",type=int,default=140);p.add_argument("--steps",type=int,default=2);run(p.parse_args())
