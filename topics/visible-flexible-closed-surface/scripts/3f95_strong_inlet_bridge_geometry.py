"""Actual full-circle R327 inlet remainder in the raised physical bridge."""
from fractions import Fraction as Q
import math
import numpy as np
from mpmath import iv

def samples(I,mat,n,center):
    rows=np.array(mat["rows"]);U=iv.pi/3;c=iv.mpf(".617")
    result=[]
    for i in range(n):
        # On global u in [0,pi/3], local material q=pi/3-u, reflected.
        j=n-1-i
        l=(j+.5)*U/n if center else j*U/n
        r=(j+.5)*U/n if center else (j+1)*U/n
        ll,rr=I.iv_pair(l)[0],I.iv_pair(r)[1]
        parts=[]
        if ll<=.790000000000001:
            q=iv.mpf([ll,min(rr,.790000000000001)])
            v=c*q
            parts.append([I.iv_pair(v),I.iv_pair(c),I.iv_pair((1-iv.cos(v))/c),I.iv_pair(iv.sin(v)/c)])
        g=rows[(rows[:,0,0]<=rr)&(rows[:,0,1]>=ll)]
        if len(g):parts.append(np.stack((g[:,1:,0].min(axis=0),g[:,1:,1].max(axis=0)),axis=1))
        if not parts:raise ValueError("Uncovered R327 true Frenet angle")
        v,k,s,co=[iv.mpf([min(p[j][0] for p in parts),max(p[j][1] for p in parts)]) for j in range(4)]
        cr,sr=iv.cos(U),iv.sin(U);X,Y=iv.mpf(mat["A"])-s,-co;beta=U-v
        P=[cr*X-sr*Y,sr*X+cr*Y,iv.mpf(0)]
        T=[-iv.sin(beta),iv.cos(beta),iv.mpf(0)]
        A=[-k*iv.cos(beta),-k*iv.sin(beta),iv.mpf(0)]
        result.append([[I.iv_pair(x) for x in q] for q in (P,T,A)])
    Z=np.array(result)
    return [[(Z[:,a,d,0],Z[:,a,d,1]) for d in range(3)] for a in range(3)]
def tables(I,n,m):
    re=[];im=[]
    for i in range(n):
        t=(2*i+1)*iv.pi/(6*n)
        cr,sr=iv.cos(t),iv.sin(t)
        row=[];imag=[]
        for j in range(m+1):
            if j%12==0:z=iv.cos(t*j),iv.sin(t*j)
            p,q=[I.iv_pair(x) for x in z]
            if max(p[1]-p[0],q[1]-q[0])>1e-14:raise ArithmeticError("Trig width")
            row.append((p[0]+p[1])/2);imag.append((q[0]+q[1])/2)
            z=z[0]*cr-z[1]*sr,z[0]*sr+z[1]*cr
        re.append(row);im.append(imag)
    return np.array(re),np.array(im)
def symmetry_error(S):
    # Split the real Nyquist cosine into its positive and negative complex halves.
    # On xy retain real coefficients of frequencies ==1 mod 3, on z real
    # coefficients ==0 mod 3. Those are exactly the dihedral equivariants.
    ks=np.arange(len(S[0]));k=np.r_[ks,-ks[1:]]
    w=np.ones(len(ks));w[-1]=.5
    w=np.r_[w,w[1:]]
    out={}
    for d,C in enumerate(S):
        s=np.concatenate((C,np.conj(C[1:])),axis=0)
        # Amplify absolute rounding error before measuring the modal defect.
        s[0]=C[0].real  # Real-part reconstruction at zero frequency.
        h=s[:,0]+1j*s[:,1];v=s[:,2]
        hp=np.where(k%3==1,h.real,0.)
        vp=np.where(k%3==0,v.real,0.)
        err=abs((h-hp).real)+abs((h-hp).imag)+abs((v-vp).real)+abs((v-vp).imag)
        err+=4e-15*(abs(s.real)+abs(s.imag)).sum(axis=1)+1e-290
        for b in range(3):out[d,b]=float((err@(w*abs(k)**b))*(1+2e-12)+1e-280)
    return out
def residual(I,mat,S,desc,dc,angles,N,du,m):
    trig=tables(I,N,m)
    k=np.array(desc)[:,1]
    nat=[samples(I,mat,N,c) for c in (False,True)]
    errors=symmetry_error(S)
    def calc(center):
        out={}
        wd=0. if center else du
        C0,S0=[(I.lo(q[:,1]-wd-2e-14),I.hi(q[:,1]+wd+2e-14)) for q in trig]
        for d in range(3):
            coef=S[d].view(float).reshape(*S[d].shape,2)
            for b in range(3):
                v=I.boxes(I.pt(coef),m,trig,wd,b)
                if d==0:v=[I.add(p,q) for p,q in zip(v,nat[int(center)][b])]
                if (d,b)==(0,0):v[2]=I.add(v[2],(I.lo(.35+.16),I.hi(.35+.16)))
                if (d,b)==(1,0):v[2]=I.add(v[2],I.pt(1.))
                v=[I.add(I.mult(C0,v[0]),I.mult(S0,v[1])),I.sub(I.mult(C0,v[1]),I.mult(S0,v[0])),v[2]]
                low=angles[b,0]@dc[d]
                mag=(abs(dc[d])@(k+1.)**b)
                off=3e-12*(1+mag)+wd*(abs(dc[d])@((k+1.)**b*k))
                out[d,b]=[I.sub(vj,(I.lo(low[:,j]-off),I.hi(low[:,j]+off))) for j,vj in enumerate(v)]
        return out
    full=calc(False);middle=calc(True)
    for d in range(3):
        for b in (1,0):
            cur=full[d,b];nxt=full[d,b+1]
            der=[I.add(nxt[0],cur[1]),I.sub(nxt[1],cur[0]),nxt[2]]
            for j in range(3):
                v=I.add(middle[d,b][j],I.mult((-du,du),der[j]))
                full[d,b][j]=np.maximum(cur[j][0],v[0]),np.minimum(cur[j][1],v[1])
                if np.any(full[d,b][j][1]<full[d,b][j][0]):raise ArithmeticError("Inconsistent true inlet enclosure")
    for (d,b),v in full.items():
        delta=2*errors[d,b]
        full[d,b]=[(I.lo(x-delta),I.hi(y+delta)) for x,y in v]
    return full,errors
def add_inlet(I,jets,full,H,L,t0,t1):
    cap=Q(.095);tm=(t0+t1)/2;rad=(t1-t0)/2/cap
    for (r,b),vec in jets.items():
        for d in range(3):
            h=list(H[d])
            for _ in range(r):h=[j*h[j] for j in range(1,len(h))]
            # Center the quintic at the exact radial midpoint, then sum its
            # nonconstant absolute Taylor coefficients on the exact half span.
            tr=[sum(h[j]*math.comb(j,i)*(tm/cap)**(j-i) for j in range(i,len(h))) for i in range(len(h))]
            mult=(Q(L)*cap)**(d-r)
            e=sum(abs(x)*rad**i for i,x in enumerate(tr) if i)*mult
            val=tr[0]*mult
            ff=I.lo(float(val-e)),I.hi(float(val+e))
            for j in range(3):vec[j]=I.add(vec[j],I.mult(ff,full[d,b][j]))
