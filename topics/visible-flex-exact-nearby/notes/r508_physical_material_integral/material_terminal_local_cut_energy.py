"""Use the physical equation and local coercivity to bound radial collar energy."""
import json
from pathlib import Path

import numpy as np
from material_terminal_cut_adjoint_prices import (
    GAMMA,UP,YETA,YH,YKAP,first,load_tube,subset,tube)
from material_two_turn_meridian_center import inputs

FULL_SOURCE=(2.533*1.644e-17+GAMMA*np.sqrt(.0998/306))*UP


def multiplier_bounds(bank,idx):
    """Signed multiplier bounds for both finite angular factors on the physical circle."""
    c=bank.data(idx)[:,:4,:]
    # Nonconstant real Fourier coefficients represent both frequencies.
    # Bound all temporal powers except the exact middle constant term.
    mid=c[0,:,0]
    dev=np.sum(abs(c[1:,:,0]),axis=0)+2*np.sum(abs(c[:,:,1:]),axis=(0,2))
    err=bank.rows[idx][0][2:6]
    dev=(dev*(1+2e-12)+err+2e-13)*UP
    return mid,dev


def positive_cell(bank,l,r,diff):
    amin=np.inf;amax=0.;dmin=np.inf;emax=0.;vmax=0.
    for ix in subset(bank.starts,l,r):
        c,rad=multiplier_bounds(bank,ix)
        # The R608 weak gradient block is (-C J, +-M J; +-M J, -X J).
        amin=min(amin,-c[0]-rad[0]-1e-14*abs(c[0]))
        amax=max(amax,-c[0]+rad[0]+1e-14*abs(c[0]))
        dmin=min(dmin,-c[2]-rad[2]-1e-14*abs(c[2]))
        emax=max(emax,abs(c[1])+rad[1])
        vmax=max(vmax,abs(c[3])+rad[3])
    da,de,dd,_,_,dv,eta,kap=diff
    alo=amin-da*UP;dlo=dmin-dd*UP;ehi=(emax+de)*UP
    lam=min(alo,dlo)-ehi
    guard=1e-12*(1+amax+abs(dmin)+ehi)
    return np.array([lam-guard,(amax+da)*UP+guard,(vmax+dv)*UP,eta,kap])


def energy(nodes,indices,coeff,obs,cut_trace,south):
    width=np.diff(nodes)[indices];n=len(indices);time=np.r_[0.,np.cumsum(width)]
    prefix=np.full(n,YH);table=[]
    mean0,ang1=cut_trace
    half2=mean0*np.hypot(mean0,ang1)*UP
    # Full reference R570 remainder, its mean and actual field transfer.
    cap=(.00015 if south else .00012)*half2
    if not south:cap+=YETA*.000034432437*mean0
    for m in range(1,n):
        for end in range(m+1,n+1):
            A=coeff[:end];lam=np.min(A[:,0])
            if lam<=0:continue
            delta=time[end]-time[m]
            # Leave a strict margin for accumulated binary64 endpoint arithmetic.
            if delta<=1e-12:continue
            slope=1/(delta*(1-1e-10))
            chi=np.ones(end)
            chi[m:]=np.minimum(1.,(time[end]-time[m:end])*slope+1e-10)
            v=obs[:end];w=width[:end]*UP
            d=np.sqrt(w[m:]@(v[m:]*slope)**2)*UP
            hv=np.sqrt(w@((chi*v)**2))*UP
            cutoff_cost=w[m:]@(A[m:,1]*(v[m:]*slope)**2)
            value_cost=w@(A[:,2]*(chi*v)**2)
            body_ports=w@((YETA*A[:,3]+YKAP*A[:,4])*chi**2*v)
            Q=(cutoff_cost+value_cost+body_ports+cap+FULL_SOURCE*(d+hv))*UP+1e-100
            E=(FULL_SOURCE+np.sqrt(FULL_SOURCE**2+4*lam*Q))/(2*lam)*UP
            prefix[m-1]=min(prefix[m-1],E)
            table.append([m,end,lam,d,hv,cutoff_cost,value_cost,body_ports,cap,E])
    # A larger plateau controls every smaller prefix. Price disjoint groups
    # by their joint L2 coefficient norm; the one-group old price is allowed.
    prefix=np.minimum.accumulate(prefix[::-1])[::-1]
    return prefix,np.asarray(table)


def group_price(coefficient,prefix):
    best=[0.]
    for b in range(1,len(prefix)+1):
        best.append(min(best[a]+np.linalg.norm(coefficient[a:b])*prefix[b-1]*UP
                        for a in range(b)))
    return best[-1]*UP


def main(root,price_dir,name,out):
    from material_terminal_cut_adjoint_prices import physical_cut_jets_from_direct
    south=name=='south';side=int(not south)
    data=np.load(first(price_dir,'actual-error-by-cell.npz'),allow_pickle=False)
    old=json.loads(first(price_dir,'price.json').read_text())
    if old['side']!=name:raise ValueError('wrong printed boundary')
    e=data['cells'];obs=data['model']
    nodes,bank=inputs(root);hull=load_tube(root,nodes)
    if not np.array_equal(e, np.arange(12) if south else np.arange(4118,4106,-1)):
        raise ValueError('incomplete physical support')
    coeff=np.array([positive_cell(bank,*nodes[i:i+2],tube(hull,nodes,i,south)) for i in e])
    cut=json.loads(first(root,'natural-cut-radii.json').read_text())[side]
    direct=np.array(cut['meanL2'])
    pref,cases=energy(nodes,e,coeff,obs[:,5],direct[0,:2],south)
    local=group_price(obs[:,0],pref)
    old_fee=old['fieldDifference'][0];local=min(local,old_fee)
    src=min(old.get('retainedPlusComplement',old['retainedSource']))
    terms=[src,old['referenceFieldRetained'][1],old['referenceFieldComplement'][1],
           local,*old['fieldDifference'][1:],sum(old['parameterDifference']),old['cap']]
    known=(1.945e-17,2.333e-18)[side]
    hi=(known+1.00691*sum(terms)/(.000698,.0001255)[side])*UP
    jets=physical_cut_jets_from_direct(direct,south,hi,known)
    result=dict(side=name,real=jets['realPhysicalJets'],cut=jets['weightedHeight'],
                originalRadialFee=old_fee,localRadialFee=local,
                prefix=pref.tolist(),positiveCosts=terms,wholeCandidate=jets)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'local-collar-energy.npz',cells=e,coeff=coeff,cases=cases,
                        responseValue=obs[:,5],slopeCoupling=obs[:,0],prefix=pref)
    (out/'energy.json').write_text(json.dumps(result,indent=2)+'\n')
    print('LOCAL_TRUE_CUT_ENERGY',json.dumps(result),flush=True)

if __name__=='__main__':
    import sys
    root,prices,name,out=sys.argv[1:]
    main(Path(root),Path(prices),name,Path(out))
