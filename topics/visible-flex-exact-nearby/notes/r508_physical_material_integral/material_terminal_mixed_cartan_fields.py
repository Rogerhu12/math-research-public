"""Mixed physical Cartan remainder on the actual signed low and C2 meridians."""
import argparse
import json
from pathlib import Path
from typing import NamedTuple

import numpy as np
from material_terminal_explicit_trial import geometry
from material_terminal_joint_source import common_weights
from r607_explicit_two_wave_sources import digest, verified

UP = 1.0000001
X = 1.699863e-7


class Jet(NamedTuple):
    value: object
    ti: object
    tl: object
    si: object
    sl: object
    mixed: object
    half_s: object


def add(*terms):
    return Jet(*(sum(col) for col in zip(*terms)))


def mul(x, y):
    best = np.minimum
    return Jet(x.value*y.value,
               x.value*y.ti+y.value*x.ti, x.value*y.tl+y.value*x.tl,
               x.value*y.si+y.value*x.si, x.value*y.sl+y.value*x.sl,
               x.value*y.mixed+y.value*x.mixed+best(x.ti*y.sl,x.tl*y.si)+best(y.ti*x.sl,y.tl*x.si),
               x.value*y.half_s+y.value*x.half_s+best(x.si*y.sl,x.sl*y.si))


def prod(*terms):
    first, *tail = terms
    for q in tail:
        first = mul(first,q)
    return first


def compose(x,value,lip,curvature):
    return Jet(value,lip*x.ti,lip*x.tl,lip*x.si,lip*x.sl,
               lip*x.mixed+2*curvature*np.minimum(x.ti*x.sl,x.tl*x.si),
               lip*x.half_s+curvature*x.si*x.sl)


def low_rows(root,nodes,iw):
    p=verified(root,'explicit-control-jet-rows.npz','a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd')
    with np.load(p) as f:
        grid=f['grid']; a=f['upper'][:,0,:,1]
        if not np.array_equal(f['orders'],[[0,0],[1,0],[0,1],[0,2],[1,1],[0,3],[1,2],[2,0]]) or grid[0]!=nodes[0] or grid[-1]!=nodes[-1]:
            raise ValueError("wrong physical low rows")
    inf=np.empty((5,len(iw)));l2=np.empty_like(inf)
    for i,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
        begin=np.searchsorted(grid,l,'right')-1;end=np.searchsorted(grid,r,'left')
        b=a[begin:end];h=np.maximum(0,np.minimum(grid[begin+1:end+1],r)-np.maximum(grid[begin:end],l))
        q=np.stack([b[:,0],iw[i]*b[:,1],iw[i]*b[:,2],iw[i]**2*(b[:,4]+1.003*b[:,2]),iw[i]**2*(b[:,3]+1.003*b[:,1])])
        inf[:,i]=q.max(axis=1);l2[:,i]=np.sqrt(q**2@h)*(1+1e-10)
    overlap=np.maximum(0,np.minimum(nodes[1:],6.23099)-np.maximum(nodes[:-1],6.2157))
    d=(7/2048)**2;dp=7/2048
    hold=X*np.stack([2.32*d+0*iw,2.32*dp*iw,.789*d*iw,
                     .789*(dp+1.003*d)*iw**2,(3.14*d+1.003*2.32*dp)*iw**2])
    inf+=hold*(overlap>0);l2+=hold*np.sqrt(overlap)*(1+1e-9)
    return inf,l2,overlap>0


def high_rows(root,iw,h):
    rec,=root.rglob('short-collars.json')
    spec=json.loads(rec.read_text())['files']
    def arr(name):
        name += '.npy'
        path=rec.parent/name
        if digest(path)!=spec[name]:raise ValueError(name)
        return np.load(path,mmap_mode='r',allow_pickle=False)
    if spec['physical-jets.npy']!='9e0e3e01fe52e5ea8d6403040815a6c68ce60bbd724a368ef6a397f56283c40d':
        raise ValueError('not the narrow C2 response')
    phys=arr('physical-jets')[:,0,0].max(axis=-1).T
    raw=arr('material-jets')[:,0,0].max(axis=-1).T
    inf=np.minimum(phys[[0,1,2,4,5]],np.stack([raw[0],iw*raw[1],iw*raw[2],
                    iw**2*(raw[4]+1.003*raw[2]),iw**2*(raw[5]+1.003*raw[1])]))
    tau,angle,val=arr('component-norms')[:,1,0].max(axis=-1).T
    e=arr('trial-mode-energies')
    if e.shape!=(4119,355,2,3):raise ValueError('wrong true collar energies')
    m2=(3*np.arange(355,dtype=float))**2
    ta=np.sqrt(np.einsum('imk,m->ik',e[:,:,0],m2)).max(axis=-1)*UP
    aa=np.sqrt(np.einsum('imk,m->ik',e[:,:,1],m2*m2)).max(axis=-1)*UP
    l2=np.stack([val,iw*tau,iw*angle,iw**2*(np.minimum(ta,1062*tau)+1.003*angle),
                 iw**2*(np.minimum(aa,1062*angle)+1.003*tau)])
    return inf*UP,np.minimum(inf*np.sqrt(h)*UP,l2)*UP


def price(t,T,s,S,gt,gs,ut,us,rt,iw,hi,den,outer):
    # State is any point of [0,t] or t-[0,s]. The second derivatives below
    # are evaluated there with the two independent physical directions t,s.
    for y in (t,T,s,S):
        y[3:]+=3e-9*iw*y[[2,1]]
        y *= UP
    basep=np.where(outer,.795,1.515);basea=np.where(outer,.016,.516)
    def slope(base,i):
        return Jet(base,t[i]+gt*base,T[i]+gt*base*rt,
                   s[i]+gs*base,S[i]+gs*base*rt,
                   gt*S[i]+gs*T[i]+gt*gs*base*rt,gs*S[i]+.5*gs**2*base*rt)
    def hess(base,i,first,j,offset):
        val=base+offset
        tt=t[i]+ut*first*iw;tl=T[i]+ut*first*iw*rt
        ss=s[i]+us*first*iw;sl=S[i]+us*first*iw*rt
        return Jet(base,tt+2*gt*val,tl+2*gt*val*rt,ss+2*gs*val,sl+2*gs*val*rt,
                   iw*(ut*S[j]+us*T[j])+2*(gt*sl+gs*tl)+4*gt*gs*val*rt,
                   iw*us*S[j]+2*gs*sl+2*gs**2*val*rt)
    p=slope(basep,1);a=slope(basea,2)
    C=hess(np.where(outer,3.863,7.53),4,basep,1,1)
    M=hess(np.where(outer,.074,1.145),3,basea,2,0)
    w=Jet(hi,hi*gt,hi*gt*rt,hi*gs,hi*gs*rt,hi*gt*gs*rt,.5*hi*gs**2*rt)
    u=Jet(1.003,ut,ut*rt,us,us*rt,0.,0.)
    R=Jet(10.1,2*t[0],2*T[0],2*s[0],2*S[0],0.,0.)
    gravity=add(R,mul(a,a));W=add(gravity,mul(p,p))
    b=np.sqrt(den)*(1-1e-10)
    inverse=lambda x:compose(x,1/den,1/den**2,1/den**3)
    iz=compose(W,1/b,1/(2*b*den),3/(8*b*den**2))
    z=compose(W,3.2,1/(2*b),1/(8*b**3))
    it=inverse(gravity);ir=inverse(R)
    P=add(prod(w,p,C,it,iz),prod(u,z,it))
    A=add(prod(w,p,M,it,iz),prod(w,a,z,ir,it))
    V=add(prod(w,w,z,ir,ir),prod(w,ir,add(mul(p,P),mul(a,A))))
    return tuple(np.stack([getattr(q,name) for q in (P,A,V)],axis=1)*UP+1e-135 for name in ('mixed','half_s'))


def main(root,notes,out):
    clock=verified(root,'signed-q-integrals-low.npz','b1c7861d2b64cb99dd494f644f249a59fdf0b586add2b5468befeebb0fc18d90')
    with np.load(clock) as f: nodes=f['nodes']
    h=np.diff(nodes);rt=np.sqrt(h)*UP
    if nodes.shape!=(4120,) or np.min(h)<=0:raise ValueError('wrong radial clock')
    md=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    lo,hi,den,outer,_=geometry(nodes,md);iw=1/lo
    t,T,sh=low_rows(root,nodes,iw);s,S=high_rows(root,iw,h)
    gs=UP*1.235*8.18e-18*(nodes[1:]>=4.647299)
    b=(nodes[1:]>=4.647299)&(nodes[:-1]<=6.757001)
    us=UP*24.2*8.18e-18*b
    gt=UP*(1.235*8.449e-13*(nodes[1:]>=4.647299)+X*(7/2048)**2*sh)
    ut=UP*(24.2*8.449e-13*b+X*(7/2048)*sh)
    mixed,half=price(t,T,s,S,gt,gs,ut,us,rt,iw,hi,den,outer)
    slots=(mixed+half)*UP
    weights=common_weights(root,nodes)
    b=np.sqrt(np.sum(slots**2,axis=0))*UP
    N=np.sqrt(np.sum(slots**2/weights))*UP
    # On complementary tests a_theta costs at most 1062 h/11 times
    # the derivative; the full finite H1 comparison gives an alternative.
    K=np.minimum(1.533*np.linalg.norm(slots,axis=1),
                 slots[:,0]+(1062*slots[:,1]+slots[:,2])*h/11)*UP
    Z=np.linalg.norm(K)*UP
    out.mkdir(parents=True,exist_ok=True)
    p=out/'mixed-cartan-rows.npz'
    np.savez_compressed(p,nodes=nodes,mixedLinear=mixed,halfSquare=half,
                        slotL2=slots,p6Weight=weights,zeroDerivative=K)
    print('CARTAN_MIXED_MATERIAL',json.dumps(dict(norm=float(np.linalg.norm(b)*UP),
          slotL2=b.tolist(),weighted=float(N),zeroDerivative=float(Z),rows=digest(p),
          axes=['radial flux','physical angular flux','value'],field='R607 minus zero-height cap lift')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for a in ('root','notes','out'):parser.add_argument(a,type=Path)
    a=parser.parse_args();main(a.root,a.notes,a.out)
