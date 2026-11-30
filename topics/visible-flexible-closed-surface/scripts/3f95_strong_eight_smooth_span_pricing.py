"""Peak pricing in a smooth, two-sided physical space with all-span material observations."""
import argparse,importlib.util,json
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
def module(n,p):
    v=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(v);v.loader.exec_module(m);return m
E=module('eight',HERE/'3f95_strong_eight_packet_real_xyz.py')
D=module('fullprice',HERE/'3f95_strong_eight_peak_positions.py')
A=module('check',HERE/'3f95_strong_eight_all_spans_observer.py')
def knot(a,b,n,extras=()):
    return np.r_[np.full(6,a),[v for v in sorted(set(np.round(np.r_[np.linspace(a,b,n+1),extras],15))) if a<v<b],np.full(6,b)]
def basis(root,n,m,k):
    class Local:pass
    b=Local();b.nx=n;b.ny=m;b.m=k
    b.tx=knot(.03,.374,n,[.087,.108,.11864,.135,.167,.20775,.2496,.34])
    # Widely separated nonrepeated knots in the correction basis.
    b.ty=knot(-.04,.04,2*m)
    if not np.array_equal(b.ty,-b.ty[::-1]):raise ArithmeticError('reflection')
    nx,ny=len(b.tx)-12,len(b.ty)-12
    b.shape=(nx,ny,2*k+1,3)
    b.mask=np.zeros((2*k+1,3));b.mask[0,:2]=1
    for j in range(1,k+1):b.mask[2*j-1:2*j+1,2 if j%2 else slice(0,2)]=1
    ix=np.arange(nx)+3;iy=np.arange(ny)+3;lo=b.ty[iy];hi=b.ty[iy+6]
    b.allowed=(b.tx[ix,None]>=.108)|((((hi<=.00479)|(lo>=.00521))&((hi<=-.00521)|(lo>=-.00479)))[None])
    return b
def grid_axes(b,seed,j):
    ex=sorted(set(b.tx)|{0.,.04,.108,.11764,.1181174,.20775,.2496,.374}|set(.108+.266*np.r_[.04,.46,.54,.96,np.arange(9)/8]))
    ey=sorted(set(abs(b.ty))|set(abs(seed.Y_KNOTS))|{0.,.005,.00479,.00521,.0066932,.02,.02064516129,.04})
    def interior(k,frac):
        u=np.array(k);return np.unique(np.r_[u,u[:-1]+np.diff(u)*frac])
    fractions=(.5,.257,.743)
    x=interior(ex,fractions[j]);y=interior(ey,fractions[j]);n=(18,23,29)[j]
    t=np.unique(np.r_[np.pi*(np.arange(n)+(.23,.49,.11)[j])/n,0.,np.pi,.104719755,.13089969,.24871,.566848,1.691627,2.805835])
    return x,y,t
def main():
    import sys
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--background',nargs='*',type=Path,default=[])
    p.add_argument('--x',type=int,default=9);p.add_argument('--y',type=int,default=12);p.add_argument('--modes',type=int,default=4);p.add_argument('--steps',type=int,default=4)
    p.add_argument('--sites',type=int,default=20);p.add_argument('--rounds',type=int,default=9);o=p.parse_args()
    E.roots=basis;native=E.Eight.build()
    E.axes=lambda b,j:grid_axes(b,native,j)
    D.E=E;D.run(o)
if __name__=='__main__':main()
