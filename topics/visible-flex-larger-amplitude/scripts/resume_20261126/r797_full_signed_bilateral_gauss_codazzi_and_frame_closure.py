#!/usr/bin/env python3
"""Two actual disjoint R787 circular ports, both signed complete meridians, full Gauss-Codazzi and SE(3) endpoint residuals."""
from math import pi
import numpy as np
from scipy import sparse
from scipy.optimize import least_squares
from scipy.interpolate import RectBivariateSpline,RegularGridInterpolator
from scipy.spatial.transform import Rotation
import r797_two_concave_ports_complete_cap_developments as b
from r742_tilted_disk_two_jets import J,cap_s7
g=b.g;rib=b.rib;R=b.R
LO=np.pi/28
HI=np.pi/2-LO
VMAX=g.B+g.T
PORT_LEVELS=((18,4,8,18),(30,7,12,24),(48,10,16,30))

def uniq(*groups):
    x=np.unique(np.concatenate([np.asarray(a).ravel() for a in groups]))
    return x[np.r_[True,np.diff(x)>2e-9]]

def grids(idx,o,upper,double=False):
    na,nv,_,_=PORT_LEVELS[idx];mult=2 if double else 1;D=-2*b.center(o)[2]
    rays=np.array([.135,.138,.139,.1395,.14,.1405,.141,.1415,.14215,.1425,.14285,.1435,.144,.1445,.145,.1455,.146,.147,.15])
    beta=[np.linspace(LO,HI,mult*na+1)]
    for q in (-b.Q,b.Q):
        for u in (g.E+g.OLD_L,g.T):
            rad=R+float(g.meridians(J(np.asarray(u)),0.,o)[1].v)
            beta.append(np.arcsin((D*np.sin(rays)-q)/rad)-rays if upper else rays-np.arcsin(q/rad))
    beta=uniq(*beta);beta=beta[(beta>=LO)&(beta<=HI)]
    clocks=uniq(g.RANGES,np.linspace(0,g.E,mult*nv+1),g.E+np.linspace(0,g.OLD_L,2*mult*nv+1),
               g.E+g.OLD_L+np.linspace(0,g.L-g.OLD_L,mult*nv+1),
               g.E+g.OLD_L-np.array([.0000005,.000002,.000008,.000032,.000128,.0004,.0015,.006,.024,.06]))
    v=uniq(np.linspace(-g.B,g.B,3*nv*mult+1),-g.B-clocks,g.B+clocks)
    return beta,v

def initial_coeff(v,o):
    d=np.abs(v)-g.B;u=np.clip(d,0,g.T);ag,ap,_,_=g.angles(u,0.)
    active=d>0.;si=np.where(active,np.sin(ag),0.);co=np.where(active,np.cos(ag),1.)
    co=np.where(d>=g.E+g.OLD_L,0.,co)
    off=g.meridians(J(u),0.,o)[1].v
    h=R+np.where(active,off,0.);hp=np.sign(v)*si
    ap=np.where((d>0)&(d<g.E+g.OLD_L),ap,0.)
    return h,hp/h,-ap*co/h,co/h,-ap

def root_coords(beta,upper,o):
    k=b.label(b.BETA,o)-R*(beta-b.BETA)
    return rib.domain(o)[0]-k if upper else k

def rim_frame(sphere,beta,upper,side):
    s=root_coords(beta,upper,sphere.o);j=sphere.evaluate("round"+("+" if side==1 else "-"),s,np.full_like(s,g.L))
    er=(1 if upper else -1)*j[:,1]
    er/=np.linalg.norm(er,axis=1)[:,None]
    du=side*j[:,2];du-=er*np.einsum("ij,ij->i",er,du)[:,None]
    du/=np.linalg.norm(du,axis=1)[:,None]
    n=(1 if upper else -1)*np.cross(er,du)
    return j[:,0],np.stack((er,du,n),axis=2)

def masks(beta,v,upper):
    ang=cap_s7(J((beta-LO)/.017))*cap_s7(J((HI-beta)/.017))
    ax=cap_s7(J((g.B+g.E+g.OLD_L-np.abs(v))/.025))
    return ang.v[:,None]*ax.v[None,:]

def baseline(beta,v,upper,ph,maximum,o):
    h,H,K,lr,nr=initial_coeff(v,o);eps=1 if upper else -1
    D=-2*b.center(o)[2];x=h[None,:]*np.sin(beta[:,None])
    z=(D if upper else 0.)-eps*h[None,:]*np.cos(beta[:,None])
    r=np.hypot(x,z);sg=np.where(v<0.,-1.,1.)
    q=b.Q*sg[None,:];ell=np.sqrt(r*r-q*q);ray=np.arctan2(x,z)+np.arcsin(q/r)
    gate=b.spherical_gate(J(ray-np.pi)).v
    a=b.params(ph,maximum);ks=(a[1]/a[0])*gate/ell
    rayproj=beta[:,None]+eps*ray;ct=np.cos(rayproj);st=np.sin(rayproj)
    near=cap_s7(J((np.abs(v)-g.B-g.E-.60*g.OLD_L)/(.38*g.OLD_L))).v[None,:]
    return np.stack(np.broadcast_arrays(lr[None,:]+near*ks*ct**2,near*ks*ct*st*sg,
                         nr[None,:]+near*ks*st**2),axis=-1)

def diffmat(x):
    return sparse.csr_matrix(np.gradient(np.eye(len(x)),x,axis=0,edge_order=2))

def weights(x):
    return np.r_[x[1]-x[0],x[2:]-x[:-2],x[-1]-x[-2]]/2

def frames(pos,A,v,m,n,jac=False):
    """Real native or independently subdivided midpoint SE(3) curve; differentiated at every input node."""
    nb,nv=m.shape;h=np.diff(v);A=A.copy();hand=np.linalg.det(A)
    rot=np.stack(((n[:,:-1]+n[:,1:])*.5,-(m[:,:-1]+m[:,1:])*.5,np.zeros((nb,nv-1))),axis=-1)*h[None,:,None]
    cells=Rotation.from_rotvec(rot.reshape(-1,3)).as_matrix().reshape(nb,nv-1,3,3)
    halves=Rotation.from_rotvec(rot.reshape(-1,3)*.5).as_matrix().reshape(nb,nv-1,3,3)
    nodes=np.empty((nb,nv,3));nodes[:,0]=pos;axes=[]
    for i in range(nv-1):
        if jac:axes.append(A.copy())
        mid=A@halves[:,i];nodes[:,i+1]=nodes[:,i]+mid[:,:,1]*h[i];A=A@cells[:,i]
    if not jac:return nodes,A
    old=np.stack(axes,axis=1)
    directions=np.array([[0.,-1.,0.],[1.,0.,0.]]).T
    J0=rib.left_jac(rot.reshape(-1,3)).reshape(nb,nv-1,3,3)
    J1=rib.left_jac(.5*rot.reshape(-1,3)).reshape(nb,nv-1,3,3)
    fac=hand[:,None,None,None]*h[None,:,None,None]
    om=np.swapaxes((old@J0@directions)*fac,-1,-2)
    oh=np.swapaxes((old@J1@directions)*(.5*fac),-1,-2)
    tail=nodes[:,-1,None,:]-nodes[:,1:];ch=nodes[:,1:]-nodes[:,:-1]
    xyz=np.cross(om,tail[:,:,None,:])+np.cross(oh,ch[:,:,None,:])
    cols=[xyz]+[np.cross(om,A[:,None,None,:,k]) for k in range(3)]
    cell=np.concatenate(cols,axis=3)*.5
    both=np.zeros((nb,nv,2,12));both[:,:-1]+=cell;both[:,1:]+=cell
    return nodes,A,both

class Problem:
    def __init__(self,base,upper,idx,ph,maximum,old=None):
        self.s=base;self.o=base.o;self.upper=upper;self.idx=idx;self.ph=ph;self.maximum=maximum
        self.beta,self.v=grids(idx,self.o,upper);B,V=self.beta,self.v;self.nb,self.nv=len(B),len(V)
        self.h,self.H,self.K,_,_=initial_coeff(V,self.o)
        self.P,self.A=rim_frame(base,B,upper,-1);self.pt,self.at=rim_frame(base,B,upper,1)
        self.base=baseline(B,V,upper,ph,maximum,self.o);self.mask=masks(B,V,upper);self.N=self.nb*self.nv
        self.active=np.flatnonzero(self.mask.ravel()>0)
        self.scatter=sparse.csr_matrix((self.mask.ravel()[self.active],(self.active,np.arange(len(self.active)))),
                                        shape=(self.N,len(self.active)))
        self.db=sparse.kron(diffmat(B),sparse.eye(self.nv),format="csr")
        self.dv=sparse.kron(sparse.eye(self.nb),diffmat(V),format="csr")
        self.W=(np.sqrt(weights(B)[:,None]*weights(V)[None,:])).ravel()
        self.wb=np.sqrt(weights(B));D=sparse.diags(np.tile(1/self.h,self.nb));H=sparse.diags(np.tile(self.H,self.nb))
        zero=sparse.csr_matrix((self.N,self.N))
        self.cod=sparse.bmat([[self.dv+H,-D@self.db,-H],[zero,self.dv+2*H,-D@self.db]],format="csr")
        self.cj=sparse.diags(np.tile(.16*self.W,2))@self.cod@sparse.block_diag([self.scatter]*3,format="csr")
        self.last_x=None
    def decode(self,x):
        p=x.reshape(3,-1);return self.base+np.stack([(self.scatter@y).reshape(self.nb,self.nv) for y in p],axis=-1)
    def pack(self,q):
        return q.reshape(-1,3)[self.active].T.ravel()
    def calc(self,x):
        if self.last_x is not None and np.array_equal(x,self.last_x):return self.last
        q=self.decode(x);l,m,n=q.transpose(2,0,1)
        f,A,J=frames(self.P,self.A,self.v,m,n,True)
        end=np.column_stack((f[:,-1]-self.pt,(A-self.at).transpose(0,2,1).reshape(self.nb,-1)))
        scale=self.wb[:,None]*np.array([.75]*3+[.16]*9)[None,:];end*=scale
        J*=scale[:,None,None,:]
        ids=np.arange(self.N).reshape(self.nb,self.nv);rr=np.arange(self.nb*12).reshape(self.nb,1,12)
        ei=np.broadcast_to(rr,(self.nb,self.nv,12)).ravel();ej=np.broadcast_to(ids[:,:,None],(self.nb,self.nv,12)).ravel()
        ejs=[sparse.csr_matrix((J[:,:,j].ravel(),(ei,ej)),shape=(self.nb*12,self.N))@self.scatter for j in range(2)]
        ej0=sparse.hstack((sparse.csr_matrix((self.nb*12,len(self.active))),*ejs),format="csr")
        gf=l*n-m*m-self.K;wn=.13*self.W
        gj=sparse.hstack([sparse.diags(wn*z.ravel())@self.scatter for z in (n,-2*m,l)],format="csr")
        cod=self.cod@q.transpose(2,0,1).ravel()
        reg=4.e-6;value=np.r_[wn*gf.ravel(),.16*np.tile(self.W,2)*cod,end.ravel(),reg*x]
        self.last=(value,sparse.vstack((gj,self.cj,ej0,reg*sparse.eye(len(x))),format="csr"))
        self.last_x=x.copy();return self.last
    def run(self,start):
        _,_,budget,lsmr=PORT_LEVELS[self.idx]
        if self.ph:
            z=least_squares(lambda x:self.calc(x)[0],start,jac=lambda x:self.calc(x)[1],method="trf",tr_solver="lsmr",
                     tr_options={"maxiter":lsmr,"atol":.0001,"btol":.0001},max_nfev=budget,
                     ftol=1e-10,xtol=1e-10,gtol=1e-10,x_scale=1.)
            return z.x,[int(z.status),int(z.nfev),float(z.cost),float(z.optimality)]
        return np.zeros_like(start),[0,0,float(np.linalg.norm(self.calc(start*0.)[0])**2/2),0.]

def table(old,beta,v):
    if old is None:return np.zeros((len(beta),len(v),3))
    x,y,q=old
    if np.array_equal(x,beta) and np.array_equal(y,v):return q.copy()
    a,c=np.meshgrid(beta,v,indexing="ij")
    return RegularGridInterpolator((x,y),q,bounds_error=False,fill_value=0.)(np.stack((a,c),axis=-1))

def native_words(prob,word):
    q=np.zeros((prob.nb*prob.nv,3))
    q[prob.active]=word.reshape(3,-1).T
    return prob.beta,prob.v,q.reshape(prob.nb,prob.nv,3)

def actual_forms(base,upper,idx,ph,maximum,coeff,double):
    a,v=grids(idx,base.o,upper,double);h,H,K,_,_=initial_coeff(v,base.o)
    c=baseline(a,v,upper,ph,maximum,base.o)+masks(a,v,upper)[:,:,None]*table(coeff,a,v)
    l,m,n=c.transpose(2,0,1)
    db=lambda x:np.gradient(x,a,axis=0,edge_order=2)
    dw=lambda x:np.gradient(x,v,axis=1,edge_order=2)
    gs=l*n-m*m-K;co=dw(l)-db(m)/h-H*(n-l);ct=dw(m)-db(n)/h+2*H*m
    start,orientation=rim_frame(base,a,upper,-1);end,O=rim_frame(base,a,upper,1)
    points,final=frames(start,orientation,v,m,n)
    def maxat(x):
        ij=np.unravel_index(np.argmax(abs(x)),x.shape);return [float(x[ij]),float(a[ij[0]]),float(v[ij[1]])]
    mass=(weights(a)[:,None]*weights(v)[None,:]);mass/=mass.sum()
    gap=np.linalg.norm(points[:,-1]-end,axis=1);rg=np.linalg.norm(final-O,axis=(1,2))
    curv=(abs(l+n)+np.hypot(l-n,2*m))/2;g0=l*n-m*m
    regions={}
    for key,mask in (("center",np.abs(v)<=g.B),("both_pre_rolls",(np.abs(v)>g.B)&(np.abs(v)<=g.B+g.E)),
                     ("both_curved_turns",(np.abs(v)>g.B+g.E)&(np.abs(v)<g.B+g.E+g.OLD_L)),
                     ("both_flat_lips",np.abs(v)>=g.B+g.E+g.OLD_L)):
        regions[key]=[float(np.max(abs(x[:,mask]))) for x in (gs,co,ct,curv)]
    rep={"port":"upper" if upper else "lower","full_beta_domain":[float(a[0]),float(a[-1])],
         "full_signed_material_domain":[float(v[0]),float(v[-1])],"grid":[len(a),len(v)],
         "maximum_signed_gauss_codazzi1_codazzi2_principal":[maxat(z) for z in (gs,co,ct,curv)],
         "weighted_rms_three_equations":[float(np.sqrt(np.sum(z*z*mass))) for z in (gs,co,ct)],
         "wrong_sign_on_strict_K_cells":int(np.sum(g0*K <0.)),
         "true_region_four_absolute_costs":regions,
         "real_other_rim_position_error":[float(np.max(gap)),float(a[np.argmax(gap)])],
         "real_other_rim_frame_error":[float(np.max(rg)),float(a[np.argmax(rg)])],
         "full_arrays_are_runner_only":True}
    return a,v,points,rep

class Immersion:
    """C2 physical field on the whole original material; the native cutoffs preserve exact rim and cap positions."""
    def __init__(self,base,idx,ph,maximum,words,double):
        self.base=base;self.ph=ph;self.o=base.o;self.rot=base.rot;self.offset=base.offset
        self.align_defect=base.align_defect;self.strips=base.strips;self.ports=[];self.reads=[]
        for upper,coef in zip((False,True),words):
            a,v,xyz,report=actual_forms(base,upper,idx,ph,maximum,coef,double)
            polys=[RectBivariateSpline(a,v,xyz[:,:,i],kx=3,ky=3,s=0) for i in range(3)]
            self.ports.append(polys)
            h=initial_coeff(v,self.o)[0]
            et=np.stack([p(a,v,dx=1) for p in polys],axis=-1)/h[None,:,None]
            ev=np.stack([p(a,v,dy=1) for p in polys],axis=-1)
            aa=np.sum(et*et,axis=-1)-1;ab=np.sum(et*ev,axis=-1);bb=np.sum(ev*ev,axis=-1)-1
            op=(abs(aa+bb)+np.hypot(aa-bb,2*ab))*.5
            def at(x):
                ij=np.unravel_index(np.argmax(abs(x)),x.shape)
                return [float(x[ij]),float(a[ij[0]]),float(v[ij[1]])]
            report["actual_raw_interpolated_port_gram_before_end_or_angular_repairs"]=[at(x) for x in (aa,ab,bb,op)]
            self.reads.append(report)
    def evaluate(self,ch,s,v):
        raw=self.base.evaluate(ch,s,v)
        if not self.ph or ch.startswith("cap"):return raw
        s,v=np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float));shape=s.shape;x=s.ravel();w=v.ravel()
        out=raw.reshape(-1,6,3).copy()
        sv=J(x,s=1.);vv=J(w,a=1.);P=rib.domain(self.o)[0]
        if ch=="cylinder":signed=vv
        else:
            sg=1 if ch.endswith("+") else -1
            signed=sg*(g.B+(g.E+vv if ch.startswith("round") else vv))
        # Exclude both genuine planar lips and the immediate C2 shared-rim neighborhoods.
        ax=cap_s7((g.B+g.E+g.OLD_L-signed)/.025)*cap_s7((g.B+g.E+g.OLD_L+signed)/.025)
        for upper,splines in enumerate(self.ports):
            beta=b.material(P-sv if upper else sv,self.o)
            wt=cap_s7((beta-LO)/.017)*cap_s7((HI-beta)/.017)*ax
            if not upper:wt=wt*(1-b.gate(sv,self.o))
            ids=np.flatnonzero(wt.v>0.)
            if not len(ids):continue
            p=beta.v[ids];u=signed.v[ids]
            def pick(j):
                return J(*(np.broadcast_to(q,x.shape)[ids] for q in j.parts()))
            bj=pick(beta);uj=pick(signed);wj=pick(wt)
            # Both coordinates are affine in these true constant-circle material charts.
            for i,spline in enumerate(splines):
                value=spline.ev(p,u);bp=spline.ev(p,u,dx=1);vp=spline.ev(p,u,dy=1)
                bb=spline.ev(p,u,dx=2);bu=spline.ev(p,u,dx=1,dy=1);uu=spline.ev(p,u,dy=2)
                jet=J(value,bp*bj.s,vp*uj.a,bb*bj.s**2,bu*bj.s*uj.a,uu*uj.a**2)
                delta=wj*(jet-J(*out[ids,:,i].T));out[ids,:,i]+=np.stack(np.broadcast_arrays(*delta.parts()),axis=1)
        return out.reshape(shape+(6,3))
