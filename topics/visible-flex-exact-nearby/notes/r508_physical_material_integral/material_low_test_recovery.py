"""Recover low material tests from the 17 prescribed polar heights in full H1."""
import hashlib,json,sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,dot_matrix

HASH=('fc9ddf424ac3595ae5c288961a04537752f5db7fdaf7b96d0d54acb736e71010','4b4547da8772837d676b114546c3fb1c408cbdcb020e851c0ba4967e0f182a7b')

def recovery(directory):
    m=192; a=Fraction(-43,100); f=[Fraction(1)]+[Fraction(0)]*m
    coeff=[]
    for j in range(16):
        coeff.append([float(t) for t in f])
        t=[-a*f[0]]
        for k in range(1,m+1):t.append(a*t[-1]+f[k-1]-a*f[k])
        f=t
    A=np.array(coeff).T
    A=Ball(A,np.maximum(np.nextafter(A,np.inf)-A,A-np.nextafter(A,-np.inf)))
    j=np.arange(16); k=np.arange(m+1)
    # Unit material H1 coordinates, uniform y Sobolev coefficients.
    normal=Ball(np.where(j==0,1.,np.sqrt(2.))/np.sqrt(1+9*j*j),3e-16)
    weight=Ball(np.sqrt((1+9*k*k)/np.where(k==0,1,2)),1e-13)
    E=A*normal*weight.at((slice(None),None))
    out=[]
    for side in range(2):
        path=directory/f'cols-{side}.npz'
        with path.open('rb') as stream:
            if hashlib.file_digest(stream,'sha256').hexdigest()!=HASH[side]:raise ValueError('input changed')
        with np.load(path) as z:
            if list(z['orders'])!=list(range(8,25)):raise ValueError('orders')
            H=np.zeros((m+1,17));H[:65]=z['boundary']
        Z=Ball(H)*weight.at((slice(None),None))
        L=np.linalg.lstsq(Z.c,E.c,rcond=None)[0]
        _,_,V=np.linalg.svd(E.c-Z.c@L,full_matrices=False)
        row={'cap':side,'ranks':{}}
        # |invB(z)|<(1.4-.43)/(1-.43*1.4)<2.44 on |z|=1.4.
        # For each unit e_j the two-sided real-cosine tail at k>192 has
        # material H1 norm < 2e-17 by sqrt(2)*2.44^15 sum(1+7.53k)*1.4^-k.
        # A possible sub-ulp change of the binary Mobius parameter adds at
        # most 1e-12 per unit e_j in H1 (differentiate the explicit phase).
        residual=E-dot_matrix(Z,Ball(L))
        u=np.nextafter(np.sqrt(2.51),np.inf)
        def value(x):return float(np.nextafter(np.max(x.mag()),np.inf))
        row['single']=[value(Ball(u)*(Ball(residual.mag()[:,i])*Ball(residual.mag()[:,i])).sum().sqrt()+Ball(2e-12)) for i in j]
        for n in (5,6,7,8,9):
            P=Ball(V[-n:].T)
            B=dot_matrix(residual,P)
            # Frobenius bound for the retained error, and separate analytic tail.
            norm=Ball(B.mag())*Ball(B.mag())
            err=dot_matrix(Ball(P.c.T),P)-Ball(np.eye(n))
            defect=value(Ball(err.mag()).sum(axis=1))
            factor=(1-Ball(defect)).sqrt()
            re=(Ball(u)*norm.sum().sqrt()+Ball(1e-11))/factor
            lv=dot_matrix(Ball(L),P)
            coeffNorm=(Ball(lv.mag())*Ball(lv.mag())).sum().sqrt()/factor
            row['ranks'][n]=[value(re),value(coeffNorm)]
        out.append(row)
    return out

if __name__=='__main__':print(json.dumps(recovery(Path(sys.argv[1])),separators=(',',':')))
