"""Use both attained inputs: a returned physical control net and a separately returned positive material registration."""
from pathlib import Path
from fractions import Fraction
from math import lcm
import json, os, time
import numpy as np
import attained_two_direction_solver as core
import handed_physical_world_with_harmonic_loads as physical
import registered_world_tangents as tangent
import attained_both_positive_material_layers as chart
import certified_changed_label_positions as exact
import combined_positive_material_clock as combined
from bound_actual_positive_clock_and_physical_world import CHART_RUN,CHART_SHA,CHART_DATA,CHART_MEM,CHART_TYPE

OUT='joint_world_and_positive_clock_with_new_reference_and_harmonic_pressures.json'
PAR='doubly_reconstructed_quintic_world_lowering_the_own_registered_tensor.npz'


def main():
    previous=Path('previous');out=Path('world');out.mkdir(exist_ok=True);core.ctx.prec=180
    K,tk,den,ep,old_guards,mask,physical_return=physical.restore(previous)
    incoming=json.loads((previous/CHART_DATA).read_text());nodes=np.asarray(incoming['nodes'] if CHART_TYPE!='patches' else incoming['knots'])
    patches=[]
    if CHART_TYPE=='patches':
        disk=incoming;patches=disk['patches']
        if not patches or not disk['finished'] or disk['physical']!=chart.ID or disk['reference']!=physical_return['reference']:raise ValueError('different disk map or comparison frame')
        incoming=json.loads((previous/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
        nodes=np.asarray(incoming['nodes'])
    if CHART_TYPE=='fixed':
        guards=incoming['signed']
    else:
        guards=incoming['guards']
    pieces=[]
    if incoming['retained_layers']:
        with np.load(previous/CHART_MEM,allow_pickle=False) as c:
            pieces=list(c['layers'].copy())
            origin=int(c['world_source']) if 'world_source' in c else int(c['source'])
            if origin!=chart.ID or int(c['denominator'])!=chart.DEN or not np.array_equal(c['nodes'],nodes):
                raise ValueError('incorrect returned registration')
    if len(pieces)!=incoming['retained_layers'] or not (pieces or patches):raise ArithmeticError('no resolved material change')
    if any(not combined.valid(a,guards) for a in patches):raise ArithmeticError('disk map does not preserve the returned endpoint witnesses')
    layers=combined.Clock(pieces,patches)
    if len(nodes)<2 or nodes[0]!=0 or nodes[-1]!=1 or np.any(np.diff(nodes)<=0):raise ValueError('invalid material times')
    shape=(25,29);sh2=(35,39);point=core.parent.points;basis=core.parent.geom.Basis
    def union(*x):return np.unique(np.vstack(x),axis=0)
    cap=Fraction(*ep['D_rational']);Kcap=np.nextafter(float(cap/10),np.inf)
    guards=[dict(q=g['q'],weights=g['weights'],sign=g['sign']) for g in guards]
    prices=combined.endpoint_prices(K,den,layers,chart.DEN,guards,cap)
    # Both inputs are genuine but may have different physical endpoints. Do not assume a transferred motion proof.
    for k,(g,z) in enumerate(zip(guards,prices)):
        if Fraction(*z['ratio'])>Fraction(3,10):continue
        q=union(point((49,53),.231),point((47,59),.529),np.vstack([x['q'] for x in guards+old_guards]))
        x=combined.physical(K,tk,den,q,0.,layers,nodes)[:,0]
        y=combined.physical(K,tk,den,q,1.,layers,nodes)[:,0]
        indexes,w=core.macros.search(x,y,g['sign'],float(cap))
        candidate=dict(q=q[indexes].tolist(),sign=g['sign'],weights=list(map(int,w)))
        fresh=combined.endpoint_prices(K,den,layers,chart.DEN,[candidate],cap)[0]
        if Fraction(*fresh['ratio'])>Fraction(*z['ratio']):guards[k],prices[k]=candidate,fresh
    if any(Fraction(*z['ratio'])<=Fraction(3,10) for z in prices):
        (out/OUT).write_text(json.dumps(dict(physical=physical.RUN,material=CHART_RUN,initial_pair_prices=prices,
                                            attempted_weights=guards,combined_endpoint_unresolved=True)))
        print('combined actual endpoints lack required two signed witnesses',prices,flush=True);return
    feet=json.loads((previous/'continuous_focal_and_double_normal_check_on_the_selected_endpoint_released_world.json').read_text())
    if feet['source']!=48916112820 or not feet['all_continuous']:raise ValueError('missing genuine prior contact positions')
    seen=set();carried=[]
    for z in sorted(feet['witnesses'],key=lambda x:-x['price']):
        ix=(z['knot'],z['kind'],z.get('sign',0))
        if ix not in seen:seen.add(ix);carried.append(z)
        if len(carried)>=128:break
    material=union(point((43,47),.339),point((41,47),.695))
    geo=union(point((47,53),.719),point((43,47),.421),[x['q'] for x in carried],[x['other'] for x in carried if 'other' in x])
    A=basis(point(shape,.317),*core.SH,1);C=basis(geo,*core.SH,2)
    T0=basis(material,*core.SH,1).jets(K[0].astype(float)/den)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    states=[]
    for t in np.unique(np.r_[tk[::7],tk[-1],nodes]):
        x=tangent.actual_packet(K,tk,t,tangent.moved_basis(material,t,layers,nodes),den)
        e=chart.extreme(x,W)[0]
        states.append(max(1-e[:,0].min(),e[:,1].max()-1))
    eps=max(.01,max(states)-.024)
    mask=np.ones(core.SH,bool)
    for g in guards:
        original=np.asarray(g['q']);terminal,_=combined.endpoint(original,layers,chart.DEN)
        pts=union(original,terminal,ep['terminal_pair'])
        mask.ravel()[np.unique(basis(pts,*core.SH,0).b[0].indices)]=False
    work,ties,origin,right,fd=tangent.collect(K,tk,den,material,C,A,shape,Kcap,eps,layers,nodes,guards,ep)
    origin,right,wfd,initial_wave=physical.extra_rows(K,tk,den,work,ties,origin,right,A,shape,carried,Kcap)
    D=dict(physical=physical.RUN,physical_sha=physical.HASH,chart_run=CHART_RUN,chart_sha=CHART_SHA,
           physical_choice=physical.CHOICE,chart_layers=len(layers),compact_disks=len(patches),rational_initial_endpoint=prices,
           signed=guards,registered_fd=fd,wave_fd=wfd,selected=None,computed=[])
    save=lambda:(out/OUT).write_text(json.dumps(D));save()
    unit=2**32;core.DEN=unit
    proposed=core.coupled_dual(K,tk,work,ties,origin,right,mask,(25,27),.0012,True,affine_weight=2.,world_den=den,smooth_fine=True)
    core.DEN=den;del work,ties,origin,right
    fields=[];keys=[[-1,0]];D['directions']=[];D['selection_tables']=[]
    for i,(field,meta) in enumerate(proposed):
        fields.append(field);D['directions'].append(meta)
        np.savez_compressed(out/('registered_world_delta_%d.npz'%i),controls=field,times=tk,denominator=unit,source=physical.RUN,chart=CHART_RUN)
        if den%unit:raise ValueError('old world denominators do not contain the physical direction grid')
        f=field.astype(np.int64)*(den//unit)
        gains,table=tangent.choose_gains(K,tk,f,den,material,geo,ep,guards,layers,nodes,range(0,321))
        keys.extend([i,v] for v in gains if np.any(field));D['selection_tables'].append(table);save()
    def world(k):
        i,n=keys[k]
        if i<0:return K,den
        nd=lcm(den,256*unit);Y=(nd//den)*K+n*(nd//(256*unit))*fields[i].astype(np.int64)
        if np.max(np.abs(Y))>=2**53:raise OverflowError('new world exceeds exact binary64 integer conversion')
        return Y,nd
    core.parent.cert.prepare()
    endpoints=[]
    for k in range(len(keys)):
        Y,nd=world(k);endpoints.append(tangent.exact_endpoint(Y,nd,ep,guards,layers,nodes,chart.DEN))
    D.update(keys=keys,endpoints=endpoints);save()
    mq=union(material,point((61,63),.157),point((59,65),.689),point((47,53),.843))
    gq=union(geo,point((61,67),.593),point((59,65),.813),point((53,59),.313))
    mt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,nodes,(nodes[:-1]+nodes[1:])/2,(np.arange(103)+.397)/103])
    gt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(109)+.317)/109,(np.arange(101)+.795)/101])
    peaks,ratios,worst,live=tangent.price_many(K,tk,den,fields,unit,keys,endpoints,layers,nodes,mq,gq,mt,gt)
    D.update(grid=[len(mt),len(mq),len(gt),len(gq)],sampled_prices=peaks.tolist(),ratios=ratios.tolist(),witnesses=worst,all_sampled=live)
    best=max(peaks[0,1])
    B2=basis(point(sh2,.483),*core.SH,1)
    for k in live:
        Y,nd=world(k);core.repair.DEN=core.parent.cert.DEN=nd
        ex,fail=core.price_carried_points(Y,tk,carried,endpoints[k],nd)
        row=dict(key=k,carried_peak=ex.tolist(),exact_overloads=fail)
        if max(ex)<1 and not fail:
            row['harmonic_area']=physical.offsets(Y,tk,nd,B2,sh2)
            if k and max(peaks[k,1])<best-1e-9:
                best=max(peaks[k,1]);D['selected']=k
                np.savez_compressed(out/PAR,controls=Y,times=tk,denominator=nd,source=physical.RUN,chart=CHART_RUN,choice=k)
        D['computed'].append(row);save()
    D.update(finished=True);save()
    print('actual positive clock and fully coupled physical return',keys,live,D['selected'],peaks[:,1].tolist(),flush=True)


if __name__=='__main__':main()
