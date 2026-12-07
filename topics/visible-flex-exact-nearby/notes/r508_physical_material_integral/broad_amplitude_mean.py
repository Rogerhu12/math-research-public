"""Price fixed-material amplitude variation away from both moving turning circles."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField,digest
from broad_low_bulk import base,upper,lower,signed_box
from broad_amplitude_chart import lo,hi

def block(AF,i,row,l,r):
    ab=Ball.endpoints(l,r); (v,va,vaa),(p,pa,_),(pp,_,_)=base(AF,i,ab,'before' if r<=5.05 else 'after' if l>=6 else 'middle')
    u,k,kp,w=[Ball.endpoints(*row[key]) for key in ('u','k','kp','w')]
    de1,de2,de3=[Ball.endpoints(*a) for a in row['eta']]
    w2=w*w;W=signed_box(v*2-(p*p+va*va)/w2,.631,7.01);rt=W.sqrt()
    C=signed_box((vaa+u*p)/w2-1,-7.55,-.388)
    M=(pa-u*va)/w2
    S=(pp-u*p)/w2-1
    det=S*C-M*M
    Q=signed_box(-w*C/rt,.14,16.5)
    g=-u+2*p*det/(W*C)
    ell=-2*(p*M+va*C)/W
    q=-k;sq=q.sqrt()
    ca=Q/32;cb=-Q*g/8
    cc=Q*g*g/8-3*w*w2*det/(2*W*rt)
    cd=-w/(2*rt)-ell*ell/(8*Q)
    b_q=(-2.5*ca*kp*kp/q-1.5*cb*kp)/(q*q*sq)-.5*cc/(q*sq)+.5*cd/sq
    b_kp=2*ca*kp/(q*q*sq)+cb/(q*sq)
    mean=lambda F:(F/AF.jac).sum()/AF.N
    def other(e,du):
        dC=-2*e*(C+1)+p*du/w2
        dS=-2*e*(S+1)-p*du/w2
        dM=-2*e*M-va*du/w2
        dd=dS*C+S*dC-2*M*dM
        dW=2*e*(p*p+va*va)/w2
        dQ=Q*(e+dC/C-.5*dW/W)
        dG=-du+2*p*dd/(W*C)-(g+u)*(dW/W+dC/C)
        dEll=-2*(p*dM+va*dC)/W-ell*dW/W
        dca=dQ/32
        dcb=-(dQ*g+Q*dG)/8
        dcc=(dQ*g*g+2*Q*g*dG)/8-3*w*w2/(2*W*rt)*(dd+det*(3*e-1.5*dW/W))
        dcd=-(w/(2*rt))*(e-.5*dW/W)-ell*dEll/(4*Q)+ell*ell*dQ/(8*Q*Q)
        return mean(dca*kp*kp/(q*q*sq)+dcb*kp/(q*sq)+dcc/sq+dcd*sq)
    direct=mean(b_q)*de2-mean(b_kp)*de3+other(Ball(0.,1.235),de1)
    return direct
def main():
    p=argparse.ArgumentParser();p.add_argument('physical',type=Path);p.add_argument('optical',type=Path);p.add_argument('--angles',type=int,default=128);p.add_argument('--part',type=int,default=0);p.add_argument('--parts',type=int,default=1);arg=p.parse_args()
    rr=json.loads((arg.optical/'roots.json').read_text());ends=[Ball.endpoints(*r['root']).c+(1-2*i)*1.99e-5 for i,r in enumerate(rr)];z=Scalar(arg.physical/'meta.json',arg.physical/'jets.bin')
    caches={};amt=Ball(0.);pos=ends[0];count=0
    def piece(i,row,l,r,nn=0):
        nonlocal amt,count
        n=arg.angles*(2**nn)
        if n not in caches:caches[n]=AngleField(z,n,arcs=True)
        try:x=block(caches[n],i,row,l,r)
        except ArithmeticError:
            if nn>=3:raise
            m=(l+r)*.5;piece(i,row,l,m,nn+1);piece(i,row,m,r,nn+1);return
        amt=amt+x*(Ball(r)-Ball(l));count+=1
    file=arg.optical/'broad-amp.ndjson'
    for nr,line in enumerate(file.open()):
        row=json.loads(line);l,r=row['l'],row['r']
        if l!=pos or r<=l:raise ArithmeticError('metric grid')
        pos=r
        if nr%arg.parts!=arg.part:continue
        i=int(np.searchsorted(z.times,(l+r)*.5)-1)
        if not z.times[i]<=l<r<=z.times[i+1] or any(l<t<r for t in [5.05,6.]):raise ArithmeticError('time panel')
        piece(i,row,l,r)
    if pos!=ends[1]:raise ArithmeticError('uncovered time')
    v=amt/Ball.endpoints(9.424777960769375,9.424777960769385)
    print(json.dumps({'grid':digest(file),'part':arg.part,'parts':arg.parts,'cells':count,'range':[lo(v),hi(v)]}))
if __name__=='__main__':main()
