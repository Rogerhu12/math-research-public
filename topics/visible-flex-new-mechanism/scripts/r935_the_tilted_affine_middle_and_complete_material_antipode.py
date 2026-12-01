"""The actual tilted reference, antipodal polar charts and rigorous whole-end bounds."""
from fractions import Fraction as Q
from math import atan2,pi,isqrt
import numpy as np
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import seed,derivatives
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import labels
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,basis,combine,add,mul,trim,prange,box,SCALE,squared_lower,true_diameter,ceiling_sqrt
from r935_certify_the_two_conjugate_threefold_endpoints_and_the_diameter_of_the_actual_first_image import Body as Parent


def matrices(axis):
    a,b,c,d=map(F,axis)
    L=[[a,0,c],[0,b,0],[0,0,d]]
    inv=[[1/a,0,-c/(a*d)],[0,1/b,0],[0,0,1/d]]
    return L,inv


def choose(s,q,u,t):
    if not (s>abs(q) and u>0 and t*t<(s+q)*u):raise ValueError('indefinite static choice')
    P=np.array([[s+q,0,t],[0,s-q,0],[t,0,u]])
    L=np.linalg.cholesky(np.linalg.inv(P)).T
    axis=tuple(float(v) for v in (L[0,0],L[1,1],L[0,2],L[2,2]))
    _,inv=matrices(axis);x=sum(v*v for v in inv[0]);y=inv[1][1]**2
    return axis,tuple(map(float,((x+y)/2,(x-y)/2,inv[2][2]**2,inv[0][2]*inv[2][2])))


def charts(model,grid,modes,fs,axis):
    n,w=labels(*grid);L,inv=[np.array(v,dtype=float) for v in matrices(axis)]
    def make(pos):
        c=seed(model,pos,w,modes,fs,(1.,1.,1.))
        c.X=c.X@L.T;c.V=c.V@inv;c.P[:,:,-3:]=c.P[:,:,-3:]@inv
        T=c.X[:,1:3];c.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        return c
    return make(n),make(-n),-np.eye(3)


def midpoint(axis,base_tau):
    a,b,c,d=map(F,axis);tr=a*a+c*c+d*d;det=a*a*d*d
    upper=(tr+ceiling_sqrt(tr*tr-4*det))/2
    high=ceiling_sqrt(max(b*b,upper));low2=min(b*b,det/upper)
    tau=base_tau*low2/high;D=2*high
    return dict(diameter_upper=str(D),whole_radius_lower=str(tau),middle_relative_lower=str(tau/D),
                lower_squared_stretch=str(low2),upper_stretch=str(high))


class Body(Parent):
    def __init__(self,model,modes,poly,fields,axis):
        self.L,self.inv=matrices(axis);self.b=F(model['b']);self.m=m=model['m']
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
                a,b,c=[sum(self.inv[i][v]*q[-9+3*v+j] for v in range(3)) for i in range(3)]
                if k==0:
                    term(j,1,0,mul(ps[0],a));term(j,1,1,mul(ps[0],b));term(j,0,0,mul(ps[1],c))
                else:
                    term(j,k+1,0,mul(ps[0],a));term(j,k+1,1,mul(ps[0],b));term(j,k-1,0,mul(ps[1],a))
                    term(j,k-1,1,mul(ps[1],-b));term(j,k,0,mul(ps[2],c))
        SA=add(self.A,[0,0]+mul(self.A,-1))
        for j in range(3):
            for i,t,sg in ((0,0,1),(1,1,-1)):
                term(j,m-1,t,mul(SA,self.inv[i][j]*sg*self.h*Q(m+1,2*m)))
                term(j,m+1,t,mul(self.A,self.inv[i][j]*self.h*Q(m-1,2*m)))
            term(j,0,0,[0,self.L[j][2]])
        self.maxk=max((k for d,k,t in self.rad),default=m+1)
    def radial(self,l,r):
        z=I(l,r);S=1-z.sq();R=(self.b+(1-self.b)*z.sq()).sqrt();ir=I(1/R.b,1/R.a);s=S.sqrt();powers=[I(1)]
        for k in range(self.maxk):powers.append(powers[-1]*s)
        m=self.m;A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        C=(m*(m+1)*z*R*A-S*(R*ap+(m*m-1)*(1-self.b)*z*ir*A))*Q(1,m*m)
        v={k:prange(p,l,r) for k,p in self.rad.items()}
        for j in range(3):
            for i,t in ((0,0),(1,1)):
                key=(j,1,t);v[key]=v.get(key,I(0))+self.L[j][i]*R
            key=(j,m,0);v[key]=v.get(key,I(0))+self.h*self.inv[2][j]*C
        return [(j,k,t,box((a*powers[k]).a,(a*powers[k]).b)) for (j,k,t),a in v.items()]


def endpoint(body,C,reg,cfg):
    D,ids=true_diameter(body,*cfg['diameter_cells']);out=[]
    for component in reg['components']:
        w=list(map(F,component['weights']));w=[q/sum(w) for q in w];x=[];y=[];er=Q(0);tags=[]
        for i in component['indices']:
            v=C.labels[i];z=max(Q(-1),min(Q(1),F(v[2])));p=Q(round(atan2(v[1],v[0])*2**30/(2*pi)),2**30)
            xx=body.point(z,p);yy=body.point(-z,p-Q(1,2));tags.append([str(z),str(p)])
            for a,t in ((x,xx),(y,yy)):a.append([(i.a+i.b)/2 for i in t])
            er=max(er,sum(ceiling_sqrt(sum(((i.b-i.a)/2)**2 for i in t)) for t in (xx,yy)))
        q=squared_lower(x,y,w,component['parity']);lower=max(Q(0),Q(isqrt(q.numerator*SCALE**2//q.denominator),SCALE)-er)
        out.append(dict(parity=component['parity'],lower=str(lower),error=str(er),weights=list(map(str,w)),tags=tags))
    return dict(diameter_upper=str(D),active_diameter_cells=ids,two_handed_material=out,lower_ratio=str(min(Q(i['lower']) for i in out)/D))

def arbitrary_first_moment(model,modes,p1,fields,axis,cells):
    """Derivative of the pulled-back centered third volume moment at the true middle."""
    J=Body(model,modes,[p1],fields,axis);_,inv=matrices(axis);b=F(model['b']);m=model['m']
    real=I(0);imag=I(0)
    for j in range(cells):
        l=Q(2*j,cells)-1;r=l+Q(2,cells);Z=I(l,r);S=1-Z.sq();R=(b+(1-b)*Z.sq()).sqrt()
        s=S.sqrt();rho=R*s;ri=I(1/R.b,1/R.a);T=-Z*R+S*(1-b)*Z*ri
        rows={(d,k,t):v for d,k,t,v in J.radial(l,r)}
        def U(d,k,t):
            return sum((inv[d][a]*rows.get((a,k,t),I(0)) for a in range(3)),I(0))
        x=U(0,m-1,0)+U(0,m+1,0)+U(1,m+1,1)-U(1,m-1,1)
        y=U(0,m-1,1)+U(0,m+1,1)+U(1,m-1,0)-U(1,m+1,0)
        w=R*T;power=rho
        for _ in range(m-1):power*=rho
        real+=power*(rho*x*Q(1,2)-w*U(2,m,0))*Q(2,cells)
        imag+=power*(rho*y*Q(1,2)-w*U(2,m,1))*Q(2,cells)
    return dict(real_over_pi=[str(real.a),str(real.b)],imag_over_pi=[str(imag.a),str(imag.b)],
                excludes_zero=bool(real.a>0 or real.b<0 or imag.a>0 or imag.b<0),cells=cells)
