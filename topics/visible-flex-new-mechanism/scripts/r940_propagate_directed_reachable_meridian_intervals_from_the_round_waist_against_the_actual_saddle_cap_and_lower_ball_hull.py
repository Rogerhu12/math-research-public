"""Directed outer reachability before the first horizontal tangent of a rotational waist extension."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import sys
import numpy as np

S=10**7
r=45*S//100
b=13*S//10
D=45*S//10
pairs=((0,-1,r),(0,1,r),(-1,0,r),(1,0,r),(-1,1,2*r),(1,-1,2*r))


def floor(x):
    return x.numerator//x.denominator


def ceil(x):
    return -floor(-x)


def vbox(x):
    return floor(x*S),ceil(x*S)


def rootbox(x):
    v=isqrt(floor(x*S*S))
    return v,v+(v*v!=x*S*S)


def isqrt_array(a):
    """Integer answer; the floating seed is checked against both adjacent integers."""
    a=np.maximum(a,0)
    v=np.sqrt(a).astype(np.int64)
    v-=v*v>a
    v+=(v+1)*(v+1)<=a
    if np.any(v*v>a) or np.any((v+1)*(v+1)<=a):
        raise ArithmeticError('integer square root bracket')
    return v


def targets(nrad,nangle):
    out={}
    rr=F(45,100)
    for j in (-1,0,1):
        rows=[]
        for lin in range(nrad+1):
            p=F(43,50)*lin/nrad
            A=p+p**3/3
            X=p-p**3/3
            h=-j*rr*2*p/(1+p*p)
            for k in range(nangle+1):
                v=F(2*k,nangle)-1
                rad2=(h+X*v)**2+A*A*(1-v*v)
                z=F(171,100)+p*p*v+j*rr*(1-p*p)/(1+p*p)
                rows.append((*rootbox(rad2),*vbox(z)))
        # Static spherical points with outward azimuth pi. Check the exact core branch.
        L=F(13,10)+j*rr
        for k in range(40):
            nz=-F(k,40)
            required=F(4,5)*(-nz)-(F(32481,10000)-F(25,1000))/(6*F(4,5))
            if required>0 and F(9,25)*(1-nz*nz)<required*required:continue
            rows.append((*rootbox(L*L*(1-nz*nz)),*vbox(L*nz)))
        # Center direction of the real deeper oblique spherical cap.
        L=F(109,100)+j*rr
        rows.append((*vbox(L*F(3,5)),*vbox(-L*F(4,5))))
        out[j]=np.unique(np.array(rows,dtype=np.int64),axis=0).T
    return out


def merge(intervals):
    result=[]
    for l,h in sorted(intervals):
        if h<l:continue
        if result and l<=result[-1][1]:
            result[-1]=(result[-1][0],max(result[-1][1],h))
        else:result.append((l,h))
    return result


def common(a,b):
    return merge((max(x,l),min(y,h)) for x,y in a for l,h in b if x<=h and l<=y)


def rotated_normal(u,v):
    lo,hi=u*u,v*v
    most=max(lo,hi)
    least=0 if u<=0<=v else min(lo,hi)
    lower=isqrt(max(0,S*S-most))
    upper=isqrt(max(0,S*S-least))+1
    return r*lower//S,(r*upper+S-1)//S


def permitted(zl,zh,u,v,T):
    # zl,zh: height interval, u,v: interval for sin of inward turning angle, all scaled by S.
    cl,ch=rotated_normal(u,v)
    wl=r*u//S
    wh=(r*v+S-1)//S
    if zh<wl or zh<-wh:return []
    lo=cl
    hi=min(D//2,D//2-r+ch)
    if hi<lo:return []
    shift={-1:(-ch,-cl,-wh,-wl),0:(0,0,0,0),1:(cl,ch,wl,wh)}
    forbidden=[]
    for i,j,threshold in pairs:
        al,ah,hl,hh=shift[i]
        p0,p1,t0,t1=T[j]
        dz=np.maximum(abs(zl+hl-t1),abs(zh+hh-t0))
        sq=threshold*threshold-dz*dz
        use=sq>0
        w=isqrt_array(sq[use]-1)
        left=p1[use]-w-al
        right=p0[use]+w-ah
        ok=(left<right)&(right>lo)&(left<hi)
        if np.any(ok):forbidden.extend(zip(left[ok].tolist(),right[ok].tolist()))
    # Farthest bearings are opposite. Every actual point or mandatory interior ball belongs
    # to the convex hull of a future closed body.
    for i in (-1,0):
        al,ah,hl,hh=shift[i]
        for j in (-1,0):
            p0,_,t0,t1=T[j]
            dz=np.maximum(0,np.maximum(zl+hl-t1,t0-(zh+hh)))
            threshold=D+(i+j)*r
            sq=threshold*threshold-dz*dz
            if np.any(sq<0):return []
            width=isqrt_array(sq)+1
            hi=min(hi,int(np.min(width-p0-al)))
    if hi<lo:return []
    # Retaining both endpoints of each strictly forbidden interval costs one integer unit
    # at most and protects closed equality cases.
    ret=[]
    for l,h in merge(forbidden):
        if l>=hi:break
        if h<=lo:continue
        if l>=lo:ret.append((lo,min(l,hi)))
        lo=max(lo,h)
        if lo>hi:break
    if lo<=hi:ret.append((lo,hi))
    return ret


def displacement(dz,t):
    # Signed lower/upper bounds on dz*(-t)/sqrt(1-t*t), in scaled length coordinates.
    if t>=S:return -D,-D
    if t<=-S:return D,D
    den=isqrt(S*S-t*t)
    if den==0:return -D,D
    return min((-dz*t)//den,(-dz*t)//(den+1)),max(-((dz*t)//den),-((dz*t)//(den+1)))


def one(cfg,out,index,T):
    dz=cfg['zstep']
    dv=cfg['vstep']
    ne=2*S//dv
    if ne*dv!=2*S:raise ValueError('slope grid must close')
    edges=[-S+i*dv for i in range(ne+1)]
    # Either closed slope cell at the initial zero is permitted.
    curr={ne//2-1:[(b,b)],ne//2:[(b,b)]}
    ds=(dz*S+r-1)//r
    events={-1:[],1:[]}
    history=[]
    saved=[]
    for iz in range((D-108*S//100)//dz+2):
        z=iz*dz
        if not curr:break
        nxt={}
        for k,intv in curr.items():
            low=max(-S,edges[k]-ds)
            high=min(S,edges[k+1]+ds)
            for sg in (-1,1):
                if (low==-S if sg<0 else high==S):
                    eb=permitted(z,z+dz,sg*S,sg*S,T)
                    # Along this final slab the sine has fixed sign. Its radial
                    # coordinate can only move outward for sg<0 or inward for sg>0.
                    bounds=[(min(x for x,y in intv),D//2)] if sg<0 else [(0,max(y for x,y in intv))]
                    final=common(eb,bounds)
                    if final:events[sg].append((iz,k,final))
            # A full step may approach a horizontal tangent arbitrarily closely;
            # truncating radial displacement at +-D exceeds the entire radial range.
            lmove=displacement(dz,high)[0]
            hmove=displacement(dz,low)[1]
            kv0=max(0,(low+S-1)//dv)
            kv1=min(ne-1,(high+S)//dv)
            translated=[(x+lmove,y+hmove) for x,y in intv]
            for kk in range(kv0,kv1+1):nxt.setdefault(kk,[]).extend(translated)
        history.append((iz,min(curr),max(curr),sum(len(q) for q in curr.values())))
        for k,intervals in curr.items():
            for x,y in intervals:saved.append([iz,k,x,y])
        curr={}
        for k,raw in nxt.items():
            av=permitted(z+dz,z+dz,edges[k],edges[k+1],T)
            if av:
                hit=common(merge(raw),av)
                if hit:curr[k]=hit
    if curr:raise ValueError('unaccounted upper height')
    np.savez_compressed(out/f'reachable-radius-intervals-{index}.npz',
        intervals=np.array(saved,dtype=np.int64),history=np.array(history,dtype=np.int64),
        sign_minus=np.array([[z,k,x,y] for z,k,ii in events[-1] for x,y in ii],dtype=np.int64),
        sign_plus=np.array([[z,k,x,y] for z,k,ii in events[1] for x,y in ii],dtype=np.int64))
    ans=dict(zstep=dz,vstep=dv,heights=len(history),last_height=(len(history)-1)*dz/S,
       slope_window=[edges[min(v[1] for v in history)]/S,edges[max(v[2] for v in history)+1]/S],
       interval_count=len(saved),possible_first_slabs=[len(events[-1]),len(events[1])],
       first_events=[(ev[0] if ev else None) for ev in (events[-1],events[1])])
    return ans


def run(config,out):
    T=targets(config['radial_pieces'],config['angular_pieces'])
    out.mkdir(exist_ok=True,parents=True)
    reports=[]
    for i,grid in enumerate(config['grids']):
        ans=one(grid,out,i,T)
        print('DIRECTED_REACHABILITY',json.dumps(ans),flush=True)
        reports.append(ans)
        (out/'continuation.json').write_text(json.dumps(reports,indent=2))


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
