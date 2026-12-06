"""Increase the static anisotropic width and locate a physical circle through which paths must pass."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution
R=1.;G=1.002;T=.0003;E=.001;SM=.0001
settings=[(2,2.5151701053012676,4.615744093951264,2.0060486146134133),
          (3,2.5198036025709607,4.6029509614521595,2.006083777284908)]
pairs=((-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2))
nr=lambda x:np.linalg.norm(x,axis=-1)
def realdisk(data,k):
    cut,l,H,a=settings[k];idx=data['selected_circles'][cut]
    X=data['six'][:idx+1,0].copy()*l;X[...,2]=H-X[...,2]
    N=data['frame'][:idx+1,...,2].copy();N[...,:2]*=-1
    return X,N,l,H,a
def anis(X,N,a,H,c):
    ell=a+.004;Y=X-N
    xy=np.maximum(nr(Y[...,:2]),nr(Y[...,:2]-[0,c]))+ell+SM+G-R+T
    z=np.maximum(abs(Y[...,2]+1),abs(Y[...,2]+2*(G+T)+E-1))
    d0=float(np.hypot(xy,z).max()+2)
    jj=np.unravel_index(np.argmax(np.hypot(xy,z)),z.shape)
    x=X[-1,0];n=N[-1,0];rho=abs((x-n)[0]);z=(x-n)[2]
    d1=float(np.hypot(rho+ell+c,z+2*G+E-1)+2)
    lower=np.hypot(2*(ell+SM+G-R+T)+c,2*T+E)+2
    return dict(c=c,initial_upper=d0,terminal_lower=d1,lower_self=lower,active=list(map(int,jj)),possible_unmarked=(d1-d0)/2)
def basis(az,el):
    a,b=np.deg2rad([az,el]);e=np.array([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)])
    f=np.array([-np.sin(a),np.cos(a),0.])
    return e,f,np.cross(e,f)
def supports(v,ell,c):
    z=v[...,2]
    return (ell+SM)*nr(v[...,:2])+np.maximum(0,c*v[...,1])+np.maximum(-G*z,-(G+T+E)*z)+(G+2*T)*nr(v)+T*abs(z)
def phase_data(X,nrings=12,step=6):
    nu=X.shape[1];ii=np.unique(np.rint(np.linspace(0,len(X)-1,nrings)).astype(int));u=np.arange(0,nu,step)
    x=X[ii][:,u].reshape(-1,3);phase=[]
    for j in range(0,nu//4+1,2):
        t=2*np.pi*j/nu;cs,ss=np.cos(t),np.sin(t)
        y=X[ii][:,(u+j)%nu].reshape(-1,3).copy();a,b=y[:,0].copy(),y[:,1].copy()
        y[:,0]=a*cs+b*ss;y[:,1]=-a*ss+b*cs
        phase.append(y)
    return x,np.array(phase)
def plane(upper,allY,e,ell,c):
    pe=upper@e;bound=max(pe.max(),supports(e,ell,c))
    lo=bound;hi=9.
    for j in range(19):
        z=(lo+hi)/2
        Q=upper+2*(z-pe)[:,None]*e
        v=Q-allY
        # Bump the price to account for a held-time displacement; separate fine refinement follows.
        val=np.min(np.sum(v*(Q+allY),axis=2)-2*supports(v,ell,c))
        if val>.04:hi=z
        else:lo=z
    return float(hi)
def prepare(X,N,e,f,g):
    rest=[]
    for t in (-1,0,1):
        V=X+t*N
        rest.append((V@e,V@f,V@g))
    return rest
def circle(w,e,f,g,pr,ell,c,angles):
    h,y,z,s,beta=w;ca,sa=np.cos(beta),np.sin(beta)
    ce=h*e+y*f+z*g
    U=angles[:,0,None]*f+angles[:,1,None]*g
    hh=[ce+(s+i*ca)*U+i*sa*e for i in (-1,0,1)]
    gap=np.inf;diam=0.
    for i,j,k in pairs:
        x,p,q=pr[j+1];v=np.hypot(x-h-i*sa,np.hypot(p-y,q-z)-abs(s+i*ca))
        gap=min(gap,float(v.min())-k)
        P=hh[i+1];xx,yy,zz=P.T
        dd=np.hypot(xx,np.maximum(0,np.maximum(-yy,yy-c)))-ell-SM
        dz=np.maximum(0,np.maximum(zz+G,-G-T-E-zz))
        gap=min(gap,float(np.hypot(np.maximum(0,dd),dz).min())-(G+j+2*T)-k)
    x,p,q=pr[0]
    diam=max(2*(abs(s-ca)+1),float(np.hypot(x-h+sa,np.hypot(p-y,q-z)+abs(s-ca)).max())+2)
    xx,yy,zz=hh[0].T
    xy=np.maximum(np.hypot(xx,yy),np.hypot(xx,yy-c))+ell+SM
    dz=np.maximum(abs(zz+G),abs(zz+G+T+E))
    diam=max(diam,float(np.hypot(xy,dz).max()+G-1+2*T+2))
    return gap,diam,ce
def run(src,k,group,out):
    with np.load(src) as data:X,N,l,H,a=realdisk(data,k)
    ell=a+.004
    widths=[anis(X,N,a,H,c) for c in [.035,.10,.16,.22,.30,.42,.56,.70,.90]]
    eligible=[v for v in widths if max(v['initial_upper'],v['lower_self'])<9.962 and v['possible_unmarked']>0]
    c=eligible[-1]['c'] if eligible else .035
    x,ys=phase_data(X)
    pc=X[::max(1,len(X)//13),::8].reshape(-1,3);nc=N[::max(1,len(N)//13),::8].reshape(-1,3)
    pc=np.r_[pc,X[-1,::8]];nc=np.r_[nc,N[-1,::8]]
    pp=X[::5,::2].reshape(-1,3);nn=N[::5,::2].reshape(-1,3);pp=np.r_[pp,X[-1]];nn=np.r_[nn,N[-1]]
    azel=[(az,el) for az in [0,12,24,36,48,60,72,90,180,-36,-60] for el in [0,12,22,32,43]]
    sol=[]
    U=lambda n:np.c_[np.cos(np.arange(n)*2*np.pi/n),np.sin(np.arange(n)*2*np.pi/n)]
    loose=U(48);fine=U(384)
    for j,(az,el) in enumerate(azel):
        if j%4!=group:continue
        e,f,g=basis(az,el);req=plane(x,ys,e,ell,c);pr=prepare(pc,nc,e,f,g)
        def objective(w):
            gap,D,_=circle(w,e,f,g,pr,ell,c,loose)
            return -min(gap,9.985-D,w[0]-req,w[3]**2-(1+np.sin(w[4])**2))
        b=differential_evolution(objective,[(1.2,6.7),(-3.,3.),(-.9,6.8),(1.05,1.79),(-1.30,1.30)],
                     seed=k*933+j+85,maxiter=36,popsize=5,tol=.002,polish=False)
        er=prepare(pp,nn,e,f,g)
        gap,D,ce=circle(b.x,e,f,g,er,ell,c,fine)
        sol.append(dict(az=az,el=el,req=req,w=b.x.tolist(),center=ce.tolist(),geometry_gap=gap,
                diameter=D,score=min(gap,10-D,b.x[0]-req,b.x[3]**2-(1+np.sin(b.x[4])**2)),work=-b.fun))
    sol.sort(key=lambda v:-v['score'])
    out.mkdir(exist_ok=True,parents=True)
    (out/'one-sided-positive-rim-windows.json').write_text(json.dumps(dict(cut=k,static_width=c,widths=widths,all_circles=sol),separators=(',',':')))
    print('LID_WIDTH_ORIENTED',k,group,json.dumps(widths,separators=(',',':')),flush=True)
    print('ONE_SIDED_POSITIVE_DISK',k,group,c,json.dumps(sol[:2],separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),Path(sys.argv[4]))
