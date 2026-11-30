"""Reconstruct the complete R426 kernel from its recorded scientific body.

This archival entry has its own source identity. The original whole_gram.py
used the same functions beginning at fixed(). Its original SHA-256 is
b0459f4437be08f0482bcfe5d174d3d510f7bdc80afd0f999c7752ee20b98f58.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fixed(name,sha):
    path=HERE/(name+'.py')
    source=path.read_bytes()
    if hashlib.sha256(source).hexdigest()!=sha:raise ValueError('Changed source '+name)
    return path,source.decode()


def alter(source,pairs):
    for old,new in pairs:
        if source.count(old)!=1:raise ValueError('Unexpected original definition '+old)
        source=source.replace(old,new)
    return source


def numerical(name,path,src,g=None):
    from types import ModuleType
    m=ModuleType(name)
    m.__dict__.update(__file__=str(path),**(g or {}))
    exec(compile(src,str(path),'exec'),m.__dict__)
    return m


def angular():
    name='3f95_r262_waist_rolled_angular_bounds'
    path,source=fixed(name,'8213f201b985e5b692feefc2d141ec27167eb167cf35a9a8e76fa789bf4e7ba3')
    # The Fourier index of X=sin²(2xi) uses exp(4i xi).
    source=alter(source,[('alpha=Q(1,64)','alpha=Q(1,32)'),
        ('d2=add({0:9*alpha**2},X,-9*alpha**2)','d2=add({0:4*alpha**2},X,-4*alpha**2)'),
        ('bound=Q(1,400)','bound=Q(1,180)'),
        ('not 10*alpha**2+h_error<bound','not 5*alpha**2+h_error<bound'),
        ('for j in range(1,8):\n        t=mul(t,s)','for j in range(1,11):\n        t=mul(t,s)'),
        ('bound**8/(1-bound)','bound**11/(1-bound)'),
        ('2*c/(6*j)','2*c/(4*j)'),
        ('np.sin(6*j*xi)','np.sin(4*j*xi)'),('iv.sin(6*j*x)','iv.sin(4*j*x)'),
        ('v=iv.sin(3*x)/64;d=3*iv.cos(3*x)/64','v=iv.sin(2*x)/32;d=2*iv.cos(2*x)/32'),
        ('-9*c*v','-4*c*v'),('2*d*d-9)-27*h*d*v','2*d*d-4)-12*h*d*v'),
        ('-9*d*v','-4*d*v')])
    return numerical('twofold_real_seam',path,source)


def build():
    ref='3f95_r262_waist_rolled_correlated_residual'
    path,source=fixed(ref,'a7c74eb7a140f638e8b728c5dd69d7162e742fe56048d60a3daec3184660ae64')
    source=alter(source,[
        ('BUDGET = Q(15, 10**15)','BUDGET = Q(2,10**12)'),
        ('(97,3,kmax+1,3)','(145,3,kmax+1,3)'),
        ('Q(267,250)','Q(28,25)'),('for i in range(96):','for i in range(144):'),
        ('integration_sites=[96,21,n]','integration_sites=[144,21,n]'),
        ('[2e-15, 2e-15, 4e-15, 2e-15, 2e-14]','[4e-14]*5'),
        ('max(amplitude)>=.05 or max(roundoff)>=2e-16','max(amplitude)>=.2 or max(roundoff)>=2e-15'),
        ('max(max_correction)>.025 or max_frame_velocity>1.1','max(max_correction)>.08 or max_frame_velocity>1.2'),
        ('    roots = frame[1][np.arange(n)[:,None] * k[None,:] % n].copy()\n    roots[:,1:] *= 2\n','')])
    start=source.index('        shape=(n,len(W),3)')
    stop=source.index('    if not np.all(np.isfinite(peak)):',start)
    block=source[start:stop].replace('shape=(n,len(W),3)','shape=(sl.stop-sl.start,len(W),3)')
    for name in ('e','A','T','eu','Au'):
        block=block.replace(name+'[:,None,:]',name+'[sl,None,:]')
    for name in ('e2','f2','f3','g3','g4'):
        block=re.sub(r'\b'+name+r'\b',name+'[sl]',block)
    tile=('        for start in range(0,n,128):\n'
          '            sl=slice(start,min(n,start+128))\n'
          '            roots=frame[1][np.arange(sl.start,sl.stop)[:,None]*k[None,:] % n].copy()\n'
          '            roots[:,1:] *= 2\n')
    source=source[:start]+tile+''.join('    '+row for row in block.splitlines(True))+source[stop:]
    # base.metric is the very same R395 target. Replace its true seam only.
    result=numerical('true_twofold_gram',path,source)
    result.ang=angular()
    original=result.check
    def checked(path,frame,stations):
        import numpy as np
        with np.load(path,allow_pickle=False) as f:
            tag=f['source'];k=result.ang.primitive()[0]
            lam=result.ang.iv.sqrt(k*k-1)
            if not (1<float(k.a) and float(k.b)<1.002 and .037<float(lam.a) and float(lam.b)<.041):
                raise ValueError('Different true analytic cuff curvature')
            if abs(float(k.a)-tag[0])>2e-14 or abs(float(lam.a)-tag[1])>2e-13:
                raise ValueError('Different physical data')
        return original(path,frame,stations)
    result.check=checked
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('fields',nargs='+',type=Path)
    a=p.parse_args()
    proof=build();frame=proof.ang.angular(8192)
    stations=proof.base.samples(20)
    for path in a.fields:
        print(json.dumps(proof.check(path,frame,stations)),flush=True)
