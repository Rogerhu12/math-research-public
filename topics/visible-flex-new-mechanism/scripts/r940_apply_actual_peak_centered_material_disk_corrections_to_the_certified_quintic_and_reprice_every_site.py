"""Correct the actual high-strain regions of a certified torus by periodic material disk maps."""
from pathlib import Path
import json, time, os
from fractions import Fraction
import numpy as np
import attained_both_positive_material_layers as chart
import certified_changed_label_positions as rigorous
import compact_metric_identity_patches as local
from bound_free_endpoint_chart_before_compact_patches import ID,ZIP,MEMBER

OUT='actual_periodic_peak_disk_changes_of_the_certified_quintic_registration.json'


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,tk,ep,_,pick,ref=chart.load_world(p,chart.ID,chart.ZIP);den=chart.repair.DEN
    old=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    if old['physical_world']!=chart.ID or old['physical_zip']!=chart.ZIP or old['world_choice']!=pick or old['reference']!=ref:
        raise ValueError('wrong physical world for the returned endpoint-free chart')
    print('directed parent strain witnesses on the actual returned chart',old.get('initial_rational_strain_witnesses'),[s.get('accepted_rational_strain_witnesses') for s in old.get('steps',[]) if s.get('accepted_rational_strain_witnesses')],flush=True)
    nodes=np.asarray(old['nodes']);guards=old['guards'];layers=[]
    if old['retained_layers']:
        with np.load(p/MEMBER,allow_pickle=False) as z:
            if int(z['world_source'])!=chart.ID or int(z['physical_choice'])!=pick or int(z['denominator'])!=chart.DEN or not np.array_equal(z['nodes'],nodes):
                raise ArithmeticError('different stored chart')
            layers=list(z['layers'].copy())
    if len(layers)!=old['retained_layers'] or any(np.any(c[0]) or min(chart.diagonal_bound(c))<=0 for c in layers):raise ValueError('invalid returned material maps')
    cap=Fraction(*ep['D_rational']);signs=rigorous.end_prices(K,den,layers,chart.DEN,guards,cap)
    if any(Fraction(*z['ratio'])<=Fraction(3,10) for z in signs):raise ArithmeticError('incoming true endpoint movement not recovered')
    pts=chart.parent.points
    q=np.unique(np.vstack((pts((67,71),.341),pts((61,67),.784),pts((47,53),.213),pts((43,47),.513),pts((29,31),.773))),axis=0)
    times=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(117)+.426)/117,(np.arange(127)+.19)/127,
                       (np.arange(59)+.283)/59,nodes])
    initial=chart.parent.geom.Basis(q,*chart.SH,1).jets(K[0].astype(float)/den)[:,1:3]
    wh=np.linalg.inv(np.linalg.cholesky(initial@initial.swapaxes(1,2)))
    def tang(q,t,a):
        y,J=local.observe(q,t,a);return J@chart.physical_jet(K,tk,den,y,t,layers,nodes,1)[:,1:3]
    def values(T,W):
        z=W@T;e=np.linalg.eigvalsh(z@z.swapaxes(1,2));return np.stack((1-e[:,0],e[:,1]-1),axis=1)
    now=np.lib.format.open_memmap('actual_registered_peaks.npy',mode='w+',dtype='<f8',shape=(len(times),len(q),2))
    for it,t in enumerate(times):now[it]=values(tang(q,t,[]),wh)
    def peaks():return np.maximum(0,now.max((0,1))).tolist()
    base=peaks();body=[];S=dict(source=ID,zip=ZIP,physical=chart.ID,reference=ref,knots=nodes.tolist(),grid=[len(times),len(q)],
        initial_positive_material_layers=len(layers),signed=signs,baseline=base,steps=[],patches=[],finished=False)
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    limit=float(os.environ['BOUR_SCIENCE_START'])+319*60
    def list_hot():
        heat=now.max(2);top=np.argpartition(heat,-18,axis=1)[:,-18:]
        v=[(heat[i,j],i,j) for i,a in enumerate(top) for j in a if heat[i,j]>.885*max(base)]
        return sorted(v,reverse=True)
    def design(hot,r,wid,g,both):
        pack=[]
        for e,j,k in hot:
            t=times[j];x=q[k]
            if any(abs(t-a['time'])<.62*a['time_radius'] and np.linalg.norm((x-a['q']+.5)%1-.5)<.62*a['radius'] for a in pack):continue
            u=tang(x[None],t,body)[0];z=local.make(x,t,u,initial[k],r,wid,g,guards)
            if z is None and t+wid>1 and t<1:
                z=local.make(x,t,u,initial[k],r,min(wid,float(1-t)),g,guards)
            if z is None:
                marks=np.vstack([a['q'] for a in guards]);seps=np.linalg.norm((x-marks+.5)%1-.5,axis=1)
                keep=seps[seps>1e-12];rr=min(r,.98*min(keep,default=r))
                if rr>1/800:z=local.make(x,t,u,initial[k],rr,wid,g,guards)
            if z is None:continue
            pack.append(z)
            if len(pack)>=both:break
        return pack
    def touched(t,pack):
        flag=np.zeros(len(q),bool)
        for a in pack:
            if abs(t-a['time'])<a['time_radius']:
                delta=q-a['q'];delta-=np.rint(delta)
                flag|=(delta*delta).sum(1)<a['radius']**2
        return flag
    def test(pack,bound,commit=False):
        z=np.zeros(2);worst=None
        for i,t in enumerate(times):
            hit=touched(t,pack)
            if hit.any():
                v=values(tang(q[hit],t,pack+body),wh[hit]);outside=now[i,~hit]
                row=np.maximum(v.max(0),outside.max(0) if len(outside) else -np.inf)
                if commit:now[i,hit]=v
            else:row=now[i].max(0)
            if max(row)>max(z):worst=i
            z=np.maximum(z,row)
            if not commit and (max(z)>=bound or time.time()>=limit):return False,z.tolist(),i+1
        return True,z.tolist(),worst
    for step in range(7):
        if time.time()+220>limit:break
        hot=list_hot();record=dict(before=base,bank=[]);S['steps'].append(record);save();best=max(base);winner=None
        for r,width,g,count in ((.044,.082,.13,36),(.076,.15,.09,30),(.11,.21,.0625,32),(.035,.055,.0625,48),
                               (.060,.098,.032,46),(.092,.157,.024,40),(.044,.078,.016,64),(.086,.131,.01,48)):
            if time.time()+70>limit:break
            pack=design(hot,r,width,g,count)
            if not pack:continue
            ok,z,w=test(pack,best-2e-10)
            record['bank'].append(dict(shape=[r,width,g,count],actual_patches=pack,full=ok,observed=z,where=w));save()
            if ok and max(z)<best-2e-10:best=max(z);winner=(len(record['bank'])-1,pack)
        if winner is None:break
        i,pack=winner;ok,price,where=test(pack,np.inf,True)
        if not ok:raise ValueError('incomplete accepted material comparison')
        body=pack+body;base=peaks()
        if max(base)>best+2e-9:raise ArithmeticError('incremental and fresh complete bank disagree')
        record.update(winner=i,after=base,max_time=float(times[where]));S.update(patches=body,final=base);save()
        print('accepted actual compact material packet',step,len(pack),base,flush=True)
    S.update(finished=True,final=base);save()
    print('all positive exact mark-preserving registered patches',S['grid'],S['baseline'],base,len(body),flush=True)


if __name__=='__main__':main()
