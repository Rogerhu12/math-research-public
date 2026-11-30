"""Materialize and measure full-XYZ Green/dual support candidates on the eight-packet target."""
from pathlib import Path
import argparse,json,importlib.util
import numpy as np
HERE=Path(__file__).resolve().parent
def mod(n,p):
    spec=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
E=mod('eight_actual',HERE/'3f95_strong_eight_packet_real_xyz.py')
K=mod('peak_support',HERE/'3f95_strong_packet_peak_pricing.py')
H=E.H
def run(o):
    kernel=o.root/'3f95_root_packet_full_xyz_v4.py'
    if H.sha(kernel)!=E.KERNEL:raise ValueError('root kernel')
    root=mod('v4',kernel);root.seed=E.Eight.build()
    hsrc=H.sha(HERE/'3f95_strong_eight_curved_envelope.py')
    old=[H.sha(p) for p in o.background]
    for j,p in enumerate(o.background):
        with np.load(p,allow_pickle=False) as z:
            if list(map(str,z['background']))!=old[:j] or str(z['seed'])!=hsrc:raise ValueError('unrelated fixed field')
    b=E.roots(root,o.x,o.y,o.modes)
    gs=[E.grid(root,b,*E.axes(b,j),o.background) for j in (0,1)]
    c=np.zeros(b.shape);o.out.mkdir(parents=True,exist_ok=False)
    def score(c):
        out=[]
        for g in gs:
            q=g.residual(c)[3];v=np.unravel_index(np.argmax(q),q.shape)
            out.append([float(q[v]),float(g.x[v[1]]),float(g.y[v[2]]),float(g.t[v[0]])])
        return out
    peak=lambda a:max(q[0] for q in a)
    prev=''
    H.emit('eight-true-all-space-peak-start',g=hsrc,background=old,active=int(b.allowed.sum()*b.mask.sum()),metrics=score(c))
    for j in range(o.steps):
        before=score(c);props,diag=K.proposals(root,b,gs,c,E.project,o.sites,o.rounds)
        sel=None
        for k,d in enumerate(props):
            for alpha in (1.,.75,.5,.32,.21,.125,.07,.035,.015,.006):
                trial=c+alpha*d
                if root.field_bound(trial)>.00004 or np.any(trial[~b.allowed]):continue
                ss=score(trial)
                if peak(ss)>=peak(before)-1e-13 or sel and peak(ss)>=sel[0]:continue
                gg=[g.geometry(trial) for g in gs]
                if any(v['K']>9.37 or v['min_projection']<.997 or v['nx']>.00265 for v in gg):continue
                sel=peak(ss),trial,ss,gg,k,alpha
        if not sel:
            H.emit('no-physical-ray',step=j+1,before=before,exchange=diag);break
        _,c,ss,gg,k,alpha=sel
        p=o.out/('peak-%02d.npz'%(j+1))
        with p.open('xb') as f:np.savez_compressed(f,C=c,tx=b.tx,ty=b.ty,modes=b.m,allowed=b.allowed,
              seed=hsrc,previous=prev,background=np.array(old,dtype='U64'),g_spec='new shaped eight-packet exact mean j*pi/48')
        prev=H.sha(p);H.emit('accepted-true-peak',step=j+1,field=prev,before=before,after=ss,K=[v['K'] for v in gg],exchange=diag,alpha=alpha,selected_round=k+1,C0=root.field_bound(c))
    H.emit('true-terminal',field=prev,actual=score(c))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--background',nargs='*',type=Path,default=[])
    p.add_argument('--x',type=int,default=10);p.add_argument('--y',type=int,default=16);p.add_argument('--modes',type=int,default=4)
    p.add_argument('--sites',type=int,default=16);p.add_argument('--rounds',type=int,default=8);p.add_argument('--steps',type=int,default=5)
    run(p.parse_args())

