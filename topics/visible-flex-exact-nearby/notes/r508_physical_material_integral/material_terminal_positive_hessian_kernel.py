"""Enclose the nonlocal radial trace operator on the supported R607 Hessians."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from material_terminal_explicit_radial_spikes import find

def green(mesh,mass,omega):
    # Columns are independent angular energies. All terms in the kernel are positive.
    h=np.diff(mesh);T=mesh[-1]-mesh[0];x=mesh-mesh[0]
    q=np.exp(-h[:,None]*omega)
    left=np.zeros_like(mass);right=np.zeros_like(mass)
    for i in range(1,len(h)):
        left[i]=mass[i-1]+q[i-1]*left[i-1]
    for i in range(len(h)-2,-1,-1):
        right[i]=mass[i+1]+q[i+1]*right[i+1]
    L=np.exp(-x[:-1,None]*omega);R=np.exp(-(T-x[1:,None])*omega)
    image=L*np.sum(L*mass,axis=0)+R*np.sum(R*mass,axis=0)
    image+=np.exp(-T*omega)*np.sum(mass,axis=0)
    row=(mass+left+right+image)/(2*omega*(-np.expm1(-2*omega*T)))
    # Up to 4119 factors in a positive recursion. Covers coordinate differences,
    # exponentials, sum roundoff, and the full possible range n*T < 12720.
    return row.max(axis=0)*(1+1e-7)+1e-140

def run(root,notes):
    z=np.load(find(root,'candidate-slot-comparison.npz','6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6'))
    power=np.load(find(root,'collar-powers.npy','0b99409f052ac6ab54c0344f6fec48a1f061822932fc3e9ea94489f7c1e3bef6'))
    frac=np.sum(2.**(-power.astype(float)),axis=1)*(1+1e-10)
    mesh=z['nodes'];h=np.diff(mesh);area=z['integratedCollarHss'];bulk=z['rawTime']
    n=3*np.arange(355);om=np.hypot(1.,n)
    md=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    grp=np.array(md['groups']);table=np.array(md['upper'])
    masses=np.empty((4119,355))
    for i,(l,r) in enumerate(zip(mesh[:-1],mesh[1:])):
        rows=table[(grp[:-1]<r+2e-12)&(grp[1:]>l-2e-12)]
        polar=np.array([.156,.156*3.86,.208,1/.00972,1.003])
        if len(rows):
            c=np.max(rows,axis=0)*(1+1e-9)+1e-13
            v=c[[11,12,7,8,9]]
            if l<grp[0]+2e-12 or r>grp[-1]-2e-12:v=np.maximum(v,polar)
        else:v=polar
        if l<6.230 and r>6.215:v=np.maximum(v,[.815,.894,1.594,.636,.391])
        j,D,w,iw,u=v
        smooth=iw**2*(bulk[i,1]+u*bulk[i,0])*(1+1e-8)
        A=(area[i]+smooth*h[i]*frac[i])*1.00001
        gh=0. if l>=4.54 and r<=6.86 else 1.001*j
        vh=3*(1.00001*w)**2*1.002*(D+1e-4)/(j**(-2/3)*.999)
        masses[i]=A*(gh*n*n+vh)*(1+1e-9)+1e-146
    loc=masses/(om*np.tanh(h[:,None]*om))*(1+1e-9)
    # The independently directed polar extensions have no support outside
    # these boundary elements. Use a fresh Neumann comparison on the interior.
    if min(h[0],h[-1])<=2**-16:raise ValueError('more than one cut element')
    loc[0]+=8.483361e-11;loc[-1]+=2.132936e-10
    G=green(mesh[1:-1],masses[1:-1],om)
    interior=np.minimum(G,loc[1:-1].max(axis=0))
    bound=np.maximum.reduce([interior,loc[0],loc[-1]])*(1+1e-8)
    # Alternative: combine independently enclosed separated time intervals.
    sub=[]
    for lo,hi in zip((0,4.54,6.86),(4.54,6.86,mesh[-1])):
        start=max(1,np.searchsorted(mesh,lo,'left'));end=min(len(h)-1,np.searchsorted(mesh,hi,'left'))
        if start<end:
            g=green(mesh[start:end+1],masses[start:end],om)
            sub.append(np.minimum(g,loc[start:end].max(axis=0)))
    alt=np.maximum.reduce([loc[0],loc[-1],*sub])*(1+1e-8)
    price=float(np.max(np.minimum(bound,alt))*(1+1e-9))
    joint=price+1.204325e-11
    print(json.dumps(dict(interiorGreen=float(G.max()),bestUnsplit=float(bound.max()),
        bestSplit=float(alt.max()),ordinaryField=price,ordinaryJoint=joint,
        shiftedGap=469571.e-15-joint,selectedMode=int(np.argmax(np.minimum(bound,alt))))),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
