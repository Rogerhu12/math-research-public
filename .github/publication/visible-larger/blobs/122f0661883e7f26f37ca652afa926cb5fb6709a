"""One physical field space on the welded complete torus, with bounded-support Cartesian columns."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, hstack, vstack
from r1034_cartesian_torus import (R, RGRIP, DISP, ARC, SOFT, END, PLAT,
        WIDTH, Z0, CHARTS, J, smooth)

TWOPI=2*np.pi
LEVELS=((40,4,10,16,4,5,45),(60,6,18,22,5,7,65),
        (84,8,35,30,7,9,85))


def sorted_period(values):
    a=np.sort(np.mod(values,TWOPI))
    a=a[np.r_[True,np.diff(a)>1.e-10]]
    return a[TWOPI-a>1.e-10]


def angular_nodes(n,marks=True):
    a=list(np.arange(n)*TWOPI/n)
    offsets=[0,.5*ARC,ARC,ARC+SOFT,END-SOFT,END]
    for base in (0.,np.pi):
        for d in (0.,DISP/2,DISP):
            for z in offsets:
                a.extend((base+(d-z)/R,base+(d+z)/R))
    for mid in (np.pi/2,3*np.pi/2):
        a.extend(mid+v for v in (-.1,-.043,-.024,-.012,0,.012,.024,.043,.1))
    beta=DISP*(1/R+1/RGRIP)
    if marks:
        a.extend(((DISP/2-.008)/R,DISP/(2*R),(DISP/2+.008)/R,np.pi/2+beta))
    return sorted_period(a)


class Grid:
    def __init__(self,body,angles,nrad):
        self.angles=angles
        self.parts=[]
        ids=[]
        us=[]
        vs=[]
        for k in range(len(CHARTS)):
            b=nrad*(2 if k in (0,1,2,4,10,12,13) else 1)
            extra=[0.,.05,.5,.95] if k in (3,5,9,11) else [0.,.5]
            v=np.unique(np.round(np.r_[np.arange(b)/b,extra],13))
            u,v=np.meshgrid(angles,v)
            u,v=u.ravel(),v.ravel()
            self.parts.append((k,u,v))
            ids.extend([k]*len(v))
            us.append(u)
            vs.append(v)
        self.ids=np.array(ids)
        self.u=np.concatenate(us)
        self.v=np.concatenate(vs)
        self.field0=self.base(body,0)
        n=len(self.v)
        ring=np.arange(n).reshape(-1,len(angles))
        nxt=np.roll(ring,-1,axis=1)
        next1=np.roll(ring,-1,axis=0)
        next2=np.roll(nxt,-1,axis=0)
        self.faces=np.concatenate([np.stack([ring,nxt,next2],axis=-1).reshape(-1,3),
                    np.stack([ring,next2,next1],axis=-1).reshape(-1,3)]).astype(np.int32)
        pairs=np.vstack((self.faces[:,:2],self.faces[:,1:],self.faces[:,[2,0]]))
        self.edges=np.unique(np.sort(pairs,axis=1),axis=0)
        self.shape=(len(ring),len(angles))

    def base(self,body,t):
        return np.concatenate([body.field(k,u,v,t) for k,u,v in self.parts])

    def addr(self,i):
        return [CHARTS[self.ids[i]],float(self.u[i]),float(self.v[i])]


def dense_bases(t,points,degree=3):
    spl=BSpline(t,np.eye(len(t)-degree-1),degree,extrapolate=False)
    return [spl(points,i) for i in range(3)]


def row_tensor(a,b):
    n=len(a)
    ia,ja=np.nonzero(a)
    aug=csr_matrix(b)
    lengths=np.diff(aug.indptr)[ia]
    i=np.repeat(ia,lengths)
    j1=np.repeat(ja,lengths)
    aa=np.repeat(a[ia,ja],lengths)
    group=np.repeat(np.cumsum(lengths)-lengths,lengths)
    loc=np.repeat(aug.indptr[ia],lengths)+np.arange(len(i))-group
    j=j1*b.shape[1]+aug.indices[loc]
    return csr_matrix((aa*aug.data[loc],(i,j)),shape=(n,a.shape[1]*b.shape[1]))


class Space:
    def __init__(self,body,lev,enriched):
        _,_,_,nb,nr,_,_=LEVELS[lev]
        nb+=4*enriched
        nr+=enriched
        nodes=list(np.arange(nb)*TWOPI/nb)
        for b in (0,np.pi):
            for d in (0,DISP):
                for z in (-END,-ARC,0,ARC,END):
                    nodes.append(b+(d+z)/R)
        self.ak=sorted_period(nodes)
        self.rk=np.r_[[0.]*3,np.linspace(0,1,nr+1),[1.]*3]
        self.nside=len(self.ak)*(len(self.rk)-4)
        centers=[]
        for chart in range(len(CHARTS)):
            for frac in ((.25,.75) if chart in (0,1,2,4,10,12,13) else (.5,)):
                count=(8+2*lev+2*enriched)
                angle=TWOPI*(np.arange(count)+.17*(chart%3))/count
                pts=body.field(chart,angle,frac,0.)[:,0]
                h=(3.4 if chart in (4,5,6,7,8,9,10) else 1.95)/(1+.14*lev)
                centers.extend((p,h) for p in pts)
        self.centers=centers
        self.size=2*self.nside+len(centers)+4
        self.grip=body.curves.evaluate(J(DISP/2),J(1.))
        self.grip=np.array([v.d[0] for v in self.grip])
        self.nose=body.field(7,np.pi/2+DISP*(1/R+1/RGRIP),.5,0.)[0]

    def shoulder(self,body,chart,u,v):
        sign,w,scale=body.side_at(chart,v)
        nside=self.nside
        nil=csr_matrix((len(u),nside))
        if not sign:
            return [hstack((nil,nil)).tocsr() for _ in range(6)]
        left=self.ak
        an=len(left)
        tk=np.r_[left[-3:]-TWOPI,left,TWOPI,left[1:4]+TWOPI]
        ang=dense_bases(tk,np.mod(u,TWOPI))
        for idx,m in enumerate(ang):
            folded=m[:,:an].copy()
            folded[:,:3]+=m[:,an:]
            ang[idx]=folded
        w=np.clip(w,0,1)
        rad=dense_bases(self.rk,w)
        vj=J(w,0.,scale)
        h=64*vj.pow(3)*(1-vj).pow(3)
        h0,h1,h2=h.d[0],h.d[2],h.d[5]
        rv=[rad[0]*h0[:,None],
            rad[1]*(scale*h0[:,None])+rad[0]*h1[:,None],
            rad[2]*(scale**2*h0[:,None])+2*rad[1]*(scale*h1[:,None])+rad[0]*h2[:,None]]
        out=[]
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            block=row_tensor(ang[a],rv[b])
            out.append(hstack((block,nil) if sign>0 else (nil,block)).tocsr())
        return out

    def features(self,body,grid):
        parts=[self.shoulder(body,k,u,v) for k,u,v in grid.parts]
        local=[vstack([p[j] for p in parts],format='csr') for j in range(6)]
        return self.join(global_jets=grid.field0,local=local)

    def join(self,global_jets,local):
        pts=global_jets[:,0]
        col=[[] for _ in range(6)]
        row=[[] for _ in range(6)]
        dat=[[] for _ in range(6)]
        def mask(p):
            grip=sum((p[k]-self.grip[k]).pow(2) for k in (0,1))
            nose=sum((p[k]-self.nose[k]).pow(2) for k in range(3))
            radial=smooth((grip-.010**2)/(.15**2-.010**2))
            axial=smooth((p[2].pow(2)-Z0**2)/((Z0+.30)**2-Z0**2))
            return (1-(1-radial)*(1-axial))*smooth(nose/.24**2)
        for idx,(ctr,r) in enumerate(self.centers):
            use=np.flatnonzero(np.sum((pts-ctr)**2,axis=1)<r*r)
            if not len(use):
                continue
            p=[J(*(global_jets[use,:,j].T)) for j in range(3)]
            h=1-sum((p[k]-ctr[k]).pow(2) for k in range(3))/(r*r)
            phi=h.pow(5)*mask(p)
            for a,value in enumerate(phi.d):
                row[a].extend(use)
                col[a].extend([idx]*len(use))
                dat[a].extend(value)
        shape=(len(pts),len(self.centers))
        p=[J(*global_jets[:,:,k].T) for k in range(3)]
        weight=mask(p)
        affine=[weight]+[weight*q/20 for q in p]
        return [hstack((m,csr_matrix((dat[i],(row[i],col[i])),shape=shape),
                 csr_matrix(np.column_stack([v.d[i] for v in affine]))),format='csr')
                 for i,m in enumerate(local)]


def add_field(base,basis,coeff):
    return base+np.stack([m@coeff for m in basis],axis=1)


def gram(j):
    return np.einsum('nai,nbi->nab',j[:,1:3],j[:,1:3])


def shape(j):
    tang=j[:,1:3]
    g=gram(j)
    det=np.linalg.det(g)
    if np.any(det<=1.e-20):
        raise ArithmeticError('singular actual first fundamental form')
    inv=np.linalg.inv(g)
    n=np.cross(tang[:,0],tang[:,1])/np.sqrt(det)[:,None]
    second=np.einsum('nij,nj->ni',j[:,3:],n)
    ii=np.stack([second[:,0],second[:,1],second[:,1],second[:,2]],axis=1).reshape(-1,2,2)
    eig=np.linalg.eigvals(inv@ii).real
    return g,inv,n,ii,eig


def normframe(g):
    # Columns are a positively oriented orthonormal material frame for g.
    return np.linalg.inv(np.linalg.cholesky(g)).transpose(0,2,1)
