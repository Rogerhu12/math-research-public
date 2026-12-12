"""Select certified physical changes on disjoint time intervals whose boundary control nets agree exactly."""
from pathlib import Path
from fractions import Fraction
from math import isqrt,lcm
import json
import os
import time
import subprocess
import numpy as np
import attained_dyadic_world_continuous_verifier as check
import registered_world_tangents as tangent
import combined_positive_material_clock as mat
import attained_both_positive_material_layers as chart
import attained_two_direction_solver as core
import actual_graph_world as graph
from bound_actual_positive_clock_and_physical_world import CHART_RUN,CHART_DATA,CHART_MEM
from spliced_graph_and_certified_starting_world import BASE_RUN,BASE_SHA,BASE_NET,BASE_GEOM,GRAPH_GEOM,BASE_CHOICE

OUT='certified_splicing_of_actual_physical_knot_intervals_with_a_common_endpoint_world.json'
PAR='complete_globally_covered_registered_physical_world_after_temporal_splicing.npz'
GAIN=np.array([0,1,2,4,8,12,16],dtype=np.int64)


def load(p):
    Y,tk,yd,ye,_,_,meta=graph.restore(p)
    with np.load(p/BASE_NET,allow_pickle=False) as z:
        if int(z['choice'])!=BASE_CHOICE or not np.array_equal(z['times'],tk):raise ValueError('incompatible base time net')
        K=z['controls'].copy();kd=int(z['denominator'])
    cert=json.loads((p/BASE_GEOM).read_text());fails=json.loads((p/GRAPH_GEOM).read_text())
    if (cert['source'],cert['zip'])!=(BASE_RUN,BASE_SHA) or not cert['all_continuous'] or cert['strict_failures'] or cert['selected'][1]!=BASE_CHOICE:
        raise ValueError('wrong continuously certified starting geometry')
    if (fails['source'],fails['zip'])!=(graph.RUN,graph.HASH) or not fails['finished'] or fails['strict_failures']!=4:
        raise ValueError('wrong moving rational foot failures')
    cap=Fraction(*ye['D_rational']);low=Fraction(*ye['D_lower_rational'])
    if Fraction(*cert['radius_upper'])*10!=cap or Fraction(*fails['radius_upper'])*10!=cap or Fraction(*cert['radius_necessary'])*10!=low:
        raise ValueError('different physical rolling radii')
    den=lcm(kd,yd)
    if max(kd,yd)!=den or den&(den-1):raise ValueError('incompatible dyadic denominators')
    K*=den//kd;Y*=den//yd
    if max(np.max(np.abs(K)),np.max(np.abs(Y)))>=2**53 or np.any(K[0]!=Y[0]):raise ValueError('initial physical image changed')
    d=Y-K;del Y
    D=json.loads((p/CHART_DATA).read_text())
    base=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    nodes=np.asarray(base['nodes']);guards=base['guards']
    with np.load(p/CHART_MEM,allow_pickle=False) as z:
        if int(z['denominator'])!=chart.DEN or not np.array_equal(z['nodes'],nodes):raise ValueError('wrong shear inputs')
        layers=z['layers'].copy()
    if len(layers)!=base['retained_layers'] or any(np.any(c[0]) or min(chart.diagonal_bound(c))<=0 for c in layers) or not all(mat.valid(a,guards) for a in D['patches']):
        raise ValueError('uncertified material registration')
    return K,d,tk,den,mat.Clock(list(layers),D['patches']),nodes,guards,ye,cert,fails


def rounding(d,n):
    q,r=np.divmod(int(n)*d,16)
    return q+((r>8)|((r==8)&((q%2)==1)))


def end(K,layers,guards,ep,den):
    cap=Fraction(*ep['D_rational'])
    z=mat.endpoint_prices(K,den,layers,chart.DEN,guards,cap)
    core.parent.cert.DEN=den
    x,y=[core.parent.cert.exact_point(K[-1],v) for v in ep['terminal_pair']]
    d=sum((a-b)**2 for a,b in zip(x,y));u=10**12
    img=(Fraction(isqrt(d.numerator*u**2//d.denominator),u)-cap)/2
    return dict(valid=bool(img>0 and all(Fraction(*v['ratio'])>Fraction(3,10) for v in z)),
                D_rational=ep['D_rational'],D_lower_rational=ep['D_lower_rational'],D_lower_witness=ep['D_lower_witness'],
                terminal_pair=ep['terminal_pair'],signed=[v['ratio'] for v in z],image=[img.numerator,img.denominator])


def prices(K,time,den,layers,nodes,guards,groups,edge_group,delta):
    q=core.parent.points;theta=2*np.pi*(np.arange(19)+.251)/19;c=np.c_[np.cos(theta),np.sin(theta)]
    Q=np.unique(np.vstack([q((67,71),.523),q((61,67),.817),q((51,57),.111),*(np.asarray(g['q']) for g in guards),
              *((np.asarray(g['q'])+s*g['radius']*c)%1. for g in layers.patches for s in (0,.4,.73,.91))]),axis=0)
    t=np.unique(np.r_[time,(time[1:]+time[:-1])/2,nodes,(np.arange(121)+.253)/121,(np.arange(109)+.849)/109])
    B=core.parent.geom.Basis(Q,*core.SH,1);k0=B.jets(K[0].astype(float)/den)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(k0@k0.swapaxes(1,2)))
    peaks=np.zeros((len(groups)+1,len(GAIN),2));counts=np.zeros(len(groups)+1,np.int64)
    for u in t:
        j,h=chart.at(u,time);g=edge_group[j];slot=g+1;counts[slot]+=1
        B=tangent.moved_basis(Q,u,layers,nodes)
        base=W@B.jets(((1-h)*K[j]+h*K[j+1])/den)[:,1:3]
        for a in range(len(GAIN) if g>=0 else 1):
            z=base
            if g>=0 and a:
                n=GAIN[a];df=(1-h)*delta.get((int(n),j),0.)+h*delta.get((int(n),j+1),0.)
                z=base+W@B.jets(df/den)[:,1:3]
            T=z@z.swapaxes(1,2);trace=T[:,0,0]+T[:,1,1];gap=np.hypot(T[:,0,0]-T[:,1,1],2*T[:,0,1])
            bound=[1.-.5*np.min(trace-gap),.5*np.max(trace+gap)-1.]
            peaks[slot,a]=np.maximum(peaks[slot,a],bound)
    peaks[0]=peaks[0,0]
    if min(counts)<=0:raise ArithmeticError('time pricing did not visit all intervals')
    return peaks,counts.tolist(),[len(t),len(Q)]


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,d,tk,den,layers,tn,guards,ep,cert,bad=load(p);check.DEN=den;check.OUT=o
    cap=Fraction(*ep['D_rational'])/10;low=Fraction(*ep['D_lower_rational'])/10
    ids=np.flatnonzero(np.any(d!=0,axis=(1,2,3)))
    if not len(ids) or ids[0]<=0:raise ArithmeticError('missing noninitial changed physical time support')
    groups=[a.tolist() for a in np.split(ids,np.flatnonzero(np.diff(ids)!=1)+1)]
    edge_group=np.full(len(tk)-1,-1,np.int64)
    for g,nodes in enumerate(groups):
        E=np.arange(nodes[0]-1,min(len(tk)-1,nodes[-1]+1))
        if np.any(edge_group[E]>=0):raise ArithmeticError('temporal intervals not disjoint')
        edge_group[E]=g
    delta={(int(n),int(j)):rounding(d[j],n) for n in GAIN[1:] for j in ids}
    peaks,count,grid=prices(K,tk,den,layers,tn,guards,groups,edge_group,delta)
    work=K.copy()
    witnessed=[x for x in bad['witnesses'] if x.get('true_failure')]
    if any(edge_group[x['knot']]<0 for x in witnessed):raise ValueError('a supposed failure is on an identical certified slab')
    S=dict(source=graph.RUN,base=BASE_RUN,base_sha=BASE_SHA,chart=CHART_RUN,grid=grid,groups=groups,
           gains=GAIN.tolist(),counts=count,prices=peaks.tolist(),true_input_failures=witnessed,trials=[],
           inherited_cells=int(np.sum(edge_group<0)),finished=False)
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    # The existing verifier emits its native executable even when the requested slab set is empty.
    deadline=int(os.environ['BOUR_SCIENCE_START'])+319*60
    check.prove(K,ep,[],deadline,{},lambda:None)
    stats=o/'continuous-new-full-step-slab-counts.txt';binary=o/'world-time-spline-sites.bin';tag=2**32
    with binary.open('wb') as f:
        for v in K:(v.astype('<f8')/den).tofile(f)
    selected=np.zeros(len(groups),np.int64);allpassed={};ends={}
    try:
        for g,ids_g in enumerate(groups):
            edges=np.flatnonzero(edge_group==g).tolist()
            # A true global bottleneck is bounded by the maximum of independently verified disjoint intervals.
            order=sorted(range(len(GAIN)),key=lambda a:(max(peaks[g+1,a]),sum(peaks[g+1,a]),-int(GAIN[a])))
            for a in order:
                n=int(GAIN[a])
                if not n or time.time()>deadline-120:break
                row=dict(group=g,gain=n,edges=edges,proved=[]);S['trials'].append(row)
                work[ids_g]=K[ids_g]+np.stack([delta[n,j] for j in ids_g])
                if np.max(np.abs(work[ids_g]))>=2**53:raise ValueError('inexact integer controls')
                if ids_g[-1]==len(tk)-1:
                    proof=end(work,layers,guards,ep,den);ends[n]=proof
                    if not proof['valid']:row['endpoint_failure']=True;save();continue
                rejects=[]
                for rec in witnessed:
                    if rec['knot'] not in edges:continue
                    z={k:v for k,v in rec.items() if k not in ('true_failure','cap_failure','working_lower','necessary_lower','unit')}
                    check.confirm(work,z,cap,low)
                    if z.get('cap_failure'):rejects.append(z)
                if rejects:row['failing_contacts']=rejects;save();continue
                with binary.open('r+b') as f:
                    for j in ids_g:
                        f.seek(j*K[0].size*8);(work[j].astype('<f8')/den).tofile(f)
                for j in sorted(edges,key=lambda j:-max((u['price'] for u in bad['witnesses'] if u['knot']==j),default=0.)):
                    if time.time()>deadline-100:break
                    Path('chosen-full-step-slabs.txt').write_text(f'{j} {tag}\n')
                    remaining=max(1,deadline-time.time()-40.)
                    try:subprocess.run(['./c4reach',str(ep['D_rational'][0]),str(ep['D_rational'][1])],check=True,timeout=remaining)
                    except subprocess.TimeoutExpired:break
                    r=list(map(int,stats.read_text().splitlines()[-1].split()))
                    if r[:2]!=[j,tag]:raise ArithmeticError('wrong slab label')
                    if r[5] or r[-1]:row['unresolved']=r;break
                    row['proved'].append(r)
                save()
                if len(row['proved'])==len(edges):
                    selected[g]=a;allpassed[g]=n;break
            n=int(GAIN[selected[g]])
            for j in ids_g:work[j]=K[j]+(delta[n,j] if n else 0)
            print('physical interval',g,ids_g[0],ids_g[-1],'certified gain',n,peaks[g+1,selected[g]],flush=True)
    finally:binary.unlink(missing_ok=True)
    epnew=end(work,layers,guards,ep,den)
    if not epnew['valid'] or np.any(work[0]!=K[0]):raise ArithmeticError('invalid actual endpoint')
    price=np.max(np.vstack([peaks[0,0],*[peaks[g+1,a] for g,a in enumerate(selected)]]),axis=0)
    baseprice=peaks[:,0].max(axis=0);changed=[j for j,g in enumerate(edge_group) if int(g) in allpassed]
    if set(cert['certified_slabs'])!=set(range(len(tk)-1)) or any(edge_group[j]<0 for j in changed):raise ArithmeticError('incomplete parent cover')
    S.update(finished=True,selected=[int(GAIN[i]) for i in selected],changed_slabs=changed,
             inherited_full_slabs=len(tk)-1-len(changed),all_continuous=True,endpoint=epnew,baseline=baseprice.tolist(),actual_price=price.tolist())
    save();np.savez_compressed(o/PAR,source=graph.RUN,base=BASE_RUN,chart=CHART_RUN,denominator=den,times=tk,
                              controls=work,groups=edge_group,selected=S['selected'])
    print('complete certified physical splice',grid,len(changed),len(tk)-1-len(changed),baseprice,price,
          'signed',[float(Fraction(*v)) for v in epnew['signed']],
          'image',float(Fraction(*epnew['image'])),flush=True)


if __name__=='__main__':main()
