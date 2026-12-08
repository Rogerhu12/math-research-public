"""Whole physical fold of a certified nonplanar torus, with registration by true
fibre arclength and independently tested finite curvature, ball and path margins."""
import json,itertools
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ellipe
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
TAU=2*np.pi
R0=.64

def diff(X,axis):
    f=np.fft.fftfreq(X.shape[axis])*X.shape[axis];s=[1]*X.ndim;s[axis]=len(f)
    return np.fft.ifft((1j*f.reshape(s))*np.fft.fft(X,axis=axis),axis=axis).real

def integrate_speed(speed):
    n=len(speed);f=np.fft.fftfreq(n)*n;f[0]=1
    mean=speed.mean();co=np.fft.fft(speed)/(1j*f);co[0]=0;pr=np.fft.ifft(co).real
    grid=TAU*np.arange(n)/n
    ar=mean*grid+pr-pr[0];return np.r_[ar,mean*TAU]

def circular_eval(X,speed,target):
    ar=integrate_speed(speed)
    if np.min(np.diff(ar))<=0:raise ArithmeticError('unresolved material circumference')
    return CubicSpline(ar,np.concatenate((X,X[:1])),bc_type='periodic',axis=0)(target*ar[-1]/TAU),ar[-1]

def bend(X,k):
    x,y,z=X[...,0],X[...,1],X[...,2];v=k*x
    return np.stack((x*np.sinc(v/np.pi)-z*np.sin(v),y,.5*k*x*x*np.sinc(v/(2*np.pi))**2+z*np.cos(v)),axis=-1)

def material(phase,config,nt,nx):
    endk,rc,ratio,post=config
    k=phase*endk;rr=1-phase*(1-rc)
    ap=TAU*(1-rc)/(4*ellipe(1-ratio**2));bp=ap*ratio
    th=TAU*np.arange(nt)/nt;x=TAU*np.arange(nx)/nx;sf=8*nx
    u=TAU*np.arange(sf)/sf;co=np.cos(u);si=np.sin(u)
    h=np.sqrt((ap*co)**2+(bp*si)**2)
    pp=np.stack((rr*co+phase*ap*ap*co/h,rr*si+phase*bp*bp*si/h),axis=1)
    rate=rr+phase*ap*ap*bp*bp/h**3
    if abs(np.mean(rate)-1)>3e-6:raise ArithmeticError('unresolved true support perimeter')
    cos=np.cos(th);sin=np.sin(th)
    axis=np.column_stack((2.2*cos,2.2*sin,.18*np.cos(2*th)))
    vel=np.column_stack((-2.2*sin,2.2*cos,-.36*np.sin(2*th)))
    vel/=np.linalg.norm(vel,axis=1)[:,None]
    E=np.column_stack((cos,sin,0*cos));H=np.cross(E,vel)
    if not post:
        curve,_=circular_eval(pp,rate,x)
        return bend(axis[:,None]+curve[None,:,0,None]*E[:,None]+curve[None,:,1,None]*H[:,None],k),[1,1]
    center=bend(axis,k);points=[];sc=[]
    for j in range(nt):
        y=bend(axis[j]+pp[:,0,None]*E[j]+pp[:,1,None]*H[j],k);spd=np.linalg.norm(diff(y,0),axis=-1)
        P,L=circular_eval(y,spd,x);scale=TAU/L
        points.append(center[j]+scale*(P-center[j]));sc.append(scale)
    return np.array(points),[min(sc),max(sc)]

def geometry(X,base,full=False):
    nt,nx=X.shape[:2];xt=diff(X,0);xu=diff(X,1);xtt=diff(xt,0);xuu=diff(xu,1);xtu=diff(xt,1)
    norm=np.cross(xt,xu);area=np.linalg.norm(norm,axis=-1);N=norm/area[...,None]
    D=np.stack((xt,xu),axis=-2);G=D@D.swapaxes(-1,-2);ic=np.linalg.inv(np.linalg.cholesky(G))
    dot=lambda A:np.sum(A*N,axis=-1)
    B=np.stack((dot(xtt),dot(xtu),dot(xtu),dot(xuu)),axis=-1).reshape(nt,nx,2,2)
    kv=np.linalg.eigvalsh(ic@B@ic.swapaxes(-1,-2));pe=int(np.argmax(abs(kv)))
    C=base@G@base.swapaxes(-1,-2);eg=np.linalg.eigvalsh(C)
    xx=X.reshape(-1,3);nn=N.reshape(-1,3);out=xx+R0*nn;inn=xx-R0*nn;xtr=cKDTree(xx)
    o=xtr.query(out)[0]-R0;i=xtr.query(inn)[0]-R0;opp=cKDTree(out).query(inn)[0]-2*R0
    wing=np.linalg.norm(X[0,0]-X[nt//2,0]);span=np.linalg.norm(X[nt//4,0]-X[3*nt//4,0])
    diameter=float(pdist(xx[ConvexHull(xx).vertices]).max()) if full else float(max(wing,span))
    return dict(curvature=float(abs(kv).max()),signed=[float(kv.min()),float(kv.max())],focal=1/R0-float(abs(kv).max()),
                balls=[float(o.min()),float(i.min()),float(opp.min())],critical=list(map(int,np.unravel_index(pe,kv.shape))),
                gram=[float(eg.min()),float(eg.max())],wing=float(wing),macro_pair=float(abs(6.4-wing)/2),
                diameter_lower=diameter,image_lower_from_diameter=max(0.,(diameter-6.4)/2),
                area=float(np.mean(area)*TAU**2),volume=float(np.mean(np.sum(X*norm,axis=-1))*TAU**2/3),
                minrank=float(area.min())),D,G,N

def path(X,D):
    nt,nx=X.shape[:2];id=np.arange(nt*nx).reshape(nt,nx);rows=[];cols=[];weights=[]
    for dt,du in ((0,1),(1,0),(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1),(1,3),(1,-3),(3,1),(3,-1)):
        target=np.roll(id,(-dt,-du),(0,1))
        tangent=(TAU*dt/nt)*D[...,0,:]+(TAU*du/nx)*D[...,1,:]
        end=np.roll(tangent,(-dt,-du),(0,1))
        V=X;delta=np.roll(V,(-dt,-du),(0,1))-V
        mid=1.5*delta-.25*(tangent+end)
        weight=(np.linalg.norm(tangent,axis=-1)+4*np.linalg.norm(mid,axis=-1)+np.linalg.norm(end,axis=-1))/6
        rows.extend([id.ravel(),target.ravel()]);cols.extend([target.ravel(),id.ravel()]);weights.extend([weight.ravel(),weight.ravel()])
    A=coo_matrix((np.concatenate(weights),(np.concatenate(rows),np.concatenate(cols))),shape=(nt*nx,nt*nx)).tocsr()
    d,p=dijkstra(A,directed=False,indices=0,return_predecessors=True)
    j=(nt//2)*nx;chain=[int(j)]
    while j:
        j=int(p[j]);chain.append(j)
    return float(d[(nt//2)*nx]),np.array(chain[::-1])

def initial(nt,nx):
    X,_=material(0.,(.60,.66,.13,0),nt,nx)
    D=np.stack((diff(X,0),diff(X,1)),axis=-2);G=D@D.swapaxes(-1,-2)
    return X,np.linalg.inv(np.linalg.cholesky(G))

def main():
    configs=list(itertools.product((.59,.63,.67),(.625,.68),(.12,.24),(0,1)))
    baseX,ref=initial(48,64);coarse=[]
    for cfg in configs:
        phases=[]
        for h in (.25,.5,.75,1.):
            X,scale=material(h,cfg,48,64);g,_,__,___=geometry(X,ref)
            phases.append(dict(h=h,scale=scale,**g))
        t=phases[-1]
        # Margins have length and curvature units; selection is diagnostic only.
        score=min(t['macro_pair']-1.92,min(r['focal'] for r in phases),
                  3*min(min(r['balls']) for r in phases))
        coarse.append(dict(cfg=cfg,phases=phases,score=score))
    select=sorted(coarse,key=lambda r:r['score'],reverse=True)[:3]
    # Also retain the best curvature trial that passes the actual physical macro at the coarse end.
    macro=[r for r in coarse if r['phases'][-1]['macro_pair']>=1.92]
    if macro:
        best=max(macro,key=lambda r:min(x['focal'] for x in r['phases']))
        if best not in select:select.append(best)
    nt,nx=120,144;X0,ref=initial(nt,nx);g0,D0,_,N0=geometry(X0,ref,True);d0,p0=path(X0,D0)
    store={'initial':X0,'initial_path':p0};fine=[]
    for j,r in enumerate(select):
        rows=[]
        for h in np.linspace(.125,1.,8):
            X,scale=material(h,r['cfg'],nt,nx);x,D,G,N=geometry(X,ref,True)
            if h==1.:
                length,route=path(X,D);store[f'end_{j}']=X;store[f'path_{j}']=route;store[f'normal_{j}']=N
                x['actual_sampled_path']=length
            rows.append(dict(h=float(h),scale=scale,**x))
        fine.append(dict(cfg=r['cfg'],phases=rows))
    result=dict(nconfig=len(coarse),coarse_macro=sum(r['phases'][-1]['macro_pair']>=1.92 for r in coarse),
                initial=g0,initial_wing_path=d0,fine=fine)
    with open('registered-nonplanar-torus-physical-fold-and-ruling-distance.json','w') as f:json.dump(dict(summary=result,coarse=coarse),f)
    np.savez_compressed('full-nonplanar-torus-initial-and-selected-large-folds.npz',**store)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
