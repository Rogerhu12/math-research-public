"""Exact rational tests on the stored coefficients of the three actual bending primitives used by the scale-four meridian."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import profile,WALLRAD,RAD,MAXANGLE,MUMIN,R,EXT

def exact(x):return F.from_float(float(x))
def txt(x):return str(x)
def main():
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);args=p.parse_args()
    start=time.perf_counter_ns();rows=[];sources={}
    def bound(name,v,limit,op):
        ok=v<limit if op=='<' else v>limit
        rows.append(dict(name=name,value=txt(v),comparison=op,limit=txt(limit),passed=ok))
    def read(label,radius,angle,mu):
        ell,P=profile(radius,angle,mu);coeff=[];d=[];jumps=F(0)
        sha=hashlib.sha256()
        for pol in P:
            x=list(map(exact,pol.x));a=pol.c;sha.update(np.asarray(pol.x,dtype='<f8').tobytes())
            sha.update(np.asarray(a,dtype='<f8').tobytes());K=a.shape[0]-1
            ctl=[[exact(v) for v in a[:,i]] for i in range(len(x)-1)]
            vel=[[K*(c[j+1]-c[j])/(x[i+1]-x[i]) for j in range(K)] for i,c in enumerate(ctl)]
            jumps+=sum(abs(b[0]-c[-1]) for c,b in zip(ctl[:-1],ctl[1:]))
            coeff.append(ctl);d.append(vel)
        bound(label+' total primitive junction mismatch',jumps,F('1e-11'),'<')
        sources[label]=dict(intervals=len(x)-1,degree=K,coefficient_sha256=sha.hexdigest(),end=txt(x[-1]))
        endpoint=[c[-1][-1]-c[0][0] for c in coeff]
        return x[-1],coeff,d,endpoint
    e,c,d,b=read('quarter turn',WALLRAD,np.pi/2,1.)
    v2=max(x*x+y*y for a,h in zip(d[0],d[1]) for x,y in zip(a,h))
    bound('wall velocity control squared norm',v2,F('1.001')**2,'<')
    for k,label in enumerate(('horizontal','vertical')):
        bound('wall '+label+' end lower',b[k],F('.2997'),'>')
        bound('wall '+label+' end upper',b[k],F('.305'),'<')
        bound('wall '+label+' least velocity',min(min(a) for a in d[k]),-F('.00061'),'>')
    bound('total rounded arc length upper',2*e*F('1.001'),F('.952'),'<')
    e,c,d,b=read('initial mild bend',RAD,MAXANGLE,MUMIN)
    postx=exact(np.cos(MAXANGLE*MUMIN));postz=exact(np.sin(MAXANGLE*MUMIN))
    bound('mild absolute vertical velocity',max(abs(postz),*(abs(x) for a in d[1] for x in a)),F('.0031'),'<')
    bound('mild horizontal velocity deviation',max(abs(1-postx),*(abs(1-x) for a in d[0] for x in a)),F('.000006'),'<')
    e,c,d,b=read('terminal disk bend',RAD,MAXANGLE,1.)
    tip=b[1]+(1+exact(.1)-e)*exact(np.sin(MAXANGLE))
    bound('terminal tip descent',tip,F('.90116'),'>')
    E=exact(EXT);w=exact(R)-E
    # Match the source's evaluated binary endpoint Bernstein controls, not a decimal replacement.
    z0=EXT**2;z1=z0+(R-EXT)*2*EXT/8
    h=list(map(exact,(z0,z1,2*z1-z0+(R-EXT)*(R-EXT)*2/56,.375,.355,.34,.34,.34,.34)))
    a0=EXT**3/3;a1=a0+(R-EXT)*EXT**2/8
    ac=list(map(exact,(a0,a1,2*a1-a0+(R-EXT)*(R-EXT)*2*EXT/56,.076,.055,.025,0.,0.,0.)))
    ax=[1-8*(v-u)/(16*w) for u,v in zip(ac,ac[1:])]
    dz=[(v-u)/4 for u,v in zip(h,h[1:])]
    bound('top horizontal speed lower',min(ax),F('.966'),'>')
    bound('top vertical variation control sum',sum(map(abs,dz)),F('.048'),'<')
    bound('top vertical speed upper',8*max(map(abs,dz))/w,F('.30'),'<')
    length=w+ac[0]/16+F('.30')*F('.048')/(2*F('.966'))
    bound('top length upper',length,F('.511'),'<')
    g=1+tip+exact(EXT**2/4)
    bound('original fixed upper vertical gap',g,F('1.96491'),'>')
    elapsed=time.perf_counter_ns()-start
    data=dict(fixed_scale=4,rows=rows,inputs=sources,scientific_exclusive_ns=elapsed,all_passed=all(v['passed'] for v in rows))
    args.output.mkdir(parents=True,exist_ok=True);(args.output/'bounds.json').write_text(json.dumps(data,indent=2)+'\n')
    print('R938_REAL_BENDING_MERIDIAN',json.dumps(data))
    if not data['all_passed']:raise SystemExit(1)
if __name__=='__main__':main()
