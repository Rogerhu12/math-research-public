"""Fit a whole closed sphere with an exactly parameterized free support-function waist."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy import sparse
from scipy.integrate import cumulative_simpson
from scipy.sparse.linalg import spsolve
from bbc97128_weak_cylindrical import CurvedRaw,check,step
from bbc97128_weak_free_cap import FreeCap
from bbc97128_weak_orbit_pool import OrbitModel,sha
from bbc97128_material_orbits import scan

def weights(c,k,M,sign):
    H=np.zeros(M+1);R=H.copy()
    if k==1:H[0]=R[0]=sign
    for j in range(1,M+1):
        n=2*j
        if k==n+1:
            H[j]=sign*(1-n)/2;R[j]=sign*(1-n*n)/2
        elif k==n-1:
            H[j]=sign*(1+n)/2*(-1 if c==1 else 1)
            R[j]=sign*(1-n*n)/2*(-1 if c==1 else 1)
    return H,R

class Waist:
    def __init__(self,model,raw,M):
        self.model=model;self.raw=raw;self.M=M
        axis=raw.at([0.],[0.,np.pi/2])[:,0]
        self.signs=[0,int(np.sign(axis[1,1])),int(np.sign(axis[2,0]))]
        loc={j:i for i,j in enumerate(model.kept)}
        self.bound=[];locked=[]
        for c,k,A,p0,idx in model.rows:
            a=loc[idx[0]]
            if c==0:self.bound.append((c,k,a,None,None,None));locked.append(a)
            else:
                b=loc[idx[1]];H,R=weights(c,k,M,self.signs[c])
                self.bound.append((c,k,a,b,H,R));locked.extend([a,b])
        self.f=np.setdiff1d(np.arange(len(model.kept)),locked)
        self.cf={int(j):i for i,j in enumerate(self.f)};self.loc=loc
        self.h0=len(self.f)
    def split(self,w):
        return w[self.h0:-2],w[-2],w[-1]
    def transform(self,w,with_jac=False):
        m=self.model;h,v,lam=self.split(w);z=np.zeros(len(m.kept));z[self.f]=w[:self.h0]
        V=sparse.lil_matrix((len(z),len(w))) if with_jac else None
        if with_jac:V[self.f,np.arange(self.h0)]=1.
        dv=m.l/(3*m.j);fac=m.l*m.l/(3*m.j*m.j)
        for c,k,a,b,H,R in self.bound:
            if c==0:
                if k==0:
                    z[a]=v*dv
                    if with_jac:V[a,-2]=dv
            else:
                z[a]=H@h;z[b]=z[a]+fac*lam*(R@h)
                if with_jac:
                    V[a,self.h0:-2]=H;V[b,self.h0:-2]=H+fac*lam*R;V[b,-1]=fac*(R@h)
        return (z,V.tocsr()) if with_jac else z
    def support(self,w):
        h,v,lam=self.split(w);n=2*np.arange(len(h));u=np.linspace(0,np.pi/2,1025);r=h*(1-n*n)
        vals=r@np.cos(n[:,None]*u)
        return dict(h=h.tolist(),speed=v,K0=-lam/(v*v),lambda_out=lam,
                    radius_lower=float(vals.min()-np.sum(abs(r*n))*np.pi/4096),radius_sample_max=float(vals.max()))
    def seed(self):
        m=self.model;raw=self.raw
        h=np.zeros(self.M+1);h[:3]=[1.,.26,-.02]
        w=np.r_[m.initial(raw)[self.f],h,1.,.6]
        # Relabel the old world body continuously back to the old cap clock.
        u=np.arange(512)*2*np.pi/512;n=2*np.arange(len(h));q=np.cos(n[:,None]*u);sn=np.sin(n[:,None]*u)
        p=h@q;hp=-(n*h)@sn;rcoef=h*(1-n*n);rho=rcoef@q
        phase=u+(rcoef[1:]/(n[1:]*h[0]))@sn[1:]
        old=np.linspace(0,2*np.pi,1537);vel=raw.at([0.],old,0,1)[:,0]
        arc=cumulative_simpson(np.linalg.norm(vel,axis=0),x=old,initial=0.);arc*=2*np.pi/arc[-1]
        beta=np.interp(phase,arc,old)
        sy,sz=self.signs[1:]
        no=np.stack([0*u,sy*np.sin(u),sz*np.cos(u)])
        tangent=np.stack([0*u,sy*np.cos(u),-sz*np.sin(u)])
        gamma=p*no+hp*tangent;delta=gamma-raw.at([0.],beta)[:,0]
        t=np.linspace(0,1,5*m.j+2);target=raw.sp(t).copy()
        for i,ti in enumerate(t):
            if ti>=.62:continue
            blend=1-step(ti/.62);angle=u+blend*(beta-u)
            X=raw.at([ti],angle)[:,0]+blend*delta;s=m.l*ti
            germ=gamma+.5*.6*s*s*rho*no
            germ[0]=s-(.6*rho)**2*s**3/6
            near=1-step((ti-.035)/.18)
            X+=near*(germ-X)
            fc=np.fft.rfft(X,axis=1)/len(u)
            for c,k,A,p0,idx in m.rows:
                target[i,c,k]=(-2*fc[c,k].imag if c==1 else (2 if k else 1)*fc[c,k].real)
        z=self.transform(w);x=m.xp+m.T@z;B=m.B(t)
        for c,k,A,p0,idx in m.rows:
            ids=[l for l,j in enumerate(idx) if self.loc.get(j) in self.cf]
            if not ids:continue
            wids=[self.cf[self.loc[idx[l]]] for l in ids]
            err=target[:,c,k]-B@(A@x[idx]+p0)
            w[wids]+=np.linalg.lstsq(B@A[:,ids],err,rcond=1e-12)[0]
        return w
    def write(self,w,path):
        m=self.model;z=self.transform(w);OrbitModel.write(m,z,path)
        data=json.loads(Path(path).read_text());sc=2**45
        quant=lambda x:F(round(x*sc),sc)
        h,v,lam=self.split(w);h=list(map(quant,h));v,lam=quant(v),quant(lam)
        L=F(data['meridian_scale']);J=m.j
        for row in data['rows']:
            c,k=row['component'],row['frequency'];cfs=row['coefficients']
            if c==0:
                d=(L*v/(3*J) if k==0 else F(0));cfs[:3]=list(map(str,[0,d,3*d]))
            else:
                H,R=weights(c,k,self.M,self.signs[c])
                p=sum(F(float(y))*x for y,x in zip(H,h));rad=sum(F(float(y))*x for y,x in zip(R,h))
                cfs[:3]=list(map(str,[p,p,p+lam*L*L*rad/(3*J*J)]))
        data['support_waist']=dict(h_even=list(map(str,h)),meridian_speed=str(v),lambda_out=str(lam),
                                  K0=str(-lam/(v*v)),axis_signs=self.signs[1:])
        Path(path).write_text(json.dumps(data,separators=(',',':'))+'\n')

def waist_audit(path):
    r=CurvedRaw(path);u=np.arange(721)*2*np.pi/721
    X,S,U,SS,SU,UU=[r.at([0.],u,a,b)[:,0] for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    n=np.cross(S.T,U.T).T;area=np.linalg.norm(n,axis=0);n/=area
    dot=lambda a,b:np.sum(a*b,axis=0)
    K=(dot(n,SS)*dot(n,UU)-dot(n,SU)**2)/(area*area)
    spec=r.d['support_waist'];target=float(F(spec['K0']));speed=float(F(spec['meridian_speed']))*r.l
    return dict(waist_K_discrepancy=float(abs(K-target).max()),waist_speed_discrepancy=float(np.max(abs(np.linalg.norm(S,axis=0)-speed))),
                true_waist_K=target,waist_curvature_range=[float(np.min(np.linalg.norm(np.cross(U.T,UU.T),axis=1)/np.linalg.norm(U,axis=0)**3)),
                                                       float(np.max(np.linalg.norm(np.cross(U.T,UU.T),axis=1)/np.linalg.norm(U,axis=0)**3))])
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('source');a.add_argument('out')
    a.add_argument('--source-sha',required=True);a.add_argument('--steps',type=int,default=28);a.add_argument('--modes',type=int,default=5)
    args=a.parse_args()
    if sha(args.source)!=args.source_sha:raise ValueError('wrong complete warm map')
    raw=CurvedRaw(args.source);out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    settings=dict(stream=True,peak=.012,arc=True,rel=True,exactk=True,cw=.13,rw=4.,kr=3.84,rb=1.285,
                  gauge=0.,arc_fair=0.,ball_weight=2.,mirror_ball=.256,support=.256,support_weight=2.,collar_points=20)
    m=FreeCap(raw,SimpleNamespace(k=raw.k,j=raw.j,orbits=96,dsamp=85,usamp=32,ratio=.201,weight=36.),settings)
    f=Waist(m,raw,args.modes);w=f.seed()
    def audit(w,name):
        p=out/name;f.write(w,p);g=check(p,7,max(176,8*raw.k))
        report=dict(stage='whole',name=name,sha=sha(p),gauss=waist_audit(p),support=f.support(w),whole=g)
        print(json.dumps(report),flush=True)
        return g
    audit(w,'seed.json')
    z,V=f.transform(w,True);rng=np.random.default_rng(76);dw=rng.normal(size=len(w));dw/=np.linalg.norm(dw)
    ep=2.e-5;err=np.max(abs((f.transform(w+ep*dw)-f.transform(w-ep*dw))/(2*ep)-V@dw))
    print(json.dumps(dict(stage='waist_jacobian',absolute_error=float(err))),flush=True)
    if err>1e-8:raise RuntimeError('wrong waist coefficient Jacobian')
    objective=lambda state:OrbitModel.residual(m,f.transform(state))
    rr=objective(w);cost=.5*rr@rr;damp=.003
    for it in range(args.steps):
        z,V=f.transform(w,True);H,grad=OrbitModel.normal(m,z)
        HH=(V.T@H@V).tocsc();grad=V.T@grad
        diag=np.maximum(HH.diagonal(),1e-6);success=False
        for retry in range(11):
            d=spsolve(HH+sparse.diags(damp*diag,format='csc'),-grad)
            new=w+d;sp=f.support(new)
            if sp['radius_lower']>.24 and .55<sp['speed']<1.55:
                rr=objective(new);cs=.5*rr@rr
                if np.isfinite(cs) and cs<cost:
                    w=new;cost=cs;damp=max(2e-9,.5*damp);success=True;break
            damp*=4
        if it%4==0 or not success or it==args.steps-1:
            print(json.dumps(dict(stage='fit',it=it,cost=float(cost),damping=damp,accepted=success)),flush=True)
        if it in (5,13,args.steps-1):audit(w,f'step{it+1}.json')
        if not success:break
    p=out/'selected.json';f.write(w,p);g=check(p,11,max(220,10*raw.k));pairs=check(p,3,max(96,4*raw.k),True)
    print(json.dumps(dict(stage='final',sha=sha(p),gauss=waist_audit(p),whole=g,material=scan(p,147,max(208,8*raw.k)),
                          finite_pair_upper=pairs['two_point_radius_sample'],support=f.support(w))),flush=True)
if __name__=='__main__':main()
