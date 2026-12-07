"""Enclose 3D positions and normals of the complete fixed positive-exit disk.
The previous native certificate supplies outward-rounded bounds for every radial cell.
"""
import json, math, sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=128
zero,one=arb(0),arb(1)
B=arb(22501)/10000
scale=10**8
NPHI=256
GROUP=8
BLOCK_GROUPS=16
def h(a,b):return a.union(b)
def norm(vals):
    return sum(t*t for t in vals).sqrt()
def qmul(a,b):
    x,y,z,w=a;f,g,h,k=b
    return (w*f+x*k+y*h-z*g,w*g-x*h+y*k+z*f,w*h+x*g-y*f+z*k,w*k-x*f-y*g-z*h)
def frame(q):
    x,y,z,w=q
    return (1-2*(y*y+z*z),2*(x*y+w*z),2*(x*z-w*y)),(2*(x*z+w*y),2*(y*z-w*x),1-2*(x*x+y*y))
def rounded(x):
    z=round(float(x.mid())*scale)
    if not abs(scale*x-z)<one:raise ArithmeticError(("quantization",str(x),z))
    return z
def up(x):
    n=math.ceil(math.nextafter(float(x.upper())*scale,math.inf))+1
    if not x<n/arb(scale):raise ArithmeticError("up")
    return n
def gr(path,C="0.25",Pstop=35680):
    a=np.load(path)["V_J_A_K"]
    if len(a)!=Pstop-16:raise ValueError(len(a))
    q=[]
    lo=arb(99998)/100000; hi=arb(100002)/100000
    # P=0..1/1000: Z=1+P²z with z>0 and z<4, w<1.000001.
    v=h(arb(999997)/1000000,one);w=h(one,arb(1000001)/1000000)
    c=h(arb(199998)/100000,arb(200002)/100000)
    q.append((0,16,(v,v*w**3*arb(C),v*c,v*w*c)))
    for i in range(0,len(a),GROUP):
        v=a[i:i+GROUP]
        t=tuple(h(arb(float(np.min(v[:,j]))),arb(float(np.max(v[:,j+1])))) for j in (0,2,4,6))
        q.append((16+i,16+i+len(v),t))
    return q
def main(radius_file,out,slab,C="0.25",Pstop=35680):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    pieces=gr(radius_file,C,Pstop)
    index=[];data=[]
    for idx in range(slab,NPHI+1,16):
        ang=arb(idx)*arb.pi()/(2*NPHI)
        u=(ang.cos(),ang.sin());si=(2*ang).sin();co=(2*ang).cos()
        q=(zero,zero,zero,one);X=(zero,zero,zero);e=zero;en=zero
        rows=[]
        # Positions in the integrating frame (e_u,e'_u,e_z) are rotated back before quantization.
        def emit(ip):
            T,N=frame(q)
            world=lambda z:(u[0]*z[0]-u[1]*z[1],u[1]*z[0]+u[0]*z[1],z[2])
            # Euclidean rounding error is below sqrt(3)/scale per vector.
            return [ip,*[rounded(k) for a in (X,N,T) for k in world(a)],up(e)+2,up(en)+2]
        rows.append(emit(0))
        for j,(left,right,(V,J,A,K)) in enumerate(pieces):
            dp=arb(right-left)/16000
            vm,jm,am,km=[z.mid() for z in (V,J,A,K)]
            gx=am*si;gy=km*co-jm
            ed=abs(A-am)+abs(J-jm)+abs(K-km)
            om=norm((gx,gy))
            T,_=frame(q)
            z1=dp*gx/4;z2=dp*gy/4;rr=z1*z1+z2*z2
            inc=(2*z1/(1+rr),2*z2/(1+rr),zero,(1-rr)/(1+rr))
            X=tuple(x+dp*vm*t for x,t in zip(X,T))
            e+=dp*(abs(V-vm)+V.upper()*(en+dp*(om+ed))).upper()
            en+=(dp*ed+(dp*om)**3/48).upper()
            q=qmul(q,inc)
            if j==0 or j%BLOCK_GROUPS==0 or right==Pstop:rows.append(emit(right))
        index.append(idx);data.append(rows)
    z=np.array(data,dtype=np.int64)
    np.savez_compressed(out/("enclosed-disk-%02d.npz"%slab),theta_index=index,
        int_X_N_T_error=z,scale=scale,Pden=16000,NPHI=NPHI)
    print("ENCLOSED_DIRECTED_3D",slab,z.shape,z[:,:,-2:].max(axis=(0,1)).tolist(),flush=True)
if __name__=="__main__":main(sys.argv[1],sys.argv[2],int(sys.argv[3]))
