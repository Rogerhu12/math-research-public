"""Continue the physical R497 field using the real-part deficit of its material harmonics."""
from decimal import Decimal, getcontext
import json
from pathlib import Path
import sys
import numpy as np
from r508_material_scalar import Scalar, Ball
getcontext().prec=75
root,receipt,outer=map(Path,sys.argv[1:4])
S=Scalar(root/'meta.json',root/'jets.bin')
mid=json.loads(receipt.read_text());outer=json.loads(outer.read_text())
e=97
sigma=['.055','.070','.085','.10','.12','.14','.16','.18']
def up(x):return (x*(1+2e-13)+1e-250)
def dec(x):return np.nextafter(float(x),np.inf)
def diffweights(s):
    z=Decimal(s);powers=[(z*n).exp() for n in range(e+2)]
    return (np.array([dec((a+1/a)/2-1) for a in powers]),np.array([dec(a-1) for a in powers]))
weights=[diffweights(s) for s in sigma]
t=S.times
lo=t[:-1];hi=t[1:]
iw=np.zeros(len(lo))
for j,(a,b) in enumerate(zip(mid['groups'],mid['groups'][1:])):
    mask=(hi>=a)&(lo<=b);iw[mask]=np.maximum(iw[mask],up(mid['upper'][j][8]))
# Both positive outer bridges have outward logarithmic w slope >=.97.
# Use a seven-term lower polynomial for exp(.97 d), all terms nonnegative.
def invcut(w,ds):
    x=.969999999*ds;term=np.ones(len(x));total=term.copy()
    for i in range(1,9):term=term*x/i;total+=term
    return up(1/(w*total))
south=lo<=2.39; iw[south]=np.maximum(iw[south],invcut(.01831562,lo[south]))
north=hi>=mid['groups'][-1];iw[north]=np.maximum(iw[north],invcut(.00973326,np.maximum(0.,t[-1]-hi[north])))
if np.any(iw<=0):raise ValueError('uncovered scalar clock')
cbase=np.full(len(lo),.38823)
# Each interval must be wholly contained in the stated group or outer collar.
for j,(a,b) in enumerate(zip(mid['groups'],mid['groups'][1:])):
    good=(lo>=a)&(hi<=b)
    cbase[good]=np.maximum(cbase[good],(1-2e-11)/(mid['upper'][j][0]*mid['upper'][j][11]))
for row in outer['rows']:
    good=hi<row['length']-2e-10 if row['side']=='south' else lo>t[-1]-row['length']+2e-10
    cbase[good]=np.maximum(cbase[good],(1-2e-11)/(.156*row['ellipticCoefficients'][5]))
def poly(coeff,x):
    z=Ball(0.)
    for a in coeff[::-1]:z=z*x+a
    return z
def moments(coeff,x):
    p=[Ball(0.)]+[Ball(float(a))/Ball(float(i+1)) for i,a in enumerate(coeff)]
    v=[Ball(0.),Ball(0.)]+[Ball(float(a))/Ball(float((i+1)*(i+2))) for i,a in enumerate(coeff)]
    return poly(p,x),poly(v,x)
f0=[0,0,0,1,-3,3,-1];f1=[0,0,0,-1,5,-9,7,-2]
t0,t1=Ball(5.05),Ball(6.);balW=t1-t0
def corrected_at_left(t):
    if t<=5.05:return Ball(0.),Ball(0.)
    x=(Ball(min(6.,t))-t0)/balW
    pa,va=moments(f0,x);pb,vb=moments(f1,x)
    p=balW*(S.ca*pa+S.cb*pb);v=balW*balW*(S.ca*va+S.cb*vb)
    if t>6.:v=v+(Ball(float(t))-t1)*p
    return v,p
def der(A):
    x=A*np.arange(A.shape[1]);b=np.zeros((len(A),A.shape[1]+1))
    b[:,:-1]+=4.37*x;b[:,1:]+=1.585*x;b[:,:-2]+=1.585*x[:,1:]
    return up(b)
def dot(A,x):return up(A@x[:A.shape[1]])
def rising(A,sz):
    L=Ball(6.)-Ball(5.05);q=(S.ca.mag()+S.cb.mag())/64
    p=up(q*.951);v=up(p*11.970)
    return [up(A[i]+[v,p,q][i]) for i in range(3)]
keys=['realWCost','realCCost','v','pw','aw','X','C','M','W']
boxes=np.zeros((len(sigma),len(keys)));lower=np.full(len(sigma),100.0)
for start in range(0,len(lo),64):
    ii=np.arange(start,min(len(lo),start+64))
    # One common interval covers every point of each original scalar node pair.
    gridv=[];gridp=[];gridq=[]
    for i in ii:
        v,p,h,q=S.data(i);dv,dp=corrected_at_left(t[i]);v=v+dv;p=p+dp
        bq=up((S.ca.mag()+S.cb.mag())/64) if lo[i]<6. and hi[i]>5.05 else 0.
        Q=up(sum(a.mag() for a in q)+bq);P=up(p.mag()+h.mag()*Q)
        gridv.append(up(v.mag()+h.mag()*P));gridp.append(P);gridq.append(Q)
    V,P,Q=map(np.array,(gridv,gridp,gridq))
    A=der(V);AA=der(A);PA=der(P);inv=iw[ii];inv2=up(inv**2)
    for k,(cw,ew) in enumerate(weights):
        cv,cp,ca=(dot(X,cw) for X in (V,P,A));ev,ep,ea=(dot(X,ew) for X in (V,P,A))
        rp,ra=up(inv*cp),up(inv*ca);ap,aa=up(inv*ep),up(inv*ea)
        Wr=up(2*cv+rp*(3.030+rp)+ra*(1.030+ra));Wa=up(2*ev+ap*(3.030+ap)+aa*(1.030+aa))
        Cr=up(inv2*(dot(AA,cw)+1.002*cp));Ca=up(inv2*(dot(AA,ew)+1.002*ep))
        Xa=up(inv2*(dot(Q,ew)+1.002*ep));Ma=up(inv2*(dot(PA,ew)+1.002*ea))
        lower[k]=min(lower[k],np.min(cbase[ii]*(1-2e-12)-Cr))
        vals=[Wr,Cr,up(2.21212+ev),up(1.515+ap),up(.515+aa),up(8.152+Xa),up(7.525+Ca),up(1.141+Ma),up(7.001+Wa)]
        boxes[k]=np.maximum(boxes[k],[a.max() for a in vals])
out=[]
for k,z in enumerate(sigma):
    ez=Decimal(z).exp();a=Decimal.from_float(.43);physical=((ez+a)/(1+a*ez)).ln()
    wr=np.nextafter(.63157-boxes[k,0],-np.inf);cr=np.nextafter(lower[k],-np.inf)
    out.append(dict(widthY=z,physicalPhi=np.nextafter(float(physical),-np.inf),ReW=wr,ReNegativeC=cr,**dict(zip(keys,boxes[k]))))
print(json.dumps(dict(cells=len(lo),rows=out),separators=(',',':')),flush=True)
