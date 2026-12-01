"""The actual nonrotational quartic, its exact discrete half-turn and all polar Cartesian columns."""
from fractions import Fraction as Q
from math import atan2,pi,isqrt
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_threefold_ground_field_and_its_forced_sixth_harmonic_on_the_complete_sphere import install
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary,labels
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,basis,combine,add,mul,trim,prange,box,SCALE,squared_lower,true_diameter,ceiling_sqrt
from r935_certify_the_two_conjugate_threefold_endpoints_and_the_diameter_of_the_actual_first_image import Body as Parent


def seed(model,pos,w,modes,fields,axis):
    zero=[Chebyshev([0.]) for _ in range(5)];ch=install(model,pos,w,modes,zero);n=pos
    u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*(n*u).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
    x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
    one=np.zeros_like(z);one[:,0]=1;Z=[one+0j]
    for _ in range(max(fields)+1):Z.append(jd(Z[-1],x+1j*y))
    def at(f):return unary(z,f(z[:,0]),f.deriv()(z[:,0]),f.deriv(2)(z[:,0]))
    horiz=np.zeros_like(z)+0j;vert=np.zeros_like(z)
    for k,fs in fields.items():
        if k==0:
            horiz+=jd(at(fs[0]),Z[1]);vert+=at(fs[1])
        else:
            horiz+=jd(at(fs[0]),Z[k+1])+jd(at(fs[1]),Z[k-1].conj());vert+=jd(at(fs[2]),Z[k].real)
    ax=np.asarray(axis,dtype=float);ch.X=ch.X*ax;ch.V=ch.V/ax
    ch.P[:,:,-3:]=np.stack((horiz.real,horiz.imag,vert),axis=-1)/ax
    T=ch.X[:,1:3];ch.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    return ch


def charts(model,grid,modes,fields,axis):
    n,w=labels(*grid);J=np.diag([-1.,-1.,1.])
    return seed(model,n,w,modes,fields,axis),seed(model,n@J,w,modes,fields,axis),J


def derivatives(C):
    q=np.zeros(C.dim);q[-9:]=np.eye(3).ravel();T=C.L@C.X[:,1:3];A=C.L@C.V[:,1:3];W=C.L@(C.six(q)-C.X)[:,1:3]
    lin=T@A.swapaxes(1,2);lin=lin+lin.swapaxes(1,2);s=T@W.swapaxes(1,2);B=s+s.swapaxes(1,2)+A@A.swapaxes(1,2)
    def report(x):
        v,U=np.linalg.eigh(x);i,j=np.unravel_index(np.argmax(abs(v)),v.shape)
        return dict(peak=float(abs(v[i,j])),label=C.labels[i],matrix=x[i],spectrum=v[i],polar_matrices=x[-2:])
    return dict(first=report(lin),second=report(B))


def midpoint(model,axis,old_tau):
    x,y,z=map(F,axis);b=F(model['b']);h=max(x,y);v=z;U=h*h*(1-b);V=v*v+h*h*(1-2*b)
    s=max(Q(0),min(Q(1),V/(2*U)));d2=4*(h*h*b+V*s-U*s*s)
    tau=old_tau*min(x,y,z)**2/max(x,y,z);d=ceiling_sqrt(d2)
    return dict(diameter_squared=str(d2),diameter_upper=str(d),stationary_height_squared=str(s),affine_whole_reach_lower=str(tau),
                middle_relative_lower=str(tau/d),middle_one_tenth=bool(tau>=d/10))


class Body(Parent):
    def __init__(self,model,modes,poly,fields,axis):
        self.ax=list(map(F,axis));x,y,z=self.ax;self.b=F(model['b']);self.m=m=model['m']
        q=[sum(F(t[i]) for t in poly) for i in range(len(poly[0]))];self.h=q[0]
        L=basis(max(len(model['A']),max(j for j,k,s in modes)+1),'L')
        self.A=combine(list(map(F,model['A'])),L);self.Ap=[i*self.A[i] for i in range(1,len(self.A))] or [0]
        self.rad={}
        def term(axis,k,t,p):self.rad[axis,k,t]=trim(add(self.rad.get((axis,k,t),[0]),p))
        for i,(j,k,t) in enumerate(modes):
            for d in range(3):term(d,k,t,mul(L[j],q[1+3*i+d]))
        T=basis(max(len(f.coef) for fs in fields.values() for f in fs),'C')
        for k,fs in fields.items():
            ps=[combine([F(v) for v in f.coef],T) for f in fs]
            for j in range(3):
                a,b,c=q[-9+j]/x,q[-6+j]/y,q[-3+j]/z
                if k==0:
                    term(j,1,0,mul(ps[0],a));term(j,1,1,mul(ps[0],b));term(j,0,0,mul(ps[1],c))
                else:
                    term(j,k+1,0,mul(ps[0],a));term(j,k+1,1,mul(ps[0],b));term(j,k-1,0,mul(ps[1],a))
                    term(j,k-1,1,mul(ps[1],-b));term(j,k,0,mul(ps[2],c))
        SA=add(self.A,[0,0]+mul(self.A,-1))
        for d,t,sg in ((0,0,1),(1,1,-1)):
            term(d,m-1,t,mul(SA,sg*self.h*Q(m+1,2*m)/self.ax[d]))
            term(d,m+1,t,mul(self.A,self.h*Q(m-1,2*m)/self.ax[d]))
        term(2,0,0,[0,z]);self.maxk=max((k for d,k,t in self.rad),default=m+1)
    def radial(self,l,r):
        z=I(l,r);S=1-z.sq();R=(self.b+(1-self.b)*z.sq()).sqrt();ir=I(1/R.b,1/R.a);s=S.sqrt();powers=[I(1)]
        for k in range(self.maxk):powers.append(powers[-1]*s)
        m=self.m;A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        C=(m*(m+1)*z*R*A-S*(R*ap+(m*m-1)*(1-self.b)*z*ir*A))*Q(1,m*m)
        v={k:prange(p,l,r) for k,p in self.rad.items()}
        v[0,1,0]=v.get((0,1,0),I(0))+self.ax[0]*R;v[1,1,1]=v.get((1,1,1),I(0))+self.ax[1]*R
        v[2,m,0]=v.get((2,m,0),I(0))+(self.h/self.ax[2])*C
        return [(j,k,t,box((a*powers[k]).a,(a*powers[k]).b)) for (j,k,t),a in v.items()]


def endpoint(body,C,reg,cfg):
    D,ids=true_diameter(body,*cfg['diameter_cells']);out=[]
    for component in reg['components']:
        w=list(map(F,component['weights']));w=[q/sum(w) for q in w];x=[];y=[];er=Q(0);tags=[]
        for i in component['indices']:
            v=C.labels[i];z=max(Q(-1),min(Q(1),F(v[2])));p=Q(round(atan2(v[1],v[0])*2**30/(2*pi)),2**30)
            xx=body.point(z,p);yy=body.point(z,p-Q(1,2));tags.append([str(z),str(p)])
            for a,t in ((x,xx),(y,yy)):a.append([(i.a+i.b)/2 for i in t])
            er=max(er,sum(ceiling_sqrt(sum(((i.b-i.a)/2)**2 for i in t)) for t in (xx,yy)))
        q=squared_lower(x,y,w,component['parity']);lower=max(Q(0),Q(isqrt(q.numerator*SCALE**2//q.denominator),SCALE)-er)
        out.append(dict(parity=component['parity'],lower=str(lower),error=str(er),weights=list(map(str,w)),tags=tags))
    return dict(diameter_upper=str(D),active_diameter_cells=ids,two_handed_material=out,lower_ratio=str(min(Q(i['lower']) for i in out)/D))
