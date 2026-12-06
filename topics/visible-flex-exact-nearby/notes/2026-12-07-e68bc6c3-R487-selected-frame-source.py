"""Pair the actual body primitives and complete raw caps with the selected normed frames."""
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import splu

task = Path(sys.argv[1])
here = Path(__file__).parent
spec = importlib.util.spec_from_file_location("original_system", here / "2026-12-06-e68bc6c3-R487-low-schur-select-directions.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
head=json.loads((task/"directional-head.json").read_text())
obs=json.loads((task/"refined-polar-source.json").read_text())
base=json.loads((here/"2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json").read_text())
original=json.loads((here/"2026-12-06-e68bc6c3-R487-low-schur-selected-physical-directions-receipt.json").read_text())
P=1<<128
def down(x):
    a,b=float(x).as_integer_ratio()
    return a*P//b
def up(x):
    return -down(-x)
def ab(x):return max(abs(x[0]),abs(x[1]))
def interval(x):return (down(x),up(x))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[1],x[1]-y[0])
def prod(x,y):
    p=[i*j for i in x for j in y]
    return min(p)//P,-(-max(p)//P)
def dpos(x,y):
    assert y[0]>0
    return (min(i*P//j for i in x for j in y),max(-(-i*P//j) for i in x for j in y))
def raw(q):return (int(q['loQ128']),int(q['hiQ128']))
def report(x):return [str(x[0]),str(x[1])]
def as_upper(x):return math.nextafter(x/P,math.inf)
def mid(x):return .5*((int(x['loQ128'])/P)+(int(x['hiQ128'])/P))
def pair_primitive(m,frame):
    vals=frame[:-2].reshape(len(head['grid']),m+1)
    loop=[(0,0) for j in range(m+1)]
    grad=[0]*(m+1);mass=[0]*(m+1)
    grid=[interval(x) for x in head['grid']]
    v0=[interval(x) for x in vals[0]]
    for it in range(len(grid)-1):
        h=sub(grid[it+1],grid[it]);v1=[interval(x) for x in vals[it+1]]
        for j,(a,b) in enumerate(zip(v0,v1)):
            dm=ab(sub(b,a))
            grad[j]+=(dm*dm+h[0]-1)//h[0]
            mass[j]+=dpos(prod(h,add(add(prod(a,a),prod(a,b)),prod(b,b))), (3*P,3*P))[1]
            loop[j]=add(loop[j],dpos(prod(h,add(a,b)),(2*P,2*P)))
        v0=v1
    rows=base['parts']['signedForcing']['completeLowWithSignedCaps']['rows']
    sig=(0,0);err=0;costs=[]
    for j in range(m+1):
        r=rows[j]
        sig=add(sig,prod(dpos(loop[j],grid[-1]),raw(r['integral'])))
        sig=add(sig,prod(interval(vals[0,j]),raw(r['south'])))
        sig=add(sig,prod(interval(vals[-1,j]),raw(obs['rows'][j]['north'])))
        dj=math.isqrt(grad[j]*P)+1
        cost=prod((dj,dj),interval(r['centeredPrimitiveL2Upper']))[1]
        err+=cost;costs.append(as_upper(cost))
    for a,d in zip(frame[-2:],[4.4181e-16,8.747e-17]):
        err+=prod((0,ab(interval(a))),(0,up(d)))[1]
    # Exact Z-feedback. Duhamel elimination of the data, with the same mixed
    # block and zero-nodal source bound as the R512 theorem.
    norm2=sum((grad[j]+(1+9*j*j)*mass[j]+(j>0))//(2 if j else 1) for j in range(m+1))+sum(prod(interval(x),interval(x))[1] for x in frame[-2:])
    frame_upper=as_upper(math.isqrt(norm2*P)+1)
    radial=frame_upper*(0.304343 if m==3 else 0.366012)*(7.608e-9/(1449*3.14))*1.00000001
    err+=up(radial)
    return {"signedMeanAndCap":report(sig),"primitiveFees":costs,"frameNormUpper":frame_upper,"zeroNodalAllowance":radial,
            "reducedInterval":report((sig[0]-err,sig[1]+err)),"reducedPairUpper":as_upper(ab(sig)+err)}
def main():
    rawdata=np.memmap(task/"directional-head.bin",dtype='<f8',mode='r').reshape(len(head["grid"])-1,3,9,15)
    if head['coefficientHash']!=original['input']['coefficientHash']:raise ValueError('changed observer angular material coefficients')
    body=np.fromfile(task/"sampled-body-load.bin",dtype='<f8').reshape(len(head['grid']),8)
    rows=base['parts']['signedForcing']['completeLowWithSignedCaps']['rows']
    for m in [3,7]:
        nominal=old.direction_receipt(head,rawdata,m,task)
        earlier=next(q for q in original['parts'] if q['m']==m)
        # A different BLAS may legitimately select a different frame: then
        # report its reproducibility state but never use the old Ritz residual on it.
        same=nominal['leftCoefficientHash']==earlier['leftCoefficientHash'] and nominal['rightCoefficientHash']==earlier['rightCoefficientHash']
        frame=np.load(task/('selected-m%d.npz'%m))
        actual=[pair_primitive(m,frame['left'][:,j]) for j in range(2)]
        J,L,_,_,_,grid=old.system(head,rawdata,m)
        f=body[:,:m+1].copy()
        f[0]+=np.array([mid(r['south']) for r in rows[:m+1]])
        f[-1]+=np.array([mid(r['north']) for r in obs['rows'][:m+1]])
        rhs=np.r_[f.ravel(),-4.418e-16,-8.746e-17]
        x=splu(J,permc_spec='COLAMD').solve(rhs)
        field=x[:-2].reshape(-1,m+1)
        ea=(L.T@x)
        report0={"m":m,"oldFrameByteIdentity":same,"newLeftHash":nominal['leftCoefficientHash'],"newRightHash":nominal['rightCoefficientHash'],
                 "rigorousPair":actual,"nominalSignedRhsOnLeft":(frame['left'].T@rhs).tolist(),"nominalNewtonH1Product":float(np.linalg.norm(ea)),
                 "nominalResponse":x[-2:].tolist(),"nominalPerModeFieldSup":np.max(abs(field),axis=0).tolist(),"sampledSignedBodyTotal":np.sum(body[:,:m+1],axis=0).tolist()}
        np.save(task/('newton-m%d.npy'%m),x)
        print("DIRECT_PHYSICAL_SOURCE_ON_SELECTED_FRAME "+json.dumps(report0,separators=(',',':')),flush=True)
if __name__=='__main__':main()
