"""For every registered pair test continuous flight lengths and every initial tangent at a true sampled origin."""
from pathlib import Path
import json
import sys
import math
import numpy as np
from numba import njit
PI=math.pi

@njit
def maxreq(alpha,beta,M):
    a=min(alpha,beta);b=max(alpha,beta);c=a+b-M
    lo=max(0.,c);hi=a+b
    if lo>hi:return 0.
    best=0.
    cand=(lo,hi,2*a,c+PI,(PI+c)/2,(PI+2*a+c)/3)
    for i in range(6):
        v=min(hi,max(lo,cand[i]))
        u=min(a,v/2);z=v-u
        need=2*math.sin(min(PI/2,max(0.,(v-c)/2)))
        best=max(best,math.cos(u)+math.cos(z)+need-math.cos(a)-math.cos(b))
    return best

@njit
def safe_ray(D,A,B,w,M,r):
    norm=math.sqrt(w@w)
    if norm<1e-12:return -100.
    unit=w/norm
    al=math.acos(min(1.,abs(unit@A)))
    be=math.acos(min(1.,abs(unit@B)))
    return D@unit-r*maxreq(al,be,M/r)
@njit
def upper_simple(D,A,B,M,r):
    length=math.sqrt(D@D)
    if length<1e-14:return 0.,0.,0.
    a=-D+(D@A)*A;b=D-(D@B)*B
    na=math.sqrt(a@a);nb=math.sqrt(b@b)
    if na>1e-12:a/=na
    if nb>1e-12:b/=nb
    best=1e4;best_l=0.;best_m=0.
    for i in range(13):
        l=i/10
        if na<1e-12 and l>0:continue
        for j in range(13):
            m=j/10
            if nb<1e-12 and m>0:continue
            need=M/r-l-m
            if need<=0:continue
            v=D+r*l*a-r*m*b
            upper=math.sqrt(v@v)+.5*r*(l*l+m*m)
            margin=upper-2*r*math.sin(min(PI/2,.999998*need/2))
            if margin<best:best=margin;best_l=l;best_m=m
    return best,best_l,best_m

@njit
def test(x,n,ss,P,r):
    nr,nu,_=x.shape
    count=np.zeros(7,np.int64);wc=np.full(4,100.);saved=np.zeros((4,8))
    for i in range(nr):
        for j in range(i,nr):
            for off in range(nu//2+1):
                if i==0 and j==0 or (i==j and off==0):continue
                # All genuine common azimuths give a stronger full-circle gate.
                maxd=0.
                for u in range(nu):
                    z=x[i,u]-x[j,(u+off)%nu];maxd=max(maxd,math.sqrt(z@z))
                # The derivative in the common angle has norm <=P_i+P_j.
                # This addition covers any unsampled target rotation.
                max_cont=maxd+(P[i]+P[j])*PI/nu
                # Independent upper bound: two intrinsic radial legs through
                # the pole, or linear interpolation in the (s,u) chart.
                ang=2*PI*off/nu
                via=min(ss[i]+ss[j],math.sqrt((ss[j]-ss[i])**2+(max(P[i],P[j])*ang)**2))
                M=min(max_cont,via)
                for u in range(nu):
                    D=x[i,u]-x[j,(u+off)%nu];A=n[i,u];B=n[j,(u+off)%nu]
                    d=math.sqrt(D@D)
                    if d<1e-10:continue
                    count[0]+=1
                    if d>=M:count[1]+=1;continue
                    # A ray surviving even infinitely long flights suffices.
                    safe=-1e3
                    for a in [-1,1]:
                        for b in [-1,1]:
                            v=D+r*(a*A+b*B);t=math.sqrt(v@v)-4*r
                            safe=max(safe,t)
                    if safe>1e-11:count[2]+=1;continue
                    rays=np.zeros((14,3));rays[0]=D;rays[1]=A;rays[2]=-A
                    rays[3]=B;rays[4]=-B;rays[5]=A+B
                    z=6
                    for f in [.5,1.]:
                        for a in [-1,1]:
                            for b in [-1,1]:
                                rays[z]=D+f*r*(a*A+b*B);z+=1
                    for w in rays:safe=max(safe,safe_ray(D,A,B,w,M,r))
                    if safe>=-1e-11:count[3]+=1;continue
                    ix=0 if M<PI*r else 1
                    if safe<wc[ix]:
                        wc[ix]=safe;saved[ix]=np.array([i,j,u,off,d,maxd,M,safe])
                    count[4+ix]+=1
                    if M<2*r:continue
                    trueup,l,m=upper_simple(D,A,B,maxd,r)
                    if trueup<wc[2]:
                        wc[2]=trueup;saved[2]=np.array([i,j,u,off,l,m,maxd,trueup])
                    if trueup< -1e-7:count[6]+=1
    return count,wc,saved

def main(inp,out,group):
    group=int(group);rec=json.loads(next(Path(inp).rglob("new-donor-pursuit-first-search.json")).read_text())["chosen"][0]
    f=np.load(next(Path(inp).rglob("new-donor-with-real-weak-flight-clearance.npz")))
    x=f['six'][:,:,0];n=f['normal'];x=np.ascontiguousarray(x[::4,::2]);n=np.ascontiguousarray(n[::4,::2])
    P=f["P"][::4];s=f['s'][::4]
    reports=[]
    for r in [rec['rmin']+.001,rec['r']]:
        c,w,z=test(x,n,s,P,r)
        reports.append(dict(radius=r,counts=c.tolist(),worst=w.tolist(),witness=z.tolist()))
    rr=dict(artifact_group=group,selected=rec,tested=reports,registered_shape=x.shape,
        counts_order=['all','Euclidean/intrinsic','all-length far support','piecewise cosine gate',
          'short unresolved sufficient test','long unresolved sufficient test','actual quadratic free-flight exclusions'])
    dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    (dest/"continuous-flight-length-prices.json").write_text(json.dumps(rr,indent=2)+"\n")
    print("ALL_LENGTH_FLIGHTS",json.dumps(rr),flush=True)
if __name__=='__main__':main(*sys.argv[1:])
