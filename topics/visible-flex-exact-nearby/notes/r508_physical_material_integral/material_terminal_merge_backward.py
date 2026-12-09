"""Compose all certified segment witnesses and test the two real dilation endpoints."""
import argparse,hashlib,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from material_terminal_segment_backward import join,pivot,charge
from material_terminal_centered_scalar import n,nn,w
from material_terminal_dyadic_blocks import pair,plus,mag,U
from material_terminal_load_budget import radial_file
from material_terminal_complete_dilation import read_midpoints

def rmat(a):
    return [[F(float(x))+F(float(y)) for x,y in zip(xr,yr)] for xr,yr in zip(*a)]
def solve(a,b):
    t=[r.copy()+s.copy() for r,s in zip(a,b)];n=len(a)
    for j in range(n):
        i=next(k for k in range(j,n) if t[k][j])
        t[i],t[j]=t[j],t[i];t[j]=[z/t[j][j] for z in t[j]]
        for k in range(n):
            if k!=j:t[k]=[x-t[k][j]*y for x,y in zip(t[k],t[j])]
    return [r[n:] for r in t]
def inertia(a):
    t=[row.copy() for row in a];s=0
    for j in range(len(t)):
        p=t[j][j]
        if not p:raise ArithmeticError("zero terminal pivot")
        s+=int(p<0)
        for i in range(j+1,len(t)):
            for k in range(j+1,len(t)):t[i][k]-=t[i][j]*t[j][k]/p
    return s

def close(side,files,rd,slices,*,matched=None,observer=None):
    t=np.r_[rd[:,0],rd[-1,1]];h=np.diff(t)
    if matched is None:
        p=6 if side<0 else 4
        gram_size=2
    else:
        spec,source=matched
        gram_size=8 if side<0 else 0
        p=4+gram_size+(source.cols if source else 0)
    wp=np.ones(p)
    if np.finfo(np.longdouble).eps>1.1e-19 or min(h)<1e-7 or max(h)>.1:raise ArithmeticError("unverified precision or radial scale")
    def W(i):return np.array(((h[i-1] if i else 0)+(h[i] if i<len(h) else 0))*w*(1+nn**2)/56,float)
    states=[];hashes=[]
    for f in files:
        with np.load(f) as z:
            if matched is not None:
                info=json.loads(str(z["metadata"]))
                if info["which"]!=side:continue
                if any(info[k]!=v for k,v in spec.items()):
                    raise ValueError("different matched segment inputs")
                if info["sourceHashes"]!=(source.sha if source else []) or info["sourceScale"]!=(source.scale if source else None):
                    raise ValueError("different physical source")
                if z["gram"].shape!=(gram_size,gram_size):
                    raise ValueError("wrong signed test space")
            l=int(z["first"]);r=int(z["end"]);a=(z["high"],z["low"])
            if len(a[0])!=2*n+p:continue
            hashes.append((l,hashlib.sha256(f.read_bytes()).hexdigest()))
            states.append((l,r,a,z["left"],z["right"],float(z["inner"]),z["port"],z["gram"],int(z["negative"])))
    states.sort(key=lambda s:s[0])
    if not states or states[0][0]!=0 or states[-1][1]!=len(h) or any(a[1]!=b[0] for a,b in zip(states,states[1:])):raise ValueError("incomplete segment cover")
    joins=[];gs=sum((s[7].astype(np.longdouble) for s in states),np.zeros((gram_size,gram_size),np.longdouble))
    while len(states)>1:
        nxt=[]
        for j in range(0,len(states)-1,2):
            l,b,A,al,ar,ai,ap,_,an=states[j];_,r,B,bl,br,bi,bp,_,bn=states[j+1]
            C,e,k,c=join(A,B,W(l),W(b),W(r),wp,slices)
            if observer is not None:observer.interface(l,b,r,A,B,k,c)
            joins.append([l,b,r,k,c,float(np.max(e[:n]))])
            nxt.append((l,r,C,al+e[n:2*n],br+e[2*n:3*n],
                max(ai,bi,float(np.max(ar+bl+e[:n]))),ap+bp+e[3*n:],None,an+bn+k))
        if len(states)%2:nxt.append(states[-1])
        states=nxt
    l,r,A,rl,rr,ri,rp,_,neg=states[0];W0=np.r_[W(l),W(r),wp]
    T=np.zeros_like(A[0],dtype=np.longdouble);k=np.arange(n)
    for off,ell,rad in ((0,".225620999",".00009"),(n,".143429934",".000025")):
        cap=(np.longdouble(ell)*nn+side*(np.longdouble(rad)+1e-13)*np.sqrt(1+nn.astype(np.longdouble)**2))*w
        T[off+k,off+k]=cap
    if matched is not None and source is not None:
        col=slice(2*n+2+gram_size,2*n+2+gram_size+source.cols)
        for k in range(2):
            rows=slice(k*n,(k+1)*n)
            values=source.cut[k].astype(np.longdouble)/np.longdouble(source.scale)
            T[rows,col]=values
            T[col,rows]=values.T
    T[0,-2]=T[-2,0]=1;T[n,-2]=T[-2,n]=-1
    T=pair(T);prices=np.r_[rl,rr,rp]+charge(30*U**2*(mag(A)+mag(T))+1e-260,W0);A=plus(A,T)
    for offset in (0,n):
        if observer is not None:before=A
        A,e,nc,c=pivot(A,W0[offset:],False,slices);neg+=nc;prices[offset:]+=e
        if observer is not None:observer.cap(l,r,offset,before,nc,c)
        joins.append([l,r,offset,nc,c,float(max(e[:n]))])
    er=max(ri,max(prices[:2*n]))*(1+1e-8);ep=prices[2*n:]*(1+1e-8)
    if not np.isfinite(er) or not np.all(np.isfinite(ep)):raise ArithmeticError("invalid total")
    print(json.dumps(dict(side=side,fieldRow=er,portRows=ep.tolist(),scalarNegative=neg,
        joinCount=len(joins),maximumJoinLocalDefect=max(j[4] for j in joins),
        worst=sorted(joins,key=lambda z:-z[5])[:5],partsDigest=hashlib.sha256(json.dumps(sorted(hashes)).encode()).hexdigest())),flush=True)
    return rmat(A),np.array(gs,float),neg,er,ep

def main(o):
    files=sorted(o.folder.rglob("segment.npz"));rd=radial_file(o.radial)
    mid=read_midpoints(o.midpoint,rd).reshape((-1,7,3))*1.125*(1+1e-9)
    h=rd[:,1]-rd[:,0];largest=0.
    for j in range(n):
        fr=(3*j)**2
        H=mid[:,:,0]+fr*(mid[:,:,1]+fr*mid[:,:,2])
        largest=max(largest,np.max(56*H[:,:2]/(h[:,None]*(1+fr))),np.max(H[:,2:]*h[:,None]*np.arange(3,12,2)/4))
    if largest>1e12 or np.any(mid<0):raise ArithmeticError("radial transform magnitude")
    print(json.dumps(dict(coefficientRadialWeightUpper=largest*(1+1e-9),maxWidth=float(max(h)),minWidth=float(min(h)))),flush=True)
    L,G,nL,eL,pL=close(-1,files,rd,o.slices);H,_,nU,eU,pU=close(1,files,rd,o.slices)
    a=[0,1,4,5];u=[2,3];sg=[1,1,-1,-1]
    # Additional source allowance includes the local arithmetic error
    # of both ordinary and the two signed columns. Extra slack is strict.
    budgets=[F(".011"),F(".000002"),F(".00000002"),F(".00000002")]
    P=[[L[a[i]][a[j]]-sg[i]*sg[j]*H[i][j] for j in range(4)] for i in range(4)]
    for i in range(4):P[i][i]-=2*budgets[i]+F(float(pL[a[i]]))+F(float(pU[i]))
    T=[[L[i][j] for j in u] for i in a];y=solve(P,T)
    Z=[[L[u[i]][u[j]]-F(6,35)*F(float(G[i,j]))-sum(T[k][i]*y[k][j] for k in range(4)) for j in range(2)] for i in range(2)]
    if np.max(abs(G))>.01:raise ArithmeticError("Gram scale exceeds the accumulation price")
    for i in range(2):Z[i][i]-=F(float(pL[u[i]]))+F("0.0000000001")
    uncertainty=[F("0.0000006973075"),F("0.0000006232999"),F("0.0000006520909")]
    box=[(b-e/35,b+e/35) for b,e in zip((Z[0][0],Z[0][1],Z[1][1]),uncertainty)]
    lo=min(a*d for a in box[0] for d in box[2])-max(b*b for b in box[1])
    if box[0][0]<=0 or lo<=0:raise ArithmeticError("two-dimensional lower test did not pass")
    count=8773825+nL-nU-2+inertia(P)
    # The two scalar comparison matrices already contain these diagonal
    # amounts. Only the Young allocations for the independent eta load
    # change; the enclosed physical matrices and their factorizations do not.
    old_mu=F("0.0000001")
    original_eta=F(".00010872881")
    mL,mU=F("0.00000000030"),F("0.00000009")
    norm_eta=F(".0000012")
    def eta_price(mu):
        return original_eta+2*norm_eta**2*(1/mu-1/old_mu)*(1+F("1e-11"))
    if max(eta_price(mL),eta_price(mU))+F("1e-8")>=budgets[0]:
        raise ArithmeticError("reassigned physical amplitude budget is insufficient")
    lower_room=F("1.3e-9")-mL-F(eL)
    upper_room=F("1.003e-7")-mU-F(eU)
    unspent=min(lower_room,upper_room)-F("3e-11")
    sigma=F((unspent*F(49,100)*10**15).__floor__(),10**15)
    width=F(float(max(h)));J2=1+(1+1062**2)*(width/11)**2
    if sigma<=0 or F(".09990270")-2*sigma*J2<=F(".0998"):raise ArithmeticError("no continuous shifted margin")
    print(json.dumps(dict(fieldCharge=max(eL,eU),sideFieldCharges=[eL,eU],reassignedEta=[str(eta_price(mL)),str(eta_price(mU))],shiftLower=str(sigma),inverseNormUpperExact=str(1/sigma),
        effectiveInverseAbsUpper=[float(max(box[2])/lo)*(1+1e-13),float(max(map(abs,box[1]))/lo)*(1+1e-13),float(max(box[0])/lo)*(1+1e-13)],
        physicalScalarCounts=[nL,nU],terminalCount=count,firstUpper=max(map(float,box[0])),secondUpper=max(map(float,box[2])),absoluteCross=max(abs(float(x)) for x in box[1]),gramEntries=G.tolist(),
        openFirstDiagonal=float(box[0][0])*(1-1e-13),openDeterminant=float(lo)*(1-1e-13))),flush=True)
    if count!=8773827 or min(lower_room,upper_room)<=2*sigma+F("3e-11"):raise ArithmeticError("continuous margin requires a sharper local segment")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path);p.add_argument("radial",type=Path)
    p.add_argument("--midpoint",type=Path,action="append",required=True);p.add_argument("--slices",type=int,default=5);main(p.parse_args())
