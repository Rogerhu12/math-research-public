"""R339's full radial Bernstein and angular Taylor Gram proof on the new sleeve."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from mpmath import iv
ROOT=Path(__file__).resolve().parent
EXPECTED="03d71995f95903cffdb55feb00fc7301555226466895417ad9c3ed788648c6cc"
def raw_rows(path):
    with path.open("rb") as f:
        if np.lib.format.read_magic(f)!=(1,0):raise ValueError("Native stream header changed")
        shape,fortran,dt=np.lib.format.read_array_header_1_0(f)
        if shape!=(513,3,3073,3) or fortran or dt!=np.dtype("<c16"):raise ValueError("Wrong curve transform")
        size=math.prod(shape[1:])*dt.itemsize
        for _ in range(shape[0]):
            bb=f.read(size)
            if len(bb)!=size:raise ValueError("Truncated physical spectrum")
            yield np.frombuffer(bb,dtype=dt).reshape(shape[1:])
        if f.read(1):raise ValueError("Trailing physical data")
def make_target(env):
    def box_real(x):
        y=float(x);return iv.mpf([np.nextafter(y,-np.inf),np.nextafter(y,np.inf)])
    # All source coefficients enclose both the displayed decimals and their
    # binary evaluation literals. The radial mesh is the actual binary mesh.
    x0,c,w=map(box_real,(.16,.6,.015));f0=1+10*x0**4;p0=40*x0**3;d0=120*x0**2;v=d0-c
    a0=f0-v*w**2;a1=p0+v*w;a2=c/2;ap=v*w**2
    def target(left,right):
        a=iv.mpf(float(left));b=iv.mpf(float(right));h=b-a;g=ap*iv.exp(-a/w)
        power=[g*(-h/w)**i/math.factorial(i) for i in range(7)]
        power[0]+=a0+a1*a+a2*a**2;power[1]+=(a1+2*a2*a)*h;power[2]+=a2*h**2
        # Lagrange remainder after order six. exp(-z h/w)<=1 on 0<=z<=1.
        error=abs(g)*(h/w)**7/math.factorial(7);pad=iv.mpf([-float(env["hi"](float(error.b))),float(env["hi"](float(error.b)))])
        coef=[]
        for i in range(7):
            v=sum(power[j]*math.comb(i,j)/math.comb(6,j) for j in range(i+1))+pad
            coef.append(env["ivbox"](v))
        bounds=np.array(coef)
        field=env["center"]((bounds[:,0,None,None],bounds[:,1,None,None]))
        one=(np.ones((1,1,1)),np.zeros((1,1,1)))
        return env["linear"]((1,one),(-1,env["product"](field,field)))
    return target
def run(o):
    path=ROOT/"3f95_finite_collar_gram.py";raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!="10c63669488de85efe940b47468bc045ff9018a3e577c2a910db536d10d031c2":raise ValueError("Wrong R339 consumer")
    s=raw.decode();s=s.replace('if sha(args.state)!=\'acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd\':',
                                'if sha(args.state)!=EXPECTED:')
    first=s.index('    with zipfile.ZipFile(args.state) as f:',s.index('def prove('));end=s.index('    start=time.monotonic()',first)
    s=s[:first]+'''    mesh=np.linspace(0.,1.23*.32,513)
    rows=raw_rows(args.state);previous=next(rows)
    if hashlib.sha256(np.ascontiguousarray(previous).view(np.uint8)).hexdigest()!="a12c05c108febef29fae707f90acaa3814424bb01742d892648a5aac654b632d":raise ValueError("Wrong physical R334 joint")
'''+s[end:]
    s=s.replace('range(256)','range(512)').replace('i>=256','i>=512')
    s=s.replace("schema='R334-actual-full-Gram-Bernstein-Taylor-v1'","schema='R327-long-negative-native-full-Gram-v1'")
    ns=dict(__name__="new_sleeve_gram",__file__=str(Path(__file__)),raw_rows=raw_rows,EXPECTED=EXPECTED)
    exec(compile(s,str(path),"exec"),ns);ns["target_residual"]=make_target(ns);ns["prove"](o)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("state","material","out"):p.add_argument(n,type=Path)
    p.add_argument("--spans");p.add_argument("--stop-above",type=float);p.add_argument("--resume",action="store_true")
    run(p.parse_args())
