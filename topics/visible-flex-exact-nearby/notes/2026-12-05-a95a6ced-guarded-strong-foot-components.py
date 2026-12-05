"""Assemble the complete guarded strong Taylor comparison for the three feet."""
import argparse, json, math
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import numpy as np
import shutil

here=Path(__file__).parent
def module(label,name):
    spec=spec_from_file_location(label,here/('2026-12-05-a95a6ced-'+name))
    m=module_from_spec(spec);spec.loader.exec_module(m);return m
base=module('base_strong','negative-jet-slab-check.py')
pair=module('paired_strong','negative-jet-paired-roundoff.py')
def up(x):
    return abs(x)*(1+8e-12)+1e-280

def main():
    parser=argparse.ArgumentParser(__doc__)
    parser.add_argument('input');parser.add_argument('output')
    parser.add_argument('--p',type=float,required=True)
    parser.add_argument('--radius',type=float,default=0.)
    parser.add_argument('--keep',type=int,required=True)
    parser.add_argument('parts',nargs='+')
    args=parser.parse_args()
    M,J,N,d,h,rt,re,fe,rho,F,raw=base.read(args.input)
    pieces=[(p,np.load(p)) for p in args.parts]
    pieces.sort(key=lambda x:int(x[1]['rows'][0,0]))
    rr=np.vstack([z['rows'] for _,z in pieces])
    tail=np.vstack([np.load(p+'.foot-tail.npy') for p,z in pieces])
    if list(rr[:,0].astype(int))!=list(range(J)) or len(tail)!=J:
        raise ValueError('incomplete strong foot data')
    for k in range(1,len(pieces)):
        if not np.array_equal(pieces[k-1][1]['exit'],pieces[k][1]['entry']):
            raise ValueError('inconsistent Taylor shard interfaces')
    with open(args.output+'.foot64','wb') as out:
        for p,z in pieces:
            with open(p+'.foot64','rb') as f:shutil.copyfileobj(f,out)
    if Path(args.output+'.foot64').stat().st_size != J*2*4*(args.keep+1)*8:
        raise ValueError('incomplete projected Fourier records')
    fj=base.W(F,3)
    initial=base.mat(re,.65,fj+fe)
    e0,e1=initial[:2]
    out=[];dt=up(h);rs=np.zeros(2);maxE=np.zeros(2)
    for j,r0 in enumerate(rr):
        r=pair.augment(r0,raw[j],fj,fe,M,N)
        n0,n1,qmin,qmax,A,b,ns=r[1:8]
        R=r[8:14].reshape(2,3);hh=r[14:22].reshape(2,4);jp=r[22:28].reshape(2,3)
        if j==J//2:e0,e1=up(ns*e0),up(ns*e1)
        early=j<J//2
        if j==0:
            H=hh[1].copy();v,vx,vxx=hh[1,:3]
            R0=up(A*n1*v*vx+b*v*(1+n1*n1*v*v))
            R1=up(A*n1*(vx*vx+v*vxx)+b*vx*(1+3*n1*n1*v*v))
        elif early:
            H=up(hh[0]/n0+hh[1]);R0,R1=up(R[0]/n0+R[1])[:2]
        else:
            H=up(hh[0]+n1*hh[1]);R0,R1=up(R[0]+n1*R[1])[:2]
        ww=A*(n1 if early else 1);zz=n1*n1 if early else 1
        bad=max(0,-qmin if early else qmax)
        rate0=up(bad+b*(1+3*zz*(H[0]+.02)**2)+ww*H[1])
        if dt*rate0>=.2:raise ValueError('zero cell')
        e0=up((e0+dt*R0)/(1-up(dt*rate0)))
        if e0>=.02:raise ValueError('zeroth tube')
        T=H[0]+e0
        def rate(x):
            return up(bad*x+b*(x+3*zz*(x*T*T+2*e0*T*(H[1]+x)))
                    +ww*(x*(2*H[1]+x)+e0*H[2])+R1)
        inc=up(1.02*dt*rate(e1))
        for _ in range(60):
            top=up(e1+inc);need=up(dt*rate(top))
            if need<=inc:break
            inc=up(1.012*need)
        else:raise ValueError('first tube')
        e1=top
        if j==0:delta=up(tail[j,1,:2])
        elif early:delta=up(tail[j,0,:2]/n0+tail[j,1,:2])
        else:delta=up(tail[j,0,:2]+n1*tail[j,1,:2])
        err0=up(e0+delta[0]);err1=up(e1+delta[1]);hs=up(hh[:,:3]+tail[j])
        # For the finite reconstructed trial the speed defect also includes
        # the change of A and A*n across a parameter box. Its magnitude is
        # charged rigorously slab-by-slab by the JS consumer.
        fl=0 if j==0 else (hs[0,1]/n0 if early else hs[0,1])
        lip=up(ww*(fl+(hs[1,1] if early else n1*hs[1,1])))
        row=[err0,lip,up(ww*err0),n1,hs[0,1],hs[1,1],int(early),
            0.,b,n0,err1,*hs[0],*hs[1]]
        out.append([float(t) for t in row])
        maxE=np.maximum(maxE,[err0,err1]);rs=np.maximum(rs,[R0,R1])
        if j==0:jump=jp[1,:2]
        elif early:jump=up(jp[0,:2]/n0+jp[1,:2])
        else:jump=up(jp[0,:2]+n1*jp[1,:2])
        e0=up(e0+jump[0]);e1=up(e1+jump[1])
    meta=dict(M=M,J=J,guardP=args.p,guardRadius=args.radius,h=float(h),keep=args.keep,
              F=F.tolist(),FErr=float(fe[0]),fe1=float(fe[1]),rhoErr=float(re[0]),rows=out)
    with open(args.output+'.json','w') as f:json.dump(meta,f,allow_nan=False)
    print(json.dumps(dict(M=M,J=J,keep=args.keep,p=args.p,radius=args.radius,
                          end=[float(e0),float(e1)],projectedPeaks=maxE.astype(float).tolist(),
                          maxima=rs.astype(float).tolist())))
if __name__=='__main__':main()
