"""An initial receiving circle against the extended material and nonlocal rolling gates.
A trial must separately pass the complete disk, the stationary hemisphere, and the return-height price."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.optimize import differential_evolution
import evaluate as old
import spherical as hemi
S=1.55;SHIFT=.62;H=6.08;L=2.72;D=.98
def support(V,r=S):
    z=V[...,2];xy=np.linalg.norm(V[...,:2],axis=-1)
    return SHIFT*V[...,1]+r*np.where(z<=0,np.hypot(xy,z),xy)
def plane(x,ys,e):
    pe=x@e
    lo=max(support(e),pe.max());hi=max(8.5,lo+.5)
    def gap(h):
        p=x+2*(h-pe[:,None])*e;df=p-ys
        return np.min(np.sum(df*(p+ys),axis=-1)-2*support(df))
    for _ in range(27):
        z=(lo+hi)/2
        if gap(z)>.007:hi=z
        else:lo=z
    return hi,float(gap(hi))
def cloud(X,N,nr,step):
    i=np.unique(np.r_[np.linspace(0,len(X)-1,nr).astype(int),len(X)-1])
    return X[i][:,::step].reshape(-1,3),N[i][:,::step].reshape(-1,3)
def ring(w,e,f,g,pr,angles,minhard,h0):
    h,y,z,rad,beta=w;sa,ca=np.sin(beta),np.cos(beta)
    ce=h*e+y*f+z*g
    u=angles[:,0,None]*f+angles[:,1,None]*g
    hp=[ce+(rad+i*ca)*u+i*sa*e for i in (-1,0,1)]
    gaps=[]
    for i,j,k in old.pairs:
        tx,ty,tz=pr[j+1]
        v=np.hypot(tx-h-i*sa,np.hypot(ty-y,tz-z)-abs(rad+i*ca))
        p=hp[i+1]
        g0=hemi.nearest(np.hypot(p[:,0],p[:,1]-SHIFT),p[:,2],S+j,1.,0.)
        gaps.append(float(min(v.min(),g0.min())-k))
    x,p,q=pr[0];c=hp[0]
    di=max(2*abs(rad-ca)+2,float(np.hypot(x-h+sa,np.hypot(p-y,q-z)+abs(rad-ca)).max()+2),
            float(hemi.far(np.hypot(c[:,0],c[:,1]-SHIFT),c[:,2],S-1,1.,0.).max()+2))
    ret=h+D*(1+sa)+2*(D-.003)-minhard
    score=min(*gaps,10-di,10-ret,h-h0,rad**2-D**2*(1+sa**2))
    return dict(score=float(score),gap=gaps,actual_diameter=di,return_cost=ret,center=ce.tolist(),
                plane_headroom=h-h0,arc_budget=rad**2-D**2*(1+sa**2))
def run(src,part,out):
    with np.load(src) as f:
        k=int(f['selected_circles'][3]);X=f['six'][:k+1,0].copy()*L
        N=f['frame'][:k+1,...,2].copy()
    X[...,2]=H-X[...,2];N[...,:2]*=-1
    work,n=cloud(X,N,11,10);held,nn=cloud(X,N,32,3)
    x,ys=old.phase_data(X,nrings=8,step=14)
    xx,yy=old.phase_data(X,nrings=19,step=6)
    azel=[(az,el) for el in [-5,10,25,40,55,70,85] for az in [0,27,55,80,110,140,180,224,270,320]]
    U=lambda m:np.c_[np.cos(np.arange(m)*2*np.pi/m),np.sin(np.arange(m)*2*np.pi/m)]
    ang=U(48);ang2=U(512);new=[]
    for j,(az,el) in enumerate(azel):
        if j%5!=part:continue
        e,f,g=old.basis(az,el);h0,margin=plane(x,ys,e)
        low=min(float(((work-D*n)@e).min()-D),float(-support(-e,S-D)-D))
        pris=old.prepare(work,n,e,f,g)
        def score(w):return -ring(w,e,f,g,pris,ang,low,h0)['score']
        sol=differential_evolution(score,[(h0-.09,h0+.21),(-4.5,4.5),(-6.,6.),(.98,2.10),(-1.45,1.3)],
                      popsize=6,maxiter=47,tol=.0005,seed=274+j,polish=False)
        realmin=min(float(((held-D*nn)@e).min()-D),float(-support(-e,S-D)-D))
        trueh,m=plane(xx,yy,e);w=sol.x
        a=ring(w,e,f,g,old.prepare(held,nn,e,f,g),ang2,realmin,trueh)
        a.update(az=az,el=el,control=w.tolist(),held_plane=trueh,plane_comparison=m,
                 finite_search_score=-sol.fun,opposite_support=realmin)
        new.append(a)
        out.mkdir(parents=True,exist_ok=True)
        (out/'stationary-hemisphere-return-circles.json').write_text(json.dumps(new,separators=(',',':')))
    print('REAL_HEMISPHERE_RETURN_WINDOW',len(new),json.dumps(sorted(new,key=lambda v:-v['score'])[:3],separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))