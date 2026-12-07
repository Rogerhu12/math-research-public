"""Stronger-radius tests using the same fixed world cells. No polar equation is integrated."""
from pathlib import Path
import importlib.util
import json
import sys
import math
import numpy as np
from flint import arb
from numba import njit

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
st=module("r940_resolve_the_remaining_first_contacts_by_the_actual_normal_strata_of_the_side_disk")
side=st.side;k=st.k
S=10**6
norm2=k.d2

def rectangular(a,raw,nr):
    # Bound each X component separately from nominal X_s=T, X_u=P E.
    # Bounds for |Xss|, |Xsu| and |Xuu| are 2.53, 8.19 and 16.8.
    A=a.reshape(1024,nr,19)
    ix=np.arange(1024);j=np.where((ix//256)%2==0,ix%256,256-ix%256)
    es=k.ceildiv(raw[j,:,10],100)+2;ef=k.ceildiv(raw[j,:,11],100)+3
    ee=2*ef+k.ceildiv(ef*ef,S)+5
    p=A[:,:,16]+1
    pr=raw[0,:,0];step=k.ceildiv(np.diff(pr)*1001*S,32000*1000)+2
    left=np.r_[0,step];right=np.r_[step,0]
    h=np.maximum(left,right);v=3070 # angular half cell is pi/1024 < .003068
    err=es+k.ceildiv(ef*h,S)+k.ceildiv(k.ceildiv(ee*p,S)*v,S)+7
    # Bound Taylor errors using only integers, avoiding squared microunit overflow.
    rem=k.ceildiv(253*h*h,200*S)+k.ceildiv(819*h*v,100*S)+k.ceildiv(1680*v*v,200*S)+3
    err+=rem
    lo=np.zeros_like(A[:,:,:3]);hi=lo.copy()
    for w in range(3):
        t=A[:,:,6+w];e=A[:,:,9+w];x=A[:,:,w]
        th=k.ceildiv(k.ceildiv(abs(e)*p,S)*v,S)
        su_max=np.maximum(-left*t,right*t)
        su_min=np.minimum(-left*t,right*t)
        lo[:,:,w]=x+su_min//S-th-err
        hi[:,:,w]=x+k.ceildiv(su_max,S)+th+err
    return lo.reshape(-1,3),hi.reshape(-1,3)

@njit
def paths(src,dl,du,st,ids,ang,nrad,R,start,stop,lo,hi):
    cnt=np.zeros(5,np.int64);bad=np.zeros((64,2),np.int64)
    threshold=(3141592*R)//1000000
    for i in range(start*nrad,stop*nrad):
        stack=np.empty(96,np.int64);stack[0]=0;sp=1
        rx=src[i,12]+2*R
        while sp:
            sp-=1;q=stack[sp];node=st[q];d2=0
            for jj in range(3):
                t=max(0,node[jj]-src[i,jj],src[i,jj]-node[jj+3]);d2+=t*t
            if d2>rx*rx:cnt[0]+=1;continue
            if node[6]:
                stack[sp]=node[7];stack[sp+1]=node[8];sp+=2;continue
            for jj in range(node[7],node[8]):
                j=ids[jj]
                if norm2(src[i,:3]-src[j,:3])>(rx+src[j,12])**2:cnt[0]+=1;continue
                if du[i]+du[j]<threshold:cnt[1]+=1;continue
                nphi=abs(src[i,18]-src[j,18]);nphi=min(nphi,1024-nphi)
                p=src[i,16]+src[i,17]+1;q1=src[j,16]+src[j,17]+1
                ds=max(du[i]-dl[j],du[j]-dl[i])
                arc=(min(p,q1)*44*(nphi+1))//(7*1024)+2
                if ds+arc<threshold:cnt[1]+=1;continue
                dp=abs(src[i,16]-src[j,16])+src[i,17]+src[j,17]+2
                u=(p*ang[nphi]+S-1)//S;v=(q1*ang[nphi]+S-1)//S
                if dp*dp+4*u*v<(threshold*1000//1001)**2:cnt[2]+=1;continue
                dw=0
                for w in range(3):
                    z=max(0,lo[i,w]-hi[j,w],lo[j,w]-hi[i,w])
                    dw+=z*z
                if dw>(2*R)**2:cnt[3]+=1;continue
                if cnt[4]<len(bad):bad[cnt[4],0]=i;bad[cnt[4],1]=j
                cnt[4]+=1
    return cnt,bad[:min(cnt[4],len(bad))]

def cross(inp,R):
    mod="r940_certify_the_whole_second_positive_cap_and_all_independent_shared_phase_prices_against_the_complete_first_disk"
    dual=module(mod)
    old,_,_=k.recover(inp,32800,25300)
    lower=np.load(next(Path(inp).rglob("complete-positive-lower-directed-cell-enclosures.npz")))
    X,N=lower["X"].reshape(-1,3),lower["N"].reshape(-1,3)
    ex,en=lower["position_error"].ravel(),lower["normal_error"].ravel()
    upper=(old[:,:3],-old[:,3:6],old[:,12],old[:,13])
    def shift(pack,sign):
        x,n,e,f=pack
        return x+k.rounded_div(sign*R*n,10**6),e+k.ceildiv(abs(sign)*R*f,10**6)+2
    result={}
    for i,j in [(-1,0),(1,0),(0,-1),(0,1),(1,-1),(-1,1),(-1,-1)]:
        a,ae=shift(upper,i);b,be=shift((X,N,ex,en),j)
        tr,ids=k.tree(b,be);diam=i==j
        threshold=10*R-2*R if diam else (abs(i)+abs(j))*R+12000
        counts,example=dual.check(a,b,ae,be,tr,ids,threshold,diam)
        result[str((i,j))]=[counts.tolist(),int(example)]
    return result

def main(inp,out,r,mode,sector):
    r=int(r);mode=str(mode);sector=int(sector);parts=4
    if r not in [385000,390000]:raise ValueError(r)
    st.R=side.R=k.R=r;k.Pterminal=2050000
    start,stop=257*sector//parts,257*(sector+1)//parts
    dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    if mode=="cross":
        ans=cross(inp,r)
    else:
        a,nr,raw=k.recover(inp,32800,25300)
        if mode=="bare":
            dl,du=side.coordinates(a,inp)
            ang=[]
            for i in range(513):
                s=arb(1) if i>=511 else (arb(i+1)*arb.pi()/1024).sin()
                n=math.ceil(float(s.upper())*S)+2
                if not arb(n)/S>s:raise ArithmeticError("angular enclosure")
                ang.append(n)
            tr,ids=k.tree(a[:,:3],a[:,12]);lo,hi=rectangular(a,raw,nr)
            counts,bad=paths(a,dl,du,tr,ids,np.array(ang,np.int64),nr,r,start,stop,lo,hi)
        else:
            L=arb("1.60");v=arb(".61")*L
            if not (v.sin()/v)**2>(arb(r)/S*arb(".79"))**2+2*arb(r)/S*arb(".79"):
                raise ArithmeticError("edge cutoff")
            x,n=a[:,:3],a[:,3:6]
            src=x+k.rounded_div(r*n,S);tar=x-k.rounded_div(r*n,S);er=a[:,12]+k.ceildiv(r*a[:,13],S)+2
            tr,ids=k.tree(tar,er);counts,bad=st.screen(a,src,tar,er,tr,ids,start,stop,nr)
        ans=dict(counts=counts.tolist(),open_count=int(counts[-1] if mode=="bare" else counts[0]),
                 examples=[a[ix,16:].tolist() for ix in bad[:4]])
        np.savez_compressed(dest/"unresolved-first-pairs.npz",indices=bad)
    rep=dict(radius=r/S,mode=mode,sector=sector,outcome=ans)
    (dest/"unchanged-hard-pieces-new-radius.json").write_text(json.dumps(rep,indent=2)+"\n")
    print("STRONGER_REAL_RADIUS",json.dumps(rep),flush=True)
if __name__=='__main__':main(*sys.argv[1:])
