#!/usr/bin/env python3
"""All radial quintic spans and the full angular circle of the R327 finite physical collar."""
import argparse
import hashlib
import json
import os
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from mpmath import iv

iv.dps=45
lo=lambda x:np.nextafter(x,-np.inf)
hi=lambda x:np.nextafter(x,np.inf)
pt=lambda a:(a,a)
def add(a,b):return lo(a[0]+b[0]),hi(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mult(a,b):
    p=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return lo(np.minimum.reduce(p)),hi(np.maximum.reduce(p))
def div(a,b):
    assert np.all(b[0]>0)
    return mult(a,(lo(1/b[1]),hi(1/b[0])))
def square(a):
    v=np.maximum(a[0]**2,a[1]**2)
    w=np.where((a[0]<=0)&(a[1]>=0),0.,np.minimum(a[0]**2,a[1]**2))
    return np.maximum(0.,lo(w)),hi(v)
def iroot(a):
    quick=np.sqrt(np.maximum(0.,a[0]))
    return np.maximum(0.,lo(quick)),hi(np.sqrt(a[1]))
def union(a,b):return np.minimum(a[0],b[0]),np.maximum(a[1],b[1])
def stack(xs):return np.stack([a[0] for a in xs]),np.stack([a[1] for a in xs])
def take(a,i):return a[0][i],a[1][i]
def summable(a,b):return add(a,b)
def normsq(a):return summable(summable(square(a[0]),square(a[1])),square(a[2]))
def dot(a,b):return add(add(mult(a[0],b[0]),mult(a[1],b[1])),mult(a[2],b[2]))
def cross(a,b):return [sub(mult(a[(i+1)%3],b[(i+2)%3]),mult(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]
def iv_pair(w):return [float(lo(float(w.a))),float(hi(float(w.b)))]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def material(data,n):
    U=iv.pi/3; c=iv.mpf(".617");L=iv.mpf(".790")
    rows=np.array(data["rows"])
    ash=data["A"]
    gathered=[]
    for j in range(6):
        rot=(2*(j//2)+1)*U
        sg=1 if j%2 else -1
        cr=iv.cos(rot);sr=iv.sin(rot)
        for i in range(n):
            it=i if sg==1 else n-1-i
            left=it*U/n;right=(it+1)*U/n;leftlo,rightup=iv_pair(left)[0],iv_pair(right)[1]
            pieces=[]
            if leftlo<=.790000000000001:
                uu=iv.mpf([leftlo,min(rightup,.790000000000001)])
                v=c*uu
                pieces.append([iv_pair(v),iv_pair(c),iv_pair((1-iv.cos(v))/c),iv_pair(iv.sin(v)/c)])
            block=rows[(rows[:,0,0]<=rightup)&(rows[:,0,1]>=leftlo)]
            if len(block):
                pieces.append(np.stack((block[:,1:,0].min(axis=0),block[:,1:,1].max(axis=0)),axis=1))
            if not pieces:raise RuntimeError("Uncovered material angle")
            v,cur,si,co=[iv.mpf([min(p[k][0] for p in pieces),max(p[k][1] for p in pieces)]) for k in range(4)]
            beta=rot+sg*v
            x=iv.mpf(ash)-si;y=sg*co
            X=[cr*x-sr*y,sr*x+cr*y,iv.mpf(0)]
            T=[-iv.sin(beta),iv.cos(beta),iv.mpf(0)]
            acc=[-cur*iv.cos(beta),-cur*iv.sin(beta),iv.mpf(0)]
            gathered.append([[iv_pair(a) for a in yy] for yy in (X,T,acc)])
    Z=np.array(gathered)
    return [[(Z[:,j,d,0],Z[:,j,d,1]) for d in range(3)] for j in range(3)]


def trig(nfull,m):
    # Compute midpoint values independently using rigorous interval trig; whole-cell
    # deviation is added with the Fourier derivative Lipschitz bound below.
    re=[];im=[]
    for j in range(nfull):
        theta=(2*j+1)*iv.pi/nfull
        step=(iv.cos(theta),iv.sin(theta))
        exact=(iv.mpf(1),iv.mpf(0));r=[];v=[]
        for k in range(m+1):
            # Use double centers of rigorous intervals; all center errors must be <=1e-14.
            if k%8==0:exact=(iv.cos(k*theta),iv.sin(k*theta))
            x,y=[iv_pair(a) for a in exact]
            if max(x[1]-x[0],y[1]-y[0])>1e-14:raise ArithmeticError("trig enclosure too wide")
            r.append((x[0]+x[1])/2);v.append((y[0]+y[1])/2)
            exact=(exact[0]*step[0]-exact[1]*step[1],exact[0]*step[1]+exact[1]*step[0])
        re.append(r);im.append(v)
    return np.array(re),np.array(im)


def boxes(coeffs,m,tables,dtheta,d):
    # coeffs are ranges over a whole radial span, in separate real/imaginary channels.
    l,h=coeffs
    k=np.arange(len(l))[:,None]
    w=np.full_like(k,2);w[0]=w[-1]=1
    weight=w*k**d
    center=(l+h)/2
    # Bound the centers' rounding, and the use of rounded radii.
    rad=(h-l)/2+2e-15*(np.maximum(abs(l),abs(h))+1e-298)
    mag=np.maximum(abs(l),abs(h))
    if d==1:
        center=np.stack([-center[:,:,1],center[:,:,0]],axis=-1)
    elif d==2:center=-center
    a,b=tables
    value=a@(center[:m+1,:,0]*weight[:m+1])-b@(center[:m+1,:,1]*weight[:m+1])
    s=(mag.sum(axis=2)*weight)
    # Each positive sum has <= 2*n+10 rounded stages.  The dot products have <=
    # 2*(m+1)+4 stages.  The bounds below dominate gamma_n under binary64.
    spread=(rad.sum(axis=2)[:m+1]*weight[:m+1]).sum(axis=0)
    spread+=s[m+1:].sum(axis=0)+(s[:m+1]*k[:m+1]).sum(axis=0)*dtheta
    spread+=1e-12*s.sum(axis=0)+1e-295
    spread=hi(spread*(1+4e-12))
    return [(lo(value[:,i]-spread[i]),hi(value[:,i]+spread[i])) for i in range(3)]


def certificate(args):
    mat=json.loads(args.frenet.read_text())
    if mat["R327SourceSHA"]!="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd":raise ValueError("Wrong material source")
    with np.load(args.state,allow_pickle=False) as zz:
        mesh=zz["mesh"].copy();z=zz["deltaSpectrum"].copy()
    if sha(args.state)!="acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd":raise ValueError("Require actual 6144 collar")
    if np.any(z[0]) or len(mesh)!=257 or mesh[0]!=0. or np.any(np.diff(mesh)<=0.):raise ValueError("Missing exact endpoint jets or strictly positive spans")
    base=material(mat,args.cells);N=6*args.cells
    tables=trig(N,args.modes);dtheta=iv_pair(iv.pi/N)[1]
    minS=np.inf;maxP=maxmixed=0.;mins=np.full(4,np.inf);bad=0;count=0
    K=8.66
    dh=dv=stretch=0.; gra=gra2=zh=np.inf
    for i,(left,right) in enumerate(zip(mesh,mesh[1:])):
        h=sub(pt(right),pt(left));H=mult(h,h)
        aa=z[i].view(float).reshape(*z[i].shape,2);bb=z[i+1].view(float).reshape(*z[i+1].shape,2)
        A,B=[pt(y) for y in (aa[0],bb[0])]
        lv,rv=[div(mult(h,pt(y)),pt(5.)) for y in (aa[1],bb[1])]
        la,ra=[div(mult(H,pt(y)),pt(20.)) for y in (aa[2],bb[2])]
        V=stack([A,add(A,lv),add(add(A,mult(pt(2.),lv)),la),add(sub(B,mult(pt(2.),rv)),ra),sub(B,rv),B])
        jets={}
        for r in range(3):
            box=(V[0].min(axis=0),V[1].max(axis=0))
            for d in range(3-r):jets[r,d]=boxes(box,args.modes,tables,dtheta,d)
            if r<2:V=div(mult(pt(5.-r),sub(take(V,slice(1,None)),take(V,slice(None,-1)))),h)
        displacement=jets[0,0]
        dh=max(dh,float(iroot(add(square(displacement[0]),square(displacement[1])))[1].max()))
        dv=max(dv,float(np.maximum(abs(displacement[2][0]),abs(displacement[2][1])).max()))
        for d in range(3):jets[0,d]=[add(a,b) for a,b in zip(jets[0,d],base[d])]
        jets[0,0][2]=add(jets[0,0][2],add((lo(.350),hi(.350)),(left,right)))
        jets[1,0][2]=add(jets[1,0][2],pt(1.))
        P=jets[0,0];V=jets[1,0];U=jets[0,1];A=jets[2,0];B=jets[1,1];D=jets[0,2]
        normal=cross(U,V);ar=iroot(normsq(normal));sa=dot(P,normal)
        support=div(sa,ar);minS=min(minS,float(np.min(support[0])))
        maxP=max(maxP,float(iroot(normsq(P))[1].max()))
        rho=iroot(add(square(P[0]),square(P[1])))
        mixed=iroot(add(square(add(rho,pt(hi(2.197)))),square(add(P[2],pt(hi(.233))))))
        maxmixed=max(maxmixed,float(mixed[1].max()))
        E=normsq(V);F=dot(U,V);G=normsq(U);I=mult(pt(K),ar)
        stretch=max(stretch,float((hi(np.maximum(E[1],G[1])+np.maximum(abs(F[0]),abs(F[1])))).max()))
        gra=min(gra,float(sub(mult(P[0],U[1]),mult(P[1],U[0]))[0].min()))
        gra2=min(gra2,float(add(mult(P[0],normal[0]),mult(P[1],normal[1]))[0].min()))
        zh=min(zh,float(V[2][0].min()))
        aa=dot(normal,A);bb=dot(normal,B);dd=dot(normal,D)
        ok=np.ones(N,dtype=bool)
        for sign in (1.,-1.):
            a=add(mult(E,I),mult(pt(sign),aa));b=add(mult(F,I),mult(pt(sign),bb));d=add(mult(G,I),mult(pt(sign),dd))
            determinant=sub(mult(a,d),square(b))
            mins=np.minimum(mins,[np.min(a[0]),np.min(d[0]),np.min(determinant[0]),np.min(ar[0])])
            ok&=(a[0]>0)&(d[0]>0)&(determinant[0]>0)
        ok&=(support[0]>.116)&(mixed[1]<3.829)
        bad+=int(np.sum(~ok));count+=N
    edge={}
    for d,power in ((0,1),(0,2),(1,0)):
        both=z[-1,d].view(float).reshape(*z[-1,d].shape,2)
        edge[d,power]=boxes(pt(both),args.modes,tables,dtheta,power)
        if d==0:edge[d,power]=[add(a,b) for a,b in zip(edge[d,power],base[power])]
    V=edge[1,0];U=edge[0,1];D=edge[0,2];V[2]=add(V[2],pt(1.))
    rim=sub(mult(dot(D,V),normsq(U)),mult(dot(D,U),dot(V,U)))
    rim_max=float(rim[1].max())
    return dict(nonlocalPrerequisites=dict(horizontalDisplacement=dh,verticalDisplacement=dv,upperMetricEigenvalue=stretch,
                    minAzimuthNumerator=gra,minHorizontalSupportNumerator=gra2,minRadialHeightDerivative=zh,
                    maxOutwardRimSecondDerivativeNumerator=rim_max),
                cells=count,unresolved=bad,spans=len(mesh)-1,angularCells=N,lowModes=args.modes,
                signedPrincipalWall=K,minimumSupport=minS,maximumNorm=maxP,maximumMixed=maxmixed,
                minimumDiagonalDeterminantArea=mins.tolist(),physicalSHA=sha(args.state),frenetReceiptSHA=sha(args.frenet))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("state",type=Path);p.add_argument("frenet",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--cells",type=int,default=96);p.add_argument("--modes",type=int,default=96)
    args=p.parse_args();r=certificate(args)
    with args.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
    print(json.dumps(r),flush=True)
