"""True whole-sphere non-mirror rotation of two four-mark rings.

Use the exact same physical thick reference and single g as the waist-chord
test. A terminal constraint rotates the two marked latitude quadruples by
opposite angles. No equatorial reflection, planar waist or rigid cap motion
is imposed in the intervening surface or the time interior.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import eval_jacobi
from hard_chord_full_movie import reference, radial, time_interp, cost_and_jac
OUT=Path("two_ring_movie_native")
OUT.mkdir(exist_ok=True)
CENTER=(1.7932809357759263,.28356159312015977)
RING=3.2061
PHI=.8


def make(per,Q,degree,high):
    if per%2:
        raise ValueError("The mid-drop material ring needs an even radial grid.")
    h=reference(*CENTER,per,True)
    S=h[0,-1]; z0=h[2,0]
    # Keep both signed poles separately in their regular Cartesian charts.
    h=h[:,1:]
    s,r,z,p,c,k=np.concatenate([h,h[:,:-1][:,::-1]],axis=1)
    cut=h.shape[1]
    s[cut:]=2*S-s[cut:]
    z[cut:]*=-1
    p[cut:]*=-1
    q=2*np.pi*np.arange(Q)/Q
    co=np.cos(q);si=np.sin(q);Z=np.zeros((len(r),Q))
    def xyz(x,y,z):
        return np.stack(np.broadcast_arrays(x,y,z),axis=-1).reshape(-1,3)
    ref=np.array([xyz(r[:,None]*co,r[:,None]*si,z[:,None]+Z),
                  xyz(p[:,None]*co,p[:,None]*si,c[:,None]+Z),
                  xyz(-si+Z,co+Z,Z),
                  xyz((-k*c)[:,None]*co,(-k*c)[:,None]*si,(k*p)[:,None]+Z),
                  xyz(-p[:,None]*si,p[:,None]*co,Z),
                  xyz(-r[:,None]*co,-r[:,None]*si,Z)])
    poles=[]
    for sign in (1.,-1.):
        poles.append(np.array([[0.,0.,sign*z0],[1,0,0],[0,1,0],
                               [0,0,sign*.6],[0,0,0],[0,0,sign*.6]]))
    ref=np.concatenate([ref,np.stack(poles,axis=1)],axis=1)
    labels=[];scale=np.pi/(2*S)
    for c0 in range(3):
        for m in range(high+1):
            for sine in (range(2) if m else [0]):
                for odd in (False,True):
                    for n in range(degree):
                        labels.append((c0,m,n,sine,odd))
    cols=np.zeros((6,ref.shape[1],3,len(labels)))
    for h0,(coord,m,n,use_sin,odd) in enumerate(labels):
        b,db,ddb=radial(s,S,m,n,odd)
        f=np.sin(m*q) if use_sin else np.cos(m*q)
        dq=m*np.cos(m*q) if use_sin else -m*np.sin(m*q)
        parts=[b[:,None]*f,db[:,None]*f,b[:,None]/r[:,None]*dq,
               ddb[:,None]*f,db[:,None]*dq,-m*m*b[:,None]*f]
        cols[:,:-2,coord,h0]=np.array([v.ravel() for v in parts])
        beta=.5 if odd else -.5
        P=eval_jacobi(n,m,beta,1.)
        dP=.5*(n+m+beta+1)*eval_jacobi(n-1,m+1,beta+1,1.) if n else 0.
        for pos,side in [(-2,1.),(-1,-1.)]:
            par=side if odd else 1.
            if m==0:
                cols[0,pos,coord,h0]=par*P
                cols[[3,5],pos,coord,h0]=-par*scale**2*(odd*P+4*dP)
            if m==1:
                cols[1+use_sin,pos,coord,h0]=par*scale*P
            if m==2:
                if use_sin:
                    cols[4,pos,coord,h0]=par*2*scale**2*P
                else:
                    cols[3,pos,coord,h0]=par*2*scale**2*P
                    cols[5,pos,coord,h0]=-par*2*scale**2*P
    # Independent regular charts at northern/southern poles have opposite
    # outward orientation; this multiplier only corrects their normal signs.
    orient=np.ones(ref.shape[1]);orient[-1]=-1
    rows=[];target=[]
    for limit,side in [(np.arange(cut),1.),(np.arange(cut,len(r)),-1.)]:
        i=limit[np.argmin(abs(r[limit]-RING))]
        assert abs(r[i]-RING)<2e-12
        for qid in (0,Q//4,Q//2,3*Q//4):
            idx=i*Q+qid
            phi=q[qid]+side*PHI
            X1=np.array([RING*np.cos(phi),RING*np.sin(phi),z[i]])
            rows.extend(cols[0,idx])
            target.extend(X1-ref[0,idx])
    C=np.array(rows);v=np.array(target)
    assert np.linalg.matrix_rank(C)==len(C)
    return dict(base=ref,cols=cols,A=C,target=v,labels=labels,orient=orient,
                radius=np.r_[np.repeat(r,Q),1.,1.],S=S,waist=h[1,-1])


def validate(x,model,T,ntimes):
    X0=model["base"];C=model["cols"];r=model["radius"]
    curve=time_interp(x,T)
    out=dict(G=0.,curvature=0.,support=1e30,minArea=1e30)
    for t in np.linspace(0,1,ntimes):
        b=min(T-1,int(t*T));w=t*T-b
        a=(1-w)*curve[b]+w*curve[b+1]
        X,U,V,A,M,B=X0+C@a
        N=np.cross(V,U)*model["orient"][:,None];area=np.linalg.norm(N,axis=1)
        N/=np.maximum(area[:,None],1e-30)
        dot=lambda x,y:np.sum(x*y,axis=1)
        E,F,G=dot(U,U),dot(U,V),dot(V,V)
        L,Mm,Nn=dot(A,N),dot(M,N)/r,dot(B,N)/(r*r)
        mean=(G*L-2*F*Mm+E*Nn)/(2*np.maximum(area*area,1e-40))
        K=(L*Nn-Mm*Mm)/np.maximum(area*area,1e-40)
        ev=.5*abs(E+G-2)+np.hypot(.5*(E-G),F)
        im=int(np.argmax(ev))
        if ev[im]>out["G"]:
            out["G"]=float(ev[im]);out["worst"]=[float(t),im]
        out["curvature"]=max(out["curvature"],float(np.max(abs(mean)+np.sqrt(np.maximum(0,mean**2-K)))))
        out["support"]=min(out["support"],float(dot(X,N).min()))
        out["minArea"]=min(out["minArea"],float(area.min()))
    out["endpointMarkMax"]=float(np.max(abs(model["A"]@curve[-1]-model["target"])))
    out["guaranteedMarkRatio"]=float(2*RING*np.sin(PHI/2)/12.1)
    return out


def run(T,per,Q,n,high,steps):
    M=make(per,Q,n,high)
    C=M["A"];tar=M["target"];d=C.shape[1]
    lift=C.T@np.linalg.inv(C@C.T)
    init=lift@tar
    x=np.concatenate([init*(i/T) for i in range(1,T+1)])
    energy=np.array([.0009*(1+k*k+i*i) for _,k,i,_,_ in M["labels"]])
    def enforce(v):
        v[-d:]+=lift@(tar-C@v[-d:])
        return v
    x=enforce(x);best=x.copy();record=[];bestval=np.inf;trust=.045
    for it in range(steps):
        v,j=cost_and_jac(x,M,T,energy,True)
        size=T*d;H=np.zeros((size,size));g=np.zeros(size);off=0
        for seg,t,row in j:
            val=v[off:off+len(row)];off+=len(row)
            blocks=[(seg,t)]+([(seg-1,1-t)] if seg else [])
            a=row.T@row;b=row.T@val
            for l,wl in blocks:
                s=slice(l*d,(l+1)*d);g[s]+=wl*b
                for m,wm in blocks:H[s,m*d:(m+1)*d]+=wl*wm*a
        reg=np.tile(energy,T)
        H.flat[::size+1]+=reg*reg+trust
        g+=reg*reg*x
        exact=np.pad(C,((0,0),(size-d,0)))
        rhs=np.c_[-g,exact.T]
        S=np.linalg.solve(H,rhs);step=S[:,0]
        step-=S[:,1:]@np.linalg.solve(exact@S[:,1:],exact@step)
        old=float(v@v);fraction=0.
        if old<bestval:best,bestval=x.copy(),old
        for frac in (1.,.5,.2,.08):
            trial=enforce(x+frac*step)
            vals,_=cost_and_jac(trial,M,T,energy,False)
            new=float(vals@vals)
            if new<old:
                fraction=frac;x=trial
                if new<bestval:best,bestval=trial.copy(),new
                break
        trust=min(5.,trust*3) if not fraction else max(.0001,trust*.68)
        record.append([it,old,fraction])
    # All four terminal directions on both rings are fixed individually.
    # The physical map has no imposed horizontal, vertical, or half-turn symmetry.
    fine=make(2*per+10,2*Q,n,high)
    out=dict(T=T,degree=n,high=high,nodes=[per,Q],unknowns=T*d,
             steps=steps,accepted=sum(r[2]>0 for r in record),
             audit=validate(best,fine,T,8*T+1),history=record)
    np.save(OUT/f"control_{T}_{high}.npy",best)
    return out


if __name__=="__main__":
    rows=[]
    for budget in [(3,6,16,3,3,18),(5,8,20,4,5,22)]:
        row=run(*budget)
        rows.append(row)
        print("RINGS",json.dumps({k:v for k,v in row.items() if k!="history"}),flush=True)
        (OUT/"mathematics.json").write_text(json.dumps(rows,indent=2))
