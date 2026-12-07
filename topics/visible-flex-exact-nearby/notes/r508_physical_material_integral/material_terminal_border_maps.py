"""Two complete bordered loads after a true local Dirichlet elimination."""
import hashlib
import json
import math
import struct
from pathlib import Path
import numpy as np
from material_terminal_lift_residual import EPS

def cube_norm(moments):
    # The factor two accounts for the negative Fourier frequencies.
    w=np.full(moments.shape[1],2.);w[0]=1.
    return float(np.sum(np.sqrt(np.sum(moments**2*w[None,:],axis=1))))*(1+(moments.size+32)*EPS)+1e-149

def price(bank,clock,change,direct,actual_excess,actual_d,reference_excess,reference_d):
    l,r=direct['interval'];Ed,Ea,Ev=direct['trialRootMeanSquares'];h=(r-l)*(1+4*EPS);t=h/3.14159265358979
    c0=c1=g0=g1=dclock=0.;cb=None;first=None;spread=0.
    for row in clock:
        if row[1]<=l or row[0]>=r:continue
        if cb is None:cb=row[3]
        dclock=max(dclock,abs(row[3]-cb)+sum(abs(x) for x in row[4:6]))
        c0=max(c0,sum(abs(x) for x in row[3:6]));c1=max(c1,row[6])
        g0=max(g0,sum(abs(x) for x in row[7:10]));g1=max(g1,row[10])
    present=np.zeros(4);error=np.zeros(4);started=False;end=l
    for path in bank:
        with path.open('rb') as f:
            if f.read(10)!=b'MTERM001\x08\x04':raise ValueError('wrong cubic bank')
            while head:=f.read(80):
                aa,bb,*e=struct.unpack('<10d',head);use=bb>l and aa<r
                S=np.zeros((4,4,355)) if use else None
                for j in range(32):
                    n=struct.unpack('<H',f.read(2))[0]
                    if n>709:raise ValueError('invalid Fourier length')
                    if use and j>=16:
                        data=np.frombuffer(f.read(8*n),'<f8');q=min(355,n)
                        S[(j-16)//4,j%4,:q]=data[:q]
                    else:f.seek(8*n,1)
                if not use:continue
                if max(aa,l)!=end:raise ValueError('gap or overlap in border bank')
                started=True;end=min(r,bb)
                if first is None:first=S[0,0].copy()
                delta=S[0].copy();delta[0]-=first
                spread=max(spread,cube_norm(delta)+4*EPS*(cube_norm(S[0])+cube_norm(first[None,:])))
                present=np.maximum(present,[cube_norm(x) for x in S])
                error=np.maximum(error,e[4:8])
    if not started or end!=r:raise ValueError('incomplete panel')
    # c0 and g0 are maxima of the exact stored quadratic polynomials;
    # c1 and g1 enclose the clock model errors for the actual shape.
    pad=1+2e-11
    c0*=pad;g0*=pad;c1*=pad;g1*=pad
    p,q,m,k=present;ep,eq,em,ek=error
    L=np.array([[c0*p/16,(g0*q+c0*m)/16],[0.,k]])*pad
    F=np.array([[(c0*ep+c1*(p+ep))/16+change[0],(g0*eq+g1*(q+eq)+c0*em+c1*(m+em))/16+change[1]],[0.,ek]])*pad+1e-149
    rows=[]
    if cb is None:raise ValueError('no metric control on this interval')
    fluxcenter=(dclock*p+abs(cb)*spread)*pad/16
    for j,(before,delta) in enumerate(zip(L,F)):
        after=before+delta
        flux=min(before[0],fluxcenter) if j==0 else 0.
        nz0=math.sqrt(h)*(flux+t*before[1])*pad
        nz1=math.sqrt(h)*(flux+delta[0]+t*after[1])*pad
        b=h*(Ed*delta[0]+Ev*delta[1])*pad
        # Each excess bounds the energy of U minus its own harmonic extension.
        true=nz1*math.sqrt(actual_excess/actual_d)*pad
        reference=nz0*math.sqrt(reference_excess/reference_d)*pad
        rows.append(dict(bankPointwise=before.tolist(),deltaPointwise=delta.tolist(),direct=b,
            zeroTestFlux=flux,actualLiftError=true,finiteLiftError=reference,condensedColumnDifference=(b+true+reference)*pad))
    return rows

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser();a.add_argument('bank',type=Path);a.add_argument('clock',type=Path)
    a.add_argument('receipt',type=Path);z=a.parse_args();raw=z.clock.read_bytes()
    if hashlib.sha256(raw).hexdigest()!='f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d':raise ValueError('incorrect shape clock')
    v=json.loads(z.receipt.read_bytes());f=v['directForm'];a=v['endpointMap']
    # Bank continuum cone was above .42878280; reducing only by the cubic error
    # still leaves .4287827 for the exact finite Galerkin interior.
    print(json.dumps(price([z.bank],json.loads(raw),v['example'][-2:],f,a['scaledEndpointFormExcess'],
         a['lockedDirichletCoercivity'],8.69e-13,.4287827)))
