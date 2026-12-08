"""Signed-strip Green bounds after continuum radial bubble condensation."""
from decimal import Decimal as D, getcontext
import json
from pathlib import Path
import sys

import numpy as np

from matched_compact_condensation import cells, load_zip

# The original real and shifted multipliers are simple Fourier series.
# All positive binary64 expressions below get a relative enlargement
# 1e-9 (over 2e6 unit roundoffs), with an additive floor for underflow.
fee = 1.000000001
getcontext().prec=55
r0=D('.055')
orders=[D(i)/1000 for i in (1,2,3,4,5,6,8,10,12,14,16,18,20,24,28,32)]
steps=np.array(list(map(float,orders)))
weights=[x/r0 for x in orders]
wide=np.array([float((r0*k).exp()+(-r0*k).exp())*fee for k in range(709)])
shifts=np.array([[float((x*k).exp()-(-x*k).exp())*fee for k in range(709)] for x in orders])
full = np.array([7300.,7300.,7300.,32000.])

def certify(bank, output, plan_path):
    boxes = np.array(json.loads(plan_path.read_text()))
    allg=np.zeros(len(steps)); eta=np.zeros(len(steps)); kw=np.zeros(len(steps))
    valid=np.ones(len(steps),dtype=bool)
    count=0
    for path in sorted(bank.glob('bank-*.zip')):
        for off,l,r,eps,coeff in cells(load_zip(path)):
            l,r=float(l),float(r)
            if r<=4.29 or l>=7.11:continue
            coeffsum=np.zeros((4,709))
            for i,c in enumerate(coeff):
                coeffsum[i//4,:len(c)]+=np.abs(c)
            wide_bound=(full+np.sum(coeffsum*wide[None,:],axis=1))*fee+1e-90
            center_shift=shifts@coeffsum.T
            for j,row in enumerate(boxes):
                a,b,p,lo,hi,dr,ds,dg,dv,d,s,g,v=row
                if b<=l or a>=r:continue
                q=2.**(-p)/3.14159*fee
                beta=61440*q
                real=(np.array([dr,ds,dg,dv])+8.63*np.array(eps,dtype=float)+1e-15)*fee
                if np.any(real>wide_bound):raise ValueError('inverted interpolation controls')
                # Three-lines for actual minus signed center; the real-axis
                # shift of the center is bounded directly, with paired signs.
                ld=[D.from_float(float(x)).ln() for x in real]
                lr=[D.from_float(float(x)).ln()-v for x,v in zip(wide_bound,ld)]
                shifted_err=np.array([[float((v+y*z).exp())*fee for v,z in zip(ld,lr)] for y in weights])
                delta=(center_shift+real+shifted_err)*fee+1e-90
                total=np.array([d,s,g,v])[None,:]+delta
                loss=(delta[:,0]+2*beta*delta[:,1]+beta**2*delta[:,2]+q**2*delta[:,3])*fee+1e-80
                left=(lo-loss)/fee-1e-80
                good=left>0
                general=np.maximum.reduce([total[:,0]+total[:,1],total[:,1]+total[:,2],total[:,3]])
                mixed=total[:,0]+(1+beta)*total[:,1]+beta*total[:,2]+q*total[:,3]
                val=np.where(good,(general+mixed*mixed/np.maximum(left,1e-80))*fee+1e-70,np.inf)
                crossfee=mixed/np.maximum(left,1e-80)
                eta=np.maximum(eta,1260000*(1.415+crossfee*(1+q))*fee)
                kw=np.maximum(kw,66*(1+q*crossfee)*fee)
                allg=np.maximum(allg,val);valid&=good
                count+=1
    if not count or not valid[0]:raise ValueError('no complete angular interval')
    prices=[(float(x),float(y))for x,y,ok in zip(steps,allg,valid)if ok]
    out={'pairs':count,'continuum_shifted_norm':prices,'cross':{},'parameter':{}}
    for gap in [354,708,1024,2048,4096,8192,16384,20000]:
        out['cross'][gap]=min(2*y*float((-D(str(x))*gap).exp())*fee+1e-280 for x,y in prices)
        out['parameter'][gap]=[
            min(2.376*y*float((-x*gap).exp())*fee+1e-280 for x,y,p in zip(orders,arr,valid) if p)
            for arr in (eta,kw)]
    output.write_text(json.dumps(out)+'\n')
    print(json.dumps(out))
if __name__=='__main__':
    certify(Path(sys.argv[1]),Path(sys.argv[3]),Path(sys.argv[2]))
