"""Improve the early fixed-tensor extrema and late marked classes on the same physically joined torus."""
import json
from copy import copy
from pathlib import Path

import numpy as np
from flint import arb,ctx

import cubic_pole_registered_torus as curved
import normalized_raw_torus_window as convex
import actual_raw_and_pole_terminal_response as signed
import localized_confirmed_marked_class_on_original_integer_spline as local
from affine_conformal_rows import compiled
from selected_joined_integer_world import ID,ZIP

saved=local.saved
fit=local.fit
reg=local.reg
OUT='independent_early_and_late_physical_controls_on_the_joined_registered_torus_against_one_frozen_tensor.json'
PAR='the_changed_integer_spline_with_its_original_and_correction_pole_clocks_and_common_material_chart.npz'
PRE='the_selected_complete_time_path_with_both_changed_late_harmonic_classes.npz'
REC='two_complete_joined_tori_with_early_tensor_and_both_late_marked_period_improvements.json'


def strains(T):
    e=np.linalg.eigvalsh(T@T.swapaxes(1,2))
    return np.array([1-e[:,0].min(),e[:,1].max()-1])


def matrix_frame(T):
    return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))


def physical_knots(K,ts,indices,bank,modes,gain):
    Y=K.copy();idx=np.array(indices,int);clock=ts[idx]
    for j in range(idx[0],idx[-1]+1):
        k,w=reg.time_row(clock,ts[j]);u=w[1];a=u*u*(3-2*u)
        c=(1-a)*bank[k]+a*bank[k+1]
        displacement=(gain*reg.DEN/local.DEN)*(modes@c)
        if not np.isfinite(displacement).all() or abs(displacement).max()>2**50:raise ArithmeticError('integer spline range')
        Y[j]+=np.rint(displacement).astype(np.int64)
    if not np.array_equal(Y[0],K[0]):raise ArithmeticError('changed initial image')
    return Y


def main():
    ctx.prec=186;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda name:json.loads((p/name).read_text())
    manifest=read('bound_complete_physical_parent.json');r=read(REC)
    if manifest['run']!=ID or manifest['sha256']!=ZIP or r['selected_material_two_jet_error']!=0:
        raise ArithmeticError('different completed three-piece physical input')
    model,view=curved.load(p/PRE);K,ts,g=model.K,model.ts,model.g
    sel=r['trials'][r['selected']]
    if fit.digest(K)!=sel['world'] or sel['all_tube_slabs']!=332:raise ArithmeticError('different true closed movie')
    g['fun']=compiled();modes=local.wave_coefficients()
    ep=read(local.OUT)['unchanged_endpoint_proof'];radius=np.nextafter(float((arb(r['initial_diameter'])/10).upper()),np.inf)
    pose=np.array(ts[[0,-1]])
    if not np.array_equal(pose,[0.,1.]):raise ArithmeticError('wrong true time interval')
    qs=view['price_material'];hcost=view['held_reference_tensor']
    stride=np.arange(0,len(qs),5);q=qs[stride];W=np.linalg.inv(np.linalg.cholesky(hcost[stride]))
    W0=matrix_frame(model.jets(0.,q,model.state(0.),1))
    qg=fit.unique_rows(np.vstack((g['BG'].x[::3],view['actual_hotspots'][:,1:3],fit.points((33,37),.673))))
    hshape=(31,35);qh=fit.points(hshape)
    H0=local.Periods(reg.Basis(qh,*reg.SH,1).jets(K[0]/reg.DEN)[:,1:3].reshape(*hshape,2,3)).H
    groups=[[0,1,2,3,4,7,12,25],[302,309,315,321,327,330,332]]
    summary=dict(source=sel['world'],material_reference=view['reference_sha'],initial_diameter=r['initial_diameter'],
        previous_terminal_energy=sel['marked_0_terminal'],previous_center_energy=r['marked_0_315'],
        work=[],candidate_worlds={},results={},selected={},finished=False)
    banks=[];directory={}
    def save():
        fit.report(o,OUT,summary)
        np.savez_compressed(o/'returned_raw_early_and_late_directions_before_the_dense_world_price.npz',
            source=sel['world'],wave_numbers=local.WAVES,denominator=local.DEN,**directory)
    for gi,ids in enumerate(groups):
        banks.append(np.zeros((2,len(ids),60,3),np.int64));folder=banks[-1];directory['controls_'+str(gi)]=folder
        for j,k in enumerate(ids):
            if j==0 or (gi==0 and j==len(ids)-1):continue
            phase=curved.Section(model,float(ts[k]),q,qg,qh,W,modes,True)
            (T,G,TH),(E,B,dH)=phase.linearize()
            induced=copy(phase);induced.L=W0
            transform=W0@np.linalg.inv(W)
            baseline=np.r_[strains(T),strains(transform@T),local.spectrum(TH,(H0,hshape))]
            if j==1:summary.setdefault('differentials',[]).append(phase.check([E,B,dH],modes))
            for method in range(2):
                # Below the current global ceilings, let the best harmonic direction use some spare local room.
                cap=max(baseline[:2]);cap0=max(baseline[2:4])
                cap=min(.995,cap*(.994 if method==0 and gi==0 else 1.002)+.0003)
                cap0=min(.997,cap0*(.998 if method==1 else 1.004)+.0005)
                windows=(convex.NormalizedPhysicalWindow(phase,g['astar'],cap,.0008),
                         convex.NormalizedPhysicalWindow(induced,g['astar'],cap0,.0008))
                class Both:
                    def rows(self,z):return windows[0].rows(z)+windows[1].rows(z)
                result=local.cone.register_at_time(T,E,G,B,TH,dH,hshape,H0,radius,g['fun'],
                    np.full(180,.06),None,cap,True,1.,Both())
                linear=local.cone.register_at_time(T,E,G,B,TH,dH,hshape,H0,radius,g['fun'],
                    np.full(180,.035),None,None,False,.13 if gi==0 else 1.)
                vectors=list(result[-2:])+list(linear[-2:]);best=np.inf
                for direction in vectors:
                    for fraction in (1.,.5,.25,.125,.03125):
                        v=np.rint(fraction*local.DEN*direction[:180]).astype(np.int64).reshape(60,3)
                        Y=K[k]+np.rint((reg.DEN/local.DEN)*(modes@v)).astype(np.int64)
                        A,F,U=phase.at(Y/reg.DEN);z=np.r_[strains(A),strains(transform@A),local.spectrum(U,(H0,hshape))]
                        if np.max(saved.shape_rows(F,radius,g['fun']))>=1:continue
                        if max(z[:2])>max(.3222,max(baseline[:2]))+2e-6 or max(z[2:4])>max(.86,max(baseline[2:4]))+1e-5:continue
                        if gi==0:
                            merit=max(z[:2])-max(baseline[:2])+.04*(z[-1]-baseline[-1])
                        else:
                            merit=(z[-1]-baseline[-1])+.22*(max(z[:2])-max(baseline[:2]))
                        if merit<min(-1.e-8,best):folder[method,j]=v;best=merit
                summary['work'].append([gi,k,method,baseline.tolist(),float(best) if np.isfinite(best) else None])
            save()
    W=np.linalg.inv(np.linalg.cholesky(hcost));W0=matrix_frame(model.jets(0.,qs,model.state(0.),1));transform=W0@np.linalg.inv(W)
    qg=fit.unique_rows(np.vstack((qg,g['BG'].x,fit.points((45,53),.591),fit.points((61,67),.749))))
    hshape=(39,43);qh=fit.points(hshape)
    H0=local.Periods(reg.Basis(qh,*reg.SH,1).jets(K[0]/reg.DEN)[:,1:3].reshape(*hshape,2,3)).H
    scenarios=[(0,0.)]+[(method,h) for method in range(2) for h in (1.,.375,.125)]
    selected_worlds=[];marked_matrices=None
    for gi,ids in enumerate(groups):
        allworlds=[physical_knots(K,ts,ids,banks[gi][method],modes,h) for method,h in scenarios]
        ft=np.unique(np.r_[view['price_times'],view['geometry_times'],ts,(ts[:-1]+ts[1:])/2,
            ts[ids[0]]+(ts[ids[-1]]-ts[ids[0]])*(np.arange(57)+.287)/57])
        ft=ft[(ft>=ts[ids[0]])&(ft<=ts[ids[-1]])]
        z=np.zeros((len(scenarios),8));corners=np.zeros((len(scenarios),len(ids)))
        for i,t in enumerate(ft):
            phase=curved.Section(model,t,qs,qg,qh,W,modes,False)
            for no,Y in enumerate(allworlds):
                T,F,U=phase.at(reg.mix(ts,t,Y)/reg.DEN)
                ratio=local.spectrum(U,(H0,hshape))
                z[no]=np.maximum(z[no],np.r_[strains(T),strains(transform@T),saved.shape_rows(F,radius,g['fun']),ratio])
                j=np.flatnonzero(ts[ids]==t)
                if j.size:corners[no,j[0]]=ratio
            if (i+1)%16==0:
                summary['results'][str(gi)]=dict(phases=i+1,price=z.tolist());save()
        summary['results'][str(gi)]=dict(phases=len(ft),material=len(qs),geometry=len(qg),price=z.tolist(),marked_at_controls=corners.tolist())
        ok=[i for i in range(1,len(z)) if max(z[i,4:7])<1. and max(z[i,2:4])<=max(.86,max(z[0,2:4]))+1e-6]
        if gi==0:ok=sorted([i for i in ok if max(z[i,:2])<max(z[0,:2])-1e-7],key=lambda i:max(z[i,:2]))
        else:ok=sorted([i for i in ok if max(z[i,:2])<=max(.32217194,max(z[0,:2]))+1.e-6 and
            z[i,7]<z[0,7]-1e-6],key=lambda i:(z[i,7],max(z[i,:2])))
        choice=0
        for i in ok:
            if gi:
                b=g['maps']['centers'][-1].copy()
                if model.extra_pole is not None:
                    times,cticks,dd=model.extra_pole
                    if dd!=g['maps']['denominator']:raise ArithmeticError('different endpoint pole denominator')
                    b+=cticks[-1]
                end=signed.signed_bounds(allworlds[i],b,g,ep)
                summary.setdefault('terminal_macro_checks',{})[str(i)]=end
                if not end['valid']:continue
            choice=i;break
        selected_worlds.append(allworlds[choice]);summary['selected'][str(gi)]=choice;save()
    Y=selected_worlds[0].copy();Y[groups[1][0]:]=selected_worlds[1][groups[1][0]:]
    summary['world_sha']=fit.digest(Y)
    if not np.array_equal(Y[0],K[0]) or not np.array_equal(Y[groups[0][-1]:groups[1][0]+1],K[groups[0][-1]:groups[1][0]+1]):
        raise ArithmeticError('disjoint time intervals or genuine initial shape')
    if summary['selected']['1']:
        initial=read('directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json')
        H=list(map(arb,initial['matrices'][list(map(int,initial['knots'])).index(0)]))
        sites=[315,327,332];M,counts=local.directed.integrate([Y[k] for k in sites],o)
        summary['directed_marked_ratios']={str(k):list(map(str,local.directed.distance(H,a))) for k,a in zip(sites,M)}
        summary['directed_sites']=counts
    with np.load(p/PRE) as z:data={k:z[k].copy() for k in z.files if k not in ('integer_world','world_sha')}
    np.savez_compressed(o/PAR,integer_world=Y,world_sha=fit.digest(Y),**data)
    summary['finished']=True;save()
    print('two physically separate time bands against one static tensor and three material periods',summary['selected'],
          summary['world_sha'],summary.get('directed_marked_ratios'),summary['results'],flush=True)


if __name__=='__main__':main()
