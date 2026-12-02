"""Enclose the exact physical angular-mode transfer on original cell 81 and the corresponding exact Hermite transfers on the two refined meshes."""
import argparse,hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np

ZERO=(0,0,0,0)
I=(1,0,0,1)
Q=1<<300
PANELS=256
DEGREE=32

def add(a,b):return tuple(i+j for i,j in zip(a,b,strict=True))
def scale(q,a):return tuple(q*j for j in a)
def mul(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def minus(a,b):return add(a,scale(-1,b))
def norm(a):return max(abs(a[0])+abs(a[1]),abs(a[2])+abs(a[3]))
def ceil(a,b):return -((-a)//b)
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def exact(z):return F(float(z))
def enc(x):
    # Outward decimal bounds avoid publishing the exact very large denominators of the compound collocation transfer.
    k=10**18;return dict(lower=str((x.numerator*k)//x.denominator),upper=str(ceil(x.numerator*k,x.denominator)),denominator=str(k),display=float(x))


def raw_power(c):
    n=len(c)-1;a=[F(0)]*(n+1)
    for j in range(n+1):
        for i in range(n-j+1):a[i+j]+=c[j]*math.comb(n,j)*math.comb(n-j,i)*(-1)**i
    return a


def shift(a,z,h):
    return [sum(a[j]*math.comb(j,k)*z**(j-k) for j in range(k,len(a)))*h**k for k in range(len(a))]


def val(a,z):
    y=0
    for q in reversed(a):y=y*z+q
    return y


def upper_transfer(l,r,a,ax,begin,end,mode):
    h=(end-begin)/PANELS;w=r-l;Z=scale(Q,I);error=0;max_ratio=F(0);largest_single_error=0
    for cell in range(PANELS):
        z=(begin+cell*h-l)/w;aa=shift(a,z,h/w);ap=shift(ax,z,h/w)+[0]
        B=[scale(h,(-(2*v+d),mode*v,mode*(v+d),-2*(v+d))) for v,d in zip(aa,ap,strict=True)]
        den=math.lcm(*(q.denominator for q in aa),*(q.denominator for block in B for q in block))
        Ai=[int(den*q) for q in aa];Bi=[tuple(int(den*q) for q in block) for block in B]
        alo=Ai[0]-sum(abs(q) for q in Ai[1:]);bmax=sum(norm(q) for q in Bi)
        assert alo>bmax and Ai[0]>0
        max_ratio=max(max_ratio,F(bmax,alo))
        Y=[scale(Q,I)]
        for k in range(DEGREE):
            rhs=ZERO
            for j in range(min(5,k)+1):rhs=add(rhs,mul(Bi[j],Y[k-j]))
            for j in range(1,min(5,k)+1):rhs=minus(rhs,scale(Ai[j]*(k-j+1),Y[k-j+1]))
            div=Ai[0]*(k+1)
            Y.append(tuple((v+div//2)//div for v in rhs))
        residual=[ZERO]*(DEGREE+6)
        for j in range(6):
            for k in range(DEGREE+1):
                residual[j+k]=add(residual[j+k],mul(Bi[j],Y[k]))
                if k:residual[j+k-1]=minus(residual[j+k-1],scale(Ai[j]*k,Y[k]))
        local=ceil(sum(norm(q) for q in residual),alo-bmax)
        largest_single_error=max(local,largest_single_error)
        T=tuple(map(sum,zip(*Y,strict=True)))
        # If intervals meet at a panel endpoint, ||Ttrue*Ztrue-T*Z|| <=
        # (||T||+local)*error + local*||Z||, with these numerators on the Q lattice.
        error=ceil((norm(T)+local)*error+local*norm(Z),Q)+2
        Z=tuple(q//Q for q in mul(T,Z))
    return tuple(F(v,Q) for v in Z),F(error,Q),dict(largest_hM=enc(max_ratio),largest_panel_transfer_radius=enc(F(largest_single_error,Q)),
                absolute_radius_numerator=str(error),absolute_radius_denominator=str(Q))


def lobatto(l,r,a,ax,x,n,rounded_midpoint):
    def coeff(t):
        z=(t-l)/(r-l);A=1+val(ax,z)/val(a,z)
        return (-(1+A),F(n),n*A,-2*A)
    p=I;errors=0
    for left,right in zip(x[:-1],x[1:],strict=True):
        h=right-left;mid=(left+right)/2
        if rounded_midpoint:
            assert exact(float(right)-float(left))==h
            mid=exact((float(left)+float(right))/2)
        L=coeff(left);U=coeff(right);C=coeff(mid)
        lhs=add(minus(I,scale(h,add(scale(F(1,6),U),scale(F(1,3),C)))),scale(h*h/12,mul(C,U)))
        rhs=add(add(I,scale(h,add(scale(F(1,6),L),scale(F(1,3),C)))),scale(h*h/12,mul(C,L)))
        det=lhs[0]*lhs[3]-lhs[1]*lhs[2];assert det!=0
        inv=scale(1/det,(lhs[3],-lhs[1],-lhs[2],lhs[0]));step=mul(inv,rhs);nextp=mul(step,p)
        # Cap the integer sizes without replacing the step by a floating approximation.
        p=tuple(F((q*Q).__floor__(),Q) for q in nextp)
        errors=(norm(step)*errors*Q).__ceil__()/F(Q)+F(2,Q)
    return p,errors


def run(args):
    g=json.loads(args.geometry.read_bytes());registry=json.loads(args.registry.read_bytes())
    assert sha(args.geometry)==registry['geometry'] and sha(args.grid)==registry['npz']
    with np.load(args.grid) as z:
        mesh={name:z[name] for name in ('original','level1','level2')}
    lo,hi=map(exact,mesh['original'][81:83]);fits=[row for row in g['log_bernstein'] if F(row[0])<=lo<hi<=F(row[1])]
    assert len(fits)==1
    ls,rs,b=fits[0];l,r=F(ls),F(rs);a=raw_power([F(q) for q in b]);ax=[(j+1)*q/(r-l) for j,q in enumerate(a[1:])]
    sub={n:[exact(x) for x in grid[(grid>=float(lo))&(grid<=float(hi))]] for n,grid in mesh.items()}
    assert [len(sub[q])-1 for q in mesh]==[1,16,32] and all(x[0]==lo and x[-1]==hi for x in sub.values())
    local={};x=sub['level2']
    for steps in (64,128,256):
        x=[q for a0,b0 in zip(x[:-1],x[1:],strict=True) for q in (a0,exact((float(a0)+float(b0))/2))]+[x[-1]]
        assert len(x)-1==steps
        local[str(steps)]=x
    result={}
    for mode in (66,96):
        Z,e,diagnostic=upper_transfer(l,r,a,ax,lo,hi,mode);assert e<F(1,10**10) and norm(Z)>e
        def compare(x,rounded_midpoint):
            T,er=lobatto(l,r,a,ax,x,mode,rounded_midpoint);s=norm(minus(T,Z))
            low=max(F(0),s-e-er)/(norm(Z)+e);high=(s+e+er)/(norm(Z)-e)
            return dict(steps=len(x)-1,compound_transfer_radius=enc(er),relative_infinity_lower=enc(low),relative_infinity_upper=enc(high))
        bymesh={name:compare(x,False) for name,x in sub.items()}
        rounded={name:compare(x,True) for name,x in sub.items()}
        finer={name:compare(x,True) for name,x in local.items()}
        result[mode]=dict(true_transfer_center_numerators=[str(int(q*Q)) for q in Z],true_transfer_center_denominator=str(Q),
                          bound=diagnostic,meshes=bymesh,binary64_collocation_abscissas=rounded,local_further_binary64_bisections=finer)
        print(mode,'radius',float(e),{n:q['relative_infinity_upper']['display'] for n,q in {**rounded,**finer}.items()},flush=True)
    args.out.write_text(json.dumps(dict(source=sha(Path(__file__)),geometry=sha(args.geometry),grid_receipt=sha(args.registry),grid_packet=sha(args.grid),
             original_cell=81,x0=str(lo),x1=str(hi),original_bernstein_piece=[ls,rs],reference_subpanels=PANELS,
             candidate_polynomial_degree=DEGREE,fixed_point_bits=300,levels=result),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('geometry','registry','grid','out'):p.add_argument('--'+key,type=Path,required=True)
    run(p.parse_args())
