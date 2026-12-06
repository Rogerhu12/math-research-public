"""A static round lid independent of the upper phase axis; test actual rotated hard pieces at every selected time."""
import sys,json
from pathlib import Path
import numpy as np
import evaluate as old
import lid
from field import Hard,directions
G,T,E,SM=old.G,old.T,old.E,old.SM

def orient(tilt,az):
    b,u=np.radians([tilt,az])
    n=np.array([np.sin(b)*np.cos(u),np.sin(b)*np.sin(u),np.cos(b)])
    f=np.array([-np.sin(u),np.cos(u),0.])
    return np.stack([f,np.cross(n,f),n])
def table(X,N,radial,angular,times):
    j=np.unique(np.r_[np.linspace(0,len(X)-1,radial).astype(int),len(X)-1])
    nu=X.shape[1];base=np.arange(0,nu,max(1,nu//angular))
    out=[];normals=[]
    for ix in np.unique(np.rint(np.linspace(0,nu//4,times)).astype(int)):
        u=ix*2*np.pi/nu;c=np.cos(u);s=np.sin(u)
        R=np.array([[c,-s,0],[s,c,0],[0,0,1]])
        out.append(X[j][:,(base+ix)%nu].reshape(-1,3)@R)
        normals.append(N[j][:,(base+ix)%nu].reshape(-1,3)@R)
    return np.array(out),np.array(normals)
def static(a,count=48):
    theta=np.arange(count)*2*np.pi/count;n=np.stack([np.cos(theta),np.sin(theta)],axis=1)
    ell=a+.004;X=[];N=[]
    for z,sgn,rs in ((0.,1.,[a,ell]),(-2*lid.GSPAN-E,-1.,[0.,a*.5,ell])):
        for r in rs:
            X.append(np.c_[r*n,np.full(len(n),z)]);N.append(np.tile([0.,0.,sgn],(len(n),1)))
    # The top/bottom arc landmarks avoid the flattened ramps; midpoint arc is exact to 2*ramp in this finite screen.
    for th in np.arange(1,12)*np.pi/12:
        zz=-G+G*np.cos(th);rr=ell+G*np.sin(th)
        X.append(np.c_[rr*n,np.full(len(n),zz)])
        N.append(np.c_[np.sin(th)*n,np.full(len(n),np.cos(th))])
    return np.concatenate(X),np.concatenate(N)
def support_marked(X0,X1,L,a,B,pole,sampling):
    # Work in original upper coordinates so its z direction is common across the endpoint pair.
    test=sampling
    rel=np.array([0.,0.,1.])-test
    rv=rel@B[2];rs=np.linalg.norm(rel,axis=1)
    center=-(pole@B)
    mid=rel@center-G*rv
    rad=(a+.004)*np.linalg.norm(rel@B[:2].T,axis=1)+G*rs
    upper=X1[:,2,None]*L-L*X0@test.T
    ranges=np.maximum(np.max(upper,axis=0),mid+rad)-np.minimum(np.min(upper,axis=0),mid-rad)
    return .5*float(ranges.min())
def initial_D(A,N,pole,L,a):
    Y=L*A+pole-N
    xy=np.linalg.norm(Y[:,:2],axis=1)+a+.004+SM+G-1+T
    dz=np.maximum(abs(Y[:,2]+1),abs(Y[:,2]+2*(G+T)+E-1))
    cross=2+np.max(np.hypot(xy,dz))
    center=Y.mean(axis=0)
    upper=2+2*np.max(np.linalg.norm(Y-center,axis=1))
    return max(cross,2*(a+.004+G+2*T)+E),upper

def coarse(scan_X,scan_N,initial,final,Bnd,tilt,az,cut):
    B=orient(tilt,az);ZZ=scan_X@B.T;NN=scan_N@B.T
    W=ZZ.reshape(-1,3);M=NN.reshape(-1,3)
    # The disk itself has a pole-axis enclosing sphere independent of the lid pose.
    sdirs=directions()
    rows=[]
    for ax in (2.01,2.17,2.36,2.58):
        lid.C=0.
        for L in np.linspace(Bnd+.003,2.62,6):
            F=[L*W+j*M for j in (-1,0,1)]
            Y=L*scan_X[0]-scan_N[0]
            own=2+2*np.max(np.hypot(np.linalg.norm(Y[:,:2],axis=1),Y[:,2]-.5*(Y[:,2].min()+Y[:,2].max())))
            for g in np.linspace(-2.0,2.0,11):
                for H in np.linspace(2.25,5.25,17):
                    pole=np.array([0.,g,H]);D,_=initial_D(ZZ[0],NN[0],pole,L,ax);D=max(D,own)
                    if D>10.16:continue
                    amp=support_marked(initial,final,L,ax,B,pole,sdirs)
                    if amp<2.84:continue
                    rho=[np.hypot(V[:,0],V[:,1]+g) for V in F]
                    gaps=[float(lid.lid_outline(rho[i+1],F[i+1][:,2]+H,ax,ax+.004,j).min())-m for i,j,m in old.pairs]
                    score=min(min(gaps),10-D,amp-3,1-Bnd/L)
                    rows.append(dict(tilt=tilt,az=az,g=g,H=H,L=L,a=ax,score=score,marked=amp,D=D,gaps=gaps,curvature=1-Bnd/L))
    rows.sort(key=lambda r:-r['score'])
    # Distinct placements with either endpoint geometry best, or the widest viable opening.
    kept=rows[:3]
    for ax in (2.01,2.17,2.36,2.58):
        one=[r for r in rows if r['a']==ax]
        if one and one[0] not in kept:kept.append(one[0])
    return kept
def price(world,normals,params,Q,M):
    P=world;F=P[0];N=normals[0];a=params['a']
    # Universal radius from individual real anchored pairs; choose 0.5% less in the finite diagnostic.
    pd=F[:,None]-Q;nd=N[:,None]-M
    pp=np.sum(pd*pd,axis=2);pn=np.sum(pd*nd,axis=2);nn=np.sum(nd*nd,axis=2)
    r0=float(np.max(pp/(np.sqrt(pn**2+(64.-nn)*pp)+pn)))
    d=r0-.005
    mx=np.zeros_like(pp);mn=np.full_like(pp,np.inf)
    for state in P:
        sq=np.sum((state[:,None]-Q)**2,axis=2)
        mx=np.maximum(mx,sq);mn=np.minimum(mn,sq)
    near=mn<4*d*d
    direct=-1.
    if near.any():
        U=2*d*np.arcsin(np.sqrt(mn[near])/(2*d))
        direct=float(np.max((mx[near]-U**2)/(mx[near]+U**2)))
    if a<2*d:return dict(radius=r0,d=d,direct=direct,forced=1.,reason='empty')
    best=None
    trials=0
    for it in np.unique(np.linspace(0,len(P)-1,min(5,len(P))).astype(int)):
        state=P[it]
        # An actual upper inward ball point must lie beyond the cylinder-capped lid.
        above=float(np.max((state-d*normals[it])[:,2]))
        for z in d*np.array([.45,.65,.85,1.,1.15,1.35,1.55]):
            if z>=above:continue
            t=z-d;lo=d-a+np.sqrt(4*d*d-t*t);hi=a-np.sqrt(d*d-t*t)
            if lo<=0 or hi<lo:continue
            for th in np.arange(0,2*np.pi,np.pi/8):
                gp=np.r_[np.cos(th),np.sin(th),0.];pp0=[]
                # For each true radius at least one pair must violate; evaluate this objective across the possible interval.
                for rho in np.linspace(lo,hi,9):
                    Y=rho*gp+np.array([0.,0.,z])
                    b=np.linalg.norm(state-Y,axis=1);c=np.linalg.norm(Q-Y,axis=1)
                    ok=np.flatnonzero(b<2*d);q=np.flatnonzero(c<2*d)
                    if not len(ok) or not len(q):pp0.append(-1.);continue
                    U=2*d*(np.arcsin(b[ok,None]/(2*d))+np.arcsin(c[q][None,:]/(2*d)))
                    mm=mx[np.ix_(ok,q)];pp0.append(float(np.max((mm-U**2)/(mm+U**2))))
                trial=dict(time_index=int(it),theta=th,z=z,lo=lo,hi=hi,price=min(pp0),radius_prices=pp0)
                trials+=1
                if best is None or trial['price']>best['price']:best=trial
    return dict(radius=r0,d=d,direct=direct,forced=best['price'] if best else -1.,active=best,count=trials)
def run(src,k,group,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with np.load(src) as f:
        j=int(f['selected_circles'][k+2]);X=f['six'][:j+1,0].copy();N=f['frame'][:j+1,...,2].copy()
        X[...,2]*=-1;N[...,:2]*=-1;K=float(f['curvature_bound'][:j+1].max())
    scan,snorm=table(X,N,6,20,5)
    held,hnorm=table(X,N,12,40,13)
    nu=X.shape[1];u=np.arange(4)*nu//4
    initial=X[-1,u]
    final=X[-1,(u+nu//4)%nu]@np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
    grid=[(t,a) for t in (25,40,55,70,82,90) for a in (0,45,90)]
    results=[]
    for idx,(tilt,az) in enumerate(grid):
        if idx%3!=group:continue
        options=coarse(scan,snorm,initial,final,K,tilt,az,k)
        for opt in options:
            B=orient(tilt,az);pole=np.array([0.,opt['g'],opt['H']])
            p=opt['L']*(held@B.T)+pole;n=hnorm@B.T
            gaps=[]
            for i,j,m in old.pairs:
                V=p+i*n;rr=np.hypot(V[...,0],V[...,1]);zz=V[...,2]
                gaps.append(float(lid.lid_outline(rr,zz,opt['a'],opt['a']+.004,j).min())-m)
            opt['held_gap']=min(gaps)
            if min(opt['score'],opt['held_gap'])>-.09:
                Q,M=static(opt['a'],32)
                r=price(p,n,opt,Q,M)
                opt['hard_motion']=r
            results.append(opt)
        (out/'actual-tilted-static-lid-and-disk-phases.json').write_text(json.dumps(results,separators=(',',':')))
        print('TILTED_STATION',k,group,tilt,az,len(options),flush=True)
    (out/'actual-tilted-static-lid-and-disk-phases.json').write_text(json.dumps(results,separators=(',',':')))
    rows=sorted([r for r in results if 'hard_motion' in r],key=lambda r:-min(r['score'],r['held_gap'],-max(r['hard_motion']['direct'],r['hard_motion']['forced'])))
    print('WHOLE_TILTED_LID_REAL_DISK',k,group,len(results),
          json.dumps([(r['tilt'],r['az'],r['L'],r['g'],r['H'],r['a'],r['score'],r['held_gap'],r['marked'],r['D'],r['hard_motion']['forced'],r['hard_motion']['direct']) for r in rows[:5]],
                     separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
