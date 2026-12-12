"""Enclose positive Gauss mass over whole physical sections and its correlated change along a coefficient segment."""
from fractions import Fraction
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from numba import njit
import r940_certify_the_complete_normal_tube_of_the_nine_profile_hersch_world_with_exact_degree_eight_time_controls as engine
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass
from r940_enclose_both_integrals_and_the_scale_and_offset_over_every_time_of_the_analytic_spheres import WorldGrid,sm,dy,dot,legendre

def weight(t):
    t=Fraction(t);q=4*t*(1-t)
    return [1-t,t,q,q*(2*t-1),q*q]
def coeffs(P,t):
    w=weight(t)
    return [sum((arb(b.numerator)/b.denominator)*dy(float(x)) for b,x in zip(w,row)) for row in P.T]
def fields(axes,coeff):
    out=np.zeros((16,16,len(coeff),6));axes=[[dy(a) for a in v] for v in axes];cc=list(zip(*coeff))
    for j in range(16):
        a=arb.pi()*j/8;st,ct=a.sin(),a.cos()
        for k in range(16):
            b=arb.pi()*k/8;sf,cf=b.sin(),b.cos()
            n=(st*cf,st*sf,ct);E=(ct*cf,ct*sf,-st);F=(-sf,cf,arb(0));Y=[[arb(0)]*6 for _ in coeff]
            for i,(ax,cs) in enumerate(zip(axes,cc)):
                z=dot(n,ax);p,q,h=legendre(int(np.sqrt(i)),z);x=dot(E,ax);y=dot(F,ax);s=p-q*z
                fe=(p,q*x,q*y,s+h*x*x,h*x*y,s+h*y*y)
                for row,c in zip(Y,cs):
                    for l in range(6):row[l]+=c*fe[l]
            for l,row in enumerate(Y):out[j,k,l]=[sm(v) for v in row]
    assert np.max(abs(out))<4;return out

@njit
def immersion(X,M,h,sc,off):
    n=X.shape[1]//2;minarea=1e20;support=1e20
    for i in range(n):
        for j in range(2*n):
            _,v,_,_=mass.cell(X,i,j,M,h,False)
            u,p,q,a,b,c=v
            sq=mass.add(mass.add(mass.sq(u),mass.sq(p)),mass.sq(q));assert u[0]>.085
            inv=mass.outward(1/sq[1],1/sq[0]);w=mass.outward(np.sqrt(sq[0]),np.sqrt(sq[1]))
            pu=mass.mul(a,mass.sq(p));pq=mass.scale(mass.mul(b,mass.mul(p,q)),2.)
            T=mass.sub(mass.add(a,c),mass.mul(inv,mass.add(mass.add(pu,pq),mass.mul(c,mass.sq(q)))))
            A0=mass.mul(w,mass.outward(u[1]**-3,u[0]**-3));trden=mass.mul(T,mass.outward(u[1]**-2,u[0]**-2))
            ga=mass.mul(mass.mul(u,mass.det(v)),mass.outward(sq[1]**-1.5,sq[0]**-1.5))
            A=mass.add(mass.add(mass.mul(mass.sq(sc),A0),mass.mul(mass.mul(sc,off),trden)),mass.mul(mass.sq(off),ga))
            hs=mass.add(mass.mul(sc,mass.outward(1/w[1],1/w[0])),off)
            minarea=min(minarea,A[0]);support=min(support,hs[0])
    return minarea,support

def box(a):return (float(a.lower())-2e-12,float(a.upper())+2e-12)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    def get(f):return np.load(next(root.rglob(f)))
    six=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    two=get('actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz')
    worlds=[six['physical'],two['physical']];labels=['original-six','two-normal-steps']
    if cfg.get('include_joint'):
        joint=get('actual-global-sphere-after-joint-positive-mass-normal-loop-and-marked-constraints.npz')
        assert np.array_equal(joint['original'],worlds[-1])
        if not np.array_equal(joint['physical'],worlds[-1]):
            worlds.append(joint['physical']);labels.append('joint-mass-normal')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    rd=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    F=mass.build_samples(six['axes'],old['coeff'][[0]])[:,:,0]
    (A0,M0),_,_=engine.initial.price.true_moments(F);ref=M0*M0-4*arb.pi()*A0;fixed=dy(float(bal['offset']))+dy(float(rd['offset']))
    report=[]
    for t in cfg['times']:
        cc=[coeffs(z,t) for z in worlds];diff=[[a-b for a,b in zip(cc[i+1],cc[i])] for i in range(len(cc)-1)]
        F=fields(six['axes'],cc+diff);ends=[]
        for j in range(len(cc)):
            (A,M),_,_=engine.initial.price.true_moments(F[:,:,j]);scale=(ref/(M*M-4*arb.pi()*A)).sqrt();off=fixed+(M0-scale*M)/(4*arb.pi())
            ends.append((box(scale),box(off)))
        for n in cfg['grids']:
            wl=[];wr=[];hh=arb.pi()/(2*n)
            for i in range(n):
                a=arb.pi()*i/n;b=arb.pi()*(i+1)/n;s=(b.sin()-a.sin())/(b-a)
                for ls,v in ((wl,hh*(a.cos()-s)),(wr,hh*(s-b.cos()))):
                    x=sm(v);assert abs(v-dy(x))<arb('3e-16')*v;ls.append(x)
            wl=np.array(wl);wr=np.array(wr);h=np.pi/n;rule=WorldGrid.axes(None,2*n,False,False)
            V=[mass.grid(F[:,:,i],rule) for i in range(F.shape[2])];M=[mass.bounds(x,n) for x in V]
            zero=np.zeros_like(V[0]);zm=mass.bounds(zero,n);rows=[];sens=[]
            for j in range(len(cc)):
                a,b,k,l=mass.mass_center(V[j],M[j],h,wl,wr);v,s=immersion(V[j],M[j],h,*ends[j]);assert v>0 and s>0
                rows.append([labels[j],a,b,v,s,int(k),int(l)])
            for j in range(len(cc)-1):
                k=len(cc)+j
                # At parameter a in [0,1], the exact negative-part derivative belongs to this interval, including zero-crossing cells.
                a,b,_,_=mass.slope_bounds(V[j],zero,V[k],M[j],zm,M[k],h,wl,wr,0.,.5,.5)
                sens.append([labels[j],labels[j+1],a,b])
            report.append(dict(t=t,n=n,sections=rows,changes=sens))
            print('DIRECTED TRUE POSITIVE GAUSS MASSES AND FINITE CHANGES',json.dumps(report[-1]),flush=True)
            (out/'directed-gauss-masses-and-correlated-physical-shape-changes.json').write_text(json.dumps(report))
if __name__=='__main__':main()
