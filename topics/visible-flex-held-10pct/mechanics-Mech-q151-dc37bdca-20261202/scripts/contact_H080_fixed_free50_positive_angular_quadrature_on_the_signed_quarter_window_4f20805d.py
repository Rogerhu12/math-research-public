"""Reintegrate the true angular support of the 50-degree K36 quarter-radius shoulder window at one fixed field.

The parent supplies a complete signed G5/1024 field and its unchanged contact operator.
Only the midpoint panels intersecting the compact C3 displacement are replaced. Two local
quadratures give independent material gradients at precisely the same shell coefficients.
"""
from copy import copy
from pathlib import Path

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw,save


def intersected_panels(site,side,q,step):
    """Return each unwrapped centre and the full positive-width subintervals of its angular cell."""
    a,b,c=(site[k] for k in ('g_sigma_sigma','g_sigma_u','g_u_u'))
    R=site['radius_mm']
    s=side*q-site['sigma0']
    H=np.hypot(c,b*s)
    # H-D with D=c+(a*s*s-R*R)/2; this form avoids subtracting nearly equal metric components.
    hd=(b*s)**2/(H+c)+(R*R-a*s*s)/2
    if hd<=0:
        return []
    check(hd<2*H,'The registered small shoulder patch unexpectedly spans the entire ring')
    D=H-hd
    half=np.arctan2(np.sqrt(hd*(2*H-hd)),D)
    centre=site['u0']-np.arctan2(b*s,c)
    left,right=centre-half,centre+half
    start=int(np.floor(left/step-.5))+1
    stop=int(np.ceil(right/step+.5))
    out=[]
    for j in range(start,stop):
        lo,hi=(j-.5)*step,(j+.5)*step
        cuts=[lo]+[v for v in (left,right) if lo<v<hi]+[hi]
        # Include the complementary portions of the edge cells, preserving the background shell integral.
        out.append((j,list(zip(cuts[:-1],cuts[1:]))))
    return out


def positive_quadratures(panels,original_u,rules):
    step=2*np.pi/len(original_u)
    nodes=[original_u[j%len(original_u)] for j,pieces in panels]
    sections=[(np.arange(len(nodes)),np.full(len(nodes),step))]
    for abscissae,weights in rules:
        first=len(nodes);angular_weights=[]
        for j,pieces in panels:
            for left,right in pieces:
                half=(right-left)/2
                nodes.extend(np.mod((right+left)/2+half*abscissae,2*np.pi))
                angular_weights.extend(half*weights)
        w=np.asarray(angular_weights)
        check(np.all(w>0) and np.isclose(w.sum(),len(panels)*step,atol=1e-14,rtol=2e-13),
              'Incorrect positive angular weights on intersected cells')
        sections.append((np.arange(first,len(nodes)),w))
    return np.asarray(nodes),sections


def row_integrals(stream,x,side,q,meridional_weight,nodes,sections):
    from q151_ritz import forms
    q=np.array([q])
    view=stream.old.sample('shoulder',q,nodes,side)
    local=stream.foot.cartesian_columns('shoulder',q[:,None],nodes[None,:],side)
    block=copy(stream.old)
    block.grid,block.basis,block.size=view.grid,view.basis,stream.size
    block.basis.extra=list(view.basis.extra)+list(np.moveaxis(local,-1,0))
    ref=block.s=copy(stream.old.s)
    ref.a,ref.b,_,area=forms(view.grid.y0)
    check(np.isfinite(area).all() and np.min(area)>0,'Invalid natural material shoulder')
    ref.detai=1/area**2
    ref.ai=(ref.a[2]*ref.detai,-ref.a[1]*ref.detai,ref.a[0]*ref.detai)
    y=block.jets(x);current=block.forms_at(y)
    block.jets=lambda _x:y
    block.forms_at=lambda _y:current
    ratio=float(np.min(current[1]/area))
    check(np.isfinite(ratio) and ratio>0,'Invalid deformed material shoulder')
    energies=[];gradients=[]
    for indices,positive in sections:
        angular=np.zeros(len(nodes));angular[indices]=positive
        ref.weights=area*(meridional_weight*angular[None,:])
        full,g=block.energy_gradient(x)
        bend=float(block.s.invariant(current[3],block.Cb)[0].sum())
        energies.append([full-bend,bend]);gradients.append(g)
    return np.asarray(energies),np.asarray(gradients),ratio


def measure(out,ctrl,fine,x,d,old_gradient,old_observation,site,source_identity,guard):
    """The caller has restored the original mathematical field, source gradients and exact added-window identity."""
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    stream=fine.stream
    check(fine.name=='g5t1024' and stream.en is None and len(stream.u)==1024 and
          np.array_equal(stream.u,np.arange(1024)*2*np.pi/1024) and
          (stream.old.size,stream.foot.size,stream.size)==(1863,12,1875) and
          ctrl.W.shape==(1875,1869) and ctrl.p.end=='free' and ctrl.p.gap=='fixed' and
          ctrl.p.h==.8 and ctrl.theta==np.deg2rad(50.) and np.array_equal(d,np.zeros(2)) and
          old_gradient.shape==(1875,) and source_identity['gradient_sha256']==raw(old_gradient) and
          old_observation['source_rule']==fine.name and old_observation['operator_identity']==ctrl.operator_identity and
          (raw(x),raw(d))==(old_observation['x_sha256'],old_observation['d_sha256']) and
          len(stream.foot.added.patches)==1 and stream.foot.added.patches[0]==site,
          'Different frozen 50-degree fixed/free equilibrium or angular rule')
    meta=dict(source=source_identity,site=site,x=raw(x),d=raw(d),operator=ctrl.operator_identity,
              original_angular_points=1024,local_gauss_orders=[4,8],original_projected_inf=old_observation['projected_inf'])
    if old_observation['projected_inf']<=ctrl.p.gtol:
        save(out/'angular_panel_comparison.json',dict(meta,stage='original 1024-point field passed the stationary gate'))
        return
    want=('membrane_J','bending_J','shell_J')
    old_E=np.array([1000*old_observation[k] for k in want[:2]])
    check(abs(old_E.sum()/1000-old_observation['shell_J'])<2e-11,'Different original membrane and bending energies')
    rule=ShellRule(None,fine.name)
    rule.bind_signed(x,float(old_E.sum()),old_gradient,{k:old_observation[k] for k in want})
    replay=ctrl.read(rule,x,d)
    check(np.isclose(replay[2]['projected_inf'],old_observation['projected_inf'],atol=2e-11,rtol=2e-8) and
          np.isclose(replay[2]['total_potential_J'],old_observation['total_potential_J'],atol=2e-11,rtol=2e-9),
          'Different measured 1024 material gradient or contact response')
    rules=[np.polynomial.legendre.leggauss(order) for order in meta['local_gauss_orders']]
    dE=np.zeros((2,2));dG=np.zeros((2,len(x)));sizes=np.zeros(3,dtype=int)
    step=2*np.pi/len(stream.u);rows=0;tiles=0;minimum_ratio=np.inf
    for chart,side,qs,weights in stream.schedule:
        if chart!='shoulder':
            continue
        contributed=False
        for q,w in zip(qs,weights,strict=True):
            if abs(side*q-site['sigma0'])>site['sigma_bound']:
                continue
            panels=intersected_panels(site,side,q,step)
            if not panels:
                continue
            guard()
            nodes,sections=positive_quadratures(panels,stream.u,rules)
            energies,gradients,ratio=row_integrals(stream,x,side,q,w,nodes,sections)
            dE+=energies[1:]-energies[0];dG+=gradients[1:]-gradients[0]
            sizes+=np.array([len(v) for v,w in sections])
            rows+=1;contributed=True;minimum_ratio=min(ratio,minimum_ratio)
        if contributed:
            tiles+=1
    check(rows>0 and np.isfinite(dE).all() and np.isfinite(dG).all(),'Missing local quadrature of the measured quarter-radius field')
    estimates={};projected=[]
    for j,order in enumerate(meta['local_gauss_orders']):
        energies=old_E+dE[j];g=old_gradient+dG[j]
        info=dict(membrane_J=float(energies[0]/1000),bending_J=float(energies[1]/1000),shell_J=float(energies.sum()/1000))
        label='g5t1024_split_g'+str(order);measured=ShellRule(None,label)
        measured.bind_signed(x,float(energies.sum()),g,info)
        state=ctrl.read(measured,x,d)
        file=out/(label+'_fixed_field_gradient.npz')
        np.savez_compressed(file,shell_gradient=g,projected=state[1])
        estimates[label]=dict(actual=state[2],stationary=ctrl.allowed(state[2]),gradient_file=file.name,
                              shell_gradient_sha256=raw(g),projected_sha256=raw(state[1]),
                              delta_membrane_Nmm=float(dE[j,0]),delta_bending_Nmm=float(dE[j,1]))
        projected.append(state[1])
    results=[v['actual'] for v in estimates.values()]
    fields=['membrane_J','bending_J','shell_J','total_potential_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm']
    change={k:compare(results[0][k],results[1][k],near_zero=k.endswith('_Nm')) for k in fields}
    change['projected_gradient_difference_inf']=float(np.linalg.norm(projected[1]-projected[0],ord=np.inf))
    save(out/'angular_panel_comparison.json',dict(meta,stage='two local angular rules measured at the same material field',
         radial_rows=rows,material_tiles=tiles,angular_node_count=sizes.tolist(),local_min_area_ratio=minimum_ratio,
         original=old_observation,local_rules=estimates,comparison=change,new_held_controls=0,new_equilibria=0,
         sampling_scope='The original independent face readback remains associated with this exact x.'))
