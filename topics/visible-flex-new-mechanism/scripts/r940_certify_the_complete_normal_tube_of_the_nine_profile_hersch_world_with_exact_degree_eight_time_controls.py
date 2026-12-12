"""Certify a continuous physical radius on the changed nine-profile Hersch sphere."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_certify_the_remaining_spherical_tube_cells_with_correlated_second_order_physical_parallel_offsets as prior
import r940_enclose_the_real_first_variation_integrals_and_second_time_derivatives_of_the_quartic_spherical_steiner_offsets as moments
mass,initial,bridge,dy=prior.mass,prior.initial,prior.bridge,prior.dy

def weight_values(t):
    m=4*t*(1-t)
    return [1-t,t,m,m*(2*t-1),m*m]+[(t/Q(k,8))**k*((1-t)/Q(8-k,8))**(8-k) for k in (1,3,5,7)]

def controls(k,l,h):
    assert k==9
    quartic=[[1,0,0,0,0],[Q(3,4),Q(1,4),1,-1,0],[Q(1,2),Q(1,2),Q(4,3),0,Q(8,3)],
             [Q(1,4),Q(3,4),1,1,0],[0,1,0,0,0]]
    V=[]
    for i in range(9):
        row=[sum(Q(comb(4,j)*comb(4,i-j),comb(8,i))*quartic[j][d]
                 for j in range(max(i-4,0),min(i,4)+1)) for d in range(5)]
        row.extend(1/(comb(8,k)*Q(k,8)**k*Q(8-k,8)**(8-k)) if i==k else Q(0) for k in (1,3,5,7))
        V.append(row)
    def split(P,t):
        left,right=[P[0]],[P[-1]]
        while len(P)>1:
            P=[[(1-t)*a+t*b for a,b in zip(x,y)] for x,y in zip(P,P[1:])]
            left.append(P[0]);right.append(P[-1])
        return left,right[::-1]
    l,h=Q(l),Q(h);V=split(V,h)[0]
    if l:V=split(V,l/h)[1]
    assert V[0]==weight_values(l) and V[-1]==weight_values(h)
    assert split(V,Q(1,2))[0][-1]==weight_values((l+h)/2)
    rows=[V]
    for _ in range(2):
        scale=(len(V)-1)/(h-l);V=[[scale*(b-a) for a,b in zip(x,y)] for x,y in zip(V,V[1:])]
        rows.append(V)
    return rows

def combine(fields,weights):
    # For each component on the 16 by 16 sphere grid all original input balls
    # have radius 2e-15. Here the weights are exact rationals. Nine binary64
    # products and eight additions, input error, and coefficient conversion
    # cost <16*eps*sum|w|*max(1,max|fields|)+2e-15*sum|w|.
    l1=sum(map(abs,weights));b=float(np.max(np.abs(fields)));eps=np.finfo(float).eps
    assert b<4 and l1<16
    tolerance=(24*eps*max(1,b)+2e-15)*float(l1)
    # Trigonometric interpolation in the two variables has row-norm below
    # four in each variable. The conservative budget also covers this evaluation.
    uncertainty=32*tolerance+2e-13
    return np.einsum('i,iabc->abc',np.array([float(v) for v in weights]),fields),uncertainty

def true_time_moments(fields,t):
    X,error=combine(fields,weight_values(Q(t)))
    low,W,A=initial.price.m.limits(X,96);g=low-6*error;w=W+6*error;hp=A+6*error
    assert g>.09 and w<1.6 and hp<4.1
    lip=max(np.sqrt(3)/g**3+3*w/g**4,(2+w*w/g**2)/g**2+(2+w*w/g**2)*hp/g**3+
            2*np.sqrt(3)*hp*(w/g**4+w**3/g**6))
    # Quadrature/complex interpolation in true_moments is for the stored
    # trigonometric field. This additional real-integral bound transfers its
    # answer to the exact nine-profile field. It only uses real denominators.
    transfer=4*arb.pi()*dy(2*error*(1+lip))
    (area,mean),_,_=initial.price.true_moments(X)
    area+=arb(0,1)*transfer;mean+=arb(0,1)*transfer
    return mean,mean*mean-4*arb.pi()*area

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    get=lambda name:np.load(next(root.rglob(name)))
    state=get('new-quartic-world-and-positive-postmap-on-the-joined-hersch-sphere.npz')
    assert list(state['layer_kinds'])==[0,1,1] and list(state['physical_bernstein_indices'])==[1,3,5,7]
    ep=json.loads(next(root.rglob('directed-full-composed-endpoints-of-the-nine-profile-hersch-sphere.json')).read_text())
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    P=state['physical'];axes=state['axes'];S=mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])));F=np.moveaxis(S[:,:,:len(P)],2,0)
    assert len(F)==9 and np.max(np.abs(F))<4
    (A0,M0),_,_=initial.price.true_moments(S[:,:,-1]);ref=M0*M0-4*arb.pi()*A0
    R=arb(ep['radius']);base=dy(float(bal['offset']))+M0/(4*arb.pi())
    cover(F,R,base,ref,cfg,out,'nine-profile-physical-time-subdivision.npz')

def cover(F,R,base,ref,cfg,out,retained_member):
    """Cover a real physical field expressed in the fixed degree-eight Bernstein basis."""
    steps=cfg['pieces'];cache={};rules={};done=[];runs=[];attempted=0
    def ends(t):
        if t not in cache:cache[t]=true_time_moments(F,t)
        return cache[t]
    def save():
        np.savez_compressed(out/retained_member,history=done,remaining=runs)
    for j in range(steps):
        l,h=j/steps,(j+1)/steps
        second,_=moments.real_bounds(F,l,h,cfg['moment_grid'],controls)
        win={}
        def check(a,b,depth):
            nonlocal attempted
            if (a,b) not in win:win[a,b]=prior.correlated_offsets(ends,a,b,*second,base,R,ref)
            L,H,inverse=win[a,b]; assert inverse>0
            W=controls(9,a,b)[0];V=[combine(F,row)[0] for row in W]
            er=max(combine(F,row)[1] for row in W)
            assert er<1e-9,'nine-profile coefficient error exceeds contact padding'
            stats,cells,n=bridge.certify_region(V,L,H,cfg['spatial'],cfg['angular_cap'],rules)
            attempted+=1
            if depth<cfg['time_depth'] and len(cells):
                mid=(a+b)/2;check(a,mid,depth+1);check(mid,b,depth+1);return
            done.append([a,b,L,H,n,len(cells),depth])
            if len(cells):
                v=np.sort(cells);cut=np.r_[0,np.flatnonzero(np.diff(v)!=1)+1,len(v)]
                runs.extend([a,b,n,int(v[i]),int(k-i)] for i,k in zip(cut,cut[1:]))
        for b in range(cfg['subwindows']):
            check((j+b/cfg['subwindows'])/steps,(j+(b+1)/cfg['subwindows'])/steps,0)
        save();print('ACTUAL NINE-PROFILE TIME BLOCK',j+1,steps,len(done),sum(q[5] for q in done),flush=True)
    assert done[0][0]==0 and done[-1][1]==1 and all(x[1]==y[0] for x,y in zip(done,done[1:]))
    print('COMPLETE NINE-PROFILE TIME AND ANGLE CHECK',len(done),len(cache),sum(q[5] for q in done),str(R),flush=True)
if __name__=='__main__':main()
