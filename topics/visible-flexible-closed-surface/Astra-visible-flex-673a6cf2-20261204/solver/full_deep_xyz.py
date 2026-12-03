"""Fixed native/log metric, independent Cartesian splines across the full active deep disk."""
import argparse
from fractions import Fraction
import gzip
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, diags, eye, hstack, kron, vstack
from scipy.sparse.linalg import spsolve
from deep_xyz import B,K,R,R0, EXPECTED_G, angular_term, digest, macro_terms, slope

FLAT = -B+np.log((R-float(.245))/R)
UPPER = -11.
LENGTH = UPPER-FLAT
METADATA = '83c321766e4a46dca66d1381ebacf16aebb0b3ab7de291c1460ae2d1b8861c64'
TEMPLATE = '8fdc2923a5602a04808bf176fc5016e4d788a418911c108a6b2f547a493fdaad'
OUTER = 'd62f5a4023b5b695094ce2fa9406f79ba605188980c65ceaa87b031c047b17b9'

def native_samples(meta_path,template_path):
    blob=meta_path.read_bytes();assert digest(blob)==METADATA
    q=json.loads(gzip.decompress(blob));b=template_path.read_bytes();assert digest(b)==TEMPLATE
    assert q['scope']['M']==32 and q['scope']['stageCount']==1152
    stage=[]
    for st in q['stages']:
        c=np.frombuffer(b,'<f8',count=44*st['npoints'],offset=st['initialOffset']+66*8).reshape(-1,44)
        assert digest(c.tobytes())==st['coefficients_sha256']
        raw_radius=np.cbrt(c[:,0]);physical_slope=np.sqrt(c[:,5])
        unscaled_slope=physical_slope/q['physicalParameters']['physicalSlopeFactor']
        stage.append(np.array([-B+np.log(raw_radius/R), float(1.1)*unscaled_slope/raw_radius]).T)
    return stage

def angular(u,axis,modes):
    k=np.arange(modes+1)*2+(axis<2)
    trig=np.sin if axis==1 else np.cos
    return [trig(u[:,None]*k+j*np.pi/2)*k**j for j in range(3)]

def splines(knots,x,length=1):
    t=BSpline(knots,np.eye(len(knots)-6),5,extrapolate=False)
    return [csr_matrix(np.nan_to_num(t(x,nu=j)[:,3:-3])/length**j) for j in range(3)]

def operators(bs,ang,p):
    b,d,dd=bs;a,h,hh=ang
    return [[(p*b+d,a)],[(b,h)],[(p*(p-1)*b+(2*p-1)*d+dd,a)],
            [((p-1)*b+d,h)],[(p*b+d,a),(b,hh)]]

def applied(factors,c):
    return np.array([sum((x@c)@A.T for x,A in row).ravel() for row in factors])

def ramp(s):
    v=np.clip((s-FLAT)/6,0,1)
    return v**3*(10-15*v+6*v**2),5*v*v*(1-v)**2

class Grid:
    def __init__(self,s,a,u,terms,outer,knots,modes,with_jac=False):
        self.s=s;self.r=R0*np.exp(np.repeat(s,len(u)));self.a=np.repeat(a,len(u))
        self.u=np.tile(u,len(s));self.cos=np.cos(self.u);self.sin=np.sin(self.u)
        H,Hs=ramp(np.repeat(s,len(u)));self.base=[];self.ops=[];self.J=[]
        inner_bs=splines(knots,(s-FLAT)/LENGTH,LENGTH);self.modes=modes
        outer_bs=splines(outer['knots'],s)
        self.nc=inner_bs[0].shape[1]
        for i,p in enumerate((3,3,2)):
            v=np.zeros_like(self.r);w=v.copy()
            for x,y,c in terms[i]:
                n=x+y
                if n<p:continue
                A,D,_=angular_term(x,y,self.u)
                f=c*self.r**(n-p)
                v+=(H*n+Hs)*f*A;w+=H*f*D
            if i==2:
                # T=P-X_rot_macro; int_0^r w_macro normalized by r^2.
                z=(self.r/R)**2
                fw=K*(1-2*z/3+z*z/5);fZ=K*(.5-z/6+z*z/30)
                v+=H*fw+Hs*fZ-self.a
            j=operators(outer_bs,angular(u,i,int(outer['modes'])),p)
            self.base.append(np.array([v,w])+applied(j[:2],outer['c'][i].reshape(-1,int(outer['modes'])+1)))
            self.ops.append(operators(inner_bs,angular(u,i,modes),p))
            if with_jac:
                self.J.append([kron(x,A,format='csr') for [(x,A)] in self.ops[-1][:2]])
    def values(self,c,jac=False):
        vv=[z+applied(op[:2],a) for z,op,a in zip(self.base,self.ops,c)]
        (vx,wx),(vy,wy),(vz,wz)=vv
        r=self.r;rr=r*r;co=self.cos;si=self.sin;a=self.a
        d=1+(r*a)**2
        B00=(2*(co*vx+si*vy)+rr*(vx*vx+vy*vy)+(vz-a)*(vz+a))/d
        B01=(co*wx+si*wy-si*vx+co*vy+rr*(vx*wx+vy*wy)+vz*wz)/np.sqrt(d)
        B11=2*(-si*wx+co*wy)+rr*(wx*wx+wy*wy)+wz*wz
        res=np.stack((B00,B01,B11))
        if jac:
            d0=[co+rr*vx,si+rr*vy,vz];d1=[-si+rr*wx,co+rr*wy,wz]
            rows=[[],[],[]]
            for j,(v,w) in enumerate(self.J):
                rows[0].append(v.multiply((2*d0[j]/d)[:,None]))
                rows[1].append(v.multiply((d1[j]/np.sqrt(d))[:,None])+w.multiply((d0[j]/np.sqrt(d))[:,None]))
                rows[2].append(w.multiply((2*d1[j])[:,None]))
            return res,vstack([hstack(row) for row in rows],format='csr')
        peaks=np.abs(B00+B11)/2+np.hypot((B00-B11)/2,B01)
        rms=np.sqrt(np.mean(B00**2+2*B01**2+B11**2))
        native=np.repeat(self.s<=-B+1e-12,len(self.u)//len(self.s))
        return dict(rms=float(rms),norm_max=float(peaks.max()),native_rms=float(np.sqrt(np.mean((B00**2+2*B01**2+B11**2)[native]))),native_max=float(peaks[native].max()),relative_max=float((peaks*rr).max()))

def sample(stage,cells,n,offset,nt,perstage):
    native=np.vstack([q[np.minimum(len(q)-1,((np.arange(perstage)+offset)*len(q)/perstage).astype(int))] for q in stage])
    native=np.vstack([[FLAT,0],native])
    mesh=np.linspace(-B,UPPER,n+1)
    s=np.unique(np.r_[mesh[:-1]+np.diff(mesh)*offset,UPPER,[x-B for x,_,_ in cells if x-B<UPPER]])
    values=np.vstack([native,np.array([s,slope(cells,s)[0]]).T])
    return values[:,0],values[:,1],(np.arange(nt)+offset)*np.pi/(2*nt)

def inner_knots(n):
    # Local breaks in the short original native region and H transition as well
    # as the broad logarithmic region. Each doubled layer contains the previous.
    q=np.r_[np.linspace(0,(-B-FLAT)/LENGTH,n+1),np.linspace((-B-FLAT)/LENGTH,6/LENGTH,n+1)[1:],np.linspace(6/LENGTH,1,4*n+1)[1:]]
    return np.r_[np.zeros(5),q,np.ones(5)]

def nested(raw,knots,modes):
    old=np.array(raw['inner_c']);m=int(raw['inner_modes'])
    old=BSpline(raw['inner_knots'],np.pad(old.reshape(3,-1,m+1).transpose(1,0,2),((3,3),(0,0),(0,0))),5)
    for x in np.unique(knots)[1:-1]:
        if x not in old.t:old=old.insert_knot(x)
    assert np.array_equal(old.t,knots)
    c=np.zeros((3,len(knots)-12,modes+1))
    c[:,:,:m+1]=old.c[3:-3].transpose(1,0,2)
    return c

def main(a):
    work=a.work.resolve()
    blob=a.geometry.read_bytes();assert digest(blob)==EXPECTED_G
    cells=[(float(Fraction(l)),float(Fraction(h)),np.array([float(Fraction(x)) for x in v])) for l,h,v in json.loads(blob)['log_bernstein']]
    outer=np.load(a.outer);assert digest(outer['c'].astype('<f8').tobytes())==a.expected_outer_sha
    terms=macro_terms(a.repo.resolve(),work)
    stage=native_samples(a.meta,a.native)
    knots=inner_knots(a.spans);m=a.modes
    ss,aa,uu=sample(stage,cells,24*a.spans,.41,2*m+5,1)
    chunks=np.array_split(np.arange(len(ss)),1 if a.spans<=4 else 12)
    training=[Grid(ss[ids],aa[ids],uu,terms,outer,knots,m,True) for ids in chunks]
    check=Grid(*sample(stage,cells,96*a.spans,.73,4*m+9,2),terms,outer,knots,m)
    c=np.zeros((3,training[0].nc,m+1)) if a.resume is None else nested(np.load(a.resume),knots,m)
    zero=np.zeros_like(c)
    old=check.values(c)
    print(json.dumps(dict(variables=c.size,source=check.values(zero),start=old)),flush=True)
    for iteration in range(a.steps):
        # Accumulate small radial blocks of the same normal equations.
        # Compact support prevents large temporary sparse row stacks.
        H=0;rhs=0
        for train in training:
            res,J=train.values(c,True)
            weights=np.where(np.repeat(train.s<=-B+1e-12,len(train.u)//len(train.s)),.6,1)
            ww=np.r_[weights,np.sqrt(2)*weights,weights]; JJ=J.multiply(ww[:,None]).tocsr()
            H=H+(JJ.T@JJ).tocsc();rhs=rhs-(JJ.T@(res.ravel()*ww))
            del J,JJ
        diag=np.sqrt(np.maximum(H.diagonal(),1));D=diags(1/diag);rhs=rhs/diag
        dz=(spsolve(D@H@D+a.ridge*eye(H.shape[0],format='csc'),rhs)/diag).reshape(c.shape)
        accepted=False
        for alpha in (1,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625):
            trial=c+alpha*dz
            from certify_full_deep import correction_bounds
            bounds=correction_bounds(knots,trial,m,LENGTH,True)
            if bounds['hessian_op_upper']>a.trust:continue
            new=check.values(trial)
            if new['rms']<old['rms'] and new['native_rms']<old['native_rms'] and new['norm_max']<=old['norm_max']*1.00001:
                old=new;c=trial;accepted=True
                print(json.dumps(dict(step=iteration+1,alpha=alpha,**new,**bounds)),flush=True)
                break
        if not accepted:break
    dst=work/a.output
    np.savez(dst,c=outer['c'],knots=outer['knots'],modes=outer['modes'],inner_c=c.reshape(3,-1),inner_knots=knots,inner_modes=m,inner_upper_s=UPPER)
    print(json.dumps(dict(final=check.values(c),parent_outer_sha=a.expected_outer_sha,coeff_sha=digest(c.astype('<f8').tobytes()),arch_sha=digest(dst.read_bytes()))),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('work','repo','geometry','outer','meta','native'):p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--output',default='full-deep.npz');p.add_argument('--resume',type=Path)
    p.add_argument('--spans',type=int,default=4);p.add_argument('--modes',type=int,default=2);p.add_argument('--steps',type=int,default=4)
    p.add_argument('--ridge',type=float,default=1e-4);p.add_argument('--trust',type=float,default=.075)
    p.add_argument('--expected-outer-sha',default=OUTER)
    main(p.parse_args())
