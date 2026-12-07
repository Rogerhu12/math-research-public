"""Exact low material length on stored quintics and measured whole area on the independent grids."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np
from scipy.integrate import simpson
from functools import lru_cache
q=F(23,20);w=1+q*q;L=F(31,5);H=F(-5,2);a=F(1,4);S=18
zero=F(0);one=F(1)
hp=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,F(1,2),F(-3,2),F(3,2),F(-1,2)],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,F(1,2),-1,F(1,2)]]
knots=[zero]*6+[F(i,S) for i in range(1,S)]+[one]*6
def val(t):
    if t==1:return [zero]*(S-1)
    @lru_cache(None)
    def bs(i,p):
        if p==0:return int(knots[i]<=t<knots[i+1])
        v=zero
        if knots[i+p]>knots[i]:v+=(t-knots[i])/(knots[i+p]-knots[i])*bs(i,p-1)
        if knots[i+p+1]>knots[i+1]:v+=(knots[i+p+1]-t)/(knots[i+p+1]-knots[i+1])*bs(i+1,p-1)
        return v
    return [bs(i,5) for i in range(3,len(knots)-9)]
def inv(A):
    n=len(A);B=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if B[k][i]);B[i],B[k]=B[k],B[i]
        v=B[i][i];B[i]=[x/v for x in B[i]]
        for k in range(n):
            if k!=i:
                v=B[k][i];B[k]=[x-v*y for x,y in zip(B[k],B[i])]
    return [v[n:] for v in B]
def ubnorm(p):
    z=sum(x*x for x in p);b=10**14
    g=math.isqrt((z.numerator*b*b)//z.denominator)
    return F(g+1,b)
def lobound(p):return ubnorm(p)-F(1,10**14)
def md(p,q,sign=1):return [x+sign*y for x,y in zip(p,q)]
def axis_controls(C,high):
    n=C.shape[1];theta=[one]
    co=(1,0,-1,0);si=(0,1,0,-1)
    for i in range(1,(n+1)//2):
        theta.extend([one,zero] if high else [F(co[i%4]),F(si[i%4])])
    corr=[[sum(F(float(v))*a for v,a in zip(C[i,:,j],theta)) for j in range(3)] for i in range(len(C))]
    sig=one if high else -one
    r=q-q**3/3;rp=(1-q*q)/w;rpp=-4*q/w**3
    zp=sig*2*q/w;zpp=sig*2*(1-q*q)/w**3
    def point(r,z):return [r,zero,z] if high else [zero,r,z]
    J=[point(r,sig*q*q),point(L*rp,L*zp),point(L*L*rpp,L*L*zpp),
       point(a,H),point(-L,0),point(0,0)]
    def fv(t):
        basis=[sum(F(z)*t**j for j,z in enumerate(p)) for p in hp]
        y=[sum(a*p[j] for a,p in zip(basis,J)) for j in range(3)]
        rad=val(t)
        if len(rad)!=len(C):raise ArithmeticError(('radial width',len(rad),len(C)))
        return [y[j]+sum(v*p[j] for v,p in zip(rad,corr)) for j in range(3)]
    nodes=[F(i,5) for i in range(6)]
    Qinv=inv([[math.comb(5,k)*t**k*(1-t)**(5-k) for k in range(6)] for t in nodes])
    return [[[sum(Qinv[i][j]*coords[j][k] for j in range(6)) for k in range(3)] for i in range(6)]
       for m in range(S) for coords in [[fv((m+t)/S) for t in nodes]]]
def biset(ctrl):
    table=[ctrl]
    for j in range(5):
        last=table[-1];table.append([[v/2 for v in md(p,q)] for p,q in zip(last,last[1:])])
    return [row[0] for row in table],[row[-1] for row in table[::-1]]
def budget(C,hi):
    ctrl=axis_controls(C,hi);tot=zero;small=zero
    for _ in range(4):ctrl=[s for v in ctrl for s in biset(v)]
    for v in ctrl:
        small+=lobound(md(v[0],v[-1],-1));tot+=sum(ubnorm(md(p,q,-1)) for p,q in zip(v,v[1:]))
    return dict(lower=str(small),upper=str(tot),decimal=[float(small),float(tot)],intervals=len(ctrl))
def main():
    out=Path('out');out.mkdir(exist_ok=True);records={}
    for j in range(3):
        f=next(Path('retained').rglob('independent-physical-'+str(j)+'.npz'));d=np.load(f)
        C=d['coeff'];J=d['shoulder_six'];u=d['u'];theta=d['theta'];s=u*float(d['L'])
        tangent=J[:,:,1];circ=J[:,:,2];area=np.linalg.norm(np.cross(tangent,circ),axis=2)
        ar=simpson(area.mean(1),x=s)*2*np.pi+np.pi*(float(q*q+q**4+q**6/3)+float(a*a))
        qsf=area/np.linalg.norm(circ,axis=2);normal_length=simpson(qsf,x=s,axis=0)
        principal=[]
        for which in (False,True):principal.append(budget(C,which))
        terminal=lobound([q+q**3/3-a,H])
        # 1/xi < 1000002/1000000 at one part per million.
        upper=F(principal[0]['upper'])*F(1000002,1000000)
        deficit=terminal-upper
        rec=dict(area=float(ar),A_over_cap=float(ar/(428*np.pi*.49**2/3)),
            upper_low_terminal_discrepancy=str(deficit),low_initial=principal[0],high_initial=principal[1],
            terminal_chord_lower=str(terminal),initial_regular_orthogonal_step=normal_length[[0,len(theta)//4]].tolist(),
            field_sha256=hashlib.sha256(f.read_bytes()).hexdigest())
        records[str(j)]=rec
        print('ACTUAL_COMPLETE_AREA_AND_TWO_EXACT_AXIAL_CURVES',j,ar,principal[0]['decimal'],principal[1]['decimal'],float(deficit),flush=True)
    (out/'true-rational-material-prices-and-whole-areas.json').write_text(json.dumps(records,indent=1))
if __name__=='__main__':main()
