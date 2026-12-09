"""Two physical active columns on all seven material shapes, their radial complements and four recovered fields."""
import argparse
import bisect
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import digest
from r623_native_reference_material_defects import MASS,MODE,SQRTM,WEIGHTS,gauss,ld,only,packed_phi
from r623_shared_scalar_physical_observations import rowdata
from r623_material_probe_phase import cards
from r623_two_material_responses import TURN
from r623_wave_parameter_actions import FC,HI,LO
from r623_zero_turn_observation_trials import Sources
from r633_new_meridian_native_actions import inputs

LD=np.longdouble
UP=LD('1.000001')
SMALL=LD('1e-95')


def measure(e,nodes,intervals,src,geo,x,w,anti,side):
    a,b=map(Q,nodes[e:e+2]);h=ld(b-a)
    seven=np.zeros((7,355,2),dtype=LD)
    qsum=np.zeros((355,2),dtype=LD);p5=np.zeros((6,355,2),dtype=LD)
    fee=np.zeros((2,2),dtype=LD);arith=np.zeros_like(fee);amx=np.zeros_like(fee)
    panels=[]
    for l,r,idx in intervals:
        P,V,cur,em,es,ke,mag=rowdata(src,l,r,x,geo,idx,side)
        ph,dph,T=packed_phi(a,b,l,r,x)
        span=ld(r-l);wx=span*w
        # The original normalized modes are 1 and sqrt(2)cos(3j theta).
        # Multiply by sqrt(m_j) only in a moment tested on the ordinary cos.
        flux=np.stack((P,np.zeros_like(P)),axis=-1)
        val=np.stack((V,cur),axis=-1)
        seven+=(np.einsum('qi,q,qjk->ijk',dph,wx,flux)+np.einsum('qi,q,qjk->ijk',ph,wx,val))*SQRTM[None,:,None]
        phi=flux-qsum[None,:,:]-span*np.einsum('qr,rjk->qjk',anti,val)
        qsum+=np.einsum('q,qjk->jk',wx,val)
        p5+=np.einsum('qk,q,qji,k->kji',T,wx/h,phi,2*np.arange(6)+1)
        panels.append((wx,T,phi))
        mr=np.array([[mag[0],0],[mag[1],mag[2]]],dtype=LD)
        physical=np.array([[em[0]+es[0],0],[em[1]+es[1],np.hypot(ke[0],ke[1])]],dtype=LD)
        fee+=span*(physical*UP+SMALL)**2
        arith+=span*(LD('6e-9')*mr*UP+SMALL)**2
        amx=np.maximum(amx,mr)
    sq=np.zeros((2,2),dtype=LD);magnitude=np.zeros_like(sq)
    for wx,T,y in panels:
        z=y-np.einsum('qk,kjc->qjc',T,p5)
        sq+=np.einsum('q,qja,qjb->ab',wx,z,z)
        magnitude+=np.einsum('q,qja,qjb->ab',wx,abs(z),abs(z))
    # Numerical uncertainty of the whole L2 fit can be bounded by the norm
    # of the evaluation error and its six computed projection coefficients.
    nz=(37*(np.sqrt(arith[0])+4*h*np.sqrt(arith[1]))+
        LD('2e-10')*np.sqrt(h)*(amx[0]+4*h*amx[1]))*UP+SMALL
    rad=LD('3e-10')*(magnitude+abs(sq))+np.outer(nz,np.sqrt(np.diag(sq)))+np.outer(np.sqrt(np.diag(sq)),nz)+np.outer(nz,nz)
    return seven,fee,arith,sq,rad


def pulse(root,side,nodes,E,h,bub,first,end):
    g=np.zeros(4,dtype=LD)
    # The weak N multiplier involves the whole H1, even though the explicit
    # signed pulse and the three coefficient differences are compact.
    rad=LD('1.47e-14')*np.sqrt(np.sum(E,axis=(0,1)))
    if side=='south':return g,rad
    fn=only(root/'pulse','full-d1-physical.npy')
    record=json.loads(only(root/'pulse','full-d1-physical.json').read_text())
    fn2=only(root/'pulse','refined-d1-control.npz','ceb6c3fe742ed7cbfa800e9a22244ccdabfe9505d17c5d25f24aaf6d5b024e35')
    lo,hi=record['first'],record['end']
    if (lo,hi)!=(3142,3159) or not np.array_equal(nodes[lo:hi+1],record['nodes']):
        raise ValueError('changed native pulse support')
    a,b=lo-first,hi-first
    field=np.concatenate((h[a:b,None],h[a+1:b+1,None],bub[a:b]),axis=1).astype(LD)
    e=E[a:b].astype(LD);d1=np.load(fn,allow_pickle=False).astype(LD)
    if d1.shape!=(17,7,355):raise ValueError('different physical pulse shapes')
    with np.load(fn2,allow_pickle=False) as z:
        if not np.array_equal(z['nodes'],nodes[lo:hi+1]):raise ValueError('different refined compact control')
        delta=z['delta'].astype(LD)
        g=np.einsum('esj,esjc->c',d1+delta,field)
        err=z['numeric'].astype(LD)+LD('3e-12')*(abs(d1)+abs(delta))+SMALL
        rad+=np.einsum('esj,esjc->c',err,abs(field))
        rates=np.sqrt(z['coefficient2'].astype(LD))+np.sqrt(np.sum(z['profile2'].astype(LD)/MASS[None,None,:],axis=2))
        rad+=np.einsum('es,esc->c',rates,np.sqrt(e))
    rad+=(LD('1.518e-13')+LD('1.275e-20')+LD(record['numeric']))*np.sqrt(np.sum(e,axis=(0,1)))
    rad+=np.array([1.54279e-11,1.16370e-11,2.47259e-11],dtype=LD)@np.sqrt(np.sum(e,axis=0))
    return g,rad*UP+SMALL


def phase(root,nodes,E,h,bub,first,end):
    before=cards(root/'phase','actual-field-phase.npz')
    after=cards(root/'refined','recentered-phase-squares.npz')
    g=np.zeros(4,dtype=LD);rad=np.zeros_like(g)
    for a,(b,fn) in sorted(before.items()):
        lo,hi=max(first,a),min(end,b)
        if lo>=hi:continue
        if b!=after[a][0]:raise ValueError('two different physical phase supports')
        with np.load(fn,allow_pickle=False) as z,np.load(after[a][1],allow_pickle=False) as w:
            for grid in (z['nodes'],w['nodes']):
                if not (np.array_equal(grid,nodes) or np.array_equal(grid,nodes[a:b+1])):raise ValueError('incorrect physical phase grid')
            C=z['body'][lo-a:hi-a].astype(LD);err=z['arithmetic'][lo-a:hi-a].astype(LD)
            W=np.minimum(z['coefficientL2Squared'],w['coefficientL2Squared'])[lo-a:hi-a].astype(LD)
            u,v=lo-first,hi-first
            f=np.concatenate((h[u:v,None],h[u+1:v+1,None],bub[u:v]),axis=1).astype(LD)
            g+=np.einsum('esn,esnj->j',C,f)
            rad+=np.einsum('esn,esnj->j',err+LD('5e-10')*abs(C),abs(f))
            rad+=np.sum(np.sqrt(W[:,:,None]*E[u:v]),axis=(0,1))
    return g,rad*UP+SMALL


def main(root,side,out):
    m,data=inputs(root,side);first,end=m['first'],m['end'];n=end-first
    h=data['values.npy'];bub=data['interiors.npy']
    with np.load(only(root/'mesh','installed-weights.npz',WEIGHTS)) as f:nodes=f['nodes']
    with np.load(only(root/'model','negative-gauss-time-budgets.npz',FC)) as f:geo={k:f[k] for k in ('left','right','terms')}
    models=[p.parent for p in (root/'model').rglob('banks') if p.is_dir()]
    if len(models)!=1:raise ValueError('complete original active model required')
    src=Sources(models[0],side,root/'geometry')
    if not np.array_equal(nodes[first:end+1],data['nodes.npy']):raise ValueError('changed meridian mesh')
    cuts=np.unique(np.r_[nodes[first:end+1],src.breaks,geo['left'],geo['right'],np.ravel(TURN),LO,HI])
    cuts=cuts[(nodes[first]<=cuts)&(cuts<=nodes[end])]
    qcuts=list(map(Q,cuts))
    isects=np.array([np.searchsorted(arr,cuts[:-1],side='right')-1 for arr in
                (src.bank.starts,src.bank.clock[:,0],src.border[0].starts,src.border[1].starts)])
    x,w,anti=gauss()
    rows=np.zeros((n,7,355,2));ef=np.zeros((n,2,2));ea=np.zeros_like(ef)
    zz=np.zeros((n,2,2));zr=np.zeros_like(zz)
    act=np.zeros((2,4),dtype=LD);art=np.zeros_like(act)
    for e in range(first,end):
        l,r=nodes[e:e+2];i=e-first
        il,ir=np.searchsorted(cuts,[l,r])
        region=[(qcuts[k],qcuts[k+1],isects[:,k]) for k in range(il,ir)]
        v,p,ar,z,er=measure(e,nodes,region,src,geo,x,w,anti,side)
        rows[i]=v
        ef[i]=p*UP+SMALL;ea[i]=ar*UP+SMALL;zz[i]=z;zr[i]=er*UP+SMALL
        coeff=np.concatenate((h[i:i+2],bub[i])).astype(LD)
        act+=np.einsum('sja,sjb->ab',v,coeff)
        art+=LD('2e-12')*np.einsum('sja,sjb->ab',abs(v),abs(coeff))
    at=0 if side=='south' else -1
    edge=h[at].astype(LD)
    cap=np.sqrt(np.einsum('jc,j,jc->c',edge,MASS*np.sqrt(1+MODE**2),edge))*LD('.000034432437')*int(side=='north')*UP+SMALL
    meet=h[-1 if at==0 else 0];bounds=[]
    for t in (Q(43,100),Q(.43)):
        weights=[Q(0)]+[(1-t*t)*j*t**(j-1) for j in range(1,355)]
        bounds.append([sum(ww*Q(float(h0)) for ww,h0 in zip(weights,vec)) for vec in meet.T])
    enfile=only(root/'traces','weak-actions.npz',m['files']['weak-actions.npz'])
    with np.load(enfile,allow_pickle=False) as f:E=f['energy'].astype(LD)*UP+SMALL
    if E.shape!=(n,3,4) or np.min(E)<0:raise ValueError('missing material H1 energy')
    xi,xr=pulse(root,side,nodes,E,h,bub,first,end)
    ell,er=phase(root,nodes,E,h,bub,first,end)
    controlRad=np.sum(np.sqrt(ef[:,:,0,None]*E[:,[0,2],:]),axis=(0,1))
    controlRad+=np.sum(np.sqrt(ea[:,:,0,None]*E[:,[0,2],:]),axis=(0,1))+cap
    krad=np.sum(np.sqrt(ef[:,1,1,None]*E[:,2,:])+np.sqrt(ea[:,1,1,None]*E[:,2,:]),axis=0)
    out.mkdir(parents=True,exist_ok=True);dest=out/(side+'-two-active-native-rows.npz')
    np.savez_compressed(dest,first=first,end=end,nodes=nodes,rows=rows,activeMaterialSquared=ef,
      activeArithmeticSquared=ea,activeZeroCenter=zz,activeZeroRadius=zr,center=np.asarray(act,dtype=float),
      arithmetic=np.asarray(art*UP+SMALL,dtype=float),
      metricAndCurvatureRadius=np.asarray((np.stack((controlRad,krad))+art)*UP+SMALL,dtype=float),
      compactCenter=np.asarray(xi,dtype=float),compactRadius=np.asarray(xr,dtype=float),phaseCenter=np.asarray(ell,dtype=float),
      phaseRadius=np.asarray(er,dtype=float),northPolarAction=np.asarray(cap,dtype=float),outerMean=edge[0].astype(float),
      mobius=np.array([[np.nextafter(float(min(t)),-np.inf),np.nextafter(float(max(t)),np.inf)] for t in zip(*bounds)]))
    result=dict(side=side,first=first,end=end,file=digest(dest),physicalRows=act.astype(float).tolist(),
        metricAndCurvatureRadius=((np.stack((controlRad,krad))+art)*UP+SMALL).astype(float).tolist(),
        compactCenter=xi.astype(float).tolist(),compactRadius=xr.astype(float).tolist(),phaseCenter=ell.astype(float).tolist(),
        phaseRadius=er.astype(float).tolist(),outerMean=edge[0].astype(float).tolist(),
        amplitudeAnchor=[[np.nextafter(float(min(t)),-np.inf),np.nextafter(float(max(t)),np.inf)] for t in zip(*bounds)],
        physicalCoordinates=data['parameters.npy'].tolist(),source=m['files'])
    dest.with_suffix('.json').write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\\n')
    print('TWO_NATIVE_CONTROL_ROWS',json.dumps(result,sort_keys=True,allow_nan=False),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('side',choices=('south','north'));p.add_argument('out',type=Path)
    main(**vars(p.parse_args()))
