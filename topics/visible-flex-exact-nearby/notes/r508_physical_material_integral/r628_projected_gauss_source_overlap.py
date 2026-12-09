"""The original scalar Gauss datum in the localized, projected Darboux flux."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

UP = 1.000001
TINY = 1e-135
F_TAPE = '2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
CLOCK = '279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a'
GEO = 'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
JETS = 'c7d5f920634b960a87a1b493d43cfcdc14973b96177b978c08b33ab911365504'
H_JETS = '1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c'
MESH = '83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
OLD_ETA, OLD_XI = 8.450e-13, 1.715475e-7
OLD_H1 = 2.538909e-9
ACTUAL_H1 = 7.158933e-10
TESTS = [1,3]

def file(root,name,sha):
    paths=list(root.rglob(name))
    if not paths: raise ValueError(('missing scientific input',name))
    for p in paths:
        if hashlib.sha256(p.read_bytes()).hexdigest()!=sha: raise ValueError(('different input',name))
    return paths[0]

def record(root,out):
    from io import BytesIO
    geo=json.loads(gzip.decompress(file(root,'full-material-coefficient-budgets.json.gz',GEO).read_bytes()))
    rows=geo['rows']; nodes=np.asarray(geo['nodes'],float); buf=BytesIO(); np.save(buf,nodes)
    if len(rows)!=4119 or hashlib.sha256(buf.getvalue()).hexdigest()!=MESH: raise ValueError('different mesh')
    with np.load(file(root,'all-material-real-jets.npz',H_JETS),allow_pickle=False) as z:
        if not np.array_equal(z['nodes'],nodes) or z['physical'].shape!=(4119,8): raise ValueError('different field')
        h=z['physical'].copy()
    q=np.load(file(root,'material-jets.npy',JETS),allow_pickle=False,mmap_mode='r')
    if q.shape!=(4119,3,2,6,8): raise ValueError('different R602 directions')
    # All eight R602 directions entered this original file. We use full material frequencies.
    qt=q[:,0,0,1,:][:,TESTS]; qa=q[:,0,0,2,:][:,TESTS]
    clock=[json.loads(x) for x in file(root,'all-clock.ndjson',CLOCK).read_text().splitlines()]
    cl=np.array([v['l'] for v in clock]);cr=np.array([v['r'] for v in clock])
    if not np.array_equal(cl[1:],cr[:-1]) or np.any(cl>=cr): raise ValueError('metric clock')
    kh=[]
    for v in clock:
        coeff=np.asarray(v['k'],float)
        if coeff.ndim!=2 or coeff.shape[1]!=2 or not 1<=len(coeff)<=16 or np.any(coeff[:,0]>coeff[:,1]): raise ValueError('metric coefficient order')
        # The independent coordinate ranges over [-1,1] on this entire original clock cell.
        err=(np.sum(np.max(abs(coeff[1:]),axis=1))+v['remainder'][1])*UP+TINY
        kh.append(np.nextafter(coeff[0,1]+err,np.inf))
    kh=np.array(kh)
    with np.load(file(root,'negative-gauss-time-budgets.npz',F_TAPE),allow_pickle=False) as z:
        l=z['left'];r=z['right'];delta=z['upper'][0]
        if not np.array_equal(z['width_X'],[0.,.0027,.0054]) or len(l)!=12877 or not np.array_equal(l[1:],r[:-1]):
            raise ValueError('incomplete negative Gauss partition')
        if np.any(delta<0) or np.any(z['terms'][0]<0): raise ValueError('signed input passed as magnitude')
        f=(1.885e-9+delta)*UP+TINY
    # The two true roots lie outside this open interval after their complete physical motion.
    lo,hi=4.671418215,6.230920330
    mesh=np.unique(np.r_[lo,hi,l[(l>lo)&(l<hi)],nodes[(nodes>lo)&(nodes<hi)],cl[(cl>lo)&(cl<hi)]])
    lens=np.zeros(4119);l2=np.zeros((4119,2));l1=np.zeros((4119,2));f1=np.zeros(4119)
    mink=np.full(4119,np.inf);count=np.zeros(4119,int);failed=np.zeros(4119,bool)
    general_sq=np.zeros((4119,2));pot_energy=np.zeros((4119,2));pot_direct=np.zeros((4119,2))
    for left,right in zip(mesh,mesh[1:]):
        i=np.searchsorted(nodes,left,'right')-1;j=np.searchsorted(l,left,'right')-1;k=np.searchsorted(cl,left,'right')-1
        if not (0<=i<4119 and l[j]<=left<right<=r[j] and cl[k]<=left<right<=cr[k] and right<=nodes[i+1]):
            raise ValueError(('physical time overlap',left,right))
        b,g=rows[i]['B'], rows[i]['G']
        # w_A^2 K_A = k_b - gamma_A'' on the original conformal clock.
        drift=(2502*b['w']**2*OLD_ETA*g['active']+OLD_XI*g['shell'])*UP+TINY
        # det A = J_A^2 (K_A W_A+(1-chi)F_A); valid also on both smooth transitions.
        leak=g['w']**2*f[j]*UP/g['W']
        guard=1e-13*(1+abs(kh[k])+drift+leak)
        kg=(-kh[k]-drift-leak-guard)/UP
        core=(-kh[k]-drift-guard)/UP
        if kg<=1e-12 or not 4.54<=left<right<=6.86:
            failed[i]=True
            continue
        amin=g['amin']/UP; amax=g['Amax']*UP; off=g['E']*UP
        diag=(g['D0']+g['J']*f[j]/.242)*UP
        vg=np.hypot(amax*qt[i]+off*qa[i],off*qt[i]+diag*qa[i])*UP+TINY
        # Real R600 upper bounds on the selected held h, both physical gradients and metric drift
        # give J_t/J_A times w_A^2/w_t^2 < 1.02 on the entire integrated path.
        # The two original smoothed ramps make chi exactly one on [4.54,6.86].
        d_factor=1.02*np.sqrt(7.278)/core*UP
        force=g['w']**2*g['J']*f[j]*UP
        multiplier=d_factor*np.sqrt(amax/amin)*vg*UP+TINY
        price=force*multiplier*UP+TINY
        vp=g['w']**2*g['J']*(2*g['K']+3*f[j]/g['W'])*UP
        # h contains the selected held direction. A separate global bound .0011 covers either convention.
        pulse=g['shell']*1.349704e-8*g['iw']*UP
        p_cap=min(.0011,h[i,1]+pulse*(7/2048)*2.32)
        a_cap=min(.0011,h[i,2]+pulse*(7/2048)**2*.789)
        grad_cap=np.hypot(p_cap,a_cap)*g['w']*UP
        width=(right-left)*UP+TINY
        l2[i]+=width*price**2; l1[i]+=width*price*grad_cap; f1[i]+=width*f[j]
        general_sq[i]+=width*(price*core/kg)**2
        pot_energy[i]=np.maximum(pot_energy[i],.5*vp*multiplier*UP)
        hcap=min(.0011,h[i,0]+g['shell']*1.349704e-8*(7/2048)**2*2.32)
        pot_direct[i]+=width*vp*multiplier*hcap*grad_cap*UP
        lens[i]+=right-left; count[i]+=1; mink[i]=min(mink[i],kg)
    lens_check=np.diff(nodes)
    full=(lens>0)&(abs(lens-lens_check)<=3e-14*lens_check)
    # Check coverage geometrically as well: no root-clipped cell is called a full cell.
    full&=(nodes[:-1]>=lo)&(nodes[1:]<=hi)
    # If any subinterval failed the curvature guard, do not claim a whole parent even if very small.
    full&=~failed
    if np.any(~np.isfinite(l2)) or np.any(~np.isfinite(l1)) or np.sum(f1)*UP>3.122e-8:
        raise ArithmeticError('invalid original Gauss-source integral')
    if not full[3035] or not full[3080]: raise ArithmeticError('one of the two measured elements lacks curvature separation')
    out.mkdir(parents=True,exist_ok=True);path=out/'projected-gauss-source-time-overlaps.npz'
    np.savez_compressed(path,nodes=nodes,covered=full,parts=count,width=lens,lowerEffectiveConformalCurvature=mink,
                        forceIntegral=f1*UP,squaredL2Coefficient=l2*UP+TINY,absolutePointwise=l1*UP+TINY,
                        withoutPlateauSquared=general_sq*UP+TINY,potentialEnergyMultiplier=pot_energy*UP+TINY,
                        potentialPointwise=pot_direct*UP+TINY)
    info={}
    for n,ids in [('q3-cost-cell',[3035]),('q1-cost-cell',[3080]),('both',[3035,3080]),
                  ('nine-neighbor-patches',list(range(3031,3040))+list(range(3076,3085))),
                  ('all-covered',np.flatnonzero(full))]:
        ix=np.asarray(ids,int)
        if not np.all(full[ix]): raise ValueError(('window is not full',n))
        factor=np.sqrt(np.sum(l2[ix],axis=0))*UP+TINY
        direct=np.sum(l1[ix],axis=0)*UP+TINY
        info[n]=dict(cells=len(ix),F_L1=float(np.sum(f1[ix])*UP),factor=factor.tolist(),pointwise=direct.tolist(),
                     atCertifiedR628H1=np.minimum(factor*ACTUAL_H1*UP,direct).tolist(),
                     oldH1Comparison=np.minimum(factor*OLD_H1*UP,direct).tolist(),
                     withoutPlateauFactor=(np.sqrt(np.sum(general_sq[ix],axis=0))*UP+TINY).tolist(),
                     potentialEnergyCoefficient=(np.max(pot_energy[ix],axis=0)*UP+TINY).tolist(),
                     potentialAtCertifiedH1=(np.minimum(ACTUAL_H1**2*np.max(pot_energy[ix],axis=0),
                                                        np.sum(pot_direct[ix],axis=0))*UP+TINY).tolist())
    summary=dict(tests=TESTS,parts=int(count.sum()),completeParents=int(full.sum()),domain=[lo,hi],
                 input=[F_TAPE,CLOCK,GEO,JETS,H_JETS,MESH],npz=hashlib.sha256(path.read_bytes()).hexdigest(),
                 fieldH1=ACTUAL_H1,oldH1Comparison=OLD_H1,results=info)
    (out/'projected-gauss-source-time-overlaps.json').write_text(json.dumps(summary,sort_keys=True)+'\n')
    print('R628_PROJECTED_GAUSS_SOURCE_PRICE',json.dumps(summary,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();record(a.root,a.out)
