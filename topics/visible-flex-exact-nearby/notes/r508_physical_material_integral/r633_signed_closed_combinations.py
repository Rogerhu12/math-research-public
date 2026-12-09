"""Contract full physical Fourier-time projections with the four actual low responses."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import MASS,WEIGHTS,only
from r633_closed_principal_operator_prices import (D,UP,TINY,BAND,coefficients,choices,components,
    dot_round,high_bounds,low_bounds,taper,weak_forms,weak_pair)
from r633_closed_scalar_response_posterior import AFILES,CAP,GG,HFILES,LFILES,loc,weights
from r633_full_closed_field_projections import DEG,HEAD
from r633_new_meridian_native_actions import inputs
from r633_weak_gauss_on_closed_responses import PREVIOUS,PROFILE,RIESZ,read_json,regular_value

PAID='d814411eb9fec39761c041ab0b36cf96ae0bc3d093362c3093104b5f337a5ff0'


def low_polynomial(z,h):
    # z contains original (left,right,5 bubbles) ordinary-cos coefficients.
    v=np.zeros((7,HEAD),dtype=D);p=np.zeros_like(v)
    q=z*np.sqrt(MASS[None,:])
    v[0,:355]=(q[0]+q[1])/2
    v[1,:355]=(q[1]-q[0])/2
    p[0,:355]=(q[1]-q[0])/h
    for k in range(2,7):
        u=q[k]/(2*k-1)
        v[k,:355]+=u;v[k-2,:355]-=u;p[k-1,:355]+=2*q[k]/h
    return np.stack((p,v))


def l2(a,h):
    wt=h/DEG[:,None];p,v=a
    return np.sqrt(np.array([np.sum(wt*p*p),np.sum(wt*(v*(3*np.arange(HEAD)))**2),np.sum(wt*v*v)]))


def whole_envelopes(root,nodes):
    f=[];rec=[]
    for d in ('sn','ns'):
        m=json.loads(only(root/'proj',d+'-full-signed-projections.json').read_text())
        with loc(root/'proj',d+'-full-signed-projections.npz',m['sha']) as z:
            if not np.array_equal(z['nodes'],nodes) or np.min(z['panels'])<=0:raise ValueError('coverage')
            f.append(tuple(z[n] for n in ('projection','projectionRadius','complement','fullNorm')))
        rec.append(m)
    return f,rec


def joint_energy(f,v,lo,hi,ar,nodes):
    # Original low responses are exact binary candidate fields. Use extended
    # arithmetic for their Legendre coefficients; the cancellation witness in
    # a difference of shared endpoints is separately protected with the native
    # scale divided by the true element length. Projection and complement are
    # orthogonal for each true field, even when their stored representatives are rounded.
    av=abs(v)
    out=np.zeros((hi-lo,3,3),dtype=D)
    jmode=3*np.arange(HEAD)
    ht=ar['values.npy'];bb=ar['interiors.npy']
    for q,e in enumerate(range(lo,hi)):
        h=D(nodes[e+1])-D(nodes[e])
        cen=sum(t*np.asarray(a[0][e],dtype=D) for t,a in zip(v,f))
        width=sum(t*np.asarray(a[1][e],dtype=D) for t,a in zip(av,f))
        residual=sum(t*np.asarray(a[2][e],dtype=D) for t,a in zip(av,f))
        full=sum(t*np.asarray(a[3][e],dtype=D) for t,a in zip(av,f))
        fields=np.concatenate((ht[q:q+2],bb[q])).astype(D)
        for k in range(3):
            if k<2:
                raw=fields[:,:,2*k:2*k+2]@v
                lp=low_polynomial(raw,h)
                safe=np.sum(np.sum(abs(fields[:,:,2*k:2*k+2])*av[None,None,:],axis=2),axis=0)*np.sqrt(MASS)
                rounding=D('1e-14')*np.sqrt(h)*np.array([np.linalg.norm(safe)*5/h,
                    8*np.linalg.norm(3*np.arange(355)*safe),8*np.linalg.norm(safe)])
            else:
                lp=0;rounding=0
            p=l2(cen-lp,h)
            tail=(width+D('2e-12')*full+rounding)*UP+TINY
            out[q,:,k]=(np.sqrt((p+tail)**2+residual**2)*UP+TINY)
    return out


def run(root,out,compact=None,grid_report=None):
    old=read_json(root/'prev','physical-closed-scalar-posterior.json',PREVIOUS)
    worn=read_json(root/'paid','all-principal-closed-responses.json',PAID)
    rb=read_json(root/'riesz','complete-weighted-material-riesz.json',RIESZ)
    with loc(root/'weights','installed-weights.npz',WEIGHTS) as f:nodes=f['nodes']
    with loc(root/'collar','joined-closed-wave-physical-jets.npz',PROFILE) as f:prof=f['physical'][:,0].astype(D)
    f,identity=whole_envelopes(root,nodes)
    h,reg,wm,W=regular_value(root,nodes)
    c,comp=coefficients(root,nodes,W,include_peak=True)
    if grid_report is not None:
        from r633_material_grid_on_closed_fields import grid_coefficients
        comp=grid_coefficients(root,nodes,comp,grid_report)
        all_stresses={}
    _,_,sh,ds=choices(nodes,c);et,ce,de=taper(nodes)
    # Use true uniform coefficient bounds on cells since joint_energy contains
    # time L2, while the alternative weak split uses cutoffs shared across cells.
    chosen=(c[:,2]<np.minimum(c[:,3],c[:,4]))&(h>D('1e-6'))&(c[:,10]>.5)
    ends=np.r_[0,np.logical_and(chosen[:-1],chosen[1:]).astype(D),0]
    if compact is not None:
        # Remove WHOLE connected components of the old open nodal selector
        # whose support intersects the physical pulse; removing isolated
        # nodes instead could introduce a new weak derivative at a seam.
        edge=compact['edges']
        hit=(nodes[:-1]<edge[-1]) & (nodes[1:]>edge[0])
        forbidden=np.r_[hit,False] | np.r_[False,hit]
        old_ends=ends.copy()
        jump=np.diff(np.r_[0,ends,0])
        starts=np.flatnonzero(jump==1);stops=np.flatnonzero(jump==-1)
        if len(starts)!=len(stops):raise ValueError('invalid selector components')
        for start,stop in zip(starts,stops):
            if np.any(forbidden[start:stop]):ends[start:stop]=0
        sh=np.maximum(ends[:-1],ends[1:])
        ds=np.abs(np.diff(ends))/h
        if np.any(ends>old_ends) or np.any(np.abs(np.diff(ends))>np.abs(np.diff(old_ends))) or np.any(sh[hit]):
            raise ValueError('weak derivative changed outside its paid bound')
    sl=np.minimum(ends[:-1],ends[1:])
    gp=((1-sl)*c[:,13]+sh*c[:,2])*UP+TINY
    R=np.sum(reg,axis=1)
    if compact is not None:
        from r633_compact_signed_stresses import reduced_coefficients
        gp,R=reduced_coefficients(root,nodes,h,reg,wm,W,c,gp,sh,compact["edges"],compact.get("bareForce"))
    hf=[];rm=[]
    for di,pin in zip(('sn','ns'),HFILES):
        with loc(root/'high',di+'-closed-material-flux.npz',pin) as d:
            hf.append(np.sqrt(d['fieldSlotErrorSquared'].astype(D)/709)*UP+TINY)
            rm.append(np.sqrt(np.sum(d['fieldRows'].astype(D)**2/MASS,axis=2))*UP+TINY)
    hf=np.stack(hf,axis=-1);rm=np.stack(rm,axis=-1)
    cc=np.asarray(old['parameterCoordinates'],dtype=D)
    result={}
    recovered={}
    paid_energy={}
    for si,(side,l,r) in enumerate((('south',0,2032),('north',2032,4119))):
        md,bodies=inputs(root/side,side)
        if (md['first'],md['end'])!=(l,r) or not np.array_equal(bodies['nodes.npy'],nodes[l:r+1]):
            raise ValueError('different four-field domain')
        recovered[side]=bodies
    for key,j,v,w in weights(root,nodes):
        av=abs(v);size=v@v;pc=cc[:,:2]@v;bc=cc[:,2:]@v
        prior=worn['rows'][key];br=prior['originalBorders']
        cr=-(np.array(br['pi']['center'])@pc+bc@np.array(br['gamma']['center']))
        arad=np.array(br['pi']['radius'])@abs(pc)+abs(bc)@np.array(br['gamma']['radius'])
        H=high_bounds(prof@av,c,wm)
        HM=weak_forms(H,c,W,sh,ds,1,0)
        ordinary=np.zeros(2,dtype=D);zsq=np.zeros(2,dtype=D)
        # The exact dual of the compact load was computed with two FREE
        # endpoint values on all original cells [3141,3161), not just on
        # the smaller nonzero support. A full P6 test restricts there.
        localize=compact is not None and compact.get('bareForce') is not None
        sector_ordinary=np.zeros(2,dtype=D)
        charge=np.zeros(2,dtype=D);halves=[]
        extra=None if compact is None else compact["rows"][key]
        if extra is not None:
            charge+=np.array([z["fullMagnitude"] for z in extra["mixed"]],dtype=D)
        for si,(side,l,r) in enumerate((('south',0,2032),('north',2032,4119))):
            s=slice(l,r)
            if (si,j) not in paid_energy:
                paid_energy[si,j]=joint_energy(f,v,l,r,recovered[side],nodes)
            en=paid_energy[si,j]
            with loc(root/'low',f'closed-response-{l}-{r}.npz',LFILES[si]) as d:
                e=np.sqrt(d['componentEnergy2'].astype(D));num=np.sqrt(d['nativeArithmetic2'].astype(D))
                ca=d['physicalOuterHalfNorm'][si];sa=d['selfArithmetic'].astype(D)
            with loc(root/'active',side+'-two-active-native-rows.npz',AFILES[si]) as d:
                act=np.sqrt(d['activeArithmeticSquared'].astype(D))+np.sqrt(d['activeMaterialSquared'].astype(D))
            part=old['parts'][si];cr+=v@np.asarray(part['rawK'],dtype=D)@v
            he=hf[s]@av;m=rm[s]@av;lowe=[e[:,:,4+j],e[:,:,6+j]]
            lowmat=[weak_forms(low_bounds(q,h[s],c[s]),c[s],W[s],sh[s],ds[s],et[s],de[s]) for q in lowe]
            high=components(en[:,:,2],c[s],comp[s],gp[s],R[s])
            dif=[];info=[]
            for k,q in enumerate(lowe):
                d=components(en[:,:,k],c[s],comp[s],gp[s],R[s])
                d[:,2]+=ce[s]*c[s,5]*q[:,2]
                d=d*UP+TINY
                dif.append(d)
                a=np.zeros_like(d)
                if not k:a[:,[0,2]]=act@abs(pc)
                bulk=d+a;rr=he+num[:,:,4+2*k+j]
                slots=np.sqrt(np.sum((bulk+rr)**2/w[s],axis=0))*UP+TINY
                priorhalf=part['prices'][key][k]
                ordinary[k]+=(np.linalg.norm(slots)+D(priorhalf['physicalCut']))**2
                sector={}
                if localize:
                    cell=np.arange(l,r)
                    inside=(3141<=cell)&(cell<3161)
                    if side=='north' and (sum(inside)!=20 or nodes[3141]>compact["edges"][0] or nodes[3161]<compact["edges"][-1]):
                        raise ValueError('free-end Riesz block does not contain the true compact load')
                    squared=(bulk+rr)**2/w[s]
                    if grid_report is not None:
                        tag=f'{key}_{side}_{k}'
                        all_stresses[tag+'_sums']=squared.astype(float)
                        all_stresses[tag+'_energy']=en[:,:,k].astype(float)
                    near=np.sqrt(np.sum(squared[inside],axis=0))*UP+TINY
                    far=np.sqrt(np.sum(squared[~inside],axis=0))*UP+TINY
                    pulse=D(extra['ordinary'][k]) if side=='north' else D(0)
                    mixed=np.hypot(np.linalg.norm(far),np.linalg.norm(near)+pulse)*UP+TINY
                    sector_ordinary[k]+=(mixed+D(priorhalf['physicalCut']))**2
                    important=np.argsort(-squared.sum(axis=1))[:8]
                    sector=dict(first=3141,end=3161,nearSlots=near.astype(float).tolist(),
                        farSlots=far.astype(float).tolist(),compactOrdinary=float(pulse),
                        largestOrdinaryCells=[[int(cell[i]),squared[i].astype(float).tolist(),
                            float(c[cell[i],0]),float(c[cell[i],1]),float(gp[cell[i]]),float(R[cell[i]]),
                            en[i,:,k].astype(float).tolist(),float(compact['bareForce'][cell[i]])] for i in important])
                zn=bulk[:,0]+D('.061151')*h[s]*(BAND*bulk[:,1]+bulk[:,2])
                zsq[k]+=(D(priorhalf['referenceDerivative'])+np.linalg.norm(zn)*UP+TINY)**2
                info.append(dict(compactSector=sector,coefficientDerivative=float(np.linalg.norm(zn)*UP+TINY),turnEnergy=en[(1216,3159)[si]-l,:,k].astype(float).tolist(),slots=slots.astype(float).tolist(),jointPhysical=np.sqrt(np.sum(d**2/w[s],axis=0)).astype(float).tolist(),
                                 energy=np.sqrt(np.sum(en[:,:,k]**2,axis=0)).astype(float).tolist()))
            # The three physical coefficient changes in K have two equivalent
            # forms, -dB(H-X,Y)-dB(H,X) or -dB(H-Y,X)-dB(H,Y).
            # The complete whole-weak multiplier tests retain both low fields.
            # Keep each ordering globally intact when selecting the tighter sum.
            sums=np.zeros(2,dtype=D)
            for k in range(2):
                q=lowe[1-k];t=lowe[k]
                sums[k]=np.sum(dif[k]*q)+np.sum(high*t)
                sums[k]+=weak_pair(HM[s]+lowmat[k],q)+weak_pair(HM[s],t)
            ff=[dot_round(m,e[:,:,p:p+2]@av,h[s])+np.sum(he*q) for p,q in zip((0,2),lowe)]
            lowarith=min(np.sum(num[:,:,4+j]*lowe[1]),np.sum(num[:,:,6+j]*lowe[0]))
            charge+=sums+sum(ff)+lowarith+av@sa[2:,:2]@av+CAP[si]*ca[4+j]*ca[6+j]
            halves.append(dict(side=side,prices=info,coefficientMixed=sums.astype(float).tolist()))
        q=av@((GG[:,:,1]-GG[:,:,0])/2)@av+(arad+np.min(charge))*UP+D('5e-12')*(abs(cr)+1)
        cr+=v@np.mean(GG,axis=2)@v
        z=[max(prior['normalizedTrial'][0],float((cr-q)/size-D('1e-13'))),
           min(prior['normalizedTrial'][1],float((cr+q)/size+D('1e-13')))]
        if z[0]>z[1]:raise ValueError('incompatible trial')
        prices=[]
        for k in range(2):
            r=min(D(prior['charges'][k]['ordinary']),(np.sqrt(ordinary[k])+D(prior['weakTotal'][k])+
                  D(rb['rows'][key]['rieszCenterUpper'][k])+D(rb['rows'][key]['inputMomentArithmetic'][k])+(0 if extra is None else D(extra['ordinary'][k])))*UP+TINY)
            if localize:
                r=min(r,(np.sqrt(sector_ordinary[k])+D(prior['weakTotal'][k])+
                    D(rb['rows'][key]['rieszCenterUpper'][k])+D(rb['rows'][key]['inputMomentArithmetic'][k]))*UP+TINY)
            zz=min(D(prior['charges'][k]['derivative']),(np.sqrt(zsq[k])+D(prior['weakDerivative'][k])+(0 if extra is None else D(extra['radialDerivative'][k])))*UP+TINY)
            prices.append(dict(ordinary=float(r),derivative=float(zz),charge=float((r*r+18*(1+1/D('.065'))/D('.0998')*zz*zz)*UP/size)))
        result[key]=dict(normalizedTrial=z,charges=prices,halves=halves,originalBorders=br)
    rules=[json.loads(t) for folder in (root/'proj',root.parent/'bk-rules') for n in folder.rglob('*.jsonl') for t in n.read_text().splitlines()]
    if compact is not None:rules.extend(compact.get('rules',[]))
    if len(rules)<3:raise ValueError('missing pull log')
    out.mkdir(exist_ok=True,parents=True)
    p=out/('signed-physical-combination-prices.json' if compact is None else 'compact-repriced-closed-meridian.json')
    body=dict(rows=result,fields=identity,rules=rules)
    if compact is not None and compact.get("bareForce") is not None:
        body['bareForce']=compact['bareReceipt']
        p=out/'bare-reference-force-and-signed-stress-sectors.json'
    if grid_report is not None:
        payload=out/'complete-material-stress-sums.npz'
        np.savez_compressed(payload,nodes=nodes,**all_stresses)
        body['physicalGrid']=dict(source=hashlib.sha256(grid_report.read_bytes()).hexdigest(),
            cellSums=hashlib.sha256(payload.read_bytes()).hexdigest())
    p.write_text(json.dumps(body,allow_nan=False,sort_keys=True)+'\n')
    print('SIGNED_COMBINED_RESPONSES',json.dumps(result,sort_keys=True),'PULLS',json.dumps(rules),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.root,a.out)
