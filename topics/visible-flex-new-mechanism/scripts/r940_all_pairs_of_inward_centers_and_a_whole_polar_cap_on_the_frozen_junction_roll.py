"""A full C2 disk on the stationary junctions. Differentiate the active diameter of the inward centers."""
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import numpy as np
from scipy.spatial import cKDTree
import r940_both_physical_shape_eigenvalues_and_spectral_logarithms_on_the_opposite_disk_of_the_full_roll as parent
from r940_both_physical_shape_eigenvalues_and_spectral_logarithms_on_the_opposite_disk_of_the_full_roll import disk,measure,dot
from pathlib import Path
import json,sys
disk.node=r""""use strict";
const fs=require('fs'),opt=JSON.parse(fs.readFileSync(process.argv[1],'utf8'));
const file=process.argv[2];process.argv[2]=process.argv[1];
const {trueHead,smoothArc,add,diff,lm,mul,dot,sq}=require('./'+opt.deps[1]);
const {stationary,root0}=require('./'+opt.deps[2]);
process.argv[2]=file;
const {S:full}=JSON.parse(fs.readFileSync(opt.sources[0].input,'utf8'));
const {sin,cos,max,min,abs}=Math;
const cfg={...opt,l:3.88,lam:1,ramp:1.e-5,k:Array.from({length:36},(_,i)=>i<10||i>25?0:i==10||i==25?.18:.9995)};
function clamp(t){return max(0,min(1,t))}
function S5(t){t=clamp(t);return t**3*(10-15*t+6*t*t)}
function width(u){u=abs(u);let o=opt;return o.w+(2.245-.187*S5((u-3.19)/.31)-1.818*S5((u-3.47)/.58)-o.w)*(1-S5((u-3.88)/(o.start-3.88)))}

const step=S5,A=x=>[-x[0],-x[1],x[2]];
function map(cfg,p){
    const t=p.t,c=cos(t),s=sin(t),e=cfg.eps,Q=cfg.Q,D=cfg.period;
    const C=trueHead(cfg,t,0),H=mul(C.N,-1),E=[H[2],0,-H[0]];
    const proj=x=>[dot(x,E),x[1],dot(x,H)];
    function core(u,v){
        let x=c*u-s*v,g=trueHead(cfg,t,x),b=(x+cfg.l)*18/cfg.l,i=Math.round(b),k=0;
        if(0<i&&i<cfg.k.length){
            let d=(b-i)*cfg.l/18;
            k=cfg.k[i-1]+(cfg.k[i]-cfg.k[i-1])*step(.5+.5*d/cfg.ramp);
        }
        let X=proj(diff(g.X,C.X));X[1]=s*u+c*v;
        return {X,T:proj(g.T),V:proj(g.V),N:proj(g.N),k:k*c*c,q:-s/c};
    }
    let delta=diff(core(cfg.start,0).X,root0(cfg,t).X);
    function error(k){
        let a=stationary(cfg,t,Q,k,false,true).cost;
        a[0]+=delta[0];a[1]+=delta[1];return a;
    }
    const x=lm(p.x,error,6,1.e-8).x;
    if(!(sq(error(x))<1.e-21))throw Error("unresolved actual endpoint");
    const {items}=stationary(cfg,t,Q,x,true,true);
    return (u,v)=>{
        if(abs(u)<=cfg.start)return core(u,v);
        if(u<0)u+=D;
        let neg=u+Q.at(-1)*v>D/2;
        if(neg){u=D-u;v=-v}
        for(let h of items){
            let {q,k,L,p}=h,r=u-h.u,d=r+q*v,f;
            if(h.flat){
                if(d>h.g+1.e-11)continue;
                f={...p,X:add(add(p.X,p.T,r),p.V,v)};
            }else{
                if(d>L+1.e-11)continue;
                f={...smoothArc(p,k,q,L,e,max(0,min(L,d)))};
                f.X=add(f.X,add(f.V,f.T,-q),v);
                k*=L/(L-e)*step(min(d,L-d)/e);
            }
            f.X=add(f.X,delta);
            if(neg)f={X:A(f.X),N:A(f.N),T:mul(A(f.T),-1),V:mul(A(f.V),-1)};
            return {...f,k,q};
        }
        throw Error("outside half");
    };
}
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
    let p=full[id],f=map(cfg,p),Y=[],B=[];
    let z=f(0,0);
    let marker=f;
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
    for(let y of Y)data.push(y);core.push(...B);phases.push([p.t,...z.X,...z.N]);
}
fs.writeFileSync(process.argv[2],Buffer.from(new Float64Array(data.concat(core)).buffer));
console.log(JSON.stringify(phases));
"""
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
                W=np.vstack([P,(P-y)@O+y,trees[R].data])
                hull=ConvexHull(W).vertices
                far=[]
                for a in range(0,count,480):
                    dist=cdist(P[a:a+480],W[hull],'sqeuclidean')
                    far.append(hull[np.argmax(dist,axis=1)])
                far=np.concatenate(far)
                L=P-W[far]
                margin=cfg['diameter']-2*R
                excess=(dot(L,L)-margin**2)/(2*margin)
                mask=excess>0
                if mask.any():
                    price=level["diam"]
                    r=excess[mask]*price;power+=r@r
                    if Jac is not None:
                        J=far[mask];D0=L[mask]
                        Z=differential(idx[mask],h,D0)
                        for ell in range(2):
                            sel=(J//count)==ell
                            if sel.any():
                                B=D0[sel]@O if ell else D0[sel]
                                Z[sel]-=differential(J[sel]%count,h,B)
                        add(Z*price/margin,r)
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
