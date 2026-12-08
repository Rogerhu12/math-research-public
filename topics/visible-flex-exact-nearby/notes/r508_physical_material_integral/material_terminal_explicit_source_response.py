"""Bound the actual R607 source response in the two signed meridian comparisons."""
import json,math,sys
from pathlib import Path
import numpy as np
from material_terminal_explicit_trial import geometry,combined_taylor
from material_terminal_explicit_radial_spikes import find
from material_terminal_joint_source import common_weights,RESERVE

def polar_return():
    h=2.**-16;n=355;r=.019;J=.111;W=4.34
    tails=[]
    for p,q in ((1.728482e-14,3.364e-11),(1.185598e-14,1.773e-11)):
        p*=1.04**(-n)
        q*=math.sqrt(2)*math.exp(-r*n)
        z=h*.122505*p+h*h*.010404*q;t=.478092*p+h*.039842*q
        tails.append(math.sqrt(h)*math.hypot(z,t,3*n*z)*(1+1e-8))
    # Compare the same genuine fixed metric between v-L and the final v.
    E=1.1951e-8*1.00001;H=.000098801*1.00001
    dw=2*E+(2*.795+E)*E+(2*.016+E)*E
    dj=1.5*J*dw/W;D=3.001*dj+J*E;S=1.181*dj+J*E;G=3.001*dj+J*H
    df=3.001*(H+E)+2*1.181*E+10*dw;f=3.001**2+1.181**2+10*8.7
    V=.0184**2*(20*dj+3*(J*df/W+f*dj/W+f*J*dw/W**2))
    change=max((D+G+math.hypot(D-G,2*S))/2,V)*(1+1e-8)
    high=math.hypot(*tails)*(1+1e-8)
    return high,change,(.47*high+change*3.917e-17)*(1+1e-8)

def main(root,notes):
    z=np.load(find(root,'candidate-slot-comparison.npz','6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6'))
    nodes=z['nodes'];weights=common_weights(root,nodes)
    d=next((root/'narrow').rglob('short-collars.json'))
    data=json.loads(d.read_text())
    arrays=[]
    for name in ('material-jets.npy','physical-jets.npy','component-norms.npy'):
        path=find(root/'narrow',name,data['files'][name]);arrays.append(np.load(path,mmap_mode='r'))
    if data['files']['physical-jets.npy']!='9e0e3e01fe52e5ea8d6403040815a6c68ce60bbd724a368ef6a397f56283c40d':raise ValueError('different narrow response')
    md=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    lo,hi,den,outer,_=geometry(nodes,md)
    taylor=combined_taylor(nodes,lo,hi,den,outer,*arrays,1.,1.)
    Lhigh,Lchange,Lrem=polar_return()
    # Includes entire zero-end physical source and the exact projected lift return.
    # Actual J on the zero-trace lift on these polar supports has norm below .47.
    zero=(1.220e-15+.47*3.917e-17)*1.533/math.sqrt(.0998)
    original=5.156404e-13
    # True physical conversion of the five represented inputs, free-cap Taylor
    # price, narrow smooth-minus-P6 linear price, and removed scalar.
    extra=2.516927e-18+2e-23+4.583150e-19+4.329382*7.223e-20+Lrem
    results=[];independent=[]
    for k in range(20,1000):
        rho=RESERVE*k/1000
        sigma=math.floor((2442279e-16-.49*rho-2e-15)*1e17)/1e17
        if sigma<=0:continue
        w=(weights-RESERVE+rho)*(1-1e-9)
        if w.min()<=0:raise ValueError('nonpositive source dual')
        qt=math.sqrt(np.sum(taylor*taylor/w))*(1+2e-8)
        base=original*math.sqrt(RESERVE/rho)*(1+1e-9)
        price=3.917e-17+math.hypot(base+qt+extra/math.sqrt(rho),math.sqrt(306)*zero)/math.sqrt(sigma)
        results.append([price*(1+1e-8),rho,sigma,base,qt])
        backup=3.917e-17+math.hypot(base+qt+(extra+1.716416e-17+1e-21)/math.sqrt(rho),math.sqrt(306)*zero)/math.sqrt(sigma)
        independent.append([backup*(1+1e-8),rho,sigma])
    best=min(results)
    print(json.dumps(dict(field='R607',norm='all physical material H1 meridians j=0..354 plus both scalar coordinates',resolvent=best[0],withIndependentRawTransfer=min(independent),rho=best[1],sigma=best[2],referenceRetained=best[3],taylorRetained=best[4],
        ordinaryExtra=extra,zeroInverseEnergy=zero,capHigh= Lhigh,capJacChange=Lchange,capReturnError=Lrem)),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
