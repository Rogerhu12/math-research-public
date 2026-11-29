"""Complete connected R936 sphere, offset tests, arclengths and physical periods."""
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r931_four_lens_caps_and_signed_radial_profile as src
from r936_true_cartesian_sphere_atlas import Grid,scalar,merged


def norm(v):return np.linalg.norm(v,axis=-1)


def unit(v):return v/np.maximum(norm(v),1e-15)[...,None]


def six(F):
    ds,du=F[...,1,:],F[...,2,:]
    n=unit(np.cross(ds,du))
    g=F[...,1:3,:]@np.swapaxes(F[...,1:3,:],-1,-2)
    h=np.einsum("...kc,...c->...k",F[...,3:,:],n)
    h=h[...,[0,1,1,2]].reshape((*h.shape[:-1],2,2))
    value,vec=np.linalg.eigh(g)
    w=(vec/np.sqrt(np.maximum(value,1e-18))[...,None,:])@np.swapaxes(vec,-1,-2)
    return g,np.linalg.eigvalsh(w@h@w),n,norm(np.cross(ds,du))


def metrics(F,O):
    g,k,n,area=six(F);g0,_,_,refarea=six(O)
    v=np.linalg.inv(np.linalg.cholesky(g0))
    d=v@g@np.swapaxes(v,-1,-2)-np.eye(2)
    return np.max(abs(np.linalg.eigvalsh(d)),axis=-1),k,n,area/refarea,d


def write(path,row):
    def common(x):
        if isinstance(x,np.ndarray):return x.tolist()
        if isinstance(x,np.generic):return x.item()
        raise TypeError(type(x).__name__)
    Path(path).write_text(json.dumps(row,default=common,separators=(",",":"),allow_nan=False)+"\n")


def meshfile(path,p,faces):
    hdr=(f"ply\nformat binary_little_endian 1.0\nelement vertex {len(p)}\n"
         f"property double x\nproperty double y\nproperty double z\nelement face {len(faces)}\n"
         "property list uchar int vertex_indices\nend_header\n").encode()
    tri=np.empty(len(faces),[("n","u1"),("id","<i4",3)])
    tri["n"]=3;tri["id"]=faces
    with open(path,"wb") as raw:
        with gzip.GzipFile(filename="",fileobj=raw,mode="wb",compresslevel=7,mtime=0) as f:
            f.write(hdr);f.write(np.asarray(p,dtype="<f8").tobytes());f.write(tri.tobytes())
    data=Path(path).read_bytes()
    if len(data)>=5000000:raise ValueError("complete physical mesh exceeds 5MB")
    return dict(file=Path(path).name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),
                vertices=len(p),faces=len(faces))


class Layout:
    def __init__(self,sf,ns,nr,nsoft):
        e0=sf.end;v=2*sf.sideheight
        cuts=sf.cuts
        ev=merged(np.r_[np.linspace(0.,e0,max(6,ns//12)+1),src.END.knots,
                            [e0-k for k in src.END.knots]])
        active=merged(np.r_[np.linspace(0.,src.SE,max(12,ns//4)+1),.019,.02,1.,1.05,
                                3.,4.5,6.20,8.,9.,11.8,11.8+np.asarray(src.TAIL.knots),
                                11.55,12.43,12.65,1.05+np.asarray(src.PULSE.knots),
                                10.02-np.asarray(src.PULSE.knots),src.SE])
        arms=merged(np.r_[-active,active])
        top=np.r_[cuts[7]+ev[:-1],src.SE+arms,cuts[1]+ev[1:]]
        bot=np.r_[cuts[5]+e0-ev[:-1],cuts[4]+src.SE-arms,cuts[3]+e0-ev[1:]]
        self.vert=np.linspace(0.,1.,2*max(4,nr//2)+1)
        le=cuts[6]+v*self.vert;ri=cuts[2]+v*(1-self.vert)
        def key(z):return np.round(np.mod(z,sf.period),11)
        self.s=np.unique(np.r_[key(top),key(bot),key(le),key(ri),0.])
        self.s=self.s[self.s<sf.period-1e-10]
        def idx(x):
            d=abs(key(x)[...,None]-self.s)
            return np.argmin(np.minimum(d,sf.period-d),axis=-1)
        self.top,self.bot,self.left,self.right=map(idx,(top,bot,le,ri))
        self.chosen=[int(idx(np.array(src.SE+6.20))),int(idx(np.array(cuts[4]+src.SE-6.20)))]
        self.waist=[int(idx(np.array(src.SE))),int(idx(np.array(cuts[4]+src.SE)))]
        u=list(np.linspace(0.,4.65,nr+1))
        a=4.65
        for arc in src.RADIAL:
            u.extend(a+np.linspace(0.,arc.length,max(5,round(nr*arc.length))+1))
            for k in arc.knots:u.append(a+k)
            u.extend(a+np.linspace(0.,arc.e,nsoft+1))
            u.extend(a+arc.length-np.linspace(0.,arc.e,nsoft+1))
            a+=arc.length
        self.u=np.unique(np.round(np.r_[u,0.,src.L,src.L-.001,src.L-.47],12))


def sqrtplane(F):
    a=unit(F[...,1,:]);n=unit(np.cross(F[...,1,:],F[...,2,:]));b=np.cross(n,a)
    return np.stack((a,b,n),-1)


def diskref(x,z,sg,p):
    q=scalar(x,1);w=scalar(z,2)
    return np.stack((q,scalar(np.zeros_like(x)+sg*(src.B+p)),w),-1)


def whole(sf,layout,F,O):
    s,u=layout.s,layout.u
    p=[];n=[];p0=[];names=[];faces=[];rings=[];edges={}
    summaries={}
    def put(f,o,sign,name):
        k=sum(map(len,p))
        gram,curv,normal,area,_=metrics(f,o)
        z=summaries.setdefault(name,[0.,0.,1e50])
        z[0]=max(z[0],float(np.max(gram)));z[1]=max(z[1],float(np.max(abs(curv))))
        z[2]=min(z[2],float(np.min(area)))
        p.append(f[...,0,:]);p0.append(o[...,0,:]);n.append(sign*normal)
        names.extend([name]*len(f))
        return np.arange(k,k+len(f))
    for side,sg in enumerate((-1,1)):
        if sg==1:
            for y in np.linspace(-src.B,src.B,max(5,len(layout.vert)//2))[1:]:
                f=sf.center(s,np.full_like(s,y));o=sf.center(s,np.full_like(s,y))
                op=sf.sec(s);o[...,0,0]=op[:,0];o[...,0,2]=op[:,1]
                for q,m in ((1,1),(3,2)):
                    o[...,q,0]=sf.sec(s,m)[:,0];o[...,q,2]=sf.sec(s,m)[:,1]
                rings.append(put(f,o,1.,"middle"))
        order=np.arange(len(u))[::-1] if sg<0 else np.arange(1,len(u))
        for k in order:
            name=("lip" if u[k]>=src.L-.001-1e-10 else "shoulder")+str(sg)
            r=put(F[side,:,k],O[side,:,k],sg,name)
            rings.append(r)
            if k==len(u)-1:edges[sg]=r
    nxt=np.roll(np.arange(len(s)),-1)
    for a,b in zip(rings,rings[1:]):
        faces.extend(np.stack((a,a[nxt],b[nxt]),axis=-1));faces.extend(np.stack((a,b[nxt],b),axis=-1))
    ref=O[1,:,-1,0]
    for sg in (-1,1):
        edge=edges[sg]
        top,bottom=layout.top[1:-1],layout.bot[1:-1]
        v=layout.vert[None,1:-1]
        x=np.broadcast_to(ref[top,None,0],(len(top),v.size))
        z=(1-v)*ref[bottom,None,2]+v*ref[top,None,2]
        xx,zz=x.ravel(),z.ravel()
        ids=put(sf.cap(scalar(xx,1),scalar(zz,2),sg),diskref(xx,zz,sg,sf.g.pL),-sg,"cap"+str(sg))
        ids=ids.reshape(x.shape)
        columns=[edge[layout.left]]+[np.r_[edge[b],q,edge[t]] for b,q,t in zip(bottom,ids,top)]+[edge[layout.right]]
        for a,b in zip(columns,columns[1:]):
            f1=np.stack((a[:-1],b[:-1],b[1:]),axis=-1);f2=np.stack((a[:-1],b[1:],a[1:]),axis=-1)
            faces.extend(f1[:,::-1] if sg>0 else f1);faces.extend(f2[:,::-1] if sg>0 else f2)
    # Exact 13 atlas roles: four active strips plus four rigid end portions,
    # one closed middle, two lips and two whole disk interiors.
    ix=np.searchsorted(sf.cuts,s%sf.period,side="right")-1
    for side,sg in enumerate((-1,1)):
        summaries.pop("shoulder"+str(sg),None)
        for title,mask in (("upper",ix==0),("lower",ix==4),
                           ("right_end",(ix>=1)&(ix<=3)),("left_end",ix>=5)):
            z,k,_,ar,_=metrics(F[side,mask,:-1],O[side,mask,:-1])
            summaries[f"{title}_{sg}"]=[float(np.max(z)),float(np.max(abs(k))),float(np.min(ar))]
    return (np.concatenate(p),np.concatenate(n),np.concatenate(p0),np.array(faces),
            np.array(names),summaries)


def balls(p,n,r):
    tree=cKDTree(p)
    inner=p-r*n;outer=p+r*n
    # All signed point-to-center nearest OTHER labels realize the exact sampled
    # extrema. Also count the number of centers with any violating other mark.
    best=0.;site=[];count=0
    for sign,centers in ((-1,inner),(1,outer)):
        d,j=tree.query(centers,k=2)
        k=np.where(j[:,0]==np.arange(len(p)),1,0);ii=np.arange(len(p))
        d=d[ii,k];j=j[ii,k];i=int(np.argmin(d))
        if r-d[i]>best:best=float(r-d[i]);site=[i,int(j[i]),sign]
        count+=int(np.sum(d<r-1e-9))
    d,j=cKDTree(inner).query(outer,k=2);ii=np.arange(len(p));k=np.where(j[:,0]==ii,1,0)
    d=d[ii,k];j=j[ii,k];i=int(np.argmin(d))
    return dict(r=r,tangent_intrusion=best,tangent_site=site,signed_centers_with_intrusion=count,
                opposite_overlap=max(0.,float(2*r-d[i])),opposite_site=[i,int(j[i])])


def pose_integral(segments):
    U=np.eye(3);shift=np.zeros(3)
    start=segments[0][0][0,0];actual_end=start
    for f,v,xy in segments:
        T=f[:,1];V=f[:,2];Ts=f[:,3]*xy[:,0,None]+f[:,4]*xy[:,1,None]
        Vs=f[:,4]*xy[:,0,None]+f[:,5]*xy[:,1,None]
        pprime=T*xy[:,0,None]+V*xy[:,1,None]
        a=unit(T);n=unit(np.cross(T,V));b=np.cross(n,a)
        az=(Ts-a*np.einsum("ij,ij->i",Ts,a)[:,None])/np.maximum(norm(T),1e-14)[:,None]
        raw=np.cross(Ts,V)+np.cross(T,Vs)
        nz=(raw-n*np.einsum("ij,ij->i",raw,n)[:,None])/np.maximum(norm(np.cross(T,V)),1e-14)[:,None]
        bz=np.cross(nz,a)+np.cross(n,az)
        frame=np.stack((a,b,n),-1);der=np.stack((az,bz,nz),-1)
        w=frame.transpose(0,2,1)@der
        # components of the angular velocity in the actual chart frame
        w=np.stack((w[:,2,1]-w[:,1,2],w[:,0,2]-w[:,2,0],w[:,1,0]-w[:,0,1]),-1)/2
        vel=np.einsum("nji,nj->ni",frame,pprime)
        for i,h in enumerate(np.diff(v)):
            dv=.5*h*(w[i]+w[i+1])
            G=U@frame[i]
            shift+=G@Rotation.from_rotvec(.5*dv).apply(.5*h*(vel[i]+vel[i+1]))
            U=G@Rotation.from_rotvec(dv).as_matrix()@frame[i+1].T
        actual_end=f[-1,0]
    return dict(rotation=float(norm(U-np.eye(3)).dot(norm(U-np.eye(3)))**.5),
                translation=float(norm(shift)),actual_position_closure=float(norm(actual_end-start)))


def periods(sf,layout,F,ref):
    s,u=layout.s,layout.u;up,dn=layout.chosen
    def seg(f,coord,i):
        d=np.zeros((len(coord),2));d[:,i]=1.
        return f,coord,d
    angular=[]
    for i in range(2):
        for k in (0,np.argmin(abs(u-4.8)),len(u)-1):
            f=F[i,:,k]
            angular.append(pose_integral([seg(np.concatenate((f,f[:1])),np.r_[s,sf.period],0)]))
    def capseg(sg,a,b):
        q=ref[1,a,-1,0];p=ref[1,b,-1,0];z=np.linspace(q[2],p[2],len(u))
        x=np.linspace(q[0],p[0],len(u));v=np.linspace(0.,1.,len(u))
        f=sf.cap(scalar(x,1),scalar(z,2),sg)
        return f,v,np.broadcast_to([p[0]-q[0],p[2]-q[2]],(len(z),2))
    def mid(i,a,b):
        y=np.linspace(a,b,7);return seg(sf.center(np.full_like(y,s[i]),y),y,1)
    path=[seg(F[1,up],u,1),capseg(1,up,dn),seg(F[1,dn,::-1],u[::-1],1),
          mid(dn,src.B,-src.B),seg(F[0,dn],u,1),capseg(-1,dn,up),
          seg(F[0,up,::-1],u[::-1],1),mid(up,-src.B,src.B)]
    return dict(angular=angular,transverse=pose_integral(path))
