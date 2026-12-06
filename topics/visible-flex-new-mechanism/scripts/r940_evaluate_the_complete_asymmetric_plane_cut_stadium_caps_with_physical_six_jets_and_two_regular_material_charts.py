"""Full six-jets of a strictly asymmetric cap of the stronger closed stadium.

The original negative belt and controlled return are imported as archived fields
by consumers. This program only evaluates the new cap. Derivatives are in
(alpha,s) with s the physical waist arclength extended to constant radial rays.
A regular Cartesian graph covers the pole. An arbitrary-point evaluator and
the explicit transition into that chart are provided.
"""
from pathlib import Path
from math import comb
import argparse
import json
import hashlib
import numpy as np

B, R = 3.72, .996
EPS, DELTA, LEVEL = 1e-5, .002, 3.77
WALL_END = 1.34
SEAM = np.arctan(WALL_END/B)
MEAN = 1+22*comb(64,32)/2**64
PERIOD = 2*np.pi*MEAN
ORDERS = 2*np.arange(1,33)
COEFFICIENTS = np.array([44*comb(64,32-j)/2**64 for j in range(1,33)])
STRONG = 1+22*np.prod(np.arange(2,65,2)/np.arange(3,66,2))
WEAK = 1+22/65

class Jet:
    """Second order in two independent real coordinates; no numerical differencing."""
    __array_priority__ = 999
    def __init__(self, f, u=0., v=0., uu=0., uv=0., vv=0.):
        self.values = tuple(np.asarray(t) for t in (f,u,v,uu,uv,vv))
    @property
    def f(self):
        return self.values[0]
    def __add__(self, other):
        if not isinstance(other,Jet): other=Jet(other)
        return Jet(*(a+b for a,b in zip(self.values,other.values)))
    __radd__=__add__
    def __neg__(self):
        return Jet(*(-a for a in self.values))
    def __sub__(self, other):
        return self+(-other)
    def __rsub__(self, other):
        return other+(-self)
    def __mul__(self, other):
        if not isinstance(other,Jet): return Jet(*(other*a for a in self.values))
        a,au,av,auu,auv,avv=self.values
        b,bu,bv,buu,buv,bvv=other.values
        return Jet(a*b,au*b+a*bu,av*b+a*bv,auu*b+2*au*bu+a*buu,
                   auv*b+au*bv+av*bu+a*buv,avv*b+2*av*bv+a*bvv)
    __rmul__=__mul__
    def __pow__(self, n):
        if n==0:return Jet(np.ones_like(self.f))
        if n==1:return self
        return self.compose(self.f**n,n*self.f**(n-1),n*(n-1)*self.f**(n-2))
    def compose(self, f, first, second):
        _,u,v,uu,uv,vv=self.values
        return Jet(f,first*u,first*v,first*uu+second*u*u,
                   first*uv+second*u*v,first*vv+second*v*v)
    def __truediv__(self, other):
        if isinstance(other,Jet): return self*other**(-1)
        return self*(1/other)
    def __rtruediv__(self, other):
        return other*self**(-1)
    def sin(self):
        return self.compose(np.sin(self.f),np.cos(self.f),-np.sin(self.f))
    def cos(self):
        return self.compose(np.cos(self.f),-np.sin(self.f),-np.cos(self.f))

def based(t,a,b):
    if isinstance(a,Jet) or isinstance(b,Jet):
        a=a if isinstance(a,Jet) else Jet(a)
        b=b if isinstance(b,Jet) else Jet(b)
        return Jet(*(np.where(t,x,y) for x,y in zip(a.values,b.values)))
    return np.where(t,a,b)

def scalar(a): return a.f if isinstance(a,Jet) else a

def maximum(first,second,width):
    d=first-second
    raw=scalar(d)
    use=np.abs(raw)<width
    # Arguments outside the smoothing interval must never be raised to power 8.
    q=based(use,d/width,0.)
    q2=q*q
    value=width*(35/128+35/16*(q2/2-q2*q2/4+q2**3/10-q2**4/56))
    slope=35/16*(q-q*q2+3*q*q2*q2/5-q*q2**3/7)
    sw=based(use,(1+slope)/2,(raw>=0).astype(float))
    value=based(use,.5*(first+second+value),based(raw>=0,first,second))
    return value,sw

def circle(s,phase):
    """Exact finite Fourier primitive for the physical waist; invert its angle clock."""
    s=np.asarray(s,float)
    unique,idx=np.unique(np.remainder(s,PERIOD),return_inverse=True)
    coeff=COEFFICIENTS*(1-phase+phase*(-1.)**(ORDERS//2))
    lo=np.zeros_like(unique);hi=np.zeros_like(unique)+2*np.pi
    for _ in range(51):
        mid=(lo+hi)/2
        clock=MEAN*mid+np.sum(coeff*np.sin(mid[:,None]*ORDERS)/ORDERS,axis=1)
        lo=np.where(clock<unique,mid,lo);hi=np.where(clock<unique,hi,mid)
    th=(lo+hi)/2
    def sine(k):return np.sin(th[:,None]*k)/k
    def omcos(k):return 2*np.sin(th[:,None]*k/2)**2/k
    x=MEAN*np.sin(th)+np.sum(coeff*(sine(ORDERS-1)+sine(ORDERS+1))/2,axis=1)
    z=-(1-phase)*WEAK-phase*STRONG+MEAN*(1-np.cos(th))+np.sum(
        coeff*(omcos(1-ORDERS)+omcos(1+ORDERS))/2,axis=1)
    ct,st=np.cos(th),np.sin(th)
    radius=1+22*((1-phase)*ct**64+phase*st**64)
    rt=22*64*(-(1-phase)*ct**63*st+phase*st**63*ct)
    def res(a):return np.asarray(a)[idx].reshape(s.shape)
    return tuple(map(res,(x,z,ct,st,1/radius,-rt/radius**3)))

def boundary(s,phase):
    x,z,ct,st,k,ks=circle(s,phase)
    foot=[]; norm=[]
    for p,t,no in ((x,ct,st),(z,st,-ct)):
        foot.append(Jet(p-R*no,0.,(1-R*k)*t,0.,0.,-(1-R*k)*k*no-R*ks*t))
        norm.append(Jet(no,0.,k*t,0.,0.,ks*t-k*k*no))
    support=foot[0]*norm[0]+foot[1]*norm[1]
    return foot,norm,support

def weights(scale,fa,fb,ell):
    old,a=maximum(scale*scale*fa,scale*scale*fb,EPS)
    whole,b=maximum(old,scale*ell,DELTA)
    return whole,a,b

def scale_at(fa,fb,ell):
    a,b,c=scalar(fa),scalar(fb),scalar(ell)
    low=np.zeros_like(a+b+c)
    high=1.000001/np.sqrt(np.maximum(a,b))
    for _ in range(50):
        mid=(high+low)/2
        val,_,_=weights(mid,a,b,c)
        low=np.where(val<1,mid,low);high=np.where(val>=1,mid,high)
    return (low+high)/2

def cap_jets(alpha,s,phase=0.):
    """Return physical outer cap 6-jet, normal and its material curvature data."""
    alpha,s=np.broadcast_arrays(np.asarray(alpha,float),np.asarray(s,float))
    f,n0,sup=boundary(s,phase)
    beta=Jet(alpha,1.); co=beta.cos();si=beta.sin()
    ray=[co*f[0],B*si,co*f[1]]
    fa=co*co;fb=(ray[0]**2+ray[1]**2)/B**2
    ell=(.4*ray[0]+ray[1]+.2*ray[2])/LEVEL
    lam=Jet(scale_at(fa,fb,ell))
    # At the converged scalar root a formal Newton step fixes the first jet,
    # and a second fixes the second jet. The third suppresses rounding error.
    for _ in range(3):
        val,inner,outer=weights(lam,fa,fb,ell)
        deriv=2*lam*(inner*fa+(1-inner)*fb)*outer+(1-outer)*ell
        lam=lam-(val-1)/deriv
    val,inner,outer=weights(lam,fa,fb,ell)
    core=[lam*e for e in ray]
    deda=2*lam*co/sup
    g1=[deda*n0[0],Jet(0.),deda*n0[1]]
    g2=[2*core[0]/B**2,2*core[1]/B**2,Jet(0.)]
    g=[outer*(inner*a+(1-inner)*b)+(1-outer)*k/LEVEL
       for a,b,k in zip(g1,g2,(.4,1.,.2))]
    length=sum(q*q for q in g)**.5
    normal=[q/length for q in g]
    xyz=[p+R*q for p,q in zip(core,normal)]
    jet=np.stack([np.stack(np.broadcast_arrays(*(p.values[i] for p in xyz)),axis=-1)
                  for i in range(6)],axis=-2)
    N=np.stack(np.broadcast_arrays(*(p.f for p in normal)),axis=-1)
    first,second=jet[...,1:3,:],jet[...,3:6,:]
    gram=first@np.swapaxes(first,-1,-2)
    ii=np.einsum('...ij,...j->...i',second,N)
    secondform=np.stack((ii[...,0],ii[...,1],ii[...,1],ii[...,2]),axis=-1).reshape(gram.shape)
    return dict(jets=jet,N=N,G=gram,II=secondform,core=np.stack([p.f for p in core],axis=-1),
            mix=np.stack([inner.f,outer.f],axis=-1),level_error=val.f-1)

def pole_graph(x,z):
    """The fixed regular world (x,z) chart near the upper pole, also valid at x=z=0."""
    x,z=np.broadcast_arrays(x,z); b=B+R
    y=np.sqrt(b*b-x*x)
    X=np.stack((x,y,z),axis=-1)
    def vec(a,b,c):return np.stack(np.broadcast_arrays(a,b,c,x)[0:3],axis=-1)
    jets=np.stack((X,vec(1.,-x/y,0.),vec(0.,0.,1.),vec(0.,-b*b/y**3,0.),
                   vec(0.,0.,0.),vec(0.,0.,0.)),axis=-2)
    N=vec(x/b,y/b,0.)
    return jets,N

def actual_args(alpha,s,phase):
    x,z,ct,st,_,_=circle(s,phase); x=x-R*st;z=z+R*ct
    ca=np.cos(alpha);sy=B*np.sin(alpha)
    a=ca*ca; b=((ca*x)**2+sy*sy)/B**2; ell=(.4*ca*x+sy+.2*ca*z)/LEVEL
    lam=scale_at(a,b,ell); old,_=maximum(lam*lam*a,lam*lam*b,EPS)
    return (lam*lam*(a-b))/EPS,(old-lam*ell)/DELTA

def transition_nodes(s,phase):
    """Resolve each actual smoothing branch separately along each true core ray."""
    s=np.asarray(s); screen=np.linspace(SEAM,np.pi/2-.002,115)
    a0,b0=actual_args(screen[:,None],s[None,:],phase)
    aa=[];ss=[];families=[];levels=[]
    for which,initial in enumerate((a0,b0)):
        for level in (-1.03,-.82,-.5,-.15,0.,.15,.5,.82,1.03):
            a=initial[:-1]-level;b=initial[1:]-level
            row,idx=np.where(a*b<0)
            if not len(row):continue
            w=s[idx];lo,hi=screen[row],screen[row+1]
            sign0=np.sign(a[row,idx])
            for _ in range(32):
                mid=(lo+hi)/2;val=actual_args(mid,w,phase)[which]-level
                mask=val*sign0>0
                lo=np.where(mask,mid,lo);hi=np.where(mask,hi,mid)
            aa.extend((lo+hi)/2);ss.extend(w);families.extend([which]*len(w));levels.extend([level]*len(w))
    return np.array(aa),np.array(ss),np.array(families),np.array(levels)

def evaluate_in_chunks(alpha,s,phase):
    alpha,s=np.broadcast_arrays(alpha,s);shape=alpha.shape
    a=alpha.ravel(); sl=s.ravel(); result={}
    for i in range(0,len(a),4096):
        data=cap_jets(a[i:i+4096],sl[i:i+4096],phase)
        for name,values in data.items():
            result.setdefault(name,[]).append(values)
    return {name:np.concatenate(vals).reshape(shape+vals[0].shape[1:]) for name,vals in result.items()}

def statistics(data):
    J,N,G,ii=[data[n] for n in ('jets','N','G','II')];gdet=np.linalg.det(G)
    if np.any(gdet<=0) or np.any(~np.isfinite(J)):raise ValueError('singular material chart')
    op=np.linalg.solve(G,ii)
    mean=np.trace(op,axis1=-2,axis2=-1)/2
    gauss=np.linalg.det(op)
    radical=np.sqrt(np.maximum(0,mean*mean-gauss))
    return dict(minimum_area=float(np.sqrt(gdet).min()),maximum_abs_curvature=float(
        np.maximum(np.abs(mean+radical),np.abs(mean-radical)).max()),
        minimum_gauss=float(gauss.min()),support_min=float(np.sum(J[...,0,:]*N,axis=-1).min()),
        implicit_level_error=float(np.max(abs(data['level_error']))))

def rest_seam(s,phase):
    x,z,ct,st,k,_=circle(s,phase)
    zero=np.zeros_like(s)
    N=np.stack((st,zero,-ct),axis=1);T=np.stack((ct,zero,st),axis=1);ey=np.broadcast_to([0.,1.,0.],T.shape)
    X=np.stack((x,zero+WALL_END,z),axis=1)
    speed=B/np.cos(SEAM)**2
    return np.stack((X,speed*ey,T,2*speed*np.tan(SEAM)*ey,T*0.,-k[:,None]*N),axis=1),N

def top_transition(phase):
    # Both descriptions of the pole-overlap give physical positions and normals.
    s=np.linspace(0,PERIOD,37,endpoint=False)
    beta=np.pi/2-.003
    d=cap_jets(beta,s,phase)
    x,y,z=d['jets'][:,0].T
    top,normal=pole_graph(x,z)
    # Chain the regular Cartesian chart back to the native polar jet.
    j=d['jets']; du,dv=j[:,1],j[:,2]; u=np.stack((du[:,0],du[:,2]),axis=1);v=np.stack((dv[:,0],dv[:,2]),axis=1)
    dp=np.stack((top[:,1],top[:,2]),axis=1)
    JJ=[top[:,0],np.einsum('ni,nij->nj',u,dp),np.einsum('ni,nij->nj',v,dp)]
    for col,a,b in ((3,u,u),(4,u,v),(5,v,v)):
        ac=j[:,col][:,[0,2]]
        JJ.append(np.einsum('ni,nij->nj',ac,dp)+(a[:,0]*b[:,0])[:,None]*top[:,3])
    return float(abs(np.stack(JJ,axis=1)-j).max()),float(abs(normal-d['N']).max())

def curvature_witness(phase=0.):
    # For the intrinsic obstruction use phase zero only. Solve the true waist
    # foot_x=1.4 on the lower (negative-z) branch.
    low=0.;high=PERIOD/4
    for _ in range(51):
        s=(low+high)/2
        x,z,ct,st,_,_=circle(np.array([s]),phase)
        if x[0]-R*st[0]<1.4:low=s
        else:high=s
    s=(low+high)/2;x,z,ct,st,_,_=circle(np.array([s,s+PERIOD/2]),phase)
    fx,fz=x-R*st,z+R*ct
    old=np.sqrt(B*B*(1-EPS)-fx*fx)
    onset=LEVEL*(1-DELTA)-.4*fx-.2*fz
    # The first point lies inside the new smoothing zone; the paired negative
    # ray is still on the original cylinder at the same old vertical coordinate.
    yref=onset[0]+LEVEL*DELTA/2
    alpha=np.arctan(yref/B)*np.ones(2);d=cap_jets(alpha,np.array([s,s+PERIOD/2]),phase)
    Kg=np.linalg.det(d['II'])/np.linalg.det(d['G'])
    return dict(s=[s,s+PERIOD/2],foot_x=fx.tolist(),foot_z=fz.tolist(),
                old=old.tolist(),cut=onset.tolist(),sample_K=Kg.tolist(),sample_mix=d['mix'].tolist())

def main(out,n):
    out.mkdir(exist_ok=True,parents=True)
    report=[]
    phases=[0.,.25,.5,.75,.95]
    for i,phase in enumerate(phases):
        s=np.arange(n)*PERIOD/n
        aa=np.linspace(SEAM,np.pi/2-.002,81)
        data=evaluate_in_chunks(aa[:,None],s[None,:],phase)
        sj,sn=rest_seam(s,phase)
        mseam=np.max(abs(data['jets'][0]-sj),axis=(0,2))
        nseam=np.max(abs(data['N'][0]-sn))
        seam_reg=top_transition(phase)
        if max(mseam)>1e-8 or nseam>1e-8 or max(seam_reg)>1e-8:
            raise ValueError(('physical seam or pole chart',mseam,nseam,seam_reg))
        archive=dict(s=s,alpha=aa,phase=phase,angular_period=PERIOD,seam_y=WALL_END,
                jet_order=np.array(['X','X_alpha','X_s','X_alphaalpha','X_alphas','X_ss']),
                material_chart=np.array('alpha,s'),**data)
        np.savez_compressed(out/f'cut-cap-{i}-rectangular.npz',**archive)
        a,w,family,level=transition_nodes(s[::2],phase)
        trans=evaluate_in_chunks(a,w,phase)
        np.savez_compressed(out/f'cut-cap-{i}-actual-transitions.npz',alpha=a,s=w,phase=phase,
                            family=family,smoothing_level=level,**trans)
        p=np.linspace(-.025,.025,19)
        x,z=np.meshgrid(p,p,indexing='ij')
        jp,npole=pole_graph(x,z)
        first,second=jp[...,1:3,:],jp[...,3:6,:]
        g=first@np.swapaxes(first,-1,-2)
        b=np.einsum('...ij,...j->...i',second,npole)
        np.savez_compressed(out/f'cut-cap-{i}-pole.npz',x=x,z=z,jets=jp,N=npole,G=g,
                     II=np.stack((b[...,0],b[...,1],b[...,1],b[...,2]),axis=-1).reshape(g.shape),
                     jet_order=np.array(['X','X_x','X_z','X_xx','X_xz','X_zz']))
        row=dict(phase=phase,regular=statistics(data),transition=statistics(trans),
                 transition_points=len(a),six_seam=list(map(float,mseam)),
                 seam_normal=float(nseam),regular_pole_transition=seam_reg)
        report.append(row);print('REAL_STRONGCUT_CAP',json.dumps(row),flush=True)
    total=dict(caps=report,intrinsic_halfturn_witness=curvature_witness(),
               source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'strongcut-summary.json').write_text(json.dumps(total,indent=2))
    print('ACTUAL_HALF_TURN_WITNESS',json.dumps(total['intrinsic_halfturn_witness']),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,required=True);parser.add_argument('--angular',type=int,default=384)
    args=parser.parse_args();main(args.out,args.angular)
