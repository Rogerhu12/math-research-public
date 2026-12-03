"""Independent Cartesian corrections on the actual R293 logarithmic deep region.

The adjacent shoulder, macro and marker disks retain their exact maps. Nothing
is inferred about the domain outside the compact correction. All maxima are
finite-grid observations. Run with single-thread BLAS.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from math import comb
from pathlib import Path
import subprocess

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, diags, eye, hstack, kron, vstack
from scipy.sparse.linalg import spsolve

R = 5314247560297185 / 18014398509481984
K = 2304076008151647 / 5668530730983664
B = 6651308478187641903 / 10**17
R0 = 1e-5
EXPECTED_G = '80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
EXPECTED_CONTROL = 'a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89'

def digest(blob):
    return hashlib.sha256(blob).hexdigest()

def macro_terms(repo, work):
    prefix = 'topics/visible-flex-held-10pct/scripts/resume_980f70e5/'
    rev = '37dd8d5d35c1c86c6c84d56f72a76c214d27987a'
    def source(name):
        return subprocess.check_output(['git','-C',str(repo),'show',rev+':'+prefix+name])
    for name in ['keep_extended_taylor_port.cjs','keep_macro_variable_anisotropy.cjs','common_cap_polar_tangent.cjs']:
        (work/name).write_bytes(source(name))
    control=source('parameters/common-lobatto48-raw128-r64-full/keep-shared-cap/joint-full72-axis-return-cap.json')
    assert digest(control) == EXPECTED_CONTROL
    step=[float.fromhex(x) for x in json.loads(control)['polar_delta_hex']]
    args=['node','-e',"process.stdout.write(JSON.stringify(require('./common_cap_polar_tangent.cjs').polarTangent(JSON.parse(process.argv[1]),0).terms))",json.dumps(step)]
    return json.loads(subprocess.check_output(args,cwd=work))

def bez(values, x):
    n=len(values)-1
    return sum(v*comb(n,j)*(1-x)**(n-j)*x**j for j,v in enumerate(values))

def slope(cells,s):
    a=np.empty_like(s); ds=np.empty_like(s)
    ends=[r for _,r,_ in cells]
    for i,z in enumerate(s+B):
        j=min(np.searchsorted(ends,z,side='right'),len(cells)-1)
        l,h,v=cells[j]
        assert l-1e-12<=z<=h+1e-12
        x=np.clip((z-l)/(h-l),0,1)
        a[i]=bez(v,x);ds[i]=bez(np.diff(v)*(len(v)-1)/(h-l),x)
    return a,ds

def angular_term(i,j,u):
    # Rotate a homogeneous polynomial to differentiate its angular restriction.
    def differentiate(poly):
        out={}
        for (a,b),c in poly.items():
            if a:out[a-1,b+1]=out.get((a-1,b+1),0)-a*c
            if b:out[a+1,b-1]=out.get((a+1,b-1),0)+b*c
        return out
    poly={(i,j):1};values=[]
    for _ in range(3):
        values.append(sum(c*np.cos(u)**a*np.sin(u)**b for (a,b),c in poly.items()))
        poly=differentiate(poly)
    return values

class FieldGrid:
    def __init__(self,s,u,terms,cells,knots,modes,with_jacobian):
        # Spatial correction on each axis is r^p sum c_kj B_k(s) A_j(u),
        # with p=(3,3,2) and every boundary two-jet fixed.
        self.r=R0*np.exp(np.repeat(s,len(u)));self.u=np.tile(u,len(s))
        self.a=np.repeat(slope(cells,s)[0],len(u))
        self.as_=np.repeat(slope(cells,s)[1],len(u));r=self.r
        self.ca=np.cos(self.u);self.sa=np.sin(self.u)
        self.shape=(len(s),len(u)); self.jets=[];self.op=[];self.factors=[]
        base=BSpline(knots,np.eye(len(knots)-6),5)
        bs=[csr_matrix(base(s,nu=d)[:,3:-3]) for d in range(3)]
        for axis,p in enumerate([3,3,2]):
            # First derivatives here omit the identity horizontal map and are
            # divided by r^(p-1). The last three are Cartesian polar Hessians.
            jets=np.zeros((5,len(r)))
            for i,j,c in terms[axis]:
                n=i+j
                if n<p:continue
                a,b,d=angular_term(i,j,self.u)
                v=c*r**(n-p)
                jets[0]+=v*n*a; jets[1]+=v*b
                jets[2]+=v*n*(n-1)*a*r**(p-2)
                jets[3]+=v*(n-1)*b*r**(p-2)
                jets[4]+=v*(d+n*a)*r**(p-2)
            if axis==2:
                v=(r/R)**2
                macro=K*(1-2*v/3+v*v/5)
                slope_delta=macro-self.a
                jets[0]+=slope_delta
                jets[2]+=slope_delta+K*(-4*v/3+4*v*v/5)-self.as_
                jets[4]+=slope_delta
            self.jets.append(jets)
            f=np.arange(1,2*modes+2,2) if axis<2 else np.arange(0,2*modes+1,2)
            arg=u[:,None]*f
            trig=np.sin if axis==1 else np.cos
            A=[csr_matrix(trig(arg+d*np.pi/2)*f**d) for d in range(3)]
            b,b1,b2=bs
            def prod(bv,av):return kron(bv,av,format='csr')
            factors=[[(p*b+b1,A[0])],[(b,A[1])],
                     [(p*(p-1)*b+(2*p-1)*b1+b2,A[0])],
                     [((p-1)*b+b1,A[1])],[(p*b+b1,A[0]),(b,A[2])]]
            self.factors.append([[(x,t.toarray()) for x,t in row] for row in factors])
            if with_jacobian:
                self.op.append([prod(x,t) for ((x,t),) in factors[:2]])
        self.n=b.shape[1]*(modes+1)
        self.modes=modes

    def evaluate(self, c, jac=False, geometry=False):
        r=self.r;rr=r*r;co=self.ca;si=self.sa;tar=1+(r*self.a)**2
        V=[]
        for axis,(jets,factors) in enumerate(zip(self.jets,self.factors)):
            coeff=c[axis].reshape(-1,self.modes+1)
            values=[]
            for k in range(5 if geometry else 2):
                change=sum((bv@coeff)@av.T for bv,av in factors[k]).ravel()
                if k>=2 and axis<2:change*=r
                values.append(jets[k]+change)
            V.append(np.array(values))
        (vx,wx),(vy,wy),(vz,wz)=[v[:2] for v in V]
        scale=(r/R0)**2
        E=(2*(co*vx+si*vy)+rr*(vx*vx+vy*vy)+vz*vz-self.a**2)/tar
        F=(co*wx+si*wy-si*vx+co*vy+rr*(vx*wx+vy*wy)+vz*wz)/np.sqrt(tar)
        G=2*(-si*wx+co*wy)+rr*(wx*wx+wy*wy)+wz*wz
        out=np.stack([E,F,G])*scale
        if jac:
            jrows=[]
            dv=[co+rr*vx,si+rr*vy,vz];dw=[-si+rr*wx,co+rr*wy,wz]
            for j in range(3):
                blocks=[]
                for a,(v,w,*_) in enumerate(self.op):
                    if j==0:op=v.multiply((2*dv[a]*scale/tar)[:,None])
                    elif j==1:op=(v.multiply((dw[a]*scale/np.sqrt(tar))[:,None])+w.multiply((dv[a]*scale/np.sqrt(tar))[:,None]))
                    else:op=w.multiply((2*dw[a]*scale)[:,None])
                    blocks.append(op)
                jrows.append(hstack(blocks,format='csr'))
            return out,vstack(jrows,format='csr')
        peak=np.abs(out[0]+out[2])/2+np.hypot((out[0]-out[2])/2,out[1])
        idx=int(np.argmax(peak))
        metrics=dict(gram=float(peak[idx]*R0**2),r_at_peak=float(r[idx]),u_at_peak=float(self.u[idx]),
                     components=(np.max(abs(out),axis=1)*R0**2).tolist())
        if geometry:
            v=np.array([co+rr*vx,si+rr*vy,r*vz]).T
            w=np.array([-si+rr*wx,co+rr*wy,r*wz]).T
            n=np.cross(v,w); area=np.linalg.norm(n,axis=1);n/=area[:,None]
            L,M,N=[np.sum(n*np.stack([v[k] for v in V],axis=1),axis=1) for k in (2,3,4)]
            actualE=(v*v).sum(axis=1);actualG=(w*w).sum(axis=1);actualF=(w*v).sum(axis=1)
            gauss=(L*N-M*M)/area**2
            mean=(actualE*N+actualG*L-2*actualF*M)/(2*area**2)
            metrics['curvature']=float((abs(mean)+np.sqrt(np.maximum(0,mean*mean-gauss))).max())
        return out,metrics

def main(args):
    work=args.work.resolve();work.mkdir(parents=True,exist_ok=True)
    blob=args.geometry.read_bytes();assert digest(blob)==EXPECTED_G
    raw=json.loads(blob)['log_bernstein'];cells=[(float(Fraction(a)),float(Fraction(b)),np.array([float(Fraction(v)) for v in x])) for a,b,x in raw]
    assert len(cells)==59 and abs(cells[-1][1]-B)<1e-13
    terms=macro_terms(args.repo,work);lo=-args.width
    assert lo>float(np.log((.295-.245)/.295))+6-B
    breaks=np.linspace(lo,0,args.spans+1)
    knots=np.r_[np.repeat(lo,5),breaks,np.zeros(5)]
    def grid(nr,nt,offset,with_jacobian=False):
        s=np.unique(np.r_[lo,np.array([(l-B) for l,_,_ in cells if l-B>lo]),lo+(-lo)*(np.arange(nr)+offset)/nr,0])
        u=(np.arange(nt)+offset)*np.pi/(2*nt)
        return FieldGrid(s,u,terms,cells,knots,args.modes,with_jacobian)
    g=grid(args.spans*3+2,2*args.modes+7,.41,True);audit=grid(args.spans*9+34,5*args.modes+32,.73)
    c=np.zeros((3,g.n))
    if args.resume:
        raw=np.load(args.resume)
        olds=BSpline(raw['knots'],np.pad(raw['c'].reshape(3,-1,int(raw['modes'])+1).transpose(1,0,2),((3,3),(0,0),(0,0))),5)
        for k in breaks[1:-1]:
            if k not in olds.t: olds=olds.insert_knot(k)
        block=np.zeros((len(knots)-6,3,args.modes+1));assert np.array_equal(olds.t,knots)
        block[:,:,:olds.c.shape[2]]=olds.c;c=block[3:-3].transpose(1,0,2).reshape(c.shape)
    print(json.dumps(dict(initial=audit.evaluate(c,geometry=True)[1],variables=c.size)),flush=True)
    for j in range(args.steps):
        res,J=g.evaluate(c,jac=True);_,old=audit.evaluate(c,geometry=True)
        peak=np.abs(res[0]+res[2])/2+np.hypot((res[0]-res[2])/2,res[1])
        # Mild spatial weighting also fits low-amplitude parts of the annulus.
        w=(np.maximum(.04,peak/peak.max())**.5)/np.maximum(.025,(g.r/R0)**1.25)
        ww=np.r_[w,np.sqrt(2)*w,w]
        JJ=J.multiply(ww[:,None]).tocsr()
        H=(JJ.T@JJ).tocsc();rhs=-JJ.T@(ww*res.ravel())
        scale=np.sqrt(np.maximum(H.diagonal(), args.scale_floor**2))
        I=diags(1/scale);H=I@H@I;rhs=rhs/scale
        accepted=False
        for reg in [args.ridge,10*args.ridge,100*args.ridge,1000*args.ridge]:
            d=spsolve(H+reg*eye(H.shape[0],format='csc'),rhs)/scale
            d=d.reshape(c.shape)
            for alpha in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125]:
                z=c+alpha*d;_,new=audit.evaluate(z,geometry=True)
                if new['gram']<old['gram']*(1-1e-7) and new['curvature']<args.curvature:
                    accepted=True;c=z
                    np.savez(work/args.output,c=c,knots=knots,modes=args.modes)
                    print(json.dumps(dict(step=j+1,alpha=alpha,ridge=reg,**new)),flush=True)
                    break
            if accepted:break
        if not accepted:break
    path=work/args.output
    np.savez(path,c=c,knots=knots,modes=args.modes)
    print(json.dumps(dict(final=audit.evaluate(c,geometry=True)[1],coeff_sha=digest(c.astype('<f8').tobytes()),arch_sha=digest(path.read_bytes()),scope_s=[lo,0])),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ['work','repo','geometry']:p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--resume',type=Path);p.add_argument('--output',default='deep.npz')
    p.add_argument('--width',type=float,default=12);p.add_argument('--spans',type=int,default=32)
    p.add_argument('--modes',type=int,default=3);p.add_argument('--steps',type=int,default=12)
    p.add_argument('--scale-floor',type=float,default=1e-5);p.add_argument('--ridge',type=float,default=3e-7);p.add_argument('--curvature',type=float,default=3.2832691)
    main(p.parse_args())
