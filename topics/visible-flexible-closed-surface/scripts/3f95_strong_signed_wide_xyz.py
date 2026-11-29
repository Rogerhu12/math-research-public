"""Both signed Gram eigenvalue cuts on a longer physical R327 annulus."""
import argparse
import hashlib
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def once(s,a,b):
    if s.count(a)!=1:raise ValueError("Unexpected registered source block")
    return s.replace(a,b)
def modify(s,o):
    s=once(s,"    n=o.spans;M=max(o.bands)",'''    extra=(np.array([a,b]),oldm,old)
    with np.load(o.overlay,allow_pickle=False) as z:
        if str(z["previousSHA"])!=stream.digest(o.previous):raise ValueError("Wrong physical composite")
        old=z["overlapC"].copy();oldm=int(z["modes"]);a,b=z["window"].copy()
    n=o.spans;M=max(o.bands)''')
    s=once(s,'if (len(old)+1)%n:raise ValueError("The small correction must be representable on the parent grid")',
             'if n%(len(old)+1):raise ValueError("Use nested wide space")')
    s=once(s,'            for key,z,w in zip(keys,low,high):blocks[key].append(z+w)',
            '''            core=loc.extension(br,*extra,v,u,keys,L)
            for key,z,w,v0 in zip(keys,low,high,core):blocks[key].append(z+w+v0)''')
    # At every point of every step use the global fixed arithmetic metric itself.
    s=once(s,'            rows.append(germ.join_germs(v,raw+2.**-60,L,.0001))','''            w=.0001
            aa=1-germ.flat_step((v-w/3)/(2*w/3));bb=1-germ.flat_step(((1-v)-w/3)/(2*w/3))
            radius=.675+L*(1-v);xx=.16+L*v
            left=np.stack((np.ones(len(v)),(1+10*xx**4)**2),axis=1)
            right=np.stack((1+(.000055*(radius/.5)**(-17))**2,radius**2),axis=1)
            rows.append((raw+2.**-60)*(1-aa-bb)[:,None]+left*aa[:,None]+right*bb[:,None])''')
    s=once(s,'    xi,wi=np.polynomial.legendre.leggauss(7)','    knots=np.unique(np.r_[knots,np.linspace(*extra[0],len(extra[2])+2)])\n    xi,wi=np.polynomial.legendre.leggauss(7)')
    s=s.replace('        u=np.unique(np.r_[np.linspace(0,.065,19)',
        '        t=np.unique(np.r_[t,np.linspace(*extra[0],len(extra[2])+2),.35+(np.arange(24)+.59)*.012/24,.002+(np.arange(25)+.41)*.02/25])\n        u=np.unique(np.r_[np.linspace(0,.065,19)')
    a=s.index('        for i,j in maxima(err,');b=s.index('        for y,z,velocity',a)
    s=s[:a]+'''        e,f0,h=q[:,:,0],q[:,:,1]/np.sqrt(2.),q[:,:,2]
        mid=(e+h)/2;sep=np.hypot((e-h)/2,f0)
        upper=mid+sep;lower=sep-mid
        for sign,wall,extraangle in ((1.,upper,0.),(-1.,lower,np.pi/2)):
            for i,j in maxima(wall,.63*pk,116):
                angle=.5*np.arctan2(2*f0[i,j],e[i,j]-h[i,j])+extraangle
                c=np.cos(angle)/np.sqrt(g[i,0]);v=np.sin(angle)/np.sqrt(g[i,1]);tang=c*V[i,j]+v*U[i,j]
                rows.append(2*sign*(c*basis(tang,(1,0),i,j)+v*basis(tang,(0,1),i,j)))
                offset.append(o.factor*pk-wall[i,j])
'''+s[b:]
    a=s.index('    t=np.linspace(0,1,8*(len(old)+1)+1)');b=s.index('    result=dict(stateSHA',a)
    s=s[:a]+'''    from scipy.interpolate import BSpline
    prior=len(old)+1;before=np.linspace(0,1,prior+1);new=np.linspace(0,1,n+1)
    if not np.array_equal(before,new[::n//prior]):raise ValueError("Binary spline knots not nested")
    bs=BSpline(np.r_[np.zeros(5),before,np.ones(5)],np.pad(old,((3,3),(0,0))),5)
    for i,y in enumerate(new):
        if i%(n//prior):bs=bs.insert_knot(y)
    out=np.zeros((n-1,len(all_desc)));out[:,:old.shape[1]]=bs.c[3:-3];out[:,slots]+=x.reshape(n-1,channels)
    with o.out.with_suffix(".npz").open("xb") as f:
        np.savez_compressed(f,overlapC=out,window=[a,b],modes=max(M,oldm),seedSHA=stream.digest(o.seed),frozenSHA=stream.digest(o.frozen),
                            previousSHA=stream.digest(o.previous),effectiveMouthSHA=tag,sourceSHA=stream.digest(Path(__file__)),previousOverlaySHA=stream.digest(o.overlay))
'''+s[b:]
    return s
def run(o):
    p=ROOT/"3f95_strong_conditioned_xyz.py";s=p.read_text()
    if hashlib.sha256(s.encode()).hexdigest()!="7792880fbf38c261fbdd8ca7afbeafff4be7c508b96a02ba475fe540b9de72b9":raise ValueError("Wrong Rayleigh evaluator")
    s=once(s,'    exec(compile(s,str(path),"exec"),env);env["run"](o)','    s=modify(s,o)\n    exec(compile(s,str(path),"exec"),env);env["run"](o)')
    env=dict(__name__="signed_annulus",__file__=str(Path(__file__)),modify=modify)
    exec(compile(s,str(p),"exec"),env);env["run"](o)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","frozen","seed","previous","overlay","out"):p.add_argument(n,type=Path)
    p.add_argument("--bands",type=int,nargs="+",default=[0,1,2,3,4,5,6,7,8,9,10,12,15,19,24,33,43,56,70,80])
    p.add_argument("--spans",type=int,default=48);p.add_argument("--steps",type=int,default=24)
    p.add_argument("--factor",type=float,default=.94);p.add_argument("--ridge",type=float,default=.000075)
    p.add_argument("--kw",type=float,default=.0006);p.add_argument("--peak-weight",type=float,default=18.)
    p.add_argument("--soft",type=float,default=.0002);p.add_argument("--ceiling",type=float,default=8.80)
    p.add_argument("--length-rows",action="store_true");p.set_defaults(freq_scale=25.)
    run(p.parse_args())
