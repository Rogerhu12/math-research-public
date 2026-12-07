"""Build C2 arclength paths with bounded turning and a common length to a full positive cap."""
import json
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog, differential_evolution
from scipy.spatial import cKDTree
cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
bank=Path(sys.argv[3])
d=np.load(next(bank.rglob(cfg['donor_member'])))
W=d['world_six'];nw=d['outward'];r=.944;limit=9.418/2
steps=leggauss(8);cnodes,cweights=leggauss(24)
start=[]
for i,c in ((0,0),(len(W)//4,2)):
    start.append([*W[i,0,[c,1]],np.arctan2(W[i,2,c],W[i,2,1]),-d['longitudinal_curvature'][i]])
start=np.array(start)
def tangent(b):return np.stack([np.sin(b),np.cos(b)],axis=-1)
def normal(b):return np.stack([np.cos(b),-np.sin(b)],axis=-1)
def cap(R,a,H,t,u):
    h=a/R;lat=np.arcsin(np.sin(t)*np.sin(u));p=np.arctan2(np.sin(t)*np.cos(u),np.cos(t))/h
    cc=np.cos(lat);ss=h*np.sin(lat);c=np.sqrt(np.maximum(1e-14,1-ss**2))
    z=R*lat*np.sum(cweights*np.sqrt(np.maximum(1e-14,1-(h*np.sin(lat[...,None]*(cnodes+1)/2))**2)),axis=-1)/2
    return (np.stack([a*cc*np.sin(p),H+a*(cc*np.cos(p)-1),z],axis=-1),
            np.stack([c*np.sin(p),c*np.cos(p),ss],axis=-1),c/(a*cc),a*cc/(R*R*c))
def targets(z):
    R,h,H,dist=z[:4];a=R*h;t=dist/R
    X,N,k1,k2=cap(R,a,H,np.array([t,t]),np.array([0.,np.pi/2]))
    return np.array([[X[0,0],X[0,1],t/h-np.pi/2,-1/a],
                     [X[1,2],X[1,1],np.arcsin(np.clip(h*np.sin(t),-.999999,.999999))-np.pi/2,-k2[1]]])
def primitives(axis,target,maximum,overshoot,res=2):
    """Each visit is a zero-curvature heading with an independent nonnegative straight length."""
    p=start[axis]; b0=p[2]; k0=p[3]; bf=target[2]; kf=target[3]
    # Linear curvature ramps at the C2 joins. Their positions are integrated by Gauss quadrature.
    delta=.009
    first=b0+k0*delta/2;final=bf-kf*delta/2
    top=max(first,maximum);bottom=min(final,final-overshoot)
    heads=np.r_[first,first+.48*(top-first),top,
                top+np.array([.22,.42,.62,.80,1.])*(bottom-top),
                bottom+.53*(final-bottom),final]
    # Duplicate headings produce valid distinct waits. Constant headings have zero turning length.
    count=len(heads);V=np.zeros((count,2));X=p[:2].copy();time=0.
    origins=[];angles=[];weights=[];times=[];slopes=[];secs=[]
    def point(b,k):
        origins.append(X.copy());angles.append(b);weights.append(V.copy());times.append(time);slopes.append(k)
    def move(h,b,k,knew):
        nonlocal X,time
        if h<1e-14:return b
        # linear variation of signed curvature k to knew. All values stay below the input bound.
        acc=(knew-k)/h
        for j in range(res):
            y=(j+(steps[0]+1)/2)*h/res
            X=X+h/res/2*(steps[1]@tangent(b+k*y+acc*y*y/2))
            time+=h/res
            v=(j+1)*h/res
            point(b+k*v+acc*v*v/2,k+acc*v)
        return b+(k+knew)*h/2
    point(b0,k0); b=move(delta,b0,k0,0.)
    for i,g in enumerate(heads):
        if i:
            diff=g-b; rate=np.sign(diff)/.9505
            if abs(diff)>1e-13:
                ramp=min(.006,abs(diff/rate))
                hold=max(0.,abs(diff/rate)-ramp)
                b=move(ramp,b,0.,rate);b=move(hold,b,rate,rate);b=move(ramp,b,rate,0.)
        secs.append(len(origins)-1)
        V[i]=tangent(g);point(g,0.)
    b=move(delta,b,0.,kf);assert abs(b-bf)<1e-8
    return dict(x=np.array(origins),b=np.array(angles),w=np.array(weights),time=np.array(times),
                k=np.array(slopes),ends=np.array(secs),heads=np.array(heads))
def find(z,detail=False,domain_check=True):
    R,h,H,dist,top0,top1,over0,over1=z;a=R*h;ang=dist/R
    if h*np.sin(ang)>=.988 or ang/h>=1.55:return 12.+abs(h*np.sin(ang))
    target=targets(z)
    guards=max(0,max(abs(target[:,3]))-1/.946,1/a-1/.946,a/R**2-1/.946)
    p=[primitives(i,target[i],top,ov,15 if detail else 1) for i,(top,ov) in enumerate([(top0,over0),(top1,over1)])]
    m=len(p[0]['heads']);nv=2*m+6
    # Four independent position equations and one common length. Last six coordinates are residual/diameter slacks.
    eq=np.zeros((5,nv));y=np.empty(5);c=np.zeros(nv);c[-6:-1]=36.;c[-1]=2.
    for i,g in enumerate(p):
        eq[2*i:2*i+2,m*i:m*(i+1)]=g['w'][-1].T
        y[2*i:2*i+2]=target[i,:2]-g['x'][-1]
    eq[4,:m]=1;eq[4,m:2*m]=-1;y[4]=p[1]['time'][-1]-p[0]['time'][-1]
    mat=np.r_[eq,-eq];rhs=np.r_[y,-y]
    for j in range(5):mat[j,2*m+j]=mat[j+5,2*m+j]=-1
    bnds=[(0,3.8)]*(2*m)+[(0,None)]*6
    cuts=[];crhs=[]
    for j in range(4 if detail else 3):
        A=np.r_[mat,cuts] if len(cuts) else mat
        B=np.r_[rhs,crhs] if len(cuts) else rhs
        lp=linprog(c,A_ub=A,b_ub=B,bounds=bnds,method='highs')
        if not lp.success:return 20.
        ww=lp.x[:2*m].reshape(2,m); add=0
        fields=[]
        for i,g in enumerate(p):
            w=g['w'];N=normal(g['b']);X=g['x']+np.einsum('ijk,j->ik',w,ww[i])
            fields.append((X,N))
            for Q,addR in [(X,0.),(X-r*N,r)]:
                norm=np.linalg.norm(Q,axis=1);pen=norm+addR-limit-lp.x[-1]
                viol=np.flatnonzero(pen>2e-5)
                if not len(viol):continue
                jj=viol[np.argsort(pen[viol])[-4:]]
                for t in jj:
                    e=Q[t]/norm[t];base=g['x'][t]-(r*N[t] if addR else 0)
                    row=np.zeros(nv);row[i*m:(i+1)*m]=w[t]@e;row[-1]=-1
                    cuts.append(row);crhs.append(limit-addR-base@e);add+=1
        if not add:break
    capx,capn,ka,kb=cap(R,a,H,np.linspace(0,ang,4)[:,None]*np.ones((1,9)),np.arange(9)[None,:]*np.pi/16)
    mag=lambda x:np.linalg.norm(x,axis=-1).max()
    diameter=max(mag(capx),r+mag(capx-r*capn),max(max(mag(x),r+mag(x-r*n)) for x,n in fields))
    guards=max(guards,np.max(ka)-1/.946,np.max(kb)-1/.946)
    # Half-space in both planes and all actual opposite/ordinary signed balls, including the real shoulder boundary.
    occ=[];nocc=[]
    for i,(X,N) in enumerate(fields):
        if detail:
            extra_x=[];extra_n=[]
            for t,amount,heading in zip(p[i]['ends'],ww[i],p[i]['heads']):
                ff=np.arange(1,int(np.ceil(amount/.004))+1)*.004
                ff=ff[ff<amount]
                extra_x.append(X[t]+ff[:,None]*tangent(heading))
                extra_n.append(np.broadcast_to(normal(heading),(len(ff),2)))
            X=np.concatenate([X,*extra_x]);N=np.concatenate([N,*extra_n])
        for sig in [-1,1]:
            xx=np.zeros((len(X),3));nn=xx.copy();cc=2*i
            xx[:,cc]=sig*X[:,0];xx[:,1]=X[:,1];nn[:,cc]=sig*N[:,0];nn[:,1]=N[:,1]
            occ.append(xx);nocc.append(nn)
    phi=np.arange(384 if detail else 20)*2*np.pi/(384 if detail else 20)
    ca,cn,_,_=cap(R,a,H,np.linspace(0,ang,49 if detail else 4)[:,None]*np.ones((1,len(phi))),phi[None,:])
    occ.extend([ca.reshape(-1,3),W[::1 if detail else 32,0]]);nocc.extend([cn.reshape(-1,3),nw[::1 if detail else 32]])
    xx=np.concatenate(occ);nn=np.concatenate(nocc)
    xx=np.r_[xx,xx*[1,-1,1]];nn=np.r_[nn,nn*[1,-1,1]]
    gap=float(cKDTree(xx-r*nn).query(xx+r*nn)[0].min()-2*r)
    loss=lp.fun+5*max(0.,diameter-limit)+4*max(0.,-gap)+6*max(0.,guards)+.15*max(0.,.32-abs(np.log(h)))+.00001*(p[0]['time'][-1]+ww[0].sum())
    if not detail:return loss
    return dict(z=z,score=loss,source=p,fields=fields,wait=ww,cap=ca,cn=cn,x=xx,n=nn,goal=target,
                gaps=[gap],cap_k=max(np.max(ka),np.max(kb)),maxD=2*diameter,
                residual=eq[:,:2*m]@lp.x[:2*m]-y,length=np.array([p[i]['time'][-1]+ww[i].sum() for i in range(2)]))
print('literal hard Cauchy',start.tolist(),flush=True)
bounds=[(1.7,18.),(.42,3.5),(4.12,4.69),(.55,1.25),(.0005,.42),(.55,1.57),(0.,.38),(0.,.45)]
rng=np.random.default_rng(221907);pop=np.array([rng.uniform(lo,hi,72) for lo,hi in bounds]).T
pop[0]=[6,2,4.39,.65,.005,1.30,.02,.02]
pop[1]=[12,.6,4.39,.65,.015,1.305,.008,.008]
pool=[]
for stage in range(cfg['generations']):
    res=differential_evolution(find,bounds,init=pop,popsize=9,maxiter=1,polish=False,tol=0.,rng=rng,workers=1)
    pop=res.population.copy();pool.append(res.x.copy())
    if stage%4==0:print('generation',stage,res.fun,res.x.tolist(),flush=True)
    if res.fun<.00009:break
for j,z in enumerate([pool[-1],*pop[np.argsort(res.population_energies)[1:5]]]):
    rd=find(z,True)
    if not isinstance(rd,dict):continue
    print('independent actual full cap and signed meridians',j,
          json.dumps({k:np.asarray(rd[k]).tolist() for k in ['z','score','wait','gaps','cap_k','maxD','residual','length']}),flush=True)
    arrays={k:rd[k] for k in ['z','wait','cap','cn','x','n','goal','gaps','cap_k','maxD','residual','length']}
    for i in range(2):
        g=rd['source'][i]
        for k in ['x','b','w','time','k','ends','heads']:arrays[f'axis{i}_{k}']=g[k]
        arrays[f'axis{i}_actual_x'],arrays[f'axis{i}_actual_normal']=rd['fields'][i]
    np.savez_compressed(out/f'complete-curvature-controlled-cap-and-mirror-meridians-{j}.npz',**arrays)
