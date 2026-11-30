"""Physical position refinement on the unchanged unequal eight-packet 48-phase target."""
import argparse,inspect,importlib.util
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
def load(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
X=load('3f95_strong_eight_green_exchange');M=load('3f95_strong_unequal_packet_seed')
E=X.E.E;D=X.E.D;S=X.E.S
def basis(root,n,m,k):
    b=S.basis(root,n,m,k);s=root.seed
    xx=s.FLAT+s.LENGTH*np.array([0,.036,.088,.153,.242,.46,.54,.69,.82,.924,1])
    b.tx=S.knot(.034,s.END,n,np.r_[.085,.102,.111,.118,.127,xx]);b.ty=S.knot(-4*s.WIDTH,4*s.WIDTH,2*m)
    nx=len(b.tx)-12;ny=len(b.ty)-12;b.shape=(nx,ny,2*k+1,3)
    ix=np.arange(nx)+3;iy=np.arange(ny)+3;lo=b.ty[iy];hi=b.ty[iy+6];c=s.H_CENTER
    b.allowed=(b.tx[ix,None]>=s.FLAT)|((((hi<=c-.000201)|(lo>=c+.000201))&((hi<=-c-.000201)|(lo>=-c+.000201)))[None])
    return b
def grid_axes(b,s,j):
    ex=sorted(set(b.tx)|{0.,s.FLAT,s.END,.25314,.116,.122,.13}|set(s.FLAT+s.LENGTH*np.r_[.04,.46,.54,.96,np.arange(9)/8]))
    ey=sorted(set(abs(b.ty))|set(abs(s.Y_KNOTS))|{0.,s.H_CENTER-.0002,s.H_CENTER,s.H_CENTER+.0002,2*s.WIDTH,4*s.WIDTH})
    frac=(.5,.257,.743)[j]
    def grid(k):
        v=np.array(k);return np.unique(np.r_[v,v[:-1]+np.diff(v)*frac])
    n=(22,27,33)[j];angles=np.unique(np.r_[np.pi*(np.arange(n)+(.23,.49,.11)[j])/n,0.,np.pi,.12044,.52461,.57245,2.65343324775,2.741])
    return grid(ex),grid(ey),angles
def main(o):
    m=M.build();E.Eight=M;E.KERNEL=X.E.FIVE;E.roots=basis;E.axes=lambda b,j:grid_axes(b,m,j);D.E=E
    # Proposals and every spatial derivative use the same time-dependent true
    # normalized Cartesian Jacobians. All candidates get both actual-grid checks.
    pr=inspect.getsource(X.proposals)
    pr=pr.replace('9.06,9.25','8.81,8.97').replace('9.355-np.asarray(rK)','9.01-np.asarray(rK)')
    ns=dict(vars(X));exec(compile(pr,str(__file__),'exec'),ns);D.K.proposals=ns['proposals']
    source=inspect.getsource(D.run)
    for a,v in [('3f95_root_packet_full_xyz_v4.py','3f95_root_packet_full_xyz_v5.py'),('3f95_strong_eight_curved_envelope.py','3f95_strong_unequal_packet_seed.py'),
                ('9.37','9.018'),('new shaped eight-packet exact mean j*pi/48','unequal paired eight packets actual exact mean j*pi/48')]:
        if source.count(a)!=1:raise ValueError(('wrong physical kernel',a))
        source=source.replace(a,v)
    n=dict(vars(D));exec(compile(source,str(__file__),'exec'),n);n['run'](o)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--background',type=Path,nargs='*',default=[])
    p.add_argument('--x',type=int,default=9);p.add_argument('--y',type=int,default=12);p.add_argument('--modes',type=int,default=4)
    p.add_argument('--steps',type=int,default=6);p.add_argument('--sites',type=int,default=12);p.add_argument('--rounds',type=int,default=7)
    main(p.parse_args())
