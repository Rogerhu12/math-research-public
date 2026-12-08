"""Directed genuine point balls and the meridian frames of the two real side edges of the static rounding."""
from pathlib import Path
import math,sys
import numpy as np
import separator as s
from mounted import rat,sq,n2,dot,v,sc,un,cross
Q=10**7;R=rat(49,100);B=2*R
def point(z):
    lo=np.array([math.floor(float(x.lower())*Q)-2 for x in z],dtype=np.int64)
    hi=np.array([math.ceil(float(x.upper())*Q)+2 for x in z],dtype=np.int64)
    m=(lo+hi)//2;e=1+math.isqrt(sum(int(x)**2 for x in np.maximum(m-lo,hi-m)))
    return [*m.tolist(),e]
def main():
    out=Path('support');out.mkdir(exist_ok=True)
    zero=rat(0);one=rat(1);down=(zero,zero,-one);up=sc(down,-1)
    balls=[];frame=[]
    for j in [-3,0,3]:
        phi=s.phi0+rat(j,1000);er=(phi.cos(),phi.sin(),zero);ea=(-phi.sin(),phi.cos(),zero)
        a=v(v(s.C,er,s.r),up,s.he);ns=sc(v(a,s.C,-1),1/s.B)
        ang=dot(ns,down).acos()
        if j:frame.append([*(point(a)),*point(er),*point(ea)])
        for i in range(4097):
            ang1=ang*rat(i,4096);nn=v(sc(down,ang1.cos()),er,ang1.sin())
            balls.append(point(v(a,nn,B)))
        for i in range(257):
            u=rat(i,256)
            for k in ('first','plane'):
                P,N=s.material(k,u,rat(j,1000));balls.append(point(v(P,N,R)))
    normal=un(cross(s.D,s.W));V=cross(normal,s.D)
    for i in range(8193):
        a=s.ang*rat(i,8192);n=v(sc(s.D,a.cos()),V,a.sin())
        balls.append(point(v(s.C,n,s.a+R)))
    assert max(e[-1] for e in balls)<=10 and max(max(f[3::4]) for f in frame)<=10
    np.savetxt(out/'sites.txt',np.array(balls,dtype=np.int64),fmt='%d')
    np.savetxt(out/'frames.txt',np.array(frame,dtype=np.int64),fmt='%d')
    print('genuine static point balls',len(balls),'max integer radius',max(e[-1] for e in balls),'true point frames',frame)
if __name__=='__main__':main()
