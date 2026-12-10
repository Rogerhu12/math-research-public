"""Pair all crossings of each literal material quadrant, retaining the full five fields."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
def charge(X,E,V,N,J,j,k,m,T):
    omega=J*(k[:,None]*V-m[:,None]*E)+j*N
    t=J*E-np.cross(omega,X)
    n=len(X)//4
    a=np.array([X[0,0],X[n,1]]);z=X[[0,n],2];h=X[:,2].min()
    f=t[:n+1,2].copy();f[0]=f[-1]=0.
    g=np.column_stack([-omega[:n+1,2],omega[:n+1,:2],t[:n+1,1],-t[:n+1,0]])
    d=np.diff(f);u=np.diff(g,axis=0);v=np.unique(f)
    vals=[];jumps=[];at=[]
    for lo,hi in zip(v[:-1],v[1:]):
        if hi-lo<1e-13:continue
        idx=np.flatnonzero((f[:-1]<.5*(lo+hi))!=(f[1:]<.5*(lo+hi)))
        for y in (lo,hi):
            r=(y-f[idx])/d[idx]
            q=-np.sign(d[idx])@(g[idx]+r[:,None]*u[idx])
            vals.append(q);at.append(y);jumps.append(len(idx))
    D=np.array(vals);p=D[:,0];O=D[:,1:3];G=D[:,3:5]
    axis=G-h*O;tip=G-T*O
    gap=np.sum((G-z*O)/a,axis=1)-p
    U=np.column_stack([p,axis,tip,gap])
    keys=['P','left_x','left_y','top_x','top_y','intercepts']
    worst={}
    for i,label in enumerate(keys):
        j=int(U[:,i].argmin())
        worst[label]=[float(U[j,i]),float(at[j]),jumps[j],D[j].tolist()]
    upper=[]
    for i in range(2):
        take=O[:,i]>1.e-5
        if not np.any(take):upper.append(None);continue
        y=np.where(take,G[:,i]/np.maximum(1e-6,O[:,i]),np.inf)
        j=int(y.argmin());upper.append([float(y[j]),float(at[j]),float(O[j,i])])
    return dict(levels=len(at),worst=worst,upper=upper,top=T)
def on_mouth(z,stride,ceiling):
    X,E,V,N=np.split(z['spatial'][::stride],4,axis=1)
    C=float(z['J']);q=float(z['Jp']);w,m=z['field'][::stride].T
    o=w[:,None]*V-(m/C)[:,None]*E+q*N
    t=C*E-np.cross(o,X);h=X[:,2].max()
    t[:,0]+=h*o[:,1];t[:,1]-=h*o[:,0]
    def area(a,b):return .5*(a@np.roll(b,-1)-b@np.roll(a,-1))
    I=np.array([area(o[:,i],t[:,i]) for i in range(3)])
    S=.5*I.sum();A=-area(t[:,0],t[:,1])
    top=h+A/S
    mark=X[0,0],X[len(X)//4,1];rho=1/np.hypot(*[1/u for u in mark])
    # If the area alone exceeds the ceiling the data are recorded separately.
    c=min(.295,(ceiling-h)/(2+np.sqrt(ceiling/.295)),2*rho/(1+np.sqrt(2*ceiling/.295-1)),
          (ceiling-h)/(1+np.ptp(X[:,2])*S/A))
    rec=charge(X,E,V,N,C,q,w/C,m/C**2,top)
    rec.update(n=len(X),c=float(c),margin=float((ceiling-h)*S-A-c*I[2]))
    return rec
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    out=[]
    for desc in [cfg]+cfg['more']:
        p=Path(desc['input']);assert hashlib.sha256(p.read_bytes()).hexdigest()==desc['sha']
        z=np.load(p,allow_pickle=False)
        for stride in cfg['strides']:
            entry=dict(file=p.name,**on_mouth(z,stride,cfg['ceiling']))
            out.append(entry)
            print('ALL_LEVELS',json.dumps(entry),flush=True)
    (dest/'critical-values.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
