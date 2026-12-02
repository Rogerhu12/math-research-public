"""Directed whole-cell Darboux, rotation and closed Cartesian Gram estimates for a C3 Fourier/septic annulus."""
import argparse
import ctypes
import functools
import json
import math
import subprocess
import tempfile
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from keep_characteristic_windows import CAP, metric as interval_metric, qround
from keep_codazzi_collar import en, root, sha
from keep_quintic_residual import Polynomial as P, metric as polynomial_metric

PI = Q(355, 113)
INNER = Q(9, 500)


def load_product():
    tmp = tempfile.TemporaryDirectory()
    libpath = Path(tmp.name) / 'metric-prod.so'
    src = Path(__file__).with_name('keep_kronecker_product.c')
    subprocess.run(['cc','-O2','-fPIC','-shared',str(src),'-lgmp','-o',str(libpath)],check=True)
    mul=ctypes.CDLL(str(libpath)).keep_unsigned_product
    mul.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_size_t]
    mul.restype=ctypes.c_int
    def exact(x,y):
        ax,ay=abs(x),abs(y); bx=ax.to_bytes(1+ax.bit_length()//8,'little'); by=ay.to_bytes(1+ay.bit_length()//8,'little')
        n=len(bx)+len(by);out=ctypes.create_string_buffer(n)
        assert mul(bx,len(bx),by,len(by),out,n)==1
        z=int.from_bytes(out.raw,'little');return -z if (x<0)!=(y<0) else z
    P.product=staticmethod(exact)
    return tmp


def radial_data(field,geometry):
    r=np.array(field['radial'],dtype=float); nr,nt=field['nr'],field['nt']
    assert len(r)==nr+1 and nt%4==0 and np.all(np.diff(r)>0)
    raw=np.array(field['values'],dtype=float).reshape(nr+1,nt)
    cos=np.fft.rfft(raw,axis=1).real[:,::2]/nt
    cos[:,-1]/=2
    # These single rounded coefficient choices define the candidate. The proofs treat every saved word as exact.
    jet=np.empty((len(r),4,cos.shape[1]));jet[:,0]=cos
    for i in range(nr+1):
        ids=np.arange(7)+min(max(i-3,0),len(r)-7);width=r[ids[-1]]-r[ids[0]];x=(r[ids]-r[i])/width
        for j in range(1,4):
            target=np.zeros(7);target[j]=math.factorial(j)/width**j
            weights=np.linalg.solve(np.vander(x,7,increasing=True).T,target)
            jet[i,j]=weights@cos[ids]
    cuts={INNER,Q('0.2566'),*[Q(v) for _,l,h,_ in geometry['macro_affine']['windows'] for v in (l,h)]}
    exact_radius={float(z):z for z in cuts}
    rr=[exact_radius.get(float(z),Q(float(z))) for z in r]
    assert rr[0]==INNER and rr[-1]==Q('0.2566') and all(q in rr for q in cuts if rr[0]<q<rr[-1])
    return rr,jet


def hermite(rr,jets,i):
    # Coefficient at both angular signs; the stored nonnegative modes are complex Fourier amplitudes.
    h=rr[i]-rr[i+1];d=jets.shape[-1];V=[]
    for ix in (i+1,i):
        for k in range(4):
            v=[Q(z)*h**k/math.factorial(k) for z in jets[ix,k]]
            V.append(list(reversed(v[1:]))+v)
    V=np.array(V,dtype=object)
    diff=np.array([V[4+j]-sum(math.comb(l,j)*V[l] for l in range(j,4)) for j in range(4)],dtype=object)
    inv=np.array([[35,-15,5,-1],[-84,39,-14,3],[70,-34,13,-3],[-20,10,-4,1]],dtype=object)
    assert np.array_equal(np.array([[math.comb(l,j) for l in range(4,8)] for j in range(4)],dtype=object)@inv,np.eye(4,dtype=int))
    return P.init(np.concatenate([V[:4],inv@diff]))


@functools.lru_cache(None)
def bernstein_matrix(degree):
    den=math.lcm(*(math.comb(degree,j) for j in range(degree+1)))
    mat=np.array([[math.comb(i,j)*(den//math.comb(degree,j)) if j<=i else 0 for j in range(degree+1)] for i in range(degree+1)],dtype=object)
    return mat,den


def bernstein(p):
    t,den=bernstein_matrix(len(p.a)-1)
    return t@p.a[:,p.m:], den*p.d


def cell_norm(p):
    a,den=bernstein(p);return Q(max(np.abs(a[:,0])+2*np.abs(a[:,1:]).sum(axis=1)),den)


def constant_value(p,t):
    return P(p.a.sum(axis=0,keepdims=True) if t==1 else p.a[0:1],p.d,p.phase)


def constant_norm(p):
    assert len(p.a)==1
    return Q(np.abs(p.a).sum(),p.d)


def spin_at_start(r,E,U,Ft,Ftt):
    ee=Q(E.a[0,0],E.d);one=P.init([[1]])
    u=r*r*(U*U*(1/ee)+Ft*Ft);s=(r*r)*(Ft*Ft);g=(r*r)*(U*Ftt)
    x,y=constant_norm(u),constant_norm(s)
    assert max(x,y)<Q(1,50)
    b,d,ub,sb=one,one,one,one
    for j in range(1,5):
        ub,sb=ub*u,sb*s
        b=b+ub*Q(math.comb(2*j,j),4**j);d=d+sb
    # 1+g/(1-s) is the angular numerator. All sums are finite exact products.
    num=one+g*d;Z=b*num;mean=Q(Z.a[0,Z.m],Z.d)
    err=x**5/(1-x)*(1+constant_norm(g)/(1-y))+constant_norm(b)*constant_norm(g)*y**5/(1-y)
    assert mean>err
    return ((mean-err)/root(ee,True)-1,(mean+err)/root(ee)-1)


def original_numerator(r,E,p,f,h):
    fr=f.dx()*(1/h);frr=fr.dx()*(1/h);rr=r*r
    U=2*f+r*fr;A=rr*frr+4*r*fr+2*f
    T=f.da();V=T.da();C=(f+r*fr).da()
    # This signed cancellation eliminates the U^2 terms from det(H)-qD/r^2.
    N=(E*rr)*(A*V-C*C)+rr*(A*U)+(p*rr)*(T*T-U*V)-p
    return N,U,T,V


def main(args):
    tmp=load_product();doc=json.loads(args.field.read_text());g=json.loads(args.geometry.read_text())
    assert sha(args.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    rr,jet=radial_data(doc['field'],g); np.savez_compressed(args.jet_out,r=np.array(list(map(str,rr))),j=jet)
    raw=json.loads(args.raw.read_text());R,W=[Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex')]
    assert R==Q(float(.295))
    wins=[(k,Q(l),Q(h),Q(v)) for k,l,h,v in g['macro_affine']['windows']]
    peaks={};history=[];slo=shi=Q(0);Ncells=len(rr)-1 if args.count is None else args.count
    for i in range(Ncells):
        lo,hi=rr[i:i+2];h=lo-hi;f=hermite(rr,jet,i);r,E,p=polynomial_metric(R,W,wins,lo,hi)
        N,U,T,V=original_numerator(r,E,p,f,h)
        b,den=bernstein(N);babs=np.abs(b)
        m=N.m;weights=np.array([0,*[math.lcm(*range(1,m+1))//j for j in range(1,m+1)]],dtype=object)
        kw=math.lcm(*range(1,m+1))
        NN=Q(max(babs[:,0]+2*babs[:,1:].sum(axis=1)),den)
        N0=Q(max(babs[:,0]),den);prim=Q(max(babs@weights),den*kw)
        nv=cell_norm(U);nt=cell_norm(T)
        w,_,_,_=interval_metric(R,W,wins,lo,hi)
        assert w.l>0
        Elo,Ehi=1+Q(w.l,CAP)**2,1+Q(w.r,CAP)**2
        S=hi*hi*(nv*nv/Elo+nt*nt);et=hi*hi*nt*nt
        assert S<Q(1,2)
        tail=1/root((1-S)**3)-1
        top=1/(lo*root(Elo**3));low=1/(hi*root(Ehi**3,True))
        if i==0:slo,shi=spin_at_start(lo,constant_value(E,1),constant_value(U,1),constant_value(T,1),constant_value(V,1));initial=(slo,shi)
        length=-h;spin=max(abs(slo),abs(shi))+length*top*(N0+tail*NN)
        flux=top*(prim+tail*NN/2)
        tangent=hi*hi*nv*nt/root(1-et);normal=root(Ehi,True)/root(1-et)
        err=PI*((normal+tangent)*spin+hi*flux)
        vals=dict(F=NN/(Elo*lo*lo),mean_spin=spin,zero_mean_primitive=flux,
                  planar_radial_error=err,normalized_rr=2*err/root(Elo)+err*err/Elo,normalized_cross=err/root(Elo),slope_squared=S)
        for k,v in vals.items():peaks[k]=max(peaks.get(k,(Q(0),-1)),(v,i))
        integral=sum(Q(N.a[k,N.m],N.d*(k+1)) for k in range(len(N.a)))*length
        mid=(low+top)/2*integral;deviation=length*((top-low)/2*N0+top*tail*NN)
        slo=-qround(-slo-mid+deviation);shi=qround(shi+mid+deviation)
        if (i+1)%25==0 or i+1==Ncells:
            row=dict(cells=i+1,radius=str(hi),spin=[en(slo),en(shi)],maxRR=en(peaks['normalized_rr'][0]))
            history.append(row);print(i+1,float(peaks['F'][0]),float(peaks['normalized_rr'][0]),flush=True)
    result=dict(source=sha(Path(__file__)),field=sha(args.field),jets=sha(args.jet_out),geometry=sha(args.geometry),rim=sha(args.raw),cells=Ncells,
                initial_spin=[en(s) for s in initial],peaks={k:dict(bound=en(v),cell=i) for k,(v,i) in peaks.items()},radial_prefixes=history)
    args.out.write_text(json.dumps(result,indent=2)+'\n');tmp.cleanup()


if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__)
    for k in ('raw','geometry','field','jet-out','out'):q.add_argument('--'+k,type=Path,required=True)
    q.add_argument('--count',type=int);main(q.parse_args())
