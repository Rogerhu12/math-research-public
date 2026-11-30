"""Continue the accepted R940B hoops on their frozen material and test a finite spatial motion at the missed curvature pocket."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import pdist

import r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve as hoops
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
from r940b_locally_broadened_spine_reversal_in_the_same_material import Broad
from r940b_exact_screw_frames_and_full_circle_Gaussian_acceleration import (
    Moved, Screw, gauss_offer, proposal)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import (
    measured, SCIENCE, listify, pack)

PARENT_RUN = 46412880647
PARENT_ARCHIVE = 15375467305
WORST = ((4.403225806451613,3.4049700103017044),(4.397058823529411,3.4105694628072563))
ORDER = 97
RADIAL_COUNT = 94


class Surface(hoops.Surface):
    def __init__(self,q,controls,width):
        self.c=controls.copy()
        self.reader=Broad(q,ORDER,controls[hoops.FIELD],RADIAL_COUNT,width)


def pocket():
    samples=[]
    for u,v in WORST:
        for t in u+np.array([-.019,-.007,0.,.007,.019]):
            for p in v+np.array([-.08,-.031,0.,.031,.08]):
                samples.append((t,p))
    return np.unique(samples,axis=0).T


def real_principal(Y):
    if not np.all(np.isfinite(Y)):
        raise ArithmeticError('nonfinite physical surface')
    V=Y[:,1:3];cross=np.cross(V[:,0],V[:,1]);area=np.linalg.norm(cross,axis=1)
    if not np.all(area>0):
        raise ArithmeticError('degenerate surface chart')
    n=cross/area[:,None];h=V@V.swapaxes(1,2)
    W=np.linalg.inv(np.linalg.cholesky(h))
    b=np.einsum('ni,nji->nj',n,Y[:,[3,4,4,5]]).reshape(-1,2,2)
    return n,np.linalg.eigvalsh(W@b@W.swapaxes(1,2))


@measured('same_finite_field_Gram_and_both_actual_principal_curvatures')
def assess(surf,blocks):
    rows=[]
    for group in blocks:
        strain=[];norm2=[];curvature=[];labels=[]
        for k,t,p,g in group:
            Y=surf.six(k,t,p);_,kappa=real_principal(Y)
            V=Y[:,1:3]/np.sqrt(g)[:,:,None];h=V@V.swapaxes(1,2)
            eig=np.linalg.eigvalsh(h)
            strain.extend(np.max(abs(eig-1),axis=1))
            norm2.extend(np.sum(pack(h-np.eye(2))**2,axis=1))
            curvature.append(kappa);labels.extend(zip([k]*len(t),t,p,strict=True))
        K=np.concatenate(curvature);im=int(np.argmax(strain));ic=int(np.argmax(np.max(abs(K),axis=1)))
        if not np.all(np.isfinite([np.max(strain),np.max(norm2),np.max(abs(K))])):
            raise ArithmeticError('nonfinite material or physical observation')
        rows.append(dict(eta=float(strain[im]),eta_site=labels[im],rms=float(np.sqrt(np.mean(norm2))),
            max_principal=float(np.max(abs(K[ic]))),principal_pair=K[ic],curvature_site=labels[ic],
            minimum_gaussian=float(np.min(np.prod(K,axis=1))),sites=len(K)))
    return rows


def prior_comparisons(parent):
    pairs=[]
    for accept in parent['accepted']:
        name=accept['name']
        for r in parent['rounds']:
            low=next((x.get('four') for x in r['trials'] if x['name']==name and 'four' in x),None)
            high=next((x['rows'] for x in r.get('higher_order_checks',[]) if x['name']==name),None)
            if low is not None and high is not None:
                e=[a['eta'] for a in low];f=[a['eta'] for a in high]
                if all(a['eta']==b['eta'] for a,b in zip(high,accept['rows'],strict=True)):
                    pairs.append(dict(name=name,eta65=e,eta97=f,difference97minus65=[v-u for u,v in zip(e,f,strict=True)]))
                    break
    if len(pairs)!=len(parent['accepted']):raise ValueError('incomplete accepted parent replay')
    return pairs


def principal_source_points(surface,rows):
    t,p=pocket()
    xy=[surface.six('tube',t,p)];sign=[np.ones(len(t))]
    for k,u,v in dict.fromkeys(tuple(row['curvature_site']) for row in rows):
        # Other grid points are regular, including both types of polar face away from their centers.
        xy.append(surface.six(k,np.array([u]),np.array([v])))
        sign.append(np.array([-1. if k in ('upper','lower-flat') else 1.]))
    Y=np.concatenate(xy);n,c=real_principal(Y)
    return Y[:,0],n*np.concatenate(sign)[:,None],float(np.max(abs(c)))


@measured('enlarged_physical_cloud_true_both_orders_and_full_comparison_Gram_sites')
def geometry(surface,rows):
    X,n,cap,cn,kcloud=hoops.cloud(surface)
    xx,nn,klocal=principal_source_points(surface,rows)
    X=np.vstack((X,xx));n=np.vstack((n,nn))
    points=np.vstack((X,cap));D=float(np.max(pdist(points[ConvexHull(points).vertices])));tau=.1*D
    support=np.array([12.,0.,-5.])/13;P=points[int(np.argmax(points@support))]
    records=[];held=inclear=None
    for beta in np.linspace(0,2*np.pi,13):
        c,s=np.cos(beta),np.sin(beta);rot=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        loc=np.vstack((X@rot,cap));normal=np.vstack((n@rot,cn))
        tree=cKDTree(loc);rr=[]
        for sign in (-1,1):
            dist,idx=tree.query(loc+sign*tau*normal,k=2)
            same=idx[:,0]==np.arange(len(loc));col=same.astype(int)
            dst=dist[np.arange(len(loc)),col];margin=tau*tau-dst*dst
            i=int(np.argmax(margin))
            rr.append(dict(sign=sign,source=i,target=int(idx[i,col[i]]),defect=float(margin[i])))
        records.append(rr)
        if abs(beta-np.pi)<1e-8:
            held=float(P@support-max(loc@support))
            inclear=float(np.min(np.linalg.norm(P-(loc-tau*normal),axis=1))-.4*D)
    kratio=tau*max(kcloud,klocal,.82,max(z['max_principal'] for z in rows))
    penetration=max(z['defect'] for r in records for z in r)
    finite=np.all(np.isfinite([D,kratio,penetration,held,inclear]))
    return dict(sampled_D=D,tau=tau,ratio=float(kratio),cloud_curvature_ratio=tau*kcloud,
                peak_pair_source_count=len(xx),both_ordered_signed_balls=records,ball_defect=penetration,
                witness=P,held=held,partner_margin=inclear,fixed_grip=2.26,
                passed=bool(finite and kratio<1 and penetration<=3e-8 and held>.3*D and inclear>=0 and 2.26>=.2*D))


@measured('finite_position_signed_direction_and_second_difference_at_old_pocket')
def jet_check(surface):
    t=np.array([x[0] for x in WORST]);p=np.array([x[1] for x in WORST])
    Y=surface.six('tube',t,p)
    out=[]
    for a,b in ((1.,0.),(0.,1.),(.6,-.8)):
        v=a*Y[:,1]+b*Y[:,2];w=a*a*Y[:,3]+2*a*b*Y[:,4]+b*b*Y[:,5]
        for h in (8e-5,4e-5,2e-5):
            plus=surface.six('tube',t+h*a,p+h*b)[:,0]
            minus=surface.six('tube',t-h*a,p-h*b)[:,0]
            out.append(dict(direction=[a,b],h=h,first=float(np.max(abs((plus-minus)/(2*h)-v))),
                second=float(np.max(abs((plus-2*Y[:,0]+minus)/h**2-w)))))
    return out


def actual_jet_usable(records):
    # Multiple signed steps for each actual direction, with scale kept in the record.
    return all(any(v['first']<2e-4 and v['second']<.008 for v in records if v['direction']==d)
               for d in ([1.,0.],[0.,1.],[.6,-.8]))


def main(parentdir,out,resume=None):
    out.mkdir(parents=True,exist_ok=True)
    npz=next(parentdir.rglob('r940b-normalized-latitude-current.npz'))
    parent=json.loads(npz.with_name('summary.json').read_text())
    if not parent['complete'] or parent['material']!=base.MATERIAL or len(parent['accepted'])!=4:
        raise ValueError('wrong complete hoop endpoint')
    with np.load(npz,allow_pickle=False) as prior:
        q=prior['q'].copy();coeff=prior['projection_center_and_shape'].copy()
        if str(prior['material'])!=base.MATERIAL or q.shape!=(hoops.parent.COUNT,) or coeff.shape!=(42,):
            raise ValueError('wrong q or finite circumference controls')
    state=dict(material=base.MATERIAL,run_parent=PARENT_RUN,artifact_parent=PARENT_ARCHIVE,
        parent_order_pairs=prior_comparisons(parent),canonical_order=ORDER,canonical_radial_count=RADIAL_COUNT,
        trials=[],accepted=[],complete=False,continuous_metric=False,continuous_reach=False)
    active_width=base.DELTA;active_cuts=np.array([0.,base.L]);active=np.zeros((1,7))
    def save():
        state['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        state['scientific_costs']=SCIENCE
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
        np.savez_compressed(out/'r940b-canonical-hoops-and-screw.npz',q=q,projection_center_and_shape=coeff,
            width=active_width,cuts=active_cuts,control=active,order=ORDER,radial_count=RADIAL_COUNT,material=base.MATERIAL)
    try:
        groups=[hoops.parent.Rule(a,b,c).blocks for a,b,c in ((21,32,.28),(27,48,.15),(32,73,.56),(35,89,.31),(38,103,.43))]
        t,p=pocket();extra=('tube',t,p,base.target(t))
        # The pocket is a separate curvature gate; an RMS on this deliberately enriched set is reported separately.
        allgroups=groups+[[extra]]
        t,p=np.meshgrid(np.unique(np.r_[np.linspace(0.,base.L,22),[z[0] for z in WORST],4.72675,4.75]),
            2*np.pi*(np.arange(43)+.19)/43,indexing='ij')
        model=[('tube',t.ravel(),p.ravel(),base.target(t.ravel())),extra]
        base_surface=Surface(q,coeff,active_width)
        if resume is not None:
            source=next(resume.rglob('r940b-canonical-hoops-and-screw.npz'))
            prev=json.loads(source.with_name('summary.json').read_text())
            with np.load(source,allow_pickle=False) as partial:
                if not np.array_equal(partial['q'],q) or not np.array_equal(partial['projection_center_and_shape'],coeff):
                    raise ValueError('different partial parent controls')
            if (prev['material']!=base.MATERIAL or prev['run_parent']!=PARENT_RUN or prev['complete']
                or prev['error']!="TypeError: 'numpy.ndarray' object is not callable"
                or prev['canonical_order']!=ORDER or prev['canonical_radial_count']!=RADIAL_COUNT):
                raise ValueError('wrong first scientific return')
            state['canonical_parent']=prev['canonical_parent']
            before=state['canonical_parent']['rows'];before_geo=state['canonical_parent']['geometry']
            state['restored_cost']=dict(run=46415845875,artifact=15376054961,
                exclusive_scientific_ns=prev['exclusive_scientific_ns'],scientific_costs=prev['scientific_costs'])
            state['trials']=[r for r in prev['trials'] if r['width']==base.DELTA and 'Gaussian_acceleration' in r]
        else:
            before=assess(base_surface,allgroups);before_geo=geometry(base_surface,before)
            state['canonical_parent']=dict(rows=before,geometry=before_geo,jets=jet_check(base_surface))
        save()
        threshold=max(r['eta'] for r in before[:-1])
        choices=[]
        for prior_record in state['trials']:
            for row in prior_record['offers']:
                if 'position_jet_check' not in row or not actual_jet_usable(row['position_jet_check']):continue
                geo=row['enlarged_geometry'];rows=row['complete_grids']
                peak=max(z['eta'] for z in rows[:-1])
                restore=not before_geo['passed'] and peak<=threshold+.012
                improved=peak<threshold-5e-7 and all(r['eta']<=z['eta']+.001 for r,z in zip(rows[:-1],before[:-1],strict=True))
                if geo['passed'] and (restore or improved):choices.append((peak,prior_record['width'],
                    np.array(prior_record['cuts']),np.array(row['control']),row['name'],rows,geo,restore,improved))
        for width in (base.DELTA,.025,.06,.12):
            surface=base_surface if width==base.DELTA else Surface(q,coeff,width)
            for part,cuts in enumerate(([0.,base.L],[0.,.32*base.L,.72*base.L,base.L])):
                if resume is not None and any(r['width']==width and r['cuts']==list(cuts) for r in state['trials'] if isinstance(r['cuts'],list)):continue
                cuts=np.asarray(cuts);record=dict(width=width,cuts=cuts,offers=[])
                state['trials'].append(record)
                try:
                    true_cone,record['cone']=proposal(surface,model,cuts,[.36,.33,.30,.27])
                    v,record['Gaussian_acceleration']=gauss_offer(surface,model,cuts,before_geo['tau'])
                    offers=[]
                    if part==0 and width!=base.DELTA:offers.append(('broaden-only',0*v))
                    if true_cone is not None:
                        offers.extend((('seven-velocity-Gram-offer',true_cone),('half-cone',.5*true_cone),
                                       ('cone-and-Gauss',.5*(true_cone+v))))
                    offers.extend((('Gauss-and-curvature',v),('half-Gauss',.5*v)))
                    for name,vector in offers:
                        control=np.asarray(vector).reshape(-1,7)
                        if width==base.DELTA and not np.any(control):continue
                        world=Moved(surface,Screw(cuts,control))
                        row=dict(name=name,control=control);record['offers'].append(row)
                        try:
                            fast=assess(world,[groups[0],groups[2],[extra]])
                            row['screen']=fast
                            if max(r['eta'] for r in fast[:-1])>threshold+.012:continue
                            if max(r['max_principal'] for r in fast)*.1*2.26>=1:continue
                            rows=assess(world,allgroups);geo=geometry(world,rows)
                            row['complete_grids']=rows;row['enlarged_geometry']=geo
                            if not geo['passed']:continue
                            peak=max(r['eta'] for r in rows[:-1])
                            restore=not before_geo['passed'] and peak<=threshold+.012
                            improved=peak<threshold-5e-7 and all(r['eta']<=z['eta']+.001 for r,z in zip(rows[:-1],before[:-1],strict=True))
                            if not (restore or improved):continue
                            check=jet_check(world);row['position_jet_check']=check
                            if not actual_jet_usable(check):continue
                            choices.append((peak,width,cuts.copy(),control.copy(),name,rows,geo,restore,improved))
                        except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                            row['failed']=str(exc)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    record['failed']=str(exc)
                save()
        if choices:
            peak,active_width,active_cuts,active,name,rows,geo,restore,improved=min(choices,key=lambda x:x[0])
            spatial=bool(active_width!=base.DELTA or np.any(active[:,:6]))
            angular=bool(np.any(active[:,6]))
            state['accepted'].append(dict(name=name,width=active_width,cuts=active_cuts,control=active,
                 spatial=spatial,material_twist=angular,repairs_sampled_geometry=restore,improves_Gram=improved))
            state.update(final=rows,final_geometry=geo)
        else:state.update(final=before,final_geometry=before_geo)
        state['complete']=True
    except Exception as exc:
        state['error']=type(exc).__name__+': '+str(exc)
        raise
    finally:
        save()
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),parent_order_pairs=state['parent_order_pairs'],
            accepted=state['accepted'],initial=state.get('canonical_parent'),final=state.get('final'),
            final_geometry=state.get('final_geometry'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('parent',type=Path);parser.add_argument('out',type=Path)
    parser.add_argument('--resume',type=Path)
    args=parser.parse_args();main(args.parent,args.out,args.resume)
