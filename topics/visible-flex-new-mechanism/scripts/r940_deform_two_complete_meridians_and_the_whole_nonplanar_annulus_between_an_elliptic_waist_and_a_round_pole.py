"""Physical low-mode changes of a complete sphere with a fixed elliptic waist and small round pole."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.special import comb
from scipy.optimize import least_squares
from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Ellipse,Developed,J,jvars,step

N=10
INITIAL=np.array([
 [4.60,4.15,3.50,2.50,1.65],
 [2.20,3.15,3.10,2.40,1.60],
 [1.60,1.94,2.20,2.44,2.52],
 [1.85,2.60,3.12,3.25,2.72]]).ravel()
START=np.r_[INITIAL,2.55,.36,.35,np.zeros(6)]
LOW=np.r_[np.full(10,.2),np.full(10,.3),1.6,.14,.15,-np.ones(6)*1.25]
HIGH=np.r_[np.full(10,5.8),np.full(10,4.7),3.8,.64,.64,np.ones(6)*1.25]
D_BOUND=10.04
TUBE_R=.1*D_BOUND

def controls(p):
    z=p[:20].reshape(4,5);H,v,t=p[20:23]
    return np.stack([np.r_[np.repeat(4.69,3),z[0],.30+2*t,.30+t,.30],
                     np.r_[np.repeat(1.64,3),z[1],.30+2*t,.30+t,.30],
                     np.r_[.56,.56+v,.56+2*v,z[2],H,H,H],
                     np.r_[.56,.56+v,.56+2*v,z[3],H,H,H]])

def bern(s,k):
    # De Casteljau evaluation avoids the zero-power endpoints in differentiated binomials.
    one=1.-s
    return comb(N,k,exact=True)*(s**k)*(one**(N-k))

def nearworld(E,s,u,p):
    S,U=jvars(s,u);a,b,c=E.a,E.b,E.c
    phi,d,dd=E.arcinv(u)
    angle0=U.lift(phi,d,dd)
    angle=angle0+step(S,.04,.94)*(U-angle0)
    sn,cs=angle.sin(),angle.cos()
    turn=(1-step(S,.04,.63))*c
    vs=((a*sn)**2+(b*cs)**2)**.5
    B=[bern(S,k) for k in range(N+1)]
    P=[sum(cc*bb for cc,bb in zip(row,B)) for row in controls(p)]
    X=(P[0]+turn*(b/vs-1))*cs
    Z=(P[1]+turn*(a/vs-1))*sn
    Y=P[2]*cs**2+P[3]*sn**2
    env=64*S**3*(1-S)**3;cos3=(3*angle).cos();sin3=(3*angle).sin()
    cos4=(4*angle).cos();q=2*S-1
    X+=env*(p[23]+p[24]*q)*cos3
    Z+=env*(p[25]+p[26]*q)*sin3
    Y+=env*(p[27]+p[28]*q)*cos4
    return np.stack([np.stack(w.q,axis=-1) for w in (X,Y,Z)],axis=-1)

class Field:
    def __init__(self,E,s,u):
        S,U=np.broadcast_arrays(s[:,None],u[None,:])
        n0,n1=S.shape;self.s=s;self.u=u
        self.x=nearworld(E,S.ravel(),U.ravel(),START).reshape(n0,n1,6,3)
        # The dependence on all physical parameters is affine; these are exact secants.
        self.b=np.empty((len(START),)+self.x.shape)
        for j in range(len(START)):
            t=START.copy();t[j]+=1.
            self.b[j]=nearworld(E,S.ravel(),U.ravel(),t).reshape(self.x.shape)-self.x
        self.b=self.b.reshape(len(START),-1)
    def get(self,p):
        return self.x+((p-START)@self.b).reshape(self.x.shape)

def staticgeom(w):
    X,R,U,RR,RU,UU=np.moveaxis(w,-2,0)
    g00=(R*R).sum(-1);g01=(R*U).sum(-1);g11=(U*U).sum(-1)
    normal=np.cross(R,U);area=np.linalg.norm(normal,axis=-1)
    normal=normal/np.maximum(area,1e-12)[...,None];det=area**2
    second=[(normal*v).sum(-1) for v in (RR,RU,UU)]
    b00,b01,b11=second
    tr=(b00*g11-2*b01*g01+b11*g00)/np.maximum(det,1e-15)
    kg=(b00*b11-b01*b01)/np.maximum(det,1e-15)
    k=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*kg)))
    # Mirror symmetry fixes the exact mean cross term to zero on the full latitude.
    a,c=g00.mean(axis=1,keepdims=True),g11.mean(axis=1,keepdims=True)
    e0=g00/a-1;e1=g01/np.sqrt(a*c);e2=g11/c-1
    ev=.5*(abs(e0+e2)+np.sqrt((e0-e2)**2+4*e1**2))
    support=(normal*(X-TUBE_R*normal)).sum(-1)
    return ev,k,np.linalg.norm(X,axis=-1),support,area,e0,e1,e2

def axial_lengths(E,G,speed,width=.08):
    u=np.array([0.,np.pi/2]);Ls=np.zeros(2)
    q,weights=np.polynomial.legendre.leggauss(48)
    for lo,hi in [(0.,width),(width,2*width)]:
        vals=(lo+hi)/2+(hi-lo)*q/2
        for l,w in zip(vals,weights):
            amp=1.;grad=0.
            if l>width:
                t=(l-width)/width;amp=1-t**3*(10+t*(-15+6*t))
                grad=-30*t*t*(1-t)**2/width
            d=G.get(np.full(2,l),u)
            vel=np.array([0.,1.,0.])+amp*d[:,1]+grad*d[:,0]
            Ls+=w*(hi-lo)/2*np.linalg.norm(vel,axis=1)
    return Ls+.4+.30

def report(F,Q,p,offset,want_arrays=False):
    w=F.get(p);ev,k,d,sup,a,_,_,_=staticgeom(w)
    v=Q.get(p)[:,:,1,:];l=offset+np.einsum('r,ru->u',Q.weights,np.linalg.norm(v,axis=-1))
    chord=float(np.hypot(4.69,p[20]))
    ans=dict(marked_meridian_lengths=l.tolist(),short_meridian_minus_long_chord=float(l[1]-chord),
          long_minus_short_meridian=float(l[0]-l[1]),long_chord=chord,ordinary_peak=float(ev.max()),
          focus=float(TUBE_R*k.max()),min_sphere_flow_support=float(sup.min()),
          max_twice_world_radius=float(2*d.max()),min_immersion_area=float(a.min()),polar_height=float(p[20]),
          max_minor_radius=float(np.max(np.abs(w[...,0,2]))))
    return (ans,w,ev,k,d,sup) if want_arrays else ans

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());d=np.load(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    E=Ellipse(d['shape']);G=Developed(d['meridian_arclength'],d['angle'],d['position_radial_jet'])
    offset=axial_lengths(E,G,1.)
    q,w=np.polynomial.legendre.leggauss(77)
    Q=Field(E,(q+1)/2,np.array([0.,np.pi/2]));Q.weights=w/2
    F=Field(E,np.linspace(0,1,31),np.linspace(0,np.pi/2,26))
    sf=np.unique(np.r_[np.linspace(0,1,145),(.27+np.arange(128))/128])
    uf=np.unique(np.r_[0,np.pi/2,(np.arange(72)+.331)*np.pi/144])
    tr=Field(E,sf,uf)
    records=[];p=START.copy()
    def save(label):
        rec,world,ev,k,diam,sup=report(tr,Q,p,offset,True);rec['stage']=label
        print('ACTUAL_TWO_MERIDIAN_ANNULUS',json.dumps(rec),flush=True);records.append(rec)
        np.savez_compressed(out/(label+'.npz'),coefficients=p,shape=d['shape'],width=d['width'],
              meridian_parameter=sf,angle=uf,physical_position_six=world,relative_tensor_peak=ev,
              absolute_max_curvature=k,world_radius=diam,radial_flow_support=sup,scalars=list(rec.values())[:0])
        (out/'summary.json').write_text(json.dumps(records,indent=2))
    save('new-physical-initial')
    for i,opts in enumerate(cfg['stages']):
        weights=np.array(opts['weights']);L,kg,dw,sg,gw=weights
        def fun(v):
            W=F.get(v);ev,k,d,sup,aa,e0,e1,e2=staticgeom(W)
            speeds=np.linalg.norm(Q.get(v)[:,:,1,:],axis=-1)
            lens=offset+Q.weights@speeds
            chord=np.hypot(4.69,v[20]);M=np.sqrt(ev.size)
            return np.r_[L*(lens[0]-lens[1]),L*max(0.,chord+.05-lens[1]),
                  kg*np.maximum(0,TUBE_R*k-.976).ravel()/M,
                  kg*.55*max(0,TUBE_R*k.max()-.992),
                  dw*np.maximum(0,2*d-D_BOUND+.025).ravel()/M,
                  dw*.55*max(0,2*d.max()-D_BOUND+.005),
                  sg*np.minimum(0,sup-.05).ravel()/M,sg*.55*min(0,sup.min()-.02),
                  gw*np.stack((e0,e1,e2)).ravel()/M,.12*np.maximum(0,ev-.20).ravel()/M,
                  .015*(v-p)]
        fit=least_squares(fun,p,bounds=(LOW,HIGH),max_nfev=opts['budget'],ftol=1e-9,xtol=2e-10,
                          x_scale='jac',diff_step=3e-5)
        p=fit.x.copy();save('complete-world-'+str(i+1))
if __name__=='__main__':main()
