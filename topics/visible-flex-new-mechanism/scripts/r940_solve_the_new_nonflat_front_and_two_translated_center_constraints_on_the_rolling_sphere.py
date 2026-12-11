"""Joint fit on the widened true negative-curvature front. Both translated centers enter the position solve."""
import numpy as np
from scipy.spatial import cKDTree
import r940_both_physical_shape_eigenvalues_and_spectral_logarithms_on_the_opposite_disk_of_the_full_roll as parent
from r940_both_physical_shape_eigenvalues_and_spectral_logarithms_on_the_opposite_disk_of_the_full_roll import disk,measure,dot
from pathlib import Path
import json,sys
extra=r"""
function width(u){
  return narrow(u)+.36*(1-step((Math.abs(u)-.22)/.23));
}
function front(cfg,p,base) {
    let s=sin(p.t),c=cos(p.t),k=.9995,w=k*c,ref=trueHead(cfg,p.t,0),H=ref.N.map(x=>-x),
        U=[H[2],0,-H[0]],Y=[0,1,0],O=H.map((x,i)=>ref.X[i]+x/k);
    function profile(r){
        let J=1+.008*r**3,j=.024*r*r,l=.048*r,t=Math.sqrt(J*J-s*s),rho=t/w;
        let u=J*j/(w*t),R=J*l/(w*t)-(s*j)**2/(w*t**3),d=Math.sqrt(1-u*u),D=-u*R/d;
        let a=-d*s/(rho*J),b=d*t/J;
        return {a,b,rho,u,R,d,t,dd:a*(D/d-u/rho-j/J),zz:b*(D/d+u/rho-j/J)};
    }
    return (u,v,da=0,db=0)=>{
        let r=v-2.245;
        if(r<0||Math.abs(u)>.4500001){
            let f=base(u,v);
            return {...f,acc:f.N.map(x=>-x*(da+db*f.q)**2*f.k)};
        }
        let h=r/16,psi=w*u-k*s*2.245,y=s*u+c*2.245;
        for(let j=0;j<=16;j++){
            let weight=h*(j===0||j===16?1:j%2===0?2:4)/3;
            let t=profile(h*j);psi+=weight*t.a;y+=weight*t.b;
        }
        let z=profile(r),E=U.map((x,i)=>sin(psi)*x-cos(psi)*H[i]),D=U.map((x,i)=>cos(psi)*x+sin(psi)*H[i]);
        let A=w*da+z.a*db;
        let X=O.map((x,i)=>x+z.rho*E[i]+y*Y[i]),T=D.map((x,i)=>z.t*x+s*Y[i]);
        let V=E.map((x,i)=>z.u*x+z.rho*z.a*D[i]+z.b*Y[i]);
        let N=E.map((x,i)=>z.d*x-z.u*(-s*D[i]+z.t*Y[i])/(1+.008*r**3));
        let acc=E.map((x,i)=>(z.R*db*db-z.rho*A*A)*x+(2*z.u*db*A+z.rho*z.dd*db*db)*D[i]+z.zz*db*db*Y[i]);
        return {X,T,V,N,acc};
    };
}
"""
source=disk.node
source=source.replace('{capJet,width,step}','{capJet,width:narrow,step}')
source=source.replace('function chartGrid',extra+'\nfunction chartGrid')
source=source.replace('f=capJet(cfg,p.t,p.x)','f=front(cfg,p,capJet(cfg,p.t,p.x))')
source=source.replace('let a=f(u,width(u));','let a=f(u,width(u),du,dv);')
source=source.replace('...a.N.map(x=>-x*(du+dv*a.q)**2*a.k)','...a.acc')
source=source.replace('let a=marker(u,width(u)*v);','let a=f(u,width(u)*v);')
source=source.replace('z=cfg.drift*step','z=.32*step((u-.13)/.09)*step((.67-u)/.22)+cfg.drift*step')
assert '...a.acc' in source and 'f=front' in source and 'for(let y of Y)' in source
disk.node=source
read0=disk.read_data
sheets=[]

def loadrim(cfg,fn,dest):
    P,B,Q=read0(cfg,fn,dest)
    sheets.clear()
    for p,G in zip(P,Q):
        y=p[1:4];z=p[4:]
        A=2*np.outer(z,z)-np.eye(3)
        X=G[:,:3];N=G[:,3:]
        X=np.vstack([X,(X-y)@A+y])
        N=np.vstack([N,N@A])
        R=cfg['R']
        trees={h:cKDTree(X-h*N) for h in (R,-R)}
        center=y-cfg["center"]*z
        size=np.linalg.norm(X-R*N-center,axis=1).max()+R
        sheets.append((A,y,center,trees))
        disk.emit("ROLLING_CENTER",t=float(p[0]),radius=float(size))
    return P,B,Q

def loss(U,cfg,grid,level,Jac=None):
    raw=parent.loss(U,cfg,grid,level,Jac)
    if Jac is None:
        if not np.isfinite(raw):return raw
        power=raw
    else:
        power,M,g=raw
        a,b=cfg["scale"]
        V=Jac/np.array([1.,a,b,a*a,a*b,b*b])[:,None,None]
        D=3*V.shape[2]
    F,N,area,G,H=measure(U,cfg['scale'])
    R=cfg['R']
    count=F.shape[2]
    idx=np.arange(count)
    for j,(O,y,center,trees) in enumerate(sheets):
        X=F[j,0];normal=N[j]
        if Jac is not None:
            col=slice(j*D,(j+1)*D)
            def differential(i,h,d):
                a,b,c=G[j,i].T
                u=dot(F[j,1,i],d);v=dot(F[j,2,i],d)
                s=(c*u-b*v)/area[j,i]**2
                t=(a*v-b*u)/area[j,i]**2
                q=V[1,i]*s[:,None]+V[2,i]*t[:,None]
                return V[0,i,:,None]*d[:,None,:]-h*q[:,:,None]*normal[i,None,:]
            def add(J,r):
                T=J.reshape(len(r),D)
                M[col,col]+=T.T@T
                g[col]-=T.T@r
        for h in (R,-R):
            P=X+h*normal
            if h<0 and j==0:
                L=P-center
                margin=cfg['diameter']/2-R
                excess=(dot(L,L)-margin**2)/(2*margin)
                mask=excess>0
                if mask.any():
                    price=level["diam"]
                    r=excess[mask]*price;power+=r@r
                    if Jac is not None:add(differential(idx[mask],h,L[mask])*price/margin,r)
            Q=X-h*normal
            for k,tree in enumerate((trees[h],cKDTree((Q-y)@O+y),cKDTree(Q))):
                dist,i=tree.query(P)
                mask=dist<2*R-1.e-10
                if not mask.any():continue
                I=idx[mask];J=i[mask]
                L=P[I]-tree.data[J]
                price=level['separation']
                r=price*(R-dot(L,L)/(4*R));power+=r@r
                if Jac is not None:
                    Z=differential(I,h,L)
                    if k:Z-=differential(J,-h,L@O if k==1 else L)
                    add(-price*Z/(2*R),r)
    if Jac is None:return float(power)
    return float(power),M,g

disk.read_data=loadrim
disk.loss=loss
if __name__=="__main__":disk.main()
