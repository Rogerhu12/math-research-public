"""Transport the actual marked material through a global radial diffeomorphism; prescribe only two separated labels."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT,Jet,jet,sext,rotation,inverse
from r935_eight_wide_curvature_caps_on_the_rounded_stadium import original,vec_jets,fixed_lower_relief,height_profile,intersect,witness_height


def skew(z):
    x,y,w=z
    return np.array([[0.,-w,y],[w,0.,-x],[-y,x,0.]])


def matrix(beta,opt):
    scale,w1,w2=opt;c,s=np.cos(beta),np.sin(beta)
    v=np.array([1-c,-s,scale*witness_height(beta)]);v/=np.linalg.norm(v)
    k=skew(np.array([-v[1],v[0],0.]));U=np.eye(3)+k+k@k/(1+v[2])
    tw=w1*s+w2*(1-c);cc,ss=np.cos(tw),np.sin(tw)
    spin=np.array([[cc,-ss,0.],[ss,cc,0.],[0.,0.,1.]])
    d=np.array([1.,1.,scale])
    return (U@spin)*d[None,:]/d[:,None]


def radial(X,a,beta,terrain,opt):
    d=X@matrix(beta,opt).T
    z=np.hypot(d[:,0,0],d[:,0,1])<1e-10*np.linalg.norm(d[:,0],axis=1)
    Y=np.empty_like(d);err=0.
    if np.any(~z):Y[~z],err=intersect(d[~z],terrain)
    if np.any(z):
        dx,dy,dz=vec_jets(d[z]);lam=inverse(dz)*(np.sign(dz.v)*HEIGHT)
        Y[z]=sext((lam*dx,lam*dy,lam*dz))
    factor=jet(np.ones(len(a)))+Jet(*((a[:,:,2]-X[:,:,2])/HEIGHT).T)
    # On the supported lower disk |X|/|b(hat X)|=-X_z/H. Else X=a and the ratio is one.
    Y=sext(tuple(factor*t for t in vec_jets(Y)))
    Y[:,0,0]+=1.;Y=rotation(Y,-beta);Y[:,0,0]-=1.
    return Y,err


class TwoLabels:
    def __init__(self,cfg):
        self.cfg=cfg;self.terrain=cfg['terrain'];self.opt=tuple(cfg['sphere_maps'][0])
        self.cache={};self.geom={};self.large={};self.max_root_error=0.
        self.centers=[(l*np.cos(2*np.pi*(i+.23)/k),l*np.sin(2*np.pi*(i+.23)/k),z,r)
                      for l,r,k in cfg['physical_centers'] for z in cfg['physical_heights'] for i in range(k)]
        self.ts=cfg['physical_time'];self.rank=8+len(self.centers)+2*4+3
        self.dim=3*self.rank*len(self.ts);self.scales=np.full(self.dim,cfg['physical_trust']);self.leading=0
        self.row=self.first_distance_row()

    def shapes(self,x,y,z):
        a=x*.5;b=y*.5;c=z*(1/HEIGHT)
        rows=[a,b,a*b,a*c,b*c,a*a,b*b,c*c]
        # Upper and lower plane displacement and tilt fields satisfying only the two specified values.
        for f in ((1+c)*.5,(1-c)*.5):
            rows.extend([f*a,f*b,f*(a*a-b*b),f*a*b])
        for cx,cy,cz,r in self.centers:
            xx=x-cx;yy=y-cy;zz=z-cz
            u=(xx*xx+yy*yy+zz*zz)*(1/r**2);h=np.maximum(1-u.v,0.)
            rows.append(u.chain(h**4,-4*h**3,12*h*h))
        return rows

    def first_distance_row(self):
        # Evaluate the actual two material centres at the original time in their planar chart.
        x=jet(np.array([-1.18,-.82]));y=jet(np.array([-.13,-.13]));z=jet(np.full(2,-HEIGHT))
        h=np.full(2,1e-9)
        if self.terrain=='eight broad hills':h+=height_profile(x,y,(-.84,0.),radius=.18).v
        D=np.array([x.v[1]-x.v[0],0.,h[0]-h[1]])
        # Lower material anchors subtract the same constant on this face. The extra three affine
        # features at beta=0 are (x,y,0); only x differs between the two marked centres.
        vals=[v.v[1]-v.v[0] for v in self.shapes(x,y,z)]+[D[0],0.,0.]
        return (np.asarray(vals)[:,None]*D[None,:]/D[0]**2).ravel()

    def fields(self,u,p):
        key=(u.tobytes(),p.tobytes())
        if key in self.cache:return self.cache[key]
        a=original(u,p,self.terrain);X=fixed_lower_relief(a,u,self.terrain)
        x,y,z=vec_jets(a)
        pair=tuple(jet(t) for t in (np.array([0.,0.]),np.array([0.,0.]),np.array([HEIGHT,-HEIGHT])))
        anchors=self.shapes(*pair);ell=(1+z*(1/HEIGHT))*.5
        rows=[x0-ell*w.v[0]-(1-ell)*w.v[1] for x0,w in zip(self.shapes(x,y,z),anchors)]
        B=np.stack([np.stack(f.six(),axis=1) for f in rows],axis=-1)
        if len(self.cache)>28:self.cache.clear()
        self.cache[key]=a,X,B
        return a,X,B

    def six(self,u,p,beta,q,der=False):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        a,X,B=self.fields(u,p)
        if beta==0.:return (X.copy(),np.zeros((*X.shape,self.dim))) if der else X.copy()
        key=(u.tobytes(),p.tobytes(),float(beta),self.opt)
        cache=self.large if len(u)>120 else self.geom
        if key not in cache:
            Y,err=radial(X,a,beta,self.terrain,self.opt)
            self.max_root_error=max(self.max_root_error,err)
            # Complete ambient affine corrections in both directions transverse to the moving witness chord.
            Hb=witness_height(beta);Q=np.array([0.,0.,-Hb]);d=np.array([2*(np.cos(beta)-1),-2*np.sin(beta),2*Hb]);d/=np.linalg.norm(d)
            V=Y.copy();V[:,0]-=Q
            free=V@(np.eye(3)-np.outer(d,d))
            if len(cache)>180:cache.clear()
            cache[key]=(Y,free)
        Y,free=cache[key]
        bank=np.concatenate((B,free),axis=-1)
        times=np.array([np.sin(-k*beta) if k<0 else (1-np.cos(beta))*np.cos(k*beta) for k in self.ts])
        qv=q.reshape((len(times),self.rank,3))
        rates=np.array([float(-k) if k<0 else 0. for k in self.ts])
        moment=np.ravel(rates[:,None]*self.row[None,:])
        # Remove one scalar of velocity at zero from all odd time harmonics together. Both pinned
        # initial labels have x=0; the x-material column is available over both complete faces.
        factor=np.sin(beta)*a[:,:,0]
        out=Y+bank@np.tensordot(times,qv,axes=1)
        out[:,:,0]-=factor*(moment@q)
        if not der:return out
        J=np.zeros((*out.shape,self.dim))
        for j,t in enumerate(times):
            for k in range(3):J[:,:,k,j*3*self.rank+k:(j+1)*3*self.rank:3]=t*bank
        J[:,:,0,:]-=factor[:,:,None]*moment
        return out,J
