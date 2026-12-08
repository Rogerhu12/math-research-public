"""Verify positive interior congruences and join complete Dirichlet panels."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from material_terminal_moments import Bank,MomentMeridian
from material_terminal_complete_dilation import read_midpoints
from material_terminal_load_budget import field_local,radial_file,prepare
from material_terminal_joint_radial_border import JointColumns
from material_terminal_centered_scalar import cell,w,nn,n
from material_terminal_dyadic_blocks import U,pair,plus,mag,sl,sym,eliminate

def zeros(a,b):
    return np.zeros((a,b)),np.zeros((a,b))
def write(dst,i,j,src):
    dst[0][i,j]=src[0];dst[1][i,j]=src[1]
def charge(E,W):
    t=1/np.sqrt(W)
    return (t*(E@t))*(1+1e-9)+1e-245
def add_block(M,inds,B,W,rows):
    I=np.ix_(inds,inds);a=sl(M,*I)
    rows[inds]+=charge(20*U**2*(mag(a)+mag(B))+1e-265,W[inds])
    write(M,*I,plus(a,B))
def pivot(M,W,positive,k):
    s=np.s_[:n];t=np.s_[n:];A=sl(M,s,s);B=sl(M,s,t);C=sl(M,t,t)
    return eliminate(A,B,C,positive,W,k)
def elem(blocks,rhs,W,p,k):
    order=[6,5,4,3,2,0,1];d=7*n+p
    M=zeros(d,d)
    for i,a in enumerate(order):
        x=slice(i*n,(i+1)*n);y=slice(7*n,7*n+rhs[a][0].shape[1])
        write(M,x,y,rhs[a]);write(M,y,x,(rhs[a][0].T,rhs[a][1].T))
        for j,b in enumerate(order):
            y=slice(j*n,(j+1)*n)
            write(M,x,y,blocks[a][b])
    # Two exact dyadic endpoint changes can differ in their last low word.
    e=charge((abs(M[0]-M[0].T)+abs(M[1]-M[1].T))*.5+60*U**2*mag(M),W)
    M=sym(M);worst=0
    for i in range(5):
        off=i*n
        M,er,neg,c=pivot(M,W[off:],True,k)
        if neg:raise ArithmeticError("indefinite interior")
        worst=max(worst,c);e[off:]+=er
    return M,e,worst
def join(a,b,wa,wb,wc,wp,k):
    p=len(wp);ik=np.arange(n);ip=np.arange(p)+3*n
    W=np.r_[wb,wa,wc,wp];M=zeros(len(W),len(W));er=np.zeros(len(W))
    add_block(M,np.r_[ik+n,ik,ip],a,W,er)
    add_block(M,np.r_[ik,ik+2*n,ip],b,W,er)
    M,delta,neg,cert=pivot(M,W,False,k)
    return M,er+delta,neg,cert
def run(o):
    B=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    rd=radial_file(o.radial);mid=read_midpoints(o.midpoint,rd)
    local=field_local(o.local);aux,weak,res=prepare(B,local,rd)
    nodes=np.r_[rd[:,0],rd[-1,1]];ds=np.diff(nodes)
    if not 0<=o.first<o.end<=len(ds):raise ValueError("invalid panel")
    lower=o.which<0
    if lower:
        floors=np.array([1e-10,1e-10,1e-9]);field=(aux-floors+1e-21)/1.05*(1+1e-9)
        aux=(field*1.05+floors+1.3e-9)*(1+1e-9)
        qc=JointColumns(rd,o.trace,o.inside,field,6);qc.radial_data(mid,o.zero,rd)
    else:
        aux=(aux+3e-10+1e-7)*(1+1e-10);field=np.zeros_like(aux)
    p=6 if lower else 4;wp=np.ones(p);m=MomentMeridian(354,6)
    # Each immutable original endpoint receives the weight of both incident
    # cells. They will share their Gershgorin row sums across segments.
    def W(j):return np.array((ds[max(0,j-1)]*int(j>0)+ds[min(j,len(ds)-1)]*int(j<len(ds)))*w*(1+nn**2)/56,float)
    nodeErr=np.zeros((o.end-o.first+1,n));pe=np.zeros(p);bm=0.;cn=0.;neg=0
    gg=np.zeros((2,2),dtype=np.longdouble);stack=[]
    anchor=B.head['grid'][B.head['anchor']]
    for i in range(o.first,o.end):
        l,r=nodes[i:i+2];a=i-o.first;q=H=ss=None
        if lower:
            j=np.searchsorted(qc.end,i,side="right");start=0 if not j else qc.end[j-1]
            q=np.concatenate((qc.val[i:i+2],qc.groups[j][i-start]))[:,:,[1,3]]
            H=qc.mid[i];ss=qc.s[i]
        blocks,cols,g=cell(B,m,l,r,o.which,aux[i],field[i],q,H,ss)
        gg+=g
        ww=np.r_[np.concatenate([4*w/(ds[i]*(2*k-1)) for k in (6,5,4,3,2)]),W(i),W(i+1),wp].astype(float)
        E,err,c=elem(blocks,cols,ww,p,o.slices);del blocks,cols
        # Immutable testing coefficient at the meridional gauge circle.
        if l==anchor:
            j=np.arange(n);v=(1-.43**2)*j*.43**np.maximum(0,j-1)
            for R in (E[0],):
                R[:n,-1]+=v;R[-1,:n]+=v
        cn=max(cn,c);bm=max(bm,max(err[:5*n]))
        nodeErr[a]+=err[5*n:6*n];nodeErr[a+1]+=err[6*n:7*n];pe+=err[7*n:]
        stack.append((i,i+1,E))
        while len(stack)>1:
            a0,b0,A=stack[-2];b1,c0,C=stack[-1]
            if b0!=b1:raise ValueError("nonadjacent segments")
            if b0-a0!=c0-b1 and i+1!=o.end:break
            out,e,nc,c=join(A,C,W(a0),W(b0),W(c0),wp,o.slices)
            cn=max(cn,c);neg+=nc
            nodeErr[b0-o.first]+=e[:n];nodeErr[a0-o.first]+=e[n:2*n]
            nodeErr[c0-o.first]+=e[2*n:3*n];pe+=e[3*n:]
            stack[-2:]=[(a0,c0,out)]
        if (a+1)%24==0:print("completed cells",a+1,"of",o.end-o.first,flush=True)
        if not np.isfinite(np.max(pe)):raise ArithmeticError("nonfinite budgets")
    if len(stack)!=1:raise ValueError("unmerged segments")
    state=stack[0][2]
    tag=dict(first=o.first,end=o.end,which=o.which,negative=neg,
        maximumLocalInertiaDefect=cn,bubbleRowUpper=bm*(1+1e-9),
        maxNodeRowUpper=float(np.max(nodeErr))*(1+1e-9),portRowUpper=(pe*(1+1e-9)).tolist(),
        minimumWidth=min(ds[o.first:o.end]),maximumWidth=max(ds[o.first:o.end]))
    if o.out:
        np.savez_compressed(o.out,high=state[0],low=state[1],left=nodeErr[0],right=nodeErr[-1],
            inner=max(bm,np.max(nodeErr[1:-1],initial=0.)),port=pe,gram=np.array(gg,float),
            negative=neg,first=o.first,end=o.end)
        tag["sha256"]=hashlib.sha256(o.out.read_bytes()).hexdigest()
    print(json.dumps(tag),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","local","radial","trace","out"):p.add_argument("--"+k,type=Path)
    for k in ("bank","low-border","high-border","midpoint","inside","zero"):
        p.add_argument("--"+k,type=Path,action="append",required=k not in ("inside","zero"))
    for k in ("first","end","which","slices"):p.add_argument("--"+k,type=int,required=True)
    o=p.parse_args()
    if o.which<0 and not (o.inside and o.zero):p.error("lower comparison requires both signed column and radial inputs")
    run(o)
