"""Validate a finite short hemisphere map against both full charts of initial B."""
import io
import json
import os
from pathlib import Path

import numpy as np
from flint import arb
import coupled as src


def cells(lo,hi,knots):
    points=[lo,hi]+[p for p in knots if p>lo and p<hi]
    # Strict comparison in the actual coefficient number field, even for
    # distinct map and material knots separated by less than one binary ulp.
    import functools
    def cmp(a,b):
        if a<b:return -1
        if a>b:return 1
        assert a==b
        return 0
    points.sort(key=functools.cmp_to_key(cmp))
    keep=[points[0]]
    for x in points[1:]:
        if x>keep[-1]:keep.append(x)
    return zip(keep,keep[1:])


def target(H,A,ri,dx,dq,pole):
    out=[]
    for typ in (0,1):
        def gradients(Z):
            if not typ:
                return (Z[ri+1,:-1]-Z[ri,:-1])/dx,np.diff(Z[ri])/dq
            return (Z[ri+1,1:]-Z[ri,1:])/dx,np.diff(Z[ri+1])/dq
        hx,hy=gradients(H)
        sx,sy=gradients(A)
        edges=(H[ri,:-1],H[ri+1,:-1],H[ri,1:]) if not typ else (H[ri+1,1:],H[ri+1,:-1],H[ri,1:])
        hmin=np.minimum.reduce(edges)
        assert hmin.min()>=0 and max(np.max(abs(z)) for z in (hx,hy,sx,sy))<50
        cs=[]
        for h in hmin:
            if h>=pole:cs.append(0.)
            else:cs.append(float(((src.q(h)/src.q(pole)*arb.pi()/2).cos()**2).upper())+1e-14)
        cs=np.array(cs)
        out.append((hmin<pole,hx*hx+cs*sx*sx,hx*hy+cs*sx*sy,hy*hy+cs*sy*sy))
    return out


def price(B,side,c,d,half,targets,idx,slope):
    mass=np.abs(B).sum(axis=(2,3))*(1+1e-11)+1e-11
    assert mass.max()<1e7
    cap=np.linalg.norm(mass,axis=1)*(1+1e-10)+1e-10
    center=float(c);width=float(d)
    if side:
        low=float((c-d).lower())-1e-12
        assert low>.55
        xx=cap[2]*((center+1e-10)/low)**2
        xy=((center+1e-10)**2*cap[3]+(center+1e-10)*cap[1])/low
        yy=(center+1e-10)**2*cap[4]+(center+1e-10)*cap[0]
    else:xx,xy,yy=cap[2:]
    err=(cap[0]+cap[1]+1)*5e-11
    for level in range(8):
        N=2**level
        M=128*4*2**level
        dr=(width+1e-15)/N
        da=np.pi/(4*M)+1e-15
        er=(dr*xx+da*xy)*(1+1e-9)+err
        ea=(dr*xy+da*yy)*(1+1e-9)+err
        # m=0..183 includes all harmonics; trigjet certifies binary64
        # trigonometric values against Arb at the exact angle lattice.
        trig=src.trigjet(2*M)
        t=(2*np.arange(N)+1)/N-1.
        powers=np.ones((N,25))
        for j in range(1,25):powers[:,j]=powers[:,j-1]*t
        vals=np.empty((2,3,N,M))
        for k in (0,1):
            for b in range(3):
                vals[k,b]=(powers@B[k,b])@trig[(k==1)^(b==1)][:,1::2]
        X,Y=vals
        if side:
            X*=(-center/(center+width*t))[None,:,None]
            Y*=center
        def dot(x,y):return np.einsum('ijk,ijk->jk',x,y)
        E=dot(X,X);F=dot(X,Y);G=dot(Y,Y)
        nx=np.sqrt(E)+err;ny=np.sqrt(G)+err
        I=E-2*nx*er-1e-9
        L=G-2*ny*ea-1e-9
        ferr=nx*ea+ny*er+er*ea+1e-9
        margin=1.
        indices=np.arange(M)//(M//128)
        for active,T,O,U in targets:
            on=active[indices]
            if not on.any():continue
            aa=(I-T[indices]-1e-8)[:,on]
            bb=(L-U[indices]-1e-8)[:,on]
            ff=(abs(F-O[indices])+ferr+1e-8)[:,on]
            residual=(aa*bb-ff*ff)/(E[:,on]*G[:,on]+1e-9)
            margin=min(margin,float(aa.min()),float(bb.min()),float(residual.min())-1e-9)
        ratio=10.
        if idx:
            # Applies everywhere on the first radial subcell, including waist.
            ratio=float(np.min(slope[indices]/(ny+ea+1e-9)))-1e-9
        if margin>0 and ratio>.915:
            return level,margin,ratio,2*N*M
        if level>=4 and (level==7 or margin<-.1):
            break
    raise ArithmeticError(('open',side,center,width,margin,ratio,level))


def run(part):
    window=src.get_file(16716674384,"4d078e860d859db6c0dc49fac61e9191cffb80ac2de4ae96ae46156c6964baea")
    mp=np.load(io.BytesIO(window.read('B-cap-lipschitz-map.npz')),allow_pickle=False)
    side=part//6;job=part%6
    assert np.array_equal(mp['0h'][-1],mp['1h'][0]) and np.array_equal(mp['0a'][-1],mp['1a'][0])
    pole=mp['0a'][0,-1]
    for k in ('0','1'):
        assert np.all(mp[k+'a'][:,0]==0) and np.all(mp[k+'a'][:,-1]==pole)
    assert np.all(mp['0h'][0]==0) and np.min(mp['1h'][-1])>pole
    rx,H,A=[mp[str(side)+s] for s in ('x','h','a')]
    assert H.shape==A.shape==(len(rx),129)
    assert rx[0]==(-src.yk[-1] if side else 0) and rx[-1]==(-.56 if side else src.xk[-1])
    assert np.all(np.diff(rx)>1e-5) and pole>1.65
    mats=src.load_inputs();layers=src.raw_layers()[0]
    spl=[src.shape(side,*layer) for layer in layers]
    data=src.native(side,0.),src.reverse(src.spectral_position(side,0.,mats)),spl
    knots=[src.q(x) for x in (src.yk if side else src.xk)]
    for kk,_,_ in spl:knots.extend(kk)
    n=len(rx)-1
    assert n%6==0
    start=job*n//6;end=(job+1)*n//6
    dq=float(arb.pi()/256)
    slope=np.diff(mp['0a'][0])/dq-1e-10
    stats=dict(part=part,side=side,first=start,last=end,map_cells=n,children=0,comparisons=0,level=0,margin=1.,boundary_ratio=10.,pole=pole)
    for ri in range(start,end):
        pars=target(H,A,ri,rx[ri+1]-rx[ri],dq,pole)
        if not np.any(pars[0][0]) and not np.any(pars[1][0]):continue
        lo,hi=map(src.q,(-rx[ri+1],-rx[ri]) if side else (rx[ri],rx[ri+1]))
        for left,right in cells(lo,hi,knots):
            c=(left+right)/2;d=(right-left)/2
            B=src.coefficients(side,data,c,d,False)
            level,g,ratio,cost=price(B,side,c,d,None,pars,not side and left==0,slope)
            stats['children']+=1;stats['comparisons']+=cost
            stats['level']=max(stats['level'],level)
            stats['margin']=min(stats['margin'],g);stats['boundary_ratio']=min(stats['boundary_ratio'],ratio)
    print("EQUATORIAL_DISTANCE",json.dumps(stats),flush=True)
    Path('B-cap-distance-%02d.json'%part).write_text(json.dumps(stats,indent=2))

if __name__=='__main__':
    run(int(os.environ['PART']))
