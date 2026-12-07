"""Test whether a smaller hard phase can share the macroscopic displacement with actual free-cap marks."""
import json,math,time
from pathlib import Path
import numpy as np
from numba import njit
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation
import audit
from prepare import field
from rebuild import macro

def positions(uv,t):
    p,u=uv.T;xt=field(p,u,t)
    nx=-2*p*np.cos(u+t)/(1+p*p);ny=2*p*np.sin(u+t)/(1+p*p)
    normal=np.c_[np.cos(t)*nx+np.sin(t)*ny,-np.sin(t)*nx+np.cos(t)*ny,(1-p*p)/(1+p*p)]
    return xt,normal

@njit
def pass_marks(y0,U,bare0,H,N,seq,shift,center,rho,delta,coarse,phi):
    # Free marks use one common rigid motion; all reciprocal free-to-free chords stay unchanged.
    nn=len(y0);np_t=len(H);allowed=np.ones(nn,np.bool_);inner=np.ones(nn,np.bool_)
    for n in range(nn):
        for t in range(1,np_t):
            y=seq[t]@(y0[n]-center)+center+shift*(t/(np_t-1))
            for k in range(0,H.shape[1],coarse):
                x=y-H[t,k]
                ds=x@x
                upper=U[n,k]*phi+1e-6
                if ds>upper*upper:
                    allowed[n]=False;break
                l0=2*rho*np.sin(min(np.pi/2,bare0[n,k]/(2*rho*phi)))
                if ds<l0*l0:
                    allowed[n]=False;break
                axial=abs(x@N[t,k])
                if ds<2*rho*axial:
                    allowed[n]=False;break
                # This stronger check certifies both metric inequalities for the sampled hard
                # marker, using bare <= true initial distance and the universal reach cap 2r.
                if ds>(max(0.,bare0[n,k]-delta))**2 or ds<(2*rho+delta)**2:
                    inner[n]=False
            if not allowed[n]:break
    return allowed,inner&allowed

def procrustes(X,Y,det,iterations=15):
    # The objective is the least rigid squared RMS for the displayed probability weights.
    # A conditional gradient chooses nonnegative weights; every iterate alone is a lower bound.
    w=np.full(len(X),1/len(X));best=0.;bestw=None
    for it in range(iterations):
        a=w@X;b=w@Y
        M=((Y-b)*w[:,None]).T@(X-a)
        U,s,V=np.linalg.svd(M);sig=1 if np.linalg.det(U@V)>0 else -1
        T=U@np.diag([1.,1.,sig*det])@V
        res=(X-a)@T.T-(Y-b);sq=np.sum(res**2,axis=1)
        value=math.sqrt(max(0.,w@sq))
        if value>best:best=value;bestw=w.copy()
        top=np.argpartition(sq,-min(3,len(sq)))[-min(3,len(sq)):]
        alpha=1.4/(it+3);w*=1-alpha;w[top]+=alpha/len(top)
    return best,bestw

def full_macro(fixed0,fixedT,x,y):
    X=np.r_[fixed0,x];Y=np.r_[fixedT,y]
    plus,wa=procrustes(X,Y,1,22);minus,wb=procrustes(X,Y,-1,22)
    return min(plus,minus),plus,minus,wa,wb

def main():
    tic=time.perf_counter();out=Path("out");out.mkdir(exist_ok=True)
    arc=np.load(next(Path("audit").rglob("complete-new-thick-cap-material-distance-audit.npz")))
    D=4.346151;rho=.4359;threshold=.3*D;phi=1.000002
    uv=arc["uv"];full=arc["physical"];hard0=arc["h0"]
    # U in the old audit archive is the graph path, before the factor phi; retain it literally.
    U0=arc["path_upper"]
    ids=arc["original_ids"];bare=cdist(full,hard0);data=[];rng=np.random.default_rng(657411)
    # Each full scan uses the same registered initial metric. These are genuine changed
    # motions, not new claims of donor-only amplitude at a shortened phase.
    phases=[.30,.35,.40,.45,.49,.52,.55]
    for t in phases:
        h,n=positions(uv,t)
        high,cases,count=audit.search_lenses(full,ids,phi*U0,hard0,h,n,uv,rho)
        data.append(dict(T=t,maximum=float(high.max()),positive=int((high>0).sum()),examinations=count,source=macro(t)))
    print("SHORTER_GENUINE_HARD_PHASE_PRICES",json.dumps(data),flush=True)
    # Prefer the largest phase passing this sampled full-cap lens screen. Also keep
    # a comparison one step lower. If all fail, the safest phase is priced explicitly.
    ok=[p["T"] for p in data if p["positive"]==0];use=ok[-2:] if ok else [phases[0]]
    motion=[];champion=None
    for T in use:
        times=np.linspace(0,T,7)
        H,N=map(np.array,zip(*(positions(uv,t) for t in times)))
        reg=np.flatnonzero(bare.min(axis=1)>2*rho+.008)
        reg=reg[np.unique(np.floor(full[reg]/.19).astype(int),axis=0,return_index=True)[1]]
        X=full[reg];U=U0[reg];db=bare[reg]
        axis0=np.array([0.,0.,-1.24]);hard_ids=np.r_[np.arange(0,256,4),np.arange(256,448,8)]
        h0=H[0,hard_ids];ht=H[-1,hard_ids]
        rows=[]
        trials=[(np.zeros(3),np.zeros(3))]
        for j in range(620):
            axis=rng.normal(size=3);axis/=np.linalg.norm(axis)
            mag=rng.uniform(.12,2.6);rot=axis*mag
            shift=rng.normal(size=3);shift/=np.linalg.norm(shift);shift*=rng.uniform(.15,2.8)
            trials.append((rot,shift))
        for j,(rot,shift) in enumerate(trials):
            seq=Rotation.from_rotvec(np.linspace(0,1,len(times))[:,None]*rot).as_matrix()
            outer,inn=pass_marks(X,U,db,H,N,seq,shift,axis0,rho,.003,8,phi)
            passing=np.flatnonzero(outer)
            if len(passing)<1:continue
            # Keep varied representative world extrema for cheap ordering.
            Y=(X[passing]-axis0)@seq[-1].T+axis0+shift
            raw=np.linalg.norm(Y-X[passing],axis=1)
            sel=np.unique(np.r_[np.argsort(raw)[-5:],np.argmax(X[passing],axis=0),np.argmin(X[passing],axis=0),
                              np.argmax(Y,axis=0),np.argmin(Y,axis=0)])
            value,_,_,_,_=full_macro(h0,ht,X[passing[sel]],Y[sel])
            rows.append((float(value),j,len(passing)))
        rows.sort(reverse=True)
        for _,j,_n in rows[:45]:
            rot,shift=trials[j];seq=Rotation.from_rotvec(np.linspace(0,1,len(times))[:,None]*rot).as_matrix()
            ok,inn=pass_marks(X,U,db,H,N,seq,shift,axis0,rho,.003,1,phi)
            passing=np.flatnonzero(ok)
            if not len(passing):continue
            Y=(X[passing]-axis0)@seq[-1].T+axis0+shift
            val,plus,minus,wp,wm=full_macro(h0,ht,X[passing],Y)
            key=np.flatnonzero(inn)
            vstrong=0.
            if len(key):
                Z=(X[key]-axis0)@seq[-1].T+axis0+shift;vstrong=full_macro(h0,ht,X[key],Z)[0]
            item=dict(T=T,angle=rot.tolist(),shift=shift.tolist(),points=len(passing),strong_points=len(key),
                      marked=val,proper=plus,improper=minus,marked_using_strong_only=vstrong,need=threshold)
            motion.append(item)
            if champion is None or val>champion["marked"]:
                champion=item
                np.savez_compressed(out/"largest-short-hard-free-mark-window.npz",source_indices=ids[reg[passing]],X=X[passing],
                     Y=Y,initial_hard=h0,final_hard=ht,proper_weights=wp,improper_weights=wm,
                     strong_indices=ids[reg[key]],T=T,center=axis0,rotvec=rot,translation=shift,hard_ids=hard_ids)
        print("FREE_AND_HARD_MACRO_WINDOW",T,max([a["marked"] for a in motion if a["T"]==T],default=None),flush=True)
    (out/"complete-short-hard-and-free-material-windows.json").write_text(json.dumps(dict(phases=data,poses=motion,
        best=champion,threshold=threshold,seconds=time.perf_counter()-tic),indent=2))
    print("BEST_SHORT_HARD_FREE_MARK_WINDOW",json.dumps(champion),flush=True)

if __name__=="__main__":main()
