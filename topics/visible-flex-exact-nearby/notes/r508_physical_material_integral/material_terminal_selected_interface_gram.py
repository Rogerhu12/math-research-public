"""Keep a full angular interface in the two directed material comparisons."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from material_terminal_centered_scalar import n, nn, w
from material_terminal_dyadic_blocks import U, mag, pair, plus, sl
from material_terminal_load_budget import radial_file
from material_terminal_matched_source_merge import physical_budgets
from material_terminal_merge_backward import inertia, solve
from material_terminal_segment_backward import charge, join, pivot

NODE = 2032
EPS = 2.**-16
LOW = 'fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff'
HIGH = 'e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848'
SOURCE = ['a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff',
          '78d4a5b984a7ddfe68bd3ad0487a10b5e7579b45f0d849c76167a4d6a802ef26',
          '1ac1e1cc6101f81bb93dd230dcca0ea4779b89fd1e5893b6e90869b417d774bb']
UP = 1+1e-8


def graph(root, side, W):
    lower = side < 0
    keep = np.array([0,1,3,5,13,14] if lower else [0,1,5,6])
    p = len(keep)
    wp = np.ones(p)
    ix = np.ix_(np.r_[np.arange(2*n), 2*n+keep], np.r_[np.arange(2*n), 2*n+keep])
    states = []
    grams = []
    for path in root.rglob('segment.npz'):
        with np.load(path, allow_pickle=False) as z:
            m = json.loads(str(z['metadata']))
            if m['which'] != side: continue
            l, r = int(z['first']), int(z['end'])
            if l < NODE < r: continue
            if m['scale']!=6 or m['sourceHashes']!=SOURCE or m['sourceScale']!=2.**-38 or m['table']!=(LOW if lower else HIGH):
                raise ValueError(('different original comparison',path))
            states.append((l,r,(z['high'][ix],z['low'][ix]),z['left'],z['right'],
                           float(z['inner']),z['port'][keep],int(z['negative'])))
            if lower:grams.append(z['gram'][np.ix_([1,3],[1,3])].astype(np.longdouble))
    states.sort(key=lambda s:s[0])
    if not states or states[0][0]!=0 or states[-1][1]!=4119 or any(a[1]!=b[0] for a,b in zip(states,states[1:])):
        raise ValueError('missing or overlapping selected leaves')
    split = next(k for k,v in enumerate(states) if v[0]==NODE)
    def march(items):
        while len(items)>1:
            nxt=[]
            for i in range(0,len(items)-1,2):
                l,b,A,al,ar,ai,ap,an=items[i]
                _,r,B,bl,br,bi,bp,bn=items[i+1]
                C,e,nc,_=join(A,B,W(l),W(b),W(r),wp,5)
                nxt.append((l,r,C,al+e[n:2*n],br+e[2*n:3*n],max(ai,bi,float(np.max(ar+bl+e[:n]))),
                            ap+bp+e[3*n:],an+bn+nc))
            if len(items)%2:nxt.append(items[-1])
            items=nxt
        return items[0]
    halves = []
    for wing,items,ell,cap,orientation in (
            ('south',states[:split],'.225620999','.00009',1),('north',states[split:],'.143429934','.000025',-1)):
        l,r,A,el,er,ei,ep,neg=march(items)
        if wing=='north':
            perm=np.r_[np.arange(n,2*n),np.arange(n),np.arange(2*n,2*n+p)]
            ix2=np.ix_(perm,perm)
            A=sl(A,*ix2);el,er=er,el
        outer=0 if wing=='south' else 4119
        weights=np.r_[W(outer),W(NODE),wp]
        c=np.zeros(A[0].shape,dtype=np.longdouble)
        idx=np.arange(n)
        c[idx,idx]=((np.longdouble(ell)*nn)+side*(np.longdouble(cap)+1e-13)*np.sqrt(1+nn.astype(np.longdouble)**2))*w
        c[0,2*n+p-2]=c[2*n+p-2,0]=orientation
        C=pair(c)
        e=charge(30*U**2*(mag(A)+mag(C))+1e-260,weights)
        A=plus(A,C)
        S,e2,nc,_=pivot(A,weights,False,5)
        e=e+e2
        halves.append((S,er+e[n:2*n],max(ei,float(np.max(el+e[:n]))),ep+e[2*n:],neg+nc))
    (L,lo,li,lp,ln),(R,ro,ri,rp,rn)=halves
    ws=np.r_[W(NODE),wp]
    e=charge(40*U**2*(mag(L)+mag(R))+1e-265,ws)
    small=plus(L,R)
    M=(np.zeros((2*n+p,2*n+p)),np.zeros((2*n+p,2*n+p)))
    for a,b in zip(M,small):a[:n+p,:n+p]=b
    j=np.arange(n)
    M[0][j,n+p+j]=EPS
    M[0][n+p+j,j]=EPS
    final,delta,nc,_=pivot(M,np.r_[ws,np.ones(n)],False,5)
    field=UP*max(li,ri,float(np.max(lo+ro+e[:n]+delta[:n])))
    pe=UP*np.r_[lp+rp+e[n:]+delta[n:n+p],delta[n+p:]]
    if not np.all(np.isfinite(pe)) or field>=1e-9:raise ValueError(('interface arithmetic',side,field))
    gram=sum(grams,np.zeros((2,2),dtype=np.longdouble))
    return final,pe,field,gram,ln+rn+nc


def selected(L,U,sgn):
    F0,lp,cl,G,nL=L
    F1,up,cu,_,nU=U
    perm=[0,1,4,5,2,3]+list(range(6,6+n))
    # Indices corresponding to the two signed directions only occur on the lower graph.
    uidx=np.array([0,1,2,3,0,0]+list(range(4,4+n)))
    signs=np.array([1,1,-1,-1,0,0]+[sgn]*n)
    base=F0[0][np.ix_(perm,perm)].astype(np.longdouble)+F0[1][np.ix_(perm,perm)]
    H=F1[0][np.ix_(uidx,uidx)].astype(np.longdouble)+F1[1][np.ix_(uidx,uidx)]
    H*=np.outer(signs,signs)
    A=base-H
    err=lp[perm]+np.abs(signs)*up[uidx]
    err[:4]+=2*np.array(physical_budgets(),dtype=float)
    A[4:6,4:6]-=np.longdouble(6)/35*G
    # A single diagonal bound encloses the three R606 signed slots, the
    # R608 additional Hessian and both dyadic Gram accumulation reserves.
    row=max((5.73401e-7+1.648946e-8)+(5.60167e-7+1.601156e-8),
            (5.60167e-7+1.601156e-8)+(5.47765e-7+1.557460e-8))/35
    err[4:6]+=row*(1+1e-10)+1.001e-10
    A[np.diag_indices(len(A))]-=err*UP
    # Freeze a lower dyadic comparison. This Gershgorin charge includes the cast
    # on every entry, signed sums above, high/low addition and diagonal debits.
    K=np.asarray(A,float)
    fee=2e-15*np.asarray(np.sum(abs(base)+abs(H)+abs(A),axis=1),float)+2e-15*err
    fee[4:6]+=3e-15*np.asarray(np.sum(abs(G),axis=1),float)
    K[np.diag_indices(len(K))]=np.nextafter(K.diagonal()-fee-1e-235,-np.inf)
    if not np.array_equal(K,K.T):raise ValueError('nonsymmetric terminal comparison')
    P=[[F(float(v)) for v in r] for r in K[:6,:6]]
    neg=inertia(P)
    if inertia([r[:4] for r in P[:4]])!=1 or 8773825+nL-nU+neg-2!=8773827 or neg!=1:
        raise ValueError(('terminal inertia',nL,nU,neg))
    I=solve(P,[[F(int(i==j)) for j in range(6)] for i in range(6)])
    Gi=np.array(I,dtype=float);Y=K[:6,6:];R=K[6:,6:]
    D=Y.T@(Gi@Y)-R
    e=1e-13*((abs(Y).T@abs(Gi))@abs(Y)+abs(R))+1e-238
    D=(D+D.T)*.5
    D[np.diag_indices(n)]+=np.sum(e+3e-15*abs(D),axis=1)*UP
    return D/(2*EPS**2)


def angular_max(K,width,degree):
    from decimal import Decimal, localcontext
    size=8192
    j=np.arange(n)
    with localcontext() as ctx:
        ctx.prec=65
        expn=np.array([float((Decimal(width)*int(3*k)).exp()) for k in j])
    amp=(3*j).astype(float)**degree/2
    vectors=[(1,amp/expn),(-1,amp*expn*((-1)**degree))]
    coeff=np.zeros(4*n-3);absolute=0.
    for s,x in vectors:
        for t,y in vectors:
            indices=t*j[None,:]-s*j[:,None]+2*(n-1)
            prod=K*x[:,None]*y[None,:]
            coeff+=np.bincount(indices.ravel(),weights=prod.ravel(),minlength=len(coeff))
            absolute+=float(abs(prod).sum())
    # Form all cosines from one Taylor-enclosed primitive root. Each of the
    # 8191 complex products costs less than 10u in absolute value. No FFT
    # or library transcendental call enters the certified grid evaluation.
    delta=6.283185307179586/size
    unit=complex(1-delta**2/2+delta**4/24-delta**6/720,delta-delta**3/6+delta**5/120)
    roots=np.ones(size,dtype=complex)
    for i in range(1,size):roots[i]=roots[i-1]*unit
    grid=np.arange(size);mid=2*(n-1);v=np.full(size,coeff[mid])
    for k in range(1,mid+1):
        v+=(coeff[mid-k]+coeff[mid+k])*roots.real[(k*grid)%size]
    roundoff=3e-11*absolute+1e-230
    bound=min(abs(coeff).sum()+roundoff,(v.max()+roundoff)/(1-.5*(3.14159265359*mid/size)**2))
    if not bound>0 or not np.isfinite(bound):raise ValueError('invalid point observation')
    return float(np.sqrt(bound)*UP)


def main(root,out):
    paths=list(root.rglob('penalties.bin'))
    if len(paths)!=1:raise ValueError('expected one radial clock')
    rd=radial_file(paths[0])
    if np.finfo(np.longdouble).eps>1.1e-19:raise ValueError('extended precision required')
    nodes=np.r_[rd[:,0],rd[-1,1]]
    if len(nodes)!=4120 or nodes[NODE]!=5.244888502563817:raise ValueError('different material node')
    h=np.diff(nodes)
    def W(i):
        return ((h[i-1] if i else 0)+(h[i] if i<len(h) else 0))*w*(1+nn**2)/56
    L=graph(root,-1,W);H=graph(root,1,W)
    margin=.49*(min(1.3e-9-3e-10-L[2],1.003e-7-9e-8-H[2])-3e-11)
    mu=4.79154174e-10
    windows=[(rho,margin-.49*rho-2.253431e-10-4e-15) for rho in (mu,2.43e-10)]
    windows=[(rho,sigma) for rho,sigma in windows if sigma>0]
    if not windows:raise ValueError(('no remaining R607 shift',L[2],H[2]))
    matrices=[selected(L,H,sign) for sign in (-1,1)]
    # Both conventions for a pure rotated field source are explicitly covered.
    rows=[]
    for strip in ['0','.0009','.00225','.005']:
        for k in range(3):
            dual=max(angular_max(K,strip,k) for K in matrices)
            ordinary=float(np.sqrt(np.sum(((nn**k)*np.cosh(float(strip)*nn))**2/(w*np.sqrt(1+nn**2)))))*1.00001
            # At the retained node the complementary point covector vanishes.
            choices=[]
            for rho,sigma in windows:
                scalar=min(2.533*4094536292*ordinary,dual/np.sqrt(sigma))*2.241009e-20
                field=2.27989e-13*np.sqrt(mu/rho)*dual
                choices.append(((1.66906e-13*ordinary+field+scalar)*UP,rho,scalar))
            result,rho,scalar=min(choices)
            rows.append(dict(strip=strip,derivative=k,signedDiagonalRoot=dual,ordinary=ordinary,
                             scalarPortCost=scalar,reserve=rho,complete=result))
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'certified-interface-gram.npz',node=NODE,negative=matrices[0],positive=matrices[1])
    report=dict(fieldCharges=[L[2],H[2]],reserveAndShift=windows,negativeCounts=[L[4],H[4]],rows=rows)
    (out/'selected-interface.json').write_text(json.dumps(report)+'\n')
    print('SIGNED_MERIDIAN_INTERFACE',json.dumps(report),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser();cli.add_argument('root',type=Path);cli.add_argument('out',type=Path)
    args=cli.parse_args();main(args.root,args.out)
