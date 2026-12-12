"""Continue the returned material fitted world, freeing all terminal labels under true two-sign witnesses."""
from pathlib import Path
from fractions import Fraction
import json, os, time
import numpy as np
import attained_both_positive_material_layers as chart
import certified_changed_label_positions as bounds
import actual_rational_signed_end_witnesses as macros
from returned_positive_chart_on_the_certified_two_end_world import SEED,SEED_ZIP

OUT='released_terminal_material_labels_on_the_certified_two_end_physical_torus.json'
PAR='positive_chart_layers_and_unfrozen_endpoint_witnesses_on_the_second_torus.npz'


def can_certify(prices,cap):
    return all(Fraction(*z['absolute'])>3*cap/10 for z in prices)


def actual_marks(K,tk,den,layers,nodes,guards,cap):
    result=list(guards)
    prices=bounds.end_prices(K,den,layers,chart.DEN,guards,cap)
    if can_certify(prices,cap):return result,prices
    # A weak old witness is not an intrinsic failure. Try fresh weights and labels on the same actual endpoints.
    make=chart.parent.points
    q=np.unique(np.vstack([make((35,41),.451),make((43,47),.727),make((51,53),.179),
                           *[g['q'] for g in guards]]),axis=0)
    x=chart.physical_jet(K,tk,den,q,0.,layers,nodes,1)[:,0]
    y=chart.physical_jet(K,tk,den,q,1.,layers,nodes,1)[:,0]
    for i,(g,old) in enumerate(zip(guards,prices)):
        if Fraction(*old['absolute'])>3*cap/10:continue
        indices,w=macros.search(x,y,g['sign'],float(cap))
        alt=dict(sign=g['sign'],weights=list(map(int,w)),q=q[indices].tolist())
        new=bounds.end_prices(K,den,layers,chart.DEN,[alt],cap)[0]
        if Fraction(*new['absolute'])>Fraction(*old['absolute']):result[i]=alt;prices[i]=new
    return result,prices


def registered_witnesses(K,tk,den,layers,nodes,price):
    result=[]
    for side,foot in enumerate(price['feet']):
        if foot is None:continue
        t,*q=foot;pts=np.array([q])
        F=chart.physical_jet(K,tk,den,pts,t,layers,nodes,1)
        T=chart.parent.geom.Basis(pts,*chart.SH,1).jets(K[0].astype(float)/den)[:,1:3]
        W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        _,v=chart.extreme(F,W)
        result.append(bounds.exact_registered_lower(K,tk,den,layers,nodes,chart.DEN,foot,side,v[0,side]))
    return result


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,ep,_,pick,ref=chart.load_world(p,chart.ID,chart.ZIP);den=chart.repair.DEN
    previous=json.loads((p/chart.OUT).read_text())
    if (previous['source'],previous['source_zip'],previous['selected_world'],previous['reference'])!=(chart.ID,chart.ZIP,pick,ref):
        raise ValueError('different source for the material return')
    nodes=np.array(previous['nodes']);guards=previous['signed'];cap=Fraction(*ep['D_rational'])
    layers=[]
    if previous.get('retained_layers',0):
        with np.load(p/chart.PAR,allow_pickle=False) as z:
            if int(z['denominator'])!=chart.DEN or int(z['source'])!=chart.ID or int(z['world_choice'])!=pick or not np.array_equal(z['nodes'],nodes):
                raise ArithmeticError('different material clock or knots')
            layers=list(z['layers'].copy())
        if len(layers)!=previous['retained_layers']:raise ArithmeticError('incomplete incoming layers')
    if any(np.any(c[0]) or min(chart.diagonal_bound(c))<=0 for c in layers):
        raise ArithmeticError('missing positive frozen-initial material map')
    initial=actual_marks(K,tk,den,layers,nodes,guards,cap)
    if not can_certify(initial[1],cap):raise ArithmeticError('incoming signed movements not recovered')
    guards=initial[0];make=chart.parent.points
    fq=np.unique(np.vstack([make((67,71),.341),make((61,67),.784),make((47,53),.213),make((29,31),.773)]),axis=0)
    ft=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(119)+.67)/119,(np.arange(127)+.19)/127,
                      (np.arange(59)+.283)/59])
    cq=np.unique(np.vstack([make((41,43),.637),make((43,47),.261)]),axis=0)
    ct=np.unique(np.r_[nodes,tk[::5],(tk[:-1]+tk[1:])[::7]/2,(np.arange(57)+.385)/57])
    train=np.unique(np.vstack([make((43,47),.321),make((37,41),.978)]),axis=0)
    baseline=chart.full_price(K,tk,den,layers,nodes,fq,ft);base=baseline
    S=dict(source=SEED,source_zip=SEED_ZIP,physical_world=chart.ID,world_choice=pick,physical_zip=chart.ZIP,
           reference=ref,nodes=nodes.tolist(),baseline=base,endpoint=ep,prior_layers=len(layers),guards=guards,
           signs=initial[1],steps=[],finished=False,grids=[len(ft),len(fq)])
    S['initial_rational_strain_witnesses']=registered_witnesses(K,tk,den,layers,nodes,baseline)
    save=lambda:(out/OUT).write_text(json.dumps(S));save()
    deadline=int(os.environ['BOUR_SCIENCE_START'])+319*60
    for step in range(4):
        if time.time()+500>deadline:break
        tt=[v[0] for v in base['feet'] if v];pt=[v[1:] for v in base['feet'] if v]
        train=np.unique(np.vstack([train,pt]),axis=0)
        fields,meta,fd=chart.propose(K,tk,den,layers,nodes,guards,train,tt,release_marks=True,diameter=float(cap))
        rec=dict(proposals=meta,fd=fd,trials=[]);S['steps'].append(rec);save()
        if fields:np.savez_compressed(out/('terminally_free_material_programs_%d.npz'%step),nodes=nodes,programs=np.array([v for v,_ in fields]))
        pool=[]
        for v,i in fields:
            for gain in (16,8,4,2,1):
                f=np.rint(chart.DEN*gain*v/16).astype(np.int64);lower=chart.diagonal_bound(f)
                if min(lower)<=0 or not np.any(f) or np.any(f[0]):continue
                proposed=[f,*layers]
                g,z=actual_marks(K,tk,den,proposed,nodes,guards,cap)
                row=dict(program=i,gain=gain,diagonal_lower_numerators=lower,marks=z)
                rec['trials'].append(row)
                if not can_certify(z,cap):continue
                co=chart.full_price(K,tk,den,proposed,nodes,cq,ct,deadline=deadline)
                row['screen']=co
                if not co['complete']:break
                pool.append((max(co['sides']),len(rec['trials'])-1,f,g,z))
        best=max(base['sides']);winner=None
        for _,i,f,g,z in sorted(pool,key=lambda x:x[:2]):
            if time.time()>deadline:break
            r=chart.full_price(K,tk,den,[f,*layers],nodes,fq,ft,limit=best-1e-9,deadline=deadline)
            rec['trials'][i]['actual']=r;save()
            if r['complete'] and max(r['sides'])<best-1e-9:
                winner=(i,f,g,z,r);best=max(r['sides'])
                np.savez_compressed(out/PAR,source=SEED,world_source=chart.ID,layers=np.asarray([f,*layers]),
                                    denominator=chart.DEN,nodes=nodes,physical_choice=pick)
                S.update(guards=g,signs=z,retained_layers=len(layers)+1,final=r);rec['selected']=i;save()
        if winner is None:break
        _,f,guards,z,base=winner;layers.insert(0,f)
        rec['accepted_rational_strain_witnesses']=registered_witnesses(K,tk,den,layers,nodes,base);save()
        print('new freely moving material labels and complete positive map',step,base['sides'],z,flush=True)
    S.update(finished=True,retained_layers=len(layers),final=base);save()
    print('released-label full registered torus tensor',S['grids'],baseline['sides'],base['sides'],len(layers),S['signs'],flush=True)


if __name__=='__main__':main()
