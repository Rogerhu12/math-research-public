"""Exact perturbation bounds for the two-window inner cuff and all whole-shell jets."""
from fractions import Fraction as F
from hashlib import sha256
from finite_twojet import splines

def check():
    sp=splines(256);q=F(9,20000);p=F(17,100);b=F(1,100000)
    assert sha256(sp.c.astype('<f8').tobytes()).hexdigest()=='bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
    disk=[5*p*b,p*b,13*p*b]
    for j in (1,2):
        a=q**j*F(float(sp.c[0,3*(j-1)]));t=q**j*F(float(sp.c[0,3*(j-1)+1]))
        for n in range(3):
            disk[n]+=abs((a+t)/2)*(3*j+1)**n+abs((a-t)/2)*(3*j-1)**n
    bounds=[F(13,100000),F(32,100000),F(1,1000)]
    assert all(x<y for x,y in zip(disk,bounds))
    print('inner planar curve jet bounds',list(map(float,disk)),flush=True)
    return [bounds[0],5*bounds[0],bounds[1],37*bounds[0],5*bounds[1],bounds[2]]
if __name__=='__main__':check()
