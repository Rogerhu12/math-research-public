"""Solve one positive-speed axial area equation on each retained spindle and check its exact finite jet response."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
import r939_repair_separated_signed_curvature_peaks_of_the_two_physical_middle_spindles_using_all_six_retained_material_and_area_layouts as parent


def profile(z,lo,hi):
    """Derivative B, its physical z derivative, and its odd primitive at signed height z."""
    z=np.asarray(z);length=hi-lo
    if length<=.07:
        raise ValueError("No positive axial band remains between the hard pieces")
    t=np.clip((abs(z)-lo)/length,0,1)
    B=64*t**3*(1-t)**3
    dB=np.sign(z)*192*t*t*(1-t)**2*(1-2*t)/length
    primitive=np.sign(z)*64*length*t**4*(.25+t*(-.6+t*(.5-t/7)))
    return B,dB,primitive


def move(W,co,lo,hi):
    out=W.copy()
    B,dB,F=profile(W[0,:,2],lo,hi)
    speed=1+co*B
    if min(speed)<=0 or co<=-1:
        raise ValueError("The axial map lost its positive speed")
    out[0,:,2]+=co*F
    out[1:3,:,2]*=speed
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out[k,:,2]=speed*W[k,:,2]+co*dB*W[i,:,2]*W[j,:,2]
    return out


def area_ratios(data,co,lo,hi):
    results=[]
    for d in data:
        B=profile(d['W'][0,:,2],lo,hi)[0]
        factor=np.sqrt(d['nz2']+(1+co*B)**2*d['horizontal_normal2'])
        results.append((d['rules']@(d['density']*factor-d['ref_density']))/d['ref_area'])
    return np.array(results)


def registration(d):
    fields,_,_,mu,density=parent.physical(d['W'],d['N'],d['reference_G'])
    if (np.max(abs(fields['G']-d['G']))>2e-9 or np.max(abs(fields['II']-d['II']))>4e-8 or
        np.max(abs(np.linalg.norm(fields['N'],axis=1)-1))>8e-12):
        raise ArithmeticError("The retained physical source or its orientation changed")
    rules=parent.area.weights(d['x'],d['u'])
    if np.min(rules[0])<=0 or abs(rules[0].sum()-2*np.pi)>2e-11:
        raise ValueError("The positive quadrature did not cover the whole material cylinder")
    ref=np.sqrt(np.linalg.det(d['reference_G']))
    small=d['x']<=np.min(d['x'])+1e-10
    collar=np.sum(fields['N'][small,:2]*fields['X'][small,:2],axis=1)
    if min(collar)*max(collar)<=0:
        raise ValueError("The sampled lower horizontal support did not orient this registered annulus")
    d.update(rules=rules,ref_density=ref,ref_area=rules@ref+parent.HARD,density=density,
             nz2=fields['N'][:,2]**2,horizontal_normal2=np.sum(fields['N'][:,:2]**2,axis=1),
             orientation=int(np.sign(collar[0])))
    return fields,mu


def evaluate(data,co,lo,hi):
    frames=[];jets=[];curvature=[];gram=[];areas=[]
    formula=area_ratios(data,co,lo,hi)
    for k,d in enumerate(data):
        W=move(d['W'],co,lo,hi)
        f,_,_,mu,ds=parent.physical(W,d['N'],d['reference_G'])
        actual=(d['rules']@(ds-d['ref_density']))/d['ref_area']
        if max(abs(actual-formula[k]))>3e-13:
            raise ArithmeticError("The cofactor area rule disagreed with the transformed Cartesian jets")
        if 'mesh_data' in d:
            M=d['mesh_data'];X=M['X'].copy()
            X[:,2]+=co*profile(X[:,2],lo,hi)[2]
            actual=np.r_[actual,parent.area.pl(X,M['F'])/d['pl_ref']-1]
        areas.append(actual.tolist())
        gram.append(float(np.max(abs(mu))))
        curvature.append([float(f['K'].min()),float(f['K'].max())])
        jets.append((W,f))
        oriented=dict(f,N=f['N']*d['orientation'])
        frames.append(oriented)
    return frames,jets,dict(curvature=curvature,gram=gram,area=areas)


def gaps(frames,hard,r,co,lo,hi):
    X=hard['X'].copy();N=hard['N'];B,dB,F=profile(X[:,2],lo,hi)
    if np.any(B!=0) or np.any(dB!=0):
        raise ValueError("A sampled hard point lies inside the vertical speed variation")
    X[:,2]+=co*F
    cloud=(X,N)
    return np.asarray([[max(row[0]) for row in parent.old.pairs(f,cloud,r,1)[2]]
                      for f in (frames+[parent.old.merge(frames[0],frames[1])])])


def main(cfg,src,out):
    start=time.perf_counter();seen=[];r=cfg['radius']
    def record(tag,**values):
        row=dict(tag=tag,seconds=time.perf_counter()-start,**values)
        seen.append(row);(out/'summary.json').write_text(json.dumps(seen,allow_nan=False))
        print("REGISTERED_MONOTONE_SPINDLE_AREA",tag,json.dumps(row,allow_nan=False),flush=True)
    for jj,op in cfg['anchors'].items():
        j=int(jj);data=[];hard=parent.area.read(src,op['hard'])
        cap,cover=parent.old.field.lower_cap_clearance((hard['X'],hard['N']),1.49,.723,192,29)
        capfloor=float(cap[:,2].min()-cover-.004)
        lower=float(hard['X'][:192*29,2].max())
        for lay,member in enumerate(op['world']):
            d=parent.area.read(src,member);registration(d)
            if op.get('mesh'):
                d['mesh_data']=parent.area.read(src,op['mesh'][lay])
                initial_mesh=parent.area.read(src,op['mesh_reference'][lay])
                d['pl_ref']=parent.area.pl(initial_mesh['X'],initial_mesh['F'])
            data.append(d)
        frames,_,base=evaluate(data,0.,.07,.58)
        base_gaps=gaps(frames,hard,r,0.,.07,min(.58,capfloor))
        record('base',index=j,lower_cloud_top=lower,cap_floor=capfloor,ordered=base_gaps.tolist(),**base)
        selected=None
        for k,band in enumerate(cfg['bands']):
            lo,hi=band[0],min(band[1],capfloor)
            if lower>=lo or hi<=lo+.07:
                raise ArithmeticError("The positive profile crossed an actual hard collar")
            def both(c):
                return float(area_ratios(data,c,lo,hi)[:,0].mean())
            ends=[both(v) for v in cfg['bracket']]
            if not ends[0]<=0<=ends[1]:
                record('unbracketed',index=j,band=k,bounds=ends);continue
            co=brentq(both,*cfg['bracket'],xtol=2e-15,rtol=1e-14)
            singles=[]
            for lay in range(len(data)):
                fun=lambda u:area_ratios([data[lay]],u,lo,hi)[0,0]
                singles.append(float(brentq(fun,*cfg['bracket'])) if fun(cfg['bracket'][0])*fun(cfg['bracket'][1])<=0 else None)
            frames,jets,trial=evaluate(data,co,lo,hi)
            penetration=gaps(frames,hard,r,co,lo,hi)
            # Keep all diagnostics, including profiles that lose a focal or a contact inequality.
            excess=max(0.,float(np.max(np.abs(trial['curvature'])))-max(1/r,float(np.max(np.abs(base['curvature'])))))
            ball_excess=max(0.,float(penetration.max())-max(0.,float(base_gaps.max())))
            gram_excess=max(0.,max(trial['gram'])-max(base['gram']))
            pole_change=co*float(profile(np.array([1e3]),lo,hi)[2][0])
            score=(excess/r+ball_excess/r**2+gram_excess, np.max(abs(np.array(trial['area'])[:,:2])),abs(pole_change))
            record('closed_equation',index=j,band=k,lo=lo,hi=hi,coefficient=co,separate_roots=singles,
                   minimum_line_speed=1+min(0.,co),half_pole_displacement=pole_change,
                   bracket_values=ends,positive_rule_joint_residual=both(co),ordered=penetration.tolist(),
                   score=np.asarray(score).tolist(),**trial)
            if selected is None or score<selected[0]:
                selected=score,k,lo,hi,co,jets
        if selected is None:continue
        _,k,lo,hi,co,jets=selected
        np.savez_compressed(out/f'positive-axial-area-profile-{j}.npz',index=j,profile=k,low=lo,
                            high=hi,requested_high=cfg['bands'][k][1],coefficient=co,time=op['time'])
        for lay,(W,f) in enumerate(jets):
            d=data[lay];np.savez_compressed(out/f'area-closed-physical-layout-{j}-{lay}.npz',x=d['x'],u=d['u'],
                W=W,G=f['G'],N=f['N'],II=f['II'],K=f['K'],reference_G=d['reference_G'],time=op['time'])
        record('selected_profile',index=j,band=k,coefficient=co)
    record('complete',selected=[f.name for f in sorted(out.glob('positive-axial-area-profile-*.npz'))])
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
