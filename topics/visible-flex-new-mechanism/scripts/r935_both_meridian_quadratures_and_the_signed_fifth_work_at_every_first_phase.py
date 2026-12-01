"""Both real Fourier quadratures, including the zero-mode swirl, for every phase of one frozen sextic."""
import numpy as np
from scipy.special import eval_legendre
from numpy.polynomial.legendre import Legendre
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import FixedInverse,first,meridian,works
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import parts
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi,serialize


def payload(field):
    u,v,b=field
    return dict(aligned=serialize(u),quarter=serialize(v),swirl=tuple(b.coef))


def derivatives(field,z,p):
    u,v,b=field
    X,Y=parts(u,z,p,3)
    for k,polys in v.items():
        dz,dp=parts({k:polys},z,p-np.pi/(2*k),3)
        X+=dz;Y+=dp
    S=1-z*z;s=np.sqrt(S)
    X[:,:,1]+=(s*b.deriv()(z)-z*b(z)/s)[:,None]
    Y[:,:,0]-=(s*b(z))[:,None]
    return X,Y


def tensors(fields,p,s,qx,qy):
    C=np.cos(2*p);S=np.sin(2*p)
    xx=s+qx*C+qy*S;yy=s-qx*C-qy*S;xy=-qx*S+qy*C
    def dot(x,y):
        return xx*x[:,:,0]*y[:,:,0]+yy*x[:,:,1]*y[:,:,1]+x[:,:,2]*y[:,:,2]+xy*(x[:,:,0]*y[:,:,1]+x[:,:,1]*y[:,:,0])
    z=[a[0] for a in fields];v=[a[1] for a in fields]
    return (-sum(dot(a,b) for a,b in zip(z,z[::-1])),-sum(dot(a,b) for a,b in zip(z,v[::-1])),
            -sum(dot(a,b) for a,b in zip(v,v[::-1])))


class Phases(FixedInverse):
    def __init__(self,model,cfg):
        super().__init__(model,cfg)
        z=self.z;s,S,R,Rp,rho,rp,*_=meridian(model,z);self.sw=[]
        cols=[]
        for j in range(2,cfg['degree']+1,2):
            f=Legendre.basis(j);zero=float(f(0.))
            v=s*(f(z)-zero);d=s*f.deriv()(z)-z*(f(z)-zero)/s
            self.sw.append((j,zero));cols.append((rho*d-rp*v)*np.sqrt(2)/(self.speed*rho))
        self.swmat=np.column_stack(cols)
        M=np.sqrt(self.w)[:,None]*self.swmat;scale=np.maximum(1e-12,np.linalg.norm(M,axis=0))
        self.swsolve=np.linalg.pinv(M/scale,rcond=cfg['svd'])/scale[:,None]

    def fullsolve(self,rows,order):
        aligned,audit=super().solve(rows,order)
        e,f,g=rows;v={};sw=np.zeros(self.cfg['degree']+1);records=[]
        for k in aligned:
            if not k:
                rhs=np.sqrt(2)*np.mean(f,axis=1)/(self.speed*self.rho)
                x=self.swsolve@(np.sqrt(self.w)*rhs)
                for (j,val),t in zip(self.sw,x):sw[j]+=t;sw[0]-=t*val
                records.append([0,'swirl',float(np.max(abs(self.swmat@x-rhs)))])
                continue
            co=2*np.cos(k*self.p)/len(self.p);si=2*np.sin(k*self.p)/len(self.p)
            rhs=np.r_[(e@si)/self.speed**2,-np.sqrt(2)*(f@co)/(self.speed*self.rho),(g@si)/self.rho**2]
            inv,labs,exps,D,rank=self.blocks[k];x=inv@(self.weights*rhs)
            C=np.zeros((len(exps),self.cfg['degree']+1))
            for (j,h),a in zip(labs,x):C[j,h]=a
            v[k]=[Jacobi(max(t-1,0),a) for t,a in zip(exps,C)]
            records.append([k,'quarter',float(np.max(abs(D@x-rhs)))])
        return (aligned,v,Jacobi(0,sw)),[audit,records]

    def actual(self,s,q,c,t,top=5,finish=True):
        # c+it is the azimuthal frame; the physical first bending phase is three times its argument.
        qx=q*(c*c-t*t);qy=-2*q*c*t
        loc=[first(self.model,self.z,self.p)];hold=[first(self.model,self.check_z,self.p)];out=[];w={};d={}
        for k in range(2,top+1):
            if k%2:w[k]=works(self.model,self.check_z,self.check_w,self.p,tensors(hold,self.p,s,qx,qy))
            if k==top and not finish:break
            field,record=self.fullsolve(tensors(loc,self.p,s,qx,qy),k);out.append(field);d[k]=record
            loc.append(derivatives(field,self.z,self.p));hold.append(derivatives(field,self.check_z,self.p))
        return out,w,d


def phase_selection(op,s,q):
    def at(a):
        return op.actual(s,q,np.cos(a/3),np.sin(a/3),finish=False)[1]
    work=[at(a) for a in [0.,np.pi/2,np.pi/4]]
    x,y=work[0][5][0],work[1][5][0];A=(x+y)/2;S=(x-y)/2;D=work[2][5][1]
    tests=[-1.,1.]
    if S*S>D*D:tests.append(float(np.clip(-A*S/(S*S-D*D),-1.,1.)))
    score=lambda x:(A+S*x)**2+D*D*(1-x*x)
    xm=min(tests,key=score)
    # Also try the real signed cancellation meridian if minimization has landed on an axis.
    candidates=[np.arccos(xm)/2,np.pi/4]
    if abs(S)>1e-14 and abs(A/S)<=1:candidates.append(np.arccos(-A/S)/2)
    probes=[]
    for a in [np.pi/7,2*np.pi/7]:
        w=at(a)[5];target=[A+S*np.cos(2*a),D*np.sin(2*a)]
        probes.append(dict(phase=float(a),actual=w,predicted=target,
                           discrepancy=float(np.linalg.norm(np.array(w)-target))))
    return candidates,dict(three_phase_works=work,A=A,S=S,D=D,minimizer_cosine=xm,
                predicted_minimum=float(np.sqrt(max(0.,score(xm)))),two_independent_phases=probes)
