"""Signed-center temporal sections and angular Hermitian-part widths (R596)."""
import json
import math
from pathlib import Path
import sys
import numpy as np
from matched_compact_condensation import cells, load_zip

U=1.00000001
def up(x): return x*U+1e-70
def down(x): return x/U-1e-70
STEPS=np.array([.012,.016,.020,.022,.024,.026,.028,.030,.032,.034,.036,.038,.040,.042,.044,.046,.048,.050])
# cosh(x)-1=2sinh²(x/2), evaluated without subtraction on narrow widths.
A=np.outer(STEPS,np.arange(709))
H=up(4*np.sinh(A/2)**2); C=up(2*np.sinh(A))
def go(bank,layout,out):
    rows=json.loads(layout.read_text())
    good=np.ones(len(STEPS),dtype=bool)
    inverse=np.zeros(len(STEPS));schur=np.zeros(len(STEPS))
    tail={m:0. for m in range(6,67,5)}
    worst=0.; count=0
    for src in sorted(bank.glob('bank-*.zip')):
        for _,aa,bb,eps,coef in cells(load_zip(src)):
            a,b=float(aa),float(bb)
            if b<=4.29 or a>=7.11:continue
            sums=np.zeros((4,709));der=0.
            for i,cc in enumerate(coef):
                sums[i//4,:len(cc)]+=np.abs(cc)
                if i//4==0 and i%4 and len(cc):der+=i%4*(abs(cc[0])+2*np.abs(cc[1:]).sum())
            herm=up(H@sums.T);shift=up(C@sums.T)
            for l,r,p,lo,hi,dd,ds,dg,dv,d,s,g,v in rows:
                loT=max(l,a);hiT=min(r,b)
                if hiT<=loT:continue
                count+=1
                # Existing compact layout accepted this p with 2 L <= dlow.
                h=up(min(2.**(-p),up(hiT-loT)))
                q=up(h/3.14159); beta=up(61440*q)
                qp=2.**(-p)/3.14159;bp=61440*qp
                Lp=down(2*s*bp+g*bp*bp+v*qp*qp)
                er=up(np.array([dd,ds,dg,dv])+8.63*np.array(eps,dtype=float)+1e-15)
                d0=down(max(lo,down(2*Lp))-er[0])
                om=up(up(der)*h/(b-a))
                D,S,G,V=up(np.array([d,s,g,v])+er)
                zz=up(er[0]+2*er[1]*beta+er[2]*beta**2+er[3]*q**2)
                al=down(lo-zz)
                rho=up((om+2*S*beta+G*beta**2+V*q**2)/d0)
                worst=max(worst,rho)
                lift=up((D+(1+beta)*S+beta*G+q*V)/al)
                for m in tail:
                    qm=up(min(q,up(h/(2*m-1))));bm=up(61440*qm)
                    ql=up(min(q,up(h/(2*(m-5)-1))));bl=up(61440*ql)
                    low=down(max(al,down(d0-om-2*S*bm-G*bm*bm-V*qm*qm)))
                    bridge=up(om+S*(bm+bl)+G*bm*bl+V*qm*ql)
                    lift=up(lift*min(1.,up(bridge/low)))
                    tail[m]=max(tail[m],up((hi+zz)*lift**2))
                hl=up(herm[:,0]+2*beta*herm[:,1]+beta**2*herm[:,2]+q**2*herm[:,3])
                low=down(al-hl); good&=low>0
                ab=up(np.array([D,S,G,V])[None,:]+shift)
                mix=up(ab[:,0]+(1+beta)*ab[:,1]+beta*ab[:,2]+q*ab[:,3])
                direct=up(np.maximum.reduce((ab[:,0]+ab[:,1],ab[:,1]+ab[:,2],ab[:,3])))
                low=np.maximum(low,1e-80)
                inverse=np.maximum(inverse,up(mix/low))
                schur=np.maximum(schur,up(direct+up(mix*mix/low)))
    if count!=8770 or worst>=1:raise ValueError((count,worst))
    vals=dict(pairs=count,preconditioned_symmetric_radius=worst,
            discarded_temporal_schur=tail,
            shifted_reference=[[float(x),float(y),float(z)] for x,y,z,ok in zip(STEPS,inverse,schur,good) if ok])
    out.write_text(json.dumps(vals)+'\n');print(json.dumps(vals))
if __name__=='__main__':go(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
