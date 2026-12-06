"""A stationary spherical cap, smooth radial transition and long curved tube with their real material coordinates."""
from pathlib import Path
from itertools import product
import json,sys
import numpy as np
from scipy.spatial import cKDTree
import spherical as hemi
L=2.72;H=6.08;S=1.55;DY=.62;WIDTH=.16;RAMP=.15;D=.98
GX,GW=np.polynomial.legendre.leggauss(24)
def primitive(x,fn,breaks):
    vals=[]
    for xx in x:
        pts=np.unique(np.r_[0.,[b for b in breaks if 0<b<xx],xx])
        v=fn((pts[1:,None]+pts[:-1,None])/2+np.diff(pts)[:,None]*GX/2)
        vals.append(np.sum(v*(np.diff(pts)[:,None,None]/2)*GW[None,:,None],axis=(0,1)))
    return np.array(vals)
def shoulder(s):
    v=s/WIDTH
    th=s/S*(1-v)**2;tp=(1-v)*(1-3*v)/S
    return th,tp
def tube(A,angle,R,straight,ns,nu):
    A=np.deg2rad(A);ang=np.deg2rad(angle)
    e=np.array([np.cos(A),np.sin(A),0.]);ez=np.array([0.,0.,1.]);f=np.cross(ez,e)
    u=np.arange(nu)*2*np.pi/nu;ca=np.cos(u-A)[:,None];sa=np.sin(u-A)[:,None]
    rad=ca*e+sa*f;rot=-sa*e+ca*f
    z0=np.array([0.,DY,0.])
    sl=np.linspace(0,WIDTH,6)
    def mer(t):
        th,_=shoulder(t);return np.stack([-np.sin(th),np.cos(th)],axis=-1)
    rz=primitive(sl,mer,[WIDTH]);b=S+rz[-1,0]
    th,tp=shoulder(sl);xx=z0+(S+rz[:,0,None,None])*rad+rz[:,1,None,None]*ez
    no=np.cos(th)[:,None,None]*rad+np.sin(th)[:,None,None]*ez
    stop=R*ang+RAMP
    a1=RAMP;a2=stop-RAMP
    def step(x):return x**3*(10-15*x+6*x*x)
    def ant(x):return x**4*(2.5-3*x+x*x)
    def turn(t):
        t=np.clip(t,0,stop)
        low=t<RAMP;high=t>a2
        x=t/RAMP;v=(stop-t)/RAMP
        v=np.clip(v,0,1);x=np.clip(x,0,1)
        lam=np.where(low,RAMP*ant(x),np.where(high,R*ang-RAMP*ant(v),t-RAMP/2))/R
        kap=np.where(low,step(x),np.where(high,step(v),1.))/R
        return lam,kap
    t=np.unique(np.r_[np.linspace(0,stop+straight,ns),RAMP,a2,stop])
    def der(v):
        lam,_=turn(v);return np.stack([np.sin(lam),np.cos(lam)],axis=-1)
    cz=primitive(t,der,[RAMP,a2,stop])
    axis=z0+rz[-1,1]*ez+cz[:,0,None]*e+cz[:,1,None]*ez
    lam,kap=turn(t)
    T=np.sin(lam)[:,None]*e+np.cos(lam)[:,None]*ez
    n=np.cos(lam)[:,None]*e-np.sin(lam)[:,None]*ez
    N=n[:,None,:]*ca+sa*f
    X=axis[:,None,:]+b*N
    tip=dict(position=X[-1],normal=N[-1],unit_meridian=np.broadcast_to(T[-1],X[-1].shape),
             angular=b*(-sa*n[-1]+ca*f),second_meridian=np.zeros_like(X[-1]),
             mixed=np.zeros_like(X[-1]),second_angular=-b*N[-1])
    allX=np.concatenate((xx,X[1:]),axis=0);allN=np.concatenate((no,N[1:]),axis=0)
    # Whole meridional arc through each tube station is at least s-b times total turning.
    required=np.r_[sl,WIDTH+t[1:]-b*lam[1:]]
    k=max(1/b,1/(R-b),1/S)
    return allX,allN,required,b,axis,T,tip,k
def upper(path,ns,nu,nt,turn_ratio):
    with np.load(path) as a:
        j=int(a['selected_circles'][3]);m=a['six'].shape[2]
        assert m%4==0
        x=a['six'][:j+1,0].copy()*L;x[...,2]=H-x[...,2]
        n=a['frame'][:j+1,...,2].copy();n[...,:2]*=-1
    inds=np.unique(np.r_[np.linspace(0,j,ns).astype(int),j]);us=np.rint(np.arange(nu)*m/nu).astype(int)
    geom=[];norm=[];trees=[]
    for b in np.linspace(0,m//4,nt).astype(int):
        t=2*np.pi*b/m;c=np.cos(t);s=np.sin(t)
        rot=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        p=x[inds][:,(us+b)%m].reshape(-1,3)@rot;v=n[inds][:,(us+b)%m].reshape(-1,3)@rot
        q=turn_ratio*t;cc=np.cos(q);ss=np.sin(q);around=np.array([[cc,-ss,0.],[ss,cc,0.],[0.,0.,1.]])
        center=np.array([0.,DY,0.]);p=(p-center)@around+center;v=v@around
        geom.append(p);norm.append(v)
    for i in [-1,0,1]:trees.append(cKDTree(np.concatenate([p+i*v for p,v in zip(geom,norm)])))
    return np.array(geom),np.array(norm),trees
pairs=((-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2))
def test(par,top,ns,nu):
    X,N,dist,b,c,T,tip,k=tube(*par,ns,nu)
    x=X.reshape(-1,3);n=N.reshape(-1,3);ph,pn,trees=top
    gaps=[float(np.min(trees[i+1].query(x+j*n)[0]))-req for i,j,req in pairs]
    U=ph[0]-pn[0];diam=0.
    for v,tt in zip(c,T):
        delta=U-v;along=delta@tt
        transverse=np.sqrt(np.maximum(0.,np.sum(delta*delta,axis=1)-along**2))
        diam=max(diam,float(np.hypot(along,transverse+b-1).max())+2)
    # Shape shoulder lies above equator by .16; include its actual center nodes and lower cap.
    from scipy.spatial.distance import cdist
    diam=max(diam,float(cdist(U,(X[:6]-N[:6]).reshape(-1,3)).max())+2)
    v=x-n
    sphere=hemi.far(np.hypot(v[:,0],v[:,1]-DY),v[:,2],S-1,1.,0.)
    diam=max(diam,2+float(sphere.max()),2+float(cdist(c,c).max())+2*(S-1),9.89)
    subset=np.unique(np.r_[np.arange(0,len(X),max(1,len(X)//13)),len(X)-1]);q=X[subset,::max(1,nu//28)].reshape(-1,3);qn=N[subset,::max(1,nu//28)].reshape(-1,3)
    best=np.inf;short=0
    for j in range(0,len(q),48):
        qq=q[j:j+48];vv=qn[j:j+48];mn=np.full((len(ph[0]),len(qq)),np.inf);mx=np.zeros_like(mn);which=np.zeros(mn.shape,int)
        for ti,P in enumerate(ph):
            dd=cdist(P,qq);which[dd>mx]=ti;mn=np.minimum(mn,dd);mx=np.maximum(mx,dd)
        good=mn<2*D
        if np.any(good):
            a,bx=np.nonzero(good);tidx=which[a,bx];ch=mx[a,bx]
            direction=(ph[tidx,a]-qq[bx])/np.maximum(ch,1.e-14)[:,None]
            U=2*D*np.arcsin(mn[a,bx]/(2*D))*1.000002
            for normal in (pn[tidx,a],vv[bx]):
                angle=np.arcsin(np.clip(np.abs(np.einsum('ij,ij->i',normal,direction)),0.,1.))
                limit=np.minimum(angle,(2*D*np.arcsin(mn[a,bx]/(2*D))*1.000002)/(2*D))
                U-=D*(limit-np.sin(angle)+np.sin(angle-limit))
            best=min(best,float(np.min(U-ch)));short+=len(a)
    # Separate the true upper weak label and bottom equator mark in their first configuration.
    c0=np.array([0.,DY+S,0.]);P=ph[0]
    iw=np.argmin(P[:,2]);p=P[iw]
    delta=p-c[-1];along=delta@T[-1];side=delta-along*T[-1]
    dist_lower=float(np.hypot(along,np.linalg.norm(side)-b)+dist[-1])
    target=float(np.max(np.linalg.norm(ph[:,iw]-c0,axis=1)))
    vals=dict(controls=list(par),radius=b,curvature=k,gaps=gaps,diameter=diam,
              direct_material_margin=best if np.isfinite(best) else None,short_pairs=short,
              weak_to_bottom_length_lower=dist_lower,other_time_chord=target,
              remaining_weak_length=target-dist_lower,tip=c[-1].tolist(),normal_axis=T[-1].tolist())
    vals['score']=min(min(gaps),10-diam,1-k,best)
    return vals,tip
def run(src,part,out,small=False):
    global S,H
    S,H=(1.22,6.42) if small else (1.55,6.08)
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    configs=list(product([112.5,135.,157.5,292.5,315.,337.5],[25.,45.,65.,85.,105.,125.],
                         [S+1.04,S+1.30,S+1.60],[0.,.5,1.0]))
    ratios=[0.,-.5,-1.,.5];coarse={r:upper(src,10,32,9,r) for r in ratios};rows=[]
    for j,par in enumerate(configs):
        if j%6==part:
            for ratio in ratios:
                r,_=test(par,coarse[ratio],23,32);r['lower_yaw_rate']=ratio;rows.append(r)
    pos=[r for r in rows if r['score']>=-.001]
    choice=sorted(pos,key=lambda r:r['remaining_weak_length'])[:3]
    if not choice:choice=[max(rows,key=lambda r:r['score'])]
    fine={r:upper(src,25,64,17,r) for r in set(row['lower_yaw_rate'] for row in choice)};final=[]
    for i,row in enumerate(choice):
        ratio=row['lower_yaw_rate'];rec,jet=test(tuple(row['controls']),fine[ratio],63,96);rec['lower_yaw_rate']=ratio;final.append(rec)
        np.savez_compressed(out/f'true-circular-port-{i}.npz',**jet)
    (out/'true-returning-tube-candidates.json').write_text(json.dumps(dict(all=rows,held=final),separators=(',',':')))
    print('TRUE_RETURN_TUBES',part,len(rows),len(pos),json.dumps(final,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]),bool(int(sys.argv[4])))