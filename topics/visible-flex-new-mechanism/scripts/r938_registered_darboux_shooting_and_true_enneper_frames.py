"""Shoot both true Enneper frames in the R924 metric with the Gauss equation and a strict shape bound."""
import argparse
import hashlib
import json
from math import comb,factorial
from pathlib import Path
import time
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.special import expit
from r936_geometric_turn_and_registered_Enneper_shoulder import L,EPS,T,RM,SCALE,C0,D0,enneper,radius

KBOUND=1/.12
LIMIT=KBOUND-.06
OUT=Path('darboux-results')
START=radius(T+T**3/3+1/200)
YAX=np.pi/2


def jet(r,sc):
    return sc*r*(1+r*r),(1+3*r*r)/(1+r*r),4*r/(sc*(1+r*r)**3)


def hard(s,right):
    z=RM+RM**3/3+(s-L)/SCALE if right else T+T**3/3+1/200+s
    return 2*np.sinh(np.arcsinh(1.5*z)/3)


def gram_radius(s):
    s=np.atleast_1d(s);x=s/L
    l,a,A=jet(START,1);h,b,B=jet(RM,SCALE)
    c=np.array([l,l+L*a/5,l+2*L*a/5+L**2*A/20,h-2*L*b/5+L**2*B/20,h-L*b/5,h])
    def bern(c):
        n=len(c)-1
        return sum(comb(n,j)*v*(1-x)**(n-j)*x**j for j,v in enumerate(c))
    D=bern(c);U=bern(5*np.diff(c)/L);AA=bern(20*np.diff(c,n=2)/L**2)
    for right in (False,True):
        d=L-s if right else s
        mask=d<=2*EPS
        p=hard(s[mask],right);v,u,t=jet(p,SCALE if right else 1)
        z=np.clip((d[mask]-EPS)/EPS,0,1)
        w=z**3*(10-15*z+6*z*z)
        w1=(1-2*int(right))*30*z**2*(1-z)**2/EPS
        w2=60*z*(1-z)*(1-2*z)/EPS**2
        e=D[mask]-v;ep=U[mask]-u
        AA[mask]=t+w*(AA[mask]-t)+2*w1*ep+w2*e
        U[mask]=u+w*ep+w1*e;D[mask]=v+w*e
    return D,U,AA,-AA/D


def smooth(t):
    t=np.clip(t,0,1)
    return t**3*(10-15*t+6*t*t)


def hard_pose(s,right):
    r=float(hard(s,right))
    P,V=enneper(r,YAX,right);v=V/np.linalg.norm(V)
    d=np.array([-C0,0.,D0]) if right else np.array([-1.,0.,0.])
    return P,np.column_stack((v,d,np.cross(v,d)))


P0,F0=hard_pose(0.,False);P1,F1=hard_pose(L,True)


def hat(v):
    x,y,z=np.moveaxis(v,-1,0);o=np.zeros_like(x)
    return np.stack((o,-z,y,z,o,-x,-y,x,o),axis=-1).reshape(v.shape[:-1]+(3,3))


def sinc_family(q,n):
    # q=|step rotation vector| squared. The retained 11 terms have ample binary64 margin on these meshes.
    coeff=np.array([(-1.)**j/factorial(2*j+n) for j in range(11)])
    return np.polynomial.polynomial.polyval(q,coeff),np.polynomial.polynomial.polyval(q,np.arange(1,11)*coeff[1:])


class Model:
    def __init__(self,n,radial,sign):
        self.n,self.sign=n,sign
        self.edges=np.unique(np.r_[np.linspace(0,L,radial+1),EPS,2*EPS,.018,.05,L-.05,L-.018,L-2*EPS,L-EPS])
        self.ds=h=np.diff(self.edges);s=self.s=(self.edges[:-1]+self.edges[1:])/2
        self.D,self.U,self.j2,self.K=gram_radius(s)
        if np.any(~np.isfinite(self.K)) or np.any(np.abs(self.K)>=LIMIT**2):raise ValueError('curvature exceeds the allowed principal range')
        g=s/L
        knots=np.r_[np.zeros(4),np.linspace(0,1,n-2)[1:-1],np.ones(4)]
        self.P=BSpline.design_matrix(g,knots,3).toarray()
        if self.P.shape!=(len(s),n):raise ValueError('unexpected open clamped controls')
        ramp=smooth((s-EPS)/.055)*smooth((L-s-EPS)/.055)
        self.W=self.P*ramp[:,None]
        self.floor=np.hypot(self.K,1.e-8)/LIMIT
        q0=[]
        for right in (False,True):
            rr=hard(s,right)
            principal=2/((SCALE if right else 1.)*(1+rr*rr)**2)
            floor=np.hypot(principal**2,1.e-8)/LIMIT
            w=(principal-floor)/(LIMIT-floor)
            q0.append(np.log(w/(1-w)))
        # These fields restore exact hard principal data inside each true open collar.
        left=smooth((s-EPS)/.055);right=smooth((L-s-EPS)/.055)
        self.offset=(1-left)*q0[0]+(1-right)*q0[1]
        self.angle_base=(np.pi/2 if sign>0 else 0)*np.ones_like(s)
        self.knots=knots;self.cached=None
        self.exact_edges={}
        for i,(lo,hi) in enumerate(zip(self.edges[:-1],self.edges[1:])):
            if hi<=EPS or lo>=L-EPS:
                side=lo>=L-EPS
                xa,fa=hard_pose(lo,side);xb,fb=hard_pose(hi,side)
                self.exact_edges[i]=(fa.T@fb,fa.T@(xb-xa))

    def coefficients(self,c):
        n=self.n;u=self.offset+self.W@c[:n];ell=expit(u)
        magnitude=self.floor+(LIMIT-self.floor)*ell
        p=self.sign*magnitude;b=self.K/p
        dp=(self.sign*(LIMIT-self.floor)*ell*(1-ell))[:,None]*self.W
        db=(-self.K/(p*p))[:,None]*dp
        t=self.angle_base+self.W@c[n:];a=np.cos(t);v=np.sin(t)
        k=p*a*a+b*v*v;omega=(p-b)*a*v;cc=p*v*v+b*a*a
        dk=np.column_stack((dp*a[:,None]**2+db*v[:,None]**2,(-2*omega)[:,None]*self.W))
        do=np.column_stack(((dp-db)*(a*v)[:,None],((p-b)*(a*a-v*v))[:,None]*self.W))
        return k,omega,cc,dk,do,p,b

    def integrate(self,c):
        if self.cached is not None and np.array_equal(c,self.cached[0]):return self.cached[1]
        k,o,a,dk,do,p,b=self.coefficients(c);h=self.ds;n=len(c)
        v=np.column_stack((o,-k,np.zeros_like(k)))*h[:,None]
        dv=np.stack((do,-dk,np.zeros_like(do)),axis=2)*h[:,None,None]
        S=hat(v);ds=hat(dv);SS=S@S
        dss=ds@S[:,None]+S[:,None]@ds
        q=np.sum(v*v,axis=1);dq=2*np.einsum('ni,nji->nj',v,dv)
        f,df=sinc_family(q,1);g,dg=sinc_family(q,2);j,dj=sinc_family(q,3)
        R=np.eye(3)+f[:,None,None]*S+g[:,None,None]*SS
        dR=dq[:,:,None,None]*(df[:,None,None]*S+dg[:,None,None]*SS)[:,None]
        dR+=f[:,None,None,None]*ds+g[:,None,None,None]*dss
        u=h[:,None]*(np.array([1.,0.,0.])+g[:,None]*S[:,:,0]+j[:,None]*SS[:,:,0])
        du=h[:,None,None]*(dq[:,:,None]*(dg[:,None]*S[:,:,0]+dj[:,None]*SS[:,:,0])[:,None]
                   +g[:,None,None]*ds[:,:,:,0]+j[:,None,None]*dss[:,:,:,0])
        for i,(r0,u0) in self.exact_edges.items():
            R[i]=r0;u[i]=u0;dR[i]=0;du[i]=0
        F=F0.copy();P=P0.copy();A=np.zeros((n,3,3));B=np.zeros((n,3));pts=[P.copy()];frames=[F.copy()]
        for i in range(len(h)):
            P=P+F@u[i]
            B=B+np.einsum('aij,j->ai',A,u[i])+du[i]@F.T
            A=A@R[i]+F@dR[i];F=F@R[i]
            pts.append(P.copy());frames.append(F.copy())
        residual=np.r_[P-P1,.38*(F-F1).ravel()]
        jac=np.vstack((B.T,.38*A.reshape(n,9).T))
        out=dict(residual=residual,jacobian=jac,positions=np.asarray(pts),frames=np.asarray(frames),
                 k=k,omega=o,angular_second=a,principal_large=p,principal_other=b,
                 gauss_error=k*a-o*o-self.K)
        self.cached=(c.copy(),out);return out


def physical(model,state,controls):
    pp=state['positions'];ff=state['frames'];normal=ff[:,:,2]
    h=np.diff(model.edges);worst=(-1.,);bad=0
    for i in range(len(pp)):
        v=pp-pp[i];rr=np.sum(v*v,axis=1);other=np.arange(len(pp))!=i
        if np.any(rr[other]<=0):raise ValueError('distinct registered radial marks coincide')
        z=np.zeros(len(pp));z[other]=.24*(v[other]@normal[i])/rr[other]
        j=int(np.argmax(abs(z)));w=(abs(float(z[j])),i,j,float(z[j]))
        if w[0]>worst[0]:worst=w
        bad+=int(np.sum(abs(z[other])>1))
    # Evaluate the neighboring-angle second-order surface determined by this physical solution.
    # A' below is a numerical centered derivative of the sampled curvature, reported with each grid.
    D,U,J,K=gram_radius(model.edges)
    k,o,a=[np.interp(model.edges,model.s,state[name]) for name in ('k','omega','angular_second')]
    for i,s in enumerate(model.edges):
        if s<=EPS or s>=L-EPS:
            side=s>=L-EPS;rr=hard(s,side)
            a[i]=2/((SCALE if side else 1.)*(1+rr*rr)**2);k[i]=-a[i];o[i]=0.
    ap=np.gradient(a,model.edges,edge_order=2)
    tt,bb,nn=ff[:,:,0],ff[:,:,1],ff[:,:,2]
    V=D[:,None]*bb
    Vp=U[:,None]*bb+(D*o)[:,None]*nn
    W=(-D*U)[:,None]*tt+(D*D*a)[:,None]*nn
    Wp=(-(U*U+D*J+D*D*a*k))[:,None]*tt+(-D*D*a*o)[:,None]*bb+(2*D*U*a+D*D*ap-D*U*k)[:,None]*nn
    strips=[]
    for y in (0.,-.001,.001,-.003,.003,-.01,.01,-.017,.017):
        ys=tt+y*Vp+y*y*Wp/2
        yphi=(V+y*W)/D[:,None]
        gram=np.stack((np.einsum('ij,ij->i',ys,ys)-1,np.einsum('ij,ij->i',ys,yphi),np.einsum('ij,ij->i',yphi,yphi)-1))
        det=np.linalg.norm(np.cross(ys,yphi),axis=1)
        strips.append(dict(y=y,maximum_gram_components=np.max(abs(gram),axis=1).tolist(),minimum_relative_area=float(np.min(det))))
    return dict(second_order_strip_samples=strips,control=controls.tolist(),q_sha=hashlib.sha256(np.asarray(controls,dtype='<f8').tobytes()).hexdigest(),
          positive_principal_branch=int(model.sign),n=model.n,radial_edges=model.edges.tolist(),
          endpoint_cartesian=(pp[-1]-P1).tolist(),endpoint_frame=(ff[-1]-F1).tolist(),
          endpoint_position_norm=float(np.linalg.norm(pp[-1]-P1)),endpoint_frame_norm=float(np.linalg.norm(ff[-1]-F1)),
          merit=float(state['residual']@state['residual']),max_sampled_gauss_debit=float(np.max(abs(state['gauss_error']))),
          maximum_sampled_principal=float(max(np.max(abs(state['principal_large'])),np.max(abs(state['principal_other'])))),
          sampled_ordered_normal_ratio=worst,violating_ordered_pairs=bad,position=pp.tolist(),frame=ff.tolist(),
          radial_normal_curvature=state['k'].tolist(),mixed_curvature=state['omega'].tolist(),
          angular_normal_curvature=state['angular_second'].tolist(),target_K=model.K.tolist(),
          complete_shell=False,analytic_two_dimensional_solution=False,continuous_reach_certified=False)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--wall',type=int,default=340);args=parser.parse_args()
    OUT.mkdir(exist_ok=True);start=time.monotonic();history=[];best=None
    def emit():
        (OUT/'history.json').write_text(json.dumps(history,allow_nan=False)+'\n')
        if best is not None:(OUT/'best-independent-fine.json').write_text(json.dumps(best,allow_nan=False)+'\n')
    for n,res,sign,style in ((7,72,1,0),(7,72,1,1),(7,72,-1,0),(11,128,1,0),(11,128,-1,0),(16,192,1,0),(16,192,-1,0)):
        if time.monotonic()-start>args.wall:break
        m=Model(n,res,sign);kn=np.linspace(0,1,n)
        amp=np.interp(kn,[0,.27,.5,.75,1],[1.,3.,-1.,-3.,-5.])*(1 if sign>0 else -1)
        angle=np.interp(kn,[0,.13,.46,.61,.84,1],[-.8,-1.55,-1.45,.5,.16,0.])*(1 if sign>0 else -1)
        if style:angle=-angle
        c=np.r_[amp,angle]
        if best is not None and best['positive_principal_branch']==sign:
            prior=np.array(best['control']);old=len(prior)//2
            knots=np.linspace(0,1,old)
            c=np.r_[np.interp(kn,knots,prior[:old]),np.interp(kn,knots,prior[old:])]
        anchor=m.integrate(c)
        vec=np.cos(np.arange(2*n)+.3);vec/=np.linalg.norm(vec);eps=1.e-5
        fd=(m.integrate(c+eps*vec)['residual']-m.integrate(c-eps*vec)['residual'])/(2*eps)
        jac_debit=float(np.max(abs(fd-anchor['jacobian']@vec)))
        if jac_debit>2.e-6 or not np.isfinite(jac_debit):raise ArithmeticError('true signed endpoint derivative mismatch')
        low=np.r_[np.full(n,-10.),np.full(n,-2*np.pi)]
        high=-low
        def resfun(v):
            d=m.integrate(v)
            return d['residual']
        fit=least_squares(resfun,c,jac=lambda v:m.integrate(v)['jacobian'],bounds=(low,high),
                         max_nfev=110,x_scale='jac',ftol=1.e-12,gtol=1.e-12,xtol=1.e-12)
        coarse=physical(m,m.integrate(fit.x),fit.x)
        dense=Model(n,4*res,sign);fine=physical(dense,dense.integrate(fit.x),fit.x)
        row=dict(n=n,radial=res,sign=sign,style=style,signed_jacobian_debit=jac_debit,
                 starting_merit=float(anchor['residual']@anchor['residual']),coarse=coarse['merit'],
                 fine=fine['merit'],fine_position=fine['endpoint_position_norm'],fine_frame=fine['endpoint_frame_norm'],
                 fine_contact_ratio=fine['sampled_ordered_normal_ratio'],nfev=fit.nfev)
        history.append(row)
        (OUT/('stage-'+str(len(history))+'.json')).write_text(json.dumps(dict(coarse=coarse,independent=fine),allow_nan=False)+'\n')
        if best is None or fine['merit']<best['merit']:best=fine
        emit();print('R938_DARBOUX_STAGE',json.dumps(row),flush=True)
    emit()


if __name__=='__main__':main()
