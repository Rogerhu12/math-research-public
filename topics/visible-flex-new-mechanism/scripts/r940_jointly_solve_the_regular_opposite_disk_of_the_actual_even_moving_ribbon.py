"""Solve one physical disk in the half-turn construction, with signed times."""
import hashlib, json, math, subprocess, sys
from pathlib import Path
import numpy as np
import scipy.linalg as sl
from scipy.spatial.distance import cdist
from scipy.interpolate import CubicSpline

node=r"""
"use strict";
const fs=require('fs'),opt=JSON.parse(fs.readFileSync(process.argv[1],'utf8'));
const {capJet,width,step}=require('./'+opt.deps[0]);
const {markcfg,trueHead}=require('./'+opt.deps[1]);
const {reflect}=require('./'+opt.deps[2]);
const {cfg,arr}=JSON.parse(fs.readFileSync(opt.sources[0].input,'utf8'));
let full=reflect(arr,cfg);
const {sin,cos}=Math;
function chartGrid(cfg,n){
    let h=cfg.period/2,half=n/2;
    function blend(x){return x+cfg.arc*(width(0)-width(x))}
    let U=blend(h),B=[];
    for(let j=0;j<=half;++j){
        let lo=0,hi=h;
        for(let k=0;k<45;k++){
            let m=(lo+hi)/2;
            if(blend(m)>j*U/half)hi=m;else lo=m;
        }
        let u=j===0?0:j===half?h:(lo+hi)/2;
        let z=cfg.drift*step((u-.7)/2.4)*step((6.6-u)/2.2),d=cfg.speed;
        B.push([u,d*sin(z),d*cos(z)]);
    }
    return B.concat(B.slice(1,-1).reverse().map(([u,x,y])=>[-u,-x,y]));
}
let grid=chartGrid({...cfg,...opt},opt.boundary);
let data=[],core=[],phases=[];
for(let id of opt.labels){
    let p=full[id],f=capJet(cfg,p.t,p.x),Y=[],B=[];
    let z=trueHead(cfg,p.t,0);
    let marker=markcfg(cfg,p.t,p.x);
    for(let i=0;i<opt.boundary;i++){
        let [u,du,dv]=grid[i];
        let a=f(u,width(u));
        Y.push(...a.X,...a.T.map((x,k)=>x*du+a.V[k]*dv),...a.N.map(x=>-x*(du+dv*a.q)**2*a.k));
    }
    for(let i=0;i<opt.cloud;i++){
        let u=(i/opt.cloud-.5)*cfg.period;
        for(let v of [.02,.5,1]){
            let a=marker(u,width(u)*v);B.push(...a.X,...a.N);
        }
    }
    data.push(...Y);core.push(...B);phases.push([p.t,...z.X,...z.N]);
}
fs.writeFileSync(process.argv[2],Buffer.from(new Float64Array(data.concat(core)).buffer));
console.log(JSON.stringify(phases));
"""

def read_data(cfg,filename,dest):
    binary=dest.parent/('rim-data-'+dest.name+'.bin')
    r=subprocess.run(['node','-e',node,str(filename),str(binary)],capture_output=True,text=True)
    if r.returncode: raise RuntimeError(r.stderr[-1800:])
    frame=np.array(json.loads(r.stdout))
    b=np.fromfile(binary,dtype='<f8')
    binary.unlink()
    N=len(cfg['labels'])
    m=N*cfg['boundary']*9
    return frame,b[:m].reshape(N,-1,3,3),b[m:].reshape(N,-1,6)

def emit(tag,**kw):
    print(tag,json.dumps(kw,default=lambda x:x.tolist(),allow_nan=False,separators=(',',':')),flush=True)

def monomial(m,p,rho):
    b=1-rho**2
    a=rho**m*b**p
    g=m/rho-2*p*rho/b
    dg=-m/rho**2-2*p*(1+rho**2)/b**2
    return np.array([a,-g*a,(g*g+dg)*a])

def pull(j,B,rho):
    v,d,h=B
    return np.stack([v,1j*j*v/rho,d,-j*j*v/(rho*rho)-d/rho,1j*j*(d/rho+v/rho**2),h])

def harmonic_data(bound,rad,na,shift):
    freq=np.fft.rfft(bound,axis=1)/bound.shape[1]
    if bound.shape[1]%2==0: freq[:,-1]*=.5
    m=np.arange(freq.shape[1])[None,:]
    rho=1-rad[:,None]
    temp=np.zeros((len(bound),6,len(rad),na,3))
    for i in range(0,len(rad),8):
        z=rho[i:i+8]
        a,b,c=[monomial(m,p,z) for p in (0,1,2)]
        comp=[pull(m,a+b*m/2+c*m*(m+2)/8,z),pull(m,b/2+c*(2*m+1)/8,z),pull(m,c/8,z)]
        T=np.stack(comp,axis=-1)*np.exp(2j*np.pi*m[...,None]*shift/na)
        V=np.einsum('prmk,tmkc->tprmc',T,freq,optimize=True)
        L=np.zeros((len(bound),6,len(z),na,3),complex)
        V[:,:,:,0]*=.5
        for k in range(0,V.shape[3],na):
            h=V[:,:,:,k:k+na,:]
            L[:,:,:,:h.shape[3]]+=h
        temp[:,:,i:i+len(z)]=2*na*np.fft.ifft(L,axis=3).real
    return temp.reshape(len(bound),6,-1,3)

def free_functions(rad,na,shift,degree,depth):
    rho=1-rad
    angle=2*np.pi*(np.arange(na)+shift)/na
    col=[]
    for m in range(degree+1):
        u=np.exp(1j*m*angle)
        for k in range(depth):
            phi=pull(m,monomial(m,k+3,rho),rho)
            z=(phi[:,:,None]*u).reshape(6,-1)
            col.append(z.real)
            if m: col.append(z.imag)
    return np.stack(col,axis=-1)

def normals(F):
    v=-np.cross(F[:,1],F[:,2])
    h=np.maximum(np.linalg.norm(v,axis=-1),1.e-13)
    return v/h[...,None], h

def dot(x,y): return np.sum(x*y,axis=-1)

def measure(U,L):
    scale=np.array([1.,L[0],L[1],L[0]**2,L[0]*L[1],L[1]**2])
    F=U/scale[None,:,None,None]
    A,B=F[:,1],F[:,2]
    N,area=normals(F)
    G=np.stack([dot(A,A),dot(A,B),dot(B,B)],axis=2)
    H=np.stack([dot(N,F[:,k]) for k in (3,4,5)],axis=2)
    return F,N,area,G,H

def generalized(H,G):
    a,b,c=np.moveaxis(G,-1,0)
    u,v,w=np.moveaxis(H,-1,0)
    delta=np.maximum(a*c-b*b,1.e-25)
    t=(u*c-2*v*b+w*a)/(2*delta)
    q=np.sqrt(np.maximum(0,t*t-(u*w-v*v)/delta))
    return np.maximum(np.abs(t+q),np.abs(t-q))

def peak(v,grid):
    idx=np.unravel_index(int(np.argmax(v)),v.shape)
    return [float(v[idx]),int(idx[0]),float(grid[0][idx[1]]),float(grid[1][idx[1]])]

def check(U,cfg,grid,target=None):
    F,N,area,G,H=measure(U,cfg['scale'])
    g=np.mean(G,axis=0,keepdims=True) if target is None else target
    return dict(sites=list(G.shape[:2]),spec=peak(generalized(G-g,g),grid),
                focus=peak(cfg['R']*generalized(H,G),grid),
                min_area=float(area.min()),rms=float(np.sqrt(np.mean((G-g)**2))),
                radius=float(np.max(np.linalg.norm(U[:,0],axis=-1))))

def cloud(U,cfg,frames,core,nr,na):
    N,_=normals(U)
    rows=[]
    J=np.arange(0,nr*na,cfg["skip"])
    for i,z in enumerate(frames):
        X=np.vstack([U[i,0,J],core[i,:,:3]])
        M=np.vstack([N[i,J],core[i,:,3:]])
        A=2*np.outer(z[4:],z[4:])-np.eye(3)
        Y=(X-z[1:4])@A+z[1:4]
        Z=M@A
        dist=0.
        result=[]
        for Y0,Z0,selfpart in [(X,M,True),(Y,Z,False)]:
            D=cdist(X,Y0,metric='sqeuclidean')
            dist=max(dist,float(np.sqrt(D.max())))
            if selfpart: np.fill_diagonal(D,np.inf)
            m=np.unravel_index(np.argmin(D),D.shape)
            Num=np.abs(M@Y0.T-dot(X,M)[:,None])
            rec=2*Num/np.maximum(D,1.e-26)
            p=np.unravel_index(np.argmax(rec),rec.shape)
            result.append([float(np.sqrt(D[m])),float(rec[p]*cfg['R']),*map(int,p)])
        rows.append([float(z[0]),dist,result])
    return rows

def gridxy(rad,n,shift):
    return np.repeat(rad,n),np.tile((np.arange(n)+shift)*2*np.pi/n,len(rad))

def build(bound,cfg,rad,n,shift):
    U=harmonic_data(bound,rad,n,shift)
    V=free_functions(rad,n,shift,cfg['degree'],cfg['depth'])
    return U,V,gridxy(rad,n,shift)

def position(base,V,y):
    return base+np.einsum('pnk,tkc->tpnc',V,y,optimize=True)
def loss(U,cfg,grid,level,Jac=None):
    L=cfg['scale']
    F,N,area,G,H=measure(U,L)
    X,A,B=F[:,0],F[:,1],F[:,2]
    a,b,c=np.moveaxis(G,-1,0)
    D=np.maximum(area**2,1.e-12)
    Y=G-G.mean(axis=0,keepdims=True)
    Y=Y*np.array([1.,np.sqrt(2.),1.])[None,None,:]
    t,n=a.shape
    mask=np.minimum(0.,area-level['area'])
    power=float(np.sum(Y**2)+level['aw']**2*np.sum(mask**2))
    if Jac is not None:
        s1,s2=L
        weights=np.array([1.,s1,s2,s1*s1,s1*s2,s2*s2])
        V=Jac/weights[:,None,None]
        k=V.shape[-1]
        diag=np.zeros((3*k*t,3*k*t))
        rhs=np.zeros(3*k*t)
        JJ=[]
        def integrate(j,Q,e):
            q=Q.reshape(len(Q),3*k)
            w=slice(3*k*j,3*k*(j+1))
            diag[w,w]+=q.T@q
            rhs[w]-=q.T@e
        for j in range(t):
            DU=V[1,:,:,None]
            DV=V[2,:,:,None]
            P=A[j,:,None,:]
            Q=B[j,:,None,:]
            d1=2*DU*P
            d2=2*DV*Q
            d3=DU*Q+DV*P
            W=np.stack([d1,np.sqrt(2)*d3,d2],axis=1).reshape(n*3,3*k)
            JJ.append(W)
            m=mask[j]<0
            if m.any():
                q=(c[j,m,None,None]*d1[m]-2*b[j,m,None,None]*d3[m]+a[j,m,None,None]*d2[m])/(2*area[j,m,None,None])
                integrate(j,level['aw']*q,level['aw']*mask[j,m])
        for i,J in enumerate(JJ):
            h=slice(i*3*k,(i+1)*3*k)
            rhs[h]-=J.T@Y[i].ravel()
            for j in range(i+1):
                g=slice(j*3*k,(j+1)*3*k)
                M=(float(i==j)-1/t)*(J.T@JJ[j])
                diag[h,g]+=M
                if i!=j:diag[g,h]+=M.T
    angles=np.arange(cfg["directions"])*np.pi/cfg["directions"]
    cw=level["curvature"]/np.sqrt(len(angles))
    R=cfg['R']
    for v in angles:
        x,z=np.cos(v),np.sin(v)
        coeff=np.array([x*x,2*x*z,z*z])
        tangent=x*A+z*B
        d=H@coeff
        res=R*np.abs(d)-level['budget']*dot(tangent,tangent)
        power+=cw*cw*np.sum(np.maximum(0,res)**2)
        if Jac is None or cw==0:continue
        v2=V[3]*x*x+V[4]*2*x*z+V[5]*z*z
        v1=V[1]*x+V[2]*z
        for j in range(t):
            m=res[j]>0
            if not m.any():continue
            Z=F[j,3,m]*x*x+F[j,4,m]*2*x*z+F[j,5,m]*z*z
            da=dot(Z,A[j,m])
            db=dot(Z,B[j,m])
            s=(c[j,m]*da-b[j,m]*db)/D[j,m]
            h=(a[j,m]*db-b[j,m]*da)/D[j,m]
            Y0=v2[m]-V[1,m]*s[:,None]-V[2,m]*h[:,None]
            Q=(R*np.sign(d[j,m])[:,None,None]*N[j,m,None,:]*Y0[:,:,None]-
               2*level['budget']*v1[m,:,None]*tangent[j,m,None,:])
            integrate(j,cw*Q,cw*res[j,m])
    if Jac is None:return float(power)
    return float(power),diag,rhs

def optimize(cfg,bound,y,level,stage):
    rad=np.array(level['rad'])
    B,J,grid=build(bound,cfg,rad,level['angles'],level['offset'])
    C=np.vstack([J[0]*.01,J[1]/cfg['scale'][0],J[2]/cfg['scale'][1],
              J[3]*.005,J[4]*.005,J[5]*.005])
    R=sl.cholesky(C.T@C+1.e-11*np.eye(C.shape[1]))
    P=sl.solve_triangular(R,np.eye(R.shape[0]))
    V=J@P
    mu=level["mu"]
    for it in range(level['iterations']):
        U=position(B,J,y)
        energy,M,rhs=loss(U,cfg,grid,level,V)
        if it==0:
            direction=np.random.default_rng(5).normal(size=y.shape)
            direction/=np.linalg.norm(direction)
            h=3.e-7
            aa=position(B,J,y+h*(P@direction))
            bb=position(B,J,y-h*(P@direction))
            pred=-2*rhs@direction.ravel()
            diff=(loss(aa,cfg,grid,level)-loss(bb,cfg,grid,level))/(2*h)
            emit("DISK_CHECK",linear=pred,finite=diff,delta=abs(diff-pred))
        ok=False
        for tr in range(9):
            D=mu*np.maximum(np.diag(M),.1)
            H=M.copy()
            H[np.diag_indices_from(H)]+=D
            try:
                step=sl.solve(H,rhs,assume_a="pos",check_finite=False)
            except (np.linalg.LinAlgError,ValueError):
                mu*=10
                continue
            delta=P@step.reshape(y.shape)
            for frac in [1.,.5,.25,.125]:
                new=y+frac*delta
                T=position(B,J,new)
                q=loss(T,cfg,grid,level)
                if q<energy:
                    pred=frac*(2-frac)*(step@rhs)+frac*frac*(step@(D*step))
                    eff=(energy-q)/max(1.e-18,pred)
                    mu=max(1.e-10,mu*(.4 if eff>.7 else 1 if eff>.2 else 4))
                    y=new
                    ok=True
                    break
            if ok:break
            mu*=8
        emit("WHOLE_STEP",stage=stage,i=it,energy=energy,mu=mu,accept=ok,check=check(U,cfg,grid))
        if not ok:break
    return y

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def holdout(cfg,fn,dest,y,nref,ax,n):
    old=np.array(cfg['labels'])
    mid=(old[:-1]+old[1:])//2
    c={**cfg,'labels':mid.tolist()}
    p=dest.parent/("between-"+dest.name+".json")
    p.write_text(json.dumps(c))
    frames,bound,core=read_data(c,p,dest)
    p.unlink()
    yy=CubicSpline(old,y,axis=0)(mid)
    B,V,grid=build(bound,c,ax,n,c["offset"])
    U=position(B,V,yy)
    emit("DISK_BETWEEN",labels=mid.tolist(),report=check(U,c,grid,nref),cloud=cloud(U,c,frames,core,len(ax),n))

def main():
    fn=Path(sys.argv[1])
    cfg=json.loads(fn.read_text())
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True,parents=True)
    frames,bound,core=read_data(cfg,fn,dest)
    emit("RIM_DATA",frames=frames[:,0],edge=bound.shape)
    ax=np.array(cfg['verify'])
    n=cfg["angles"]
    B,V,grid=build(bound,cfg,ax,n,cfg["offset"])
    y=np.zeros((len(bound),V.shape[-1],3))
    for j in range(len(cfg["levels"])+1):
        if j:y=optimize(cfg,bound,y,cfg["levels"][j-1],j)
        U=position(B,V,y)
        result=check(U,cfg,grid)
        A=cloud(U,cfg,frames,core,len(ax),n)
        out=dest/f"one-disk-{j}.npz"
        np.savez_compressed(out,y=y,frames=frames,labels=cfg['labels'],boundary=bound)
        emit("WHOLE_DISK",j=j,sha=digest(out),report=result,cloud=A)
    target=measure(U,cfg['scale'])[3].mean(axis=0,keepdims=True)
    holdout(cfg,fn,dest,y,target,ax,n)
    small=bound[:,::2]
    B0=harmonic_data(small,ax,n,cfg["offset"])
    emit("LIFT_CHECK",coarse=check(position(B0,V,y),cfg,grid,target),
        change=[float(np.max(np.linalg.norm(B[:,k]-B0[:,k],axis=-1))) for k in range(6)])

if __name__=='__main__':main()
