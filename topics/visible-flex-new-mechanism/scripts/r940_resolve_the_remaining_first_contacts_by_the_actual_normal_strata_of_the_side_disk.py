"""Use equal-offset injectivity, rim curvature, and signed first-contact stationarity."""
import importlib.util
import json
import math
from pathlib import Path
import sys
import numpy as np
from numba import njit
p=Path(__file__).with_name("r940_certify_the_eccentric_positive_exit_disk_its_orbit_short_chords_and_both_rolling_balls.py")
sp=importlib.util.spec_from_file_location("side",p)
side=importlib.util.module_from_spec(sp)
sp.loader.exec_module(side)
k=side.k
norm2=k.d2
rootup=k.rootup
near=k.near
old=k.cannot
R=375000
S=1000000

@njit
def one_interior(a,b,first):
    # At the first positive contact with one interior foot, the two center
    # distances can only have the two signs of its unit normal.  The minus
    # sign implies identical equal-signed offset points, excluded by reach.
    v=a if first else b
    w=b if first else a
    d=b[:3]-a[:3];n=3*v[3:6]+w[3:6]
    de=a[12]+b[12];ne=3*v[13]+w[13]
    err=de+(R*ne+S-1)//S
    # For the other sign the equation is d=t*n, 0<=t<=R. Each component
    # of d cross n is then bounded by err*|n| on our integer centers.
    cutoff=err*rootup(n)
    for j in range(3):
        h=(j+1)%3;l=(j+2)%3
        if abs(d[h]*n[l]-d[l]*n[h])>cutoff:return True
        if d[j]*S>R*max(0,n[j])+err*S or d[j]*S<R*min(0,n[j])-err*S:return True
    return False

@njit
def strata(a,b):
    # Any intrinsic length <=.60 has B*l<pi/2 and l<2/B.
    dp=abs(a[16]-b[16])+a[17]+b[17]+2
    delta=abs(a[18]-b[18]);delta=min(delta,1024-delta)+1
    ell=min((1001*(a[16]+a[17]+b[16]+b[17]+4))//1000+2,
            1001*dp//1000+4+((min(a[16]+a[17],b[16]+b[17])+2)*44*delta)//(7*1024))
    if ell<=600000:inta=True;intb=True
    else:
        inta=one_interior(a,b,True)
        intb=one_interior(a,b,False)
    # Is each point allowed to be on the true rim?
    A=a[16]+a[17]>=2049999
    B=b[16]+b[17]>=2049999
    if not A and not B:return 1 if (inta or intb) else 0
    if (not inta and B) or (not intb and A):return 0
    if not(A and B):return 2
    # Both feet on the rim. Its normal speed is <.79, its space curvature <1.22.
    # For edge arc <=1.60 the simple chord bound gives the full signed inequality.
    if 2050000*44*delta//(7*1024)+2<=1600000:return 3
    return 0

@njit
def screen(a,src,tar,err,tr,idx,start,stop,nrad):
    nums=np.zeros(5,np.int64);bad=np.zeros((256,2),np.int64);nb=0
    # Only new certificates for the unresolved intersection of the old tests.
    for i in range(start*nrad,stop*nrad):
        stack=np.empty(96,np.int64);stack[0]=0;sp=1;rr=err[i]+2*R
        while sp:
            sp-=1;row=tr[stack[sp]];dd=0
            for j in range(3):
                t=max(0,row[j]-src[i,j],src[i,j]-row[j+3]);dd+=t*t
            if dd>rr*rr:continue
            if row[6]:
                stack[sp]=row[7];stack[sp+1]=row[8];sp+=2;continue
            for kidx in range(row[7],row[8]):
                j=idx[kidx]
                if norm2(src[i]-tar[j])>(rr+err[j])**2 or old(a[i],a[j],1):continue
                val=strata(a[i],a[j]);nums[val]+=1
                if val==0:
                    if nb<256:bad[nb,0]=i;bad[nb,1]=j
                    nb+=1
    return nums,bad[:min(nb,256)]
def main(inp,out,sector):
    sector=int(sector);start,stop=257*sector//8,257*(sector+1)//8
    a,nrad,_=k.recover(inp,32800,25300)
    x,n=a[:,:3],a[:,3:6]
    src=x+k.rounded_div(R*n,S);tar=x-k.rounded_div(R*n,S)
    er=a[:,12]+k.ceildiv(R*a[:,13],S)+2
    tr,idx=k.tree(tar,er)
    nums,bad=screen(a,src,tar,er,tr,idx,start,stop,nrad)
    dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(dest/f"remaining-{sector}.npz",open_examples=bad,source_cells=a[bad][:,:,12:])
    rr=dict(sector=sector,range=[start,stop],previous_unresolved=int(np.sum(nums)),counts=nums.tolist(),
            remaining_examples=[a[z,16:].tolist() for z in bad[:4]])
    (dest/f"strata-{sector}.json").write_text(json.dumps(rr,indent=2)+"\n")
    print("NORMAL_STRATA",json.dumps(rr),flush=True)
if __name__=="__main__":main(*sys.argv[1:])
