"""Replace the midpoint cells covering all six compact shoulder windows by positive angular Gauss rules."""
from copy import copy
from hashlib import sha256
import json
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


def union_panels(sites,side,q,nt):
    # Use one periodic cell key even if a support crosses u=0.
    step=2*np.pi/nt
    cells={}
    for site in sites:
        if abs(side*q-site['sigma0'])>site['sigma_bound']:
            continue
        for j,pieces in intersected_panels(site,side,q,step):
            k=j%nt
            cuts=cells.setdefault(k,set())
            lo,hi=(k-.5)*step,(k+.5)*step
            for _,edge in pieces[:-1]:
                value=edge+(k-j)*step
                if lo<value<hi:
                    cuts.add(value)
    panels=[]
    for k,inner in sorted(cells.items()):
        cuts=[(k-.5)*step,*sorted(inner),(k+.5)*step]
        segments=list(zip(cuts[:-1],cuts[1:]))
        check(all(a<b for a,b in segments),'Non-positive shoulder cell interval')
        panels.append((k,segments))
    return panels


def direct_midpoint_check(stream,index,ring,panels,x,energies,gradient):
    """Independently integrate precisely the old midpoint pieces with the original native source block."""
    block,unused=stream.block(index)
    ref=copy(block.s)
    block.s=ref
    ids=[k for k,pieces in panels]
    w=np.zeros_like(ref.weights)
    w[ring,ids]=ref.weights[ring,ids]
    ref.weights=w
    y=block.jets(x)
    calc=block.forms_at(y)
    block.jets=lambda coeff:y
    block.forms_at=lambda jets:calc
    total,g=block.energy_gradient(x)
    bend=float(ref.invariant(calc[3],block.Cb)[0].sum())
    exact=np.array([total-bend,bend])
    diff=float(np.max(abs(g-gradient)))
    scale=max(float(np.max(abs(g))),float(np.max(abs(gradient))),1.)
    check(np.allclose(exact,energies,rtol=2e-8,atol=2e-9) and diff<=2e-9+2e-8*scale,
          'Restored midpoint shell, compact basis or positive weights changed')
    return dict(energy_Nmm=exact.tolist(),shell_gradient_difference_inf=diff,gradient_scale=scale)


def integrate(directory,ctrl,rule,x,d,baseline,base_gradient,sites,guard):
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    out=Path(directory)/rule.name
    out.mkdir(exist_ok=True,parents=True)
    stream=rule.stream
    nt=len(stream.u)
    check((stream.old.size,stream.foot.size,stream.size,ctrl.W.shape,ctrl.A.shape)==(639,18,657,(657,650),(7,657))
          and stream.en is None and nt==1024 and np.array_equal(stream.u,np.arange(nt)*2*np.pi/nt)
          and ctrl.p.h==.4 and ctrl.p.gap=='fixed' and ctrl.p.end=='sync' and abs(ctrl.theta-np.deg2rad(105.))<1e-13
          and np.array_equal(d,np.zeros(2)) and len(sites)==6 and sites==stream.foot.patches and
          baseline['operator_identity']==ctrl.operator_identity and (raw(x),raw(d))==(baseline['x_sha256'],baseline['d_sha256']),
          'Different return-105 base or joined material windows')
    orders=(4,8)
    rules=[np.polynomial.legendre.leggauss(n) for n in orders]
    step=2*np.pi/nt
    schedule=[[ch,side,raw(q),raw(w)] for ch,side,q,w in stream.schedule]
    key=dict(x=raw(x),d=raw(d),operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),
        material_rule=stream.rule,angular_nodes=raw(stream.u),orders=orders,sites=sites,base_gradient=raw(base_gradient),
        base_energy=[baseline['membrane_J'],baseline['bending_J']],
        schedule=sha256(json.dumps(schedule,separators=(',',':')).encode()).hexdigest())
    identity=json.dumps(key,sort_keys=True,separators=(',',':'))
    delta_E=np.zeros((2,2));delta_g=np.zeros((2,len(x)));counts=np.zeros(5,dtype=int)
    witnesses={}
    cursor=out/'angular_window_cells.npz'
    done=0
    if cursor.exists():
        with np.load(cursor,allow_pickle=False) as z:
            m=json.loads(z['metadata'].item())
            delta_E,delta_g,counts=[z[n].copy() for n in ('delta_E','delta_g','counts')]
        check(m['identity']==identity and m['payload']==[raw(v) for v in (delta_E,delta_g,counts)] and
              delta_E.shape==(2,2) and delta_g.shape==(2,len(x)) and counts.shape==(5,) and
              np.isfinite(delta_E).all() and np.isfinite(delta_g).all() and np.all(counts>=0),
              'Different measured angular correction cursor')
        done=m['next_tile'];witnesses=m['witnesses']
        check(type(done) is int and 0<=done<=len(schedule),'Invalid angular correction cursor')
    for i in range(done,len(stream.schedule)):
        guard()
        chart,side,qs,weights=stream.schedule[i]
        if chart=='shoulder':
            for ring,(q,w) in enumerate(zip(qs,weights,strict=True)):
                panels=union_panels(sites,side,q,nt)
                if not panels:
                    continue
                nodes,sections=positive_quadratures(panels,stream.u,rules)
                for _,local_weights in sections:
                    check(np.isclose((nt-len(panels))*step+local_weights.sum(),2*np.pi,rtol=4e-14,atol=4e-14),
                          'The angular cells do not exhaust the full circle')
                energies,gradients,area_ratio=row_integrals(stream,x,side,q,w,nodes,sections)
                check(area_ratio>0 and np.isfinite(energies).all() and np.isfinite(gradients).all(),
                      'Invalid shoulder quadrature response')
                side_key=str(side)
                if side_key not in witnesses:
                    witnesses[side_key]=direct_midpoint_check(stream,i,ring,panels,x,energies[0],gradients[0])
                delta_E+=energies[1:]-energies[0]
                delta_g+=gradients[1:]-gradients[0]
                counts+=np.array([1,len(panels),len(sections[1][0]),len(sections[2][0]),sum(len(v) for k,v in panels)])
        if (i+1)%8==0 or i+1==len(schedule):
            m=dict(identity=identity,next_tile=i+1,payload=[raw(v) for v in (delta_E,delta_g,counts)],witnesses=witnesses)
            tmp=cursor.with_suffix('.tmp')
            with tmp.open('wb') as f:
                np.savez(f,metadata=np.array(json.dumps(m,allow_nan=False)),delta_E=delta_E,delta_g=delta_g,counts=counts)
            tmp.replace(cursor)
    check(counts[0]>0 and witnesses,'No compact-support cells on the actual material rows')
    results={}
    fields=('membrane_J','bending_J','shell_J','total_potential_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
    projected=[]
    for i,n in enumerate(orders):
        E=np.array(key['base_energy'])*1000+delta_E[i]
        grad=base_gradient+delta_g[i]
        label=rule.name+'_split_'+str(n)
        local=ShellRule(None,label)
        local.bind_signed(x,float(E.sum()),grad,dict(membrane_J=float(E[0]/1000),bending_J=float(E[1]/1000),shell_J=float(E.sum()/1000)))
        _,projected_gradient,observation=ctrl.read(local,x,d)
        check(observation['proper_pose'] and np.isfinite(projected_gradient).all() and
              np.allclose(observation['finger_N'],baseline['finger_N'],rtol=1e-11,atol=1e-12),'Different exact hand at same shell field')
        folder=out/label
        folder.mkdir(exist_ok=True)
        arrays=preserve_arrays(folder,dict(shell_gradient=grad,projected_total=projected_gradient))
        results[str(n)]=dict(actual=observation,stationary=ctrl.allowed(observation),gradient_arrays=arrays,
            delta_material_Nmm=delta_E[i].tolist())
        projected.append(projected_gradient)
    change={k:compare(results['4']['actual'][k],results['8']['actual'][k],near_zero=k.endswith('_Nm')) for k in fields}
    return dict(field_identity=key,radial_rows=int(counts[0]),angular_cells=int(counts[1]),angular_nodes=[int(v) for v in counts[2:4]],
                positive_subintervals=int(counts[4]),midpoint_witnesses=witnesses,local_rules=results,
                difference=change,projected_4_to_8_inf=float(np.linalg.norm(projected[1]-projected[0],ord=np.inf)))
