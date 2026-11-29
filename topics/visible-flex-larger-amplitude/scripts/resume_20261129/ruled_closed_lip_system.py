"""All-phase Cartesian Gauss-Newton on two complete angular lips with true normal-ball pairs."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse.linalg import LinearOperator,lsmr
import ruled_closed_lip_field as field


def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.sqrt(dot(a,a))


def rel(g,b):
    a,f,c=np.moveaxis(g-b,-1,0);e,h,k=np.moveaxis(b,-1,0)
    det=e*k-h*h;tr=(a*k+c*e-2*f*h)/np.maximum(det,1e-25)
    return .5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*(a*c-f*f)/np.maximum(det,1e-25))))


def quantities(j):
    x=j[...,1,:];p=j[...,2,:];u=np.cross(x,p);area=np.maximum(norm(u),1e-14);n=u/area[...,None]
    e=dot(x,x);f=dot(x,p);g=dot(p,p);ee=np.sqrt(np.maximum(e,1e-15))
    l=dot(j[...,3,:],n);m=dot(j[...,4,:],n);k=dot(j[...,5,:],n)
    u0=1/ee;v0=-f/(ee*area);v1=ee/area
    a=u0*u0*l;b=u0*(v0*l+v1*m);d=v0*v0*l+2*v0*v1*m+v1*v1*k
    th=.5*np.arctan2(2*b,a-d);rad=.5*np.hypot(a-d,2*b);avg=.5*(a+d)
    plus=abs(avg+rad)>=abs(avg-rad);ca=np.where(plus,np.cos(th),-np.sin(th));sa=np.where(plus,np.sin(th),np.cos(th))
    dx=ca*u0+sa*v0;dp=sa*v1;kap=np.where(plus,avg+rad,avg-rad)
    return np.stack((e,f,g),axis=-1),area,n,kap,dx,dp


class Local:
    def __init__(self,j,b,sp,scale,guide,old_peak,terminal):
        x,p=j[...,1,:],j[...,2,:];x0,p0=b[...,1,:],b[...,2,:]
        g,area,n,k,dx,dp=quantities(j);g0,area0,*_=quantities(b)
        sh=g.shape[:-1];rr=[];J=[];B=[]
        def new():return np.zeros(sh+(6,3))
        for a,c in ((1.,0.),(0.,1.),(1.,1.),(1.,-1.)):
            u=a*x+c*p;v=a*x0+c*p0;w=np.maximum(dot(v,v),1e-12)
            q=dot(u,u)/w;rr.append((q-1)*scale*sp["gram_weight"])
            fac=scale*sp["gram_weight"];M=new();N=new()
            M[...,1,:]=(2*a*fac/w)[...,None]*u;M[...,2,:]=(2*c*fac/w)[...,None]*u
            N[...,1,:]=(-2*a*fac*q/w)[...,None]*v;N[...,2,:]=(-2*c*fac*q/w)[...,None]*v
            J.append(M);B.append(N)
        # Directional derivative at the actual maximal-absolute principal
        # curvature. The generalized eigenvector is I-normalized.
        h=dx[...,None]**2*j[...,3,:]+2*(dx*dp)[...,None]*j[...,4,:]+dp[...,None]**2*j[...,5,:]
        w=(h-n*dot(h,n)[...,None])/area[...,None];du=dx[...,None]*x+dp[...,None]*p
        cut=sp["inverse_radius"];v=np.maximum(abs(k)/cut-1,0.)
        rr.append(scale*sp["curvature_weight"]*v)
        fac=(scale*sp["curvature_weight"]/cut*np.sign(k)*(abs(k)>cut))[...,None]
        M=new();N=new()
        M[...,1,:]=fac*(np.cross(p,w)-2*(k*dx)[...,None]*du)
        M[...,2,:]=fac*(np.cross(w,x)-2*(k*dp)[...,None]*du)
        M[...,3,:]=fac*dx[...,None]**2*n;M[...,4,:]=fac*2*(dx*dp)[...,None]*n;M[...,5,:]=fac*dp[...,None]**2*n
        J.append(M);B.append(N)
        ar=area/np.maximum(area0,1e-12);rr.append(scale*3*np.maximum(.65-ar,0.))
        fac=(-3*scale*(ar<.65)/np.maximum(area0,1e-12))[...,None]
        M=new();N=new();M[...,1,:]=fac*np.cross(p,n);M[...,2,:]=fac*np.cross(n,x)
        n0=np.cross(x0,p0)/area0[...,None]
        N[...,1,:]=-fac*ar[...,None]*np.cross(p0,n0);N[...,2,:]=-fac*ar[...,None]*np.cross(n0,x0)
        J.append(M);B.append(N)
        offset=j[...,0,:]-guide[...,0,:];dis=norm(offset);eps=np.maximum(dis,1e-12)
        rr.append(scale*sp["placement_weight"]*np.maximum(dis-sp["placement_radius"],0.))
        M=new();M[...,0,:]=(scale*sp["placement_weight"]*(dis>sp["placement_radius"])/eps)[...,None]*offset
        J.append(M);B.append(new())
        v=j[...,0,:]-old_peak;dist=norm(v)
        rr.append(scale*sp["witness_weight"]*terminal*np.maximum(sp["witness_distance"]-dist,0.))
        M=new();M[...,0,:]=(-scale*sp["witness_weight"]*terminal*(dist<sp["witness_distance"])/np.maximum(dist,1e-12))[...,None]*v
        J.append(M);B.append(new())
        self.r=np.stack(rr,axis=-1);self.J=np.stack(J,axis=-3);self.B=np.stack(B,axis=-3)
        self.facts=[float(np.max(rel(g,g0))),float(np.max(abs(k))),float(np.min(ar)),float(np.max(dis)),float(np.min(dist))]

    def jvp(self,d,b):
        return np.einsum("...kij,...ij->...k",self.J,d)+np.einsum("...kij,...ij->...k",self.B,b)
    def vjp(self,v):
        return np.einsum("...kij,...k->...ij",self.J,v),np.einsum("...kij,...k->...ij",self.B,v)


class Chords:
    def __init__(self,j,cut,weight):
        j=np.concatenate([x.reshape(-1,6,3) for x in j]);x=j[:,0];self.size=len(x)
        _,area,n,*_=quantities(j)
        tree=cKDTree(x);dst,idx=tree.query(x,k=min(len(x),20))
        delta=x[idx[:,1:]]-x[:,None,:]
        d2=np.maximum(dst[:,1:]**2,1e-19);signed=np.einsum("id,ijd->ij",n,delta)
        inv=2*abs(signed)/d2;inv[d2<1e-14]=0.
        ix=np.argmax(inv,axis=1);row=np.arange(len(ix));val=inv[row,ix];self.maximum=float(np.max(val))
        self.j=idx[row,ix+1];d=delta[row,ix];r2=d2[row,ix];s=signed[row,ix]
        fac=(weight/cut*np.sign(s)*(val>cut))[:,None]
        self.r=weight*np.maximum(val/cut-1,0.)
        self.dp=fac*(2*n/r2[:,None]-4*(s/r2**2)[:,None]*d)
        dn=2*fac*d/r2[:,None];w=(dn-n*dot(n,dn)[:,None])/area[:,None]
        self.dx=np.cross(j[:,2],w);self.dq=np.cross(w,j[:,1])

    def forward(self,d):return dot(self.dp,d[self.j,0]-d[:,0])+dot(self.dx,d[:,1])+dot(self.dq,d[:,2])
    def transpose(self,v):
        o=np.zeros((len(v),6,3));p=self.dp*v[:,None]
        o[:,0]-=p;np.add.at(o[:,0],self.j,p);o[:,1]=self.dx*v[:,None];o[:,2]=self.dq*v[:,None]
        return o


def lip_chord_targets(world,q,phases):
    # Full continuum of broad-peak material labels is an interval because
    # background spherical speed is constant, and the packet arclength is fixed.
    if world.guide.translated:return np.full((2,len(q)),.40)
    data=[world.donor.values(q,t) for t in phases]
    p0=float(world.donor.psi_at_longitude(1.10,0.))
    p1=float(world.donor.psi_at_longitude(2.30,1.))
    hit=(np.mod(q,np.pi)>=p0-2e-14)&(np.mod(q,np.pi)<=p1+2e-14)
    result=[]
    for a in (2.,1.):
        d=np.maximum.reduce([2*abs(world.guide.height+v[6][:,2]+a*np.sin(v[3])) for v in data])
        strict=2*(world.guide.height+a*np.sin(.60)-np.pi*np.hypot(world.donor.h,1e-7))
        result.append(np.maximum(d,strict*hit))
    return np.stack(result)


def length_report(w,angles,nodes,phases):
    q=np.unique(np.r_[2*np.pi*np.arange(angles)/angles,w.donor.psi_at_longitude(1.10,0.),
                     w.donor.psi_at_longitude(2.30,1.)])
    y,weight=np.polynomial.legendre.leggauss(nodes);x=.5*(y+1);weight=weight*.5
    vx,qq=np.meshgrid(x,q,indexing="ij");target=lip_chord_targets(w,q,phases);info=[]
    for i,piece in enumerate((1,3)):
        j=w.chart(piece,vx,qq,0.);length=weight@norm(j[...,1,:])
        debt=target[i]/np.sqrt(1.000001)-length;ix=int(np.argmax(debt))
        info.append(dict(piece=piece,angular_nodes=len(q),radial_gauss_nodes=nodes,
                maximum_required_minus_initial_path=float(debt[ix]),psi=float(q[ix]),
                required_world_chord=float(target[i,ix]),actual_initial_path_quadrature=float(length[ix]),
                minimum_initial_path_to_required_ratio=float(np.min(length/np.maximum(target[i],1e-15)))))
    return info


class Length:
    def __init__(self,j,weights,target,penalty):
        xx=j[...,1,:];size=norm(xx);self.path=weights@size;self.target=target
        debt=target/np.sqrt(1.000001)-self.path;self.debt=float(debt.max())
        self.r=penalty*np.maximum(debt,0.)
        self.v=-(penalty*(debt>0))[None,:,None]*weights[:,None,None]*xx/np.maximum(size,1e-14)[...,None]

    def forward(self,j):return np.sum(self.v*j[...,1,:],axis=(0,2))
    def transpose(self,f):return self.v*f[None,:,None]


class Problem:
    def __init__(self,world,sp,phases,radial,angles):
        self.w=world;self.sp=sp;self.t=np.asarray(phases);self.q=np.unique(np.r_[2*np.pi*(np.arange(angles)+.23)/angles,
             world.donor.psi_at_longitude(1.10,0.),world.donor.psi_at_longitude(2.30,1.)])
        a,w=np.polynomial.legendre.leggauss(radial);self.x=.5*(1+a);self.quad=.5*w
        self.targets=lip_chord_targets(world,self.q,self.t)
        self.old_peak=world.chart(0,np.array([1.]),np.array([world.donor.psi_at_longitude(1.10,0.)]),0.)[0,0]
        self.tiles=[];self.core=[];self.ordinal=[]
        cx=np.linspace(.02,.98,max(3,radial//3))
        for t in self.t:
            pair=[field.Tile(world,j,self.x,self.q,t) for j in (1,3)];self.tiles.append(pair)
            xx,qq=np.meshgrid(cx,self.q,indexing="ij")
            self.core.append([world.chart(j,xx,qq,t) for j in (0,2)])
        n=world.z.shape;ri,ai,ti=np.indices(n[1:4])
        self.penalty=(1+(ri/3)**2+(ai/8)**2+(ti/3)**2)[None,:,:,:,None]+np.zeros(n)

    def prepare(self,z,ref):
        self.ref=ref
        j=[[tile.base+tile.forward(z[i]) for i,tile in enumerate(row)] for row in self.tiles]
        self.locals=[];self.chords=[];parts=[];self.order=[]
        count=len(self.t)*len(self.x)*len(self.q)*2;scale=1/np.sqrt(count)
        for k,row in enumerate(j):
            L=[Local(a,b,self.sp,scale,tile.base,self.old_peak,float(self.t[k]>=1-1e-12)) for a,b,tile in zip(row,j[0],self.tiles[k])];self.locals.append(L)
            c=Chords([*row,*self.core[k]],self.sp["inverse_radius"],scale*self.sp["chord_weight"]);self.chords.append(c)
            for v in (*[l.r for l in L],c.r):parts.append(v.ravel());self.order.append(v.shape)
        self.lengths=[Length(a,self.quad,self.targets[i],self.sp["length_weight"]/np.sqrt(2*len(self.q))) for i,a in enumerate(j[0])]
        parts.extend(l.r.ravel() for l in self.lengths)
        reg=self.sp["spectral_regularizer"]*self.penalty*z
        pred=self.sp["near_predictor"]*(z-ref)
        parts.extend((reg.ravel(),pred.ravel()));self.state=z
        self.r=np.concatenate(parts)
        return self.r

    def raw(self,d):
        d=d.reshape(self.state.shape)
        return [[tile.forward(d[i]) for i,tile in enumerate(pair)] for pair in self.tiles]

    def matvec(self,d):
        q=self.raw(d);out=[]
        for k,row in enumerate(q):
            for i,u in enumerate(row):out.append(self.locals[k][i].jvp(u,q[0][i]).ravel())
            flat=np.concatenate([x.reshape(-1,6,3) for x in row]+[np.zeros_like(x).reshape(-1,6,3) for x in self.core[k]])
            out.append(self.chords[k].forward(flat))
        out.extend(l.forward(q[0][i]) for i,l in enumerate(self.lengths))
        return np.concatenate([*out,(self.sp["spectral_regularizer"]*self.penalty*d.reshape(self.state.shape)).ravel(),
                               self.sp["near_predictor"]*d.ravel()])

    def rmatvec(self,y):
        out=np.zeros_like(self.state);zero=[np.zeros_like(q.base) for q in self.tiles[0]];i=0
        for k,row in enumerate(self.tiles):
            acc=[]
            for l in range(2):
                local=self.locals[k][l];n=local.r.size
                F,B=local.vjp(y[i:i+n].reshape(local.r.shape));i+=n;acc.append(F);zero[l]+=B
            ch=self.chords[k];nc=ch.size;dd=ch.transpose(y[i:i+nc]);i+=nc
            j=0
            for l,force in enumerate(acc):
                n=force.size//18;force+=dd[j:j+n].reshape(force.shape);j+=n
                out[l]+=row[l].transpose(force)
        for l,term in enumerate(self.lengths):
            m=len(term.r);zero[l][...,1,:]+=term.transpose(y[i:i+m]);i+=m
        for l,z in enumerate(zero):out[l]+=self.tiles[0][l].transpose(z)
        n=out.size
        return (out+self.sp["spectral_regularizer"]*self.penalty*y[i:i+n].reshape(out.shape)
                  +self.sp["near_predictor"]*y[i+n:i+2*n].reshape(out.shape)).ravel()

    def facts(self):
        f=np.array([[q.facts for q in row] for row in self.locals])
        return dict(maximum_actual_G0=float(f[:,:,0].max()),maximum_lip_curvature=float(f[:,:,1].max()),
                    minimum_relative_area=float(f[:,:,2].min()),maximum_measured_lip_correction=float(f[:,:,3].max()),
                    maximum_true_chord_minus_initial_lip_quadrature=max(l.debt for l in self.lengths),
                    final_old_core_peak_to_sampled_lips=float(f[-1,:,4].min()),maximum_complete_sample_inverse_chord=max(c.maximum for c in self.chords))

    def optimize(self,z):
        sp=self.sp;ref=z.copy();history=[];damp=sp["damping"]
        for it in range(sp["iterations"]):
            er=self.prepare(z,ref);cost=float(er@er)
            L=LinearOperator((len(er),z.size),matvec=self.matvec,rmatvec=self.rmatvec,dtype=float)
            step=lsmr(L,-er,damp=damp,atol=sp["linear_tolerance"],btol=sp["linear_tolerance"],
                      maxiter=sp["linear_iterations"])[0].reshape(z.shape)
            size=np.linalg.norm(step);alpha=min(1.,sp["step_radius"]/max(size,1e-16));ok=0.
            for k in range(sp["line_search"]):
                q=z+alpha*step;v=self.prepare(q,ref)
                if np.isfinite(v).all() and v@v<cost:z=q;ok=alpha;break
                alpha*=.5
            history.append(dict(iteration=it,objective=cost,accepted=ok,step_norm=size))
            damp=max(2e-5,damp*.7) if ok else min(2.,damp*3.)
        v=self.prepare(z,ref)
        return z,dict(objective=float(v@v),iterations=history,all_columns=z.size,**self.facts())
