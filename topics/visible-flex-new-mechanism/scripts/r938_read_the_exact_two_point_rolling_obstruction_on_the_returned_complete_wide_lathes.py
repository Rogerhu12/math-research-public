"""Read exact finite Cartesian boxes around paid whole-bridge latitude positions.

A target's actual rotation-invariant metric and lower reach are hypotheses.
Where the radius is derived from an antipodal pair, those two displaced-point
boxes are explicit additional hypotheses with their own material labels.
"""
import argparse
import hashlib
import json
from fractions import Fraction as Q
import time
import traceback
from pathlib import Path

import numpy as np
import r938_verify_a_latitude_shape_obstruction_on_positive_width_cartesian_twojet_boxes as rat


def sha(path):
    raw=path.read_bytes()
    return dict(name=path.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def checked(root,obj):
    p=root/obj['name']
    if sha(p)!=obj:raise ValueError('Incorrect returned member '+obj['name'])
    return p


def exact_diameter(X,position_error):
    # Two actual labels, centered here at +/-X, regardless of whether a
    # future sphere itself is centrally symmetric. Cubes have radius sqrt(3)d.
    box=rat.vec(X,rat.I.rational(0))
    n=rat.square(box).root()
    a=rat.I.rational(position_error);rd=rat.I.rational(3).root()*a
    return Q(2*(n.lo-rd.hi),rat.B)


def rows_of(files,root,queries):
    sources=[]
    for i,f in enumerate(files):
        with np.load(checked(root,f),allow_pickle=False) as z:
            t=z['t'];su=z['source_u'] if 'source_u' in z else z['u']
            th=z['material_theta'] if 'material_theta' in z else np.broadcast_to(su,(len(t),len(su)))
            X=z['X'];U=z['Xu'];UU=z['Xuu']
            # The source and material angles may differ on the new bridge.
            # X,U,UU are all the same actual position read in material theta.
            r2=np.einsum('tuc,tuc->tu',X,X);ia,ja=np.unravel_index(r2.argmax(),r2.shape)
            ax=dict(layout=i,t=float(t[ia]),source_u=float(su[ja]),material_theta=float(th[ia,ja]),
                    X=X[ia,ja].tolist(),squared_radius=float(r2[ia,ja]))
            ids=np.unique([np.argmin(abs(t-v)) for v in queries])
            piece=[(float(t[j]),su,th[j],X[j],U[j],UU[j]) for j in ids]
            sources.append((piece,ax))
    D=max((x[1] for x in sources),key=lambda ax:ax['squared_radius'])
    result=[];done=set()
    for t0 in queries:
        near=min((entry[0] for data,_ in sources for entry in data),key=lambda ti:abs(ti-t0))
        if near in done:continue
        done.add(near)
        groups=[(i,entry) for i,(rows,_) in enumerate(sources) for entry in rows if entry[0]==near]
        lab=[];parts=[]
        for i,(_,su,th,X,U,UU) in groups:
            lab.append(np.column_stack((np.full(len(su),i),su,th)))
            parts.append((X,U,UU))
        labels=np.vstack(lab);order=np.argsort(np.mod(labels[:,2],2*np.pi),kind='stable')
        labels=labels[order];ang=np.mod(labels[:,2],2*np.pi)
        keep=np.r_[True,np.diff(ang)>1e-12]
        arrays=[np.vstack([p[k] for p in parts])[order][keep] for k in range(3)]
        result.append((near,labels[keep],arrays))
    return result,D


def output_data(out,name,labels,jets):
    file=out/name
    np.savez_compressed(file,labels=labels,X=jets[0],Xu=jets[1],Xuu=jets[2],
                        label_columns=['source_layout','source_angle','material_angle'])
    return sha(file)


def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    doc=dict(status='entered',objects=[],PDE=0,old_fits=0,new_fits=0,third_derivatives=0);start=time.perf_counter_ns()
    def save():
        doc['contained_ns']=time.perf_counter_ns()-start
        path=out/'summary.tmp';path.write_text(json.dumps(doc,allow_nan=False)+'\n');path.replace(out/'summary.json')
    try:
        for pin in cfg['parents']:
            root=a.input/pin['tag'];data=json.loads(checked(root,pin['summary']).read_bytes())
            if pin['format']=='trace':
                old=next(c for c in data['cases'] if c['name']=='43-with-refined-disk')
                files=old['exported_maps'];geom=old['geometry'];maxk=geom['k'][1][1]
                curve=old['largest_fixed_ring_lower'][0];shared=old['common'][1]
            else:
                dd=data['final'];files=dd['files'];maxk=dd['k'][1][1] if dd['k'][1] is not None else None
                curve=dd['fixed_latitude_order_two_lower'][1];shared=dd['common'][1]
            if files!=pin['maps']:raise ValueError('Full paid layouts changed')
            queries=[x for x in [curve,maxk,shared,*cfg['stations']] if x is not None]
            rows,D=rows_of(files,root,queries)
            obj=dict(tag=pin['tag'],source_run=pin['run'],D_pair=D,rings=[])
            doc['objects'].append(obj);save()
            for j,(ti,labels,J) in enumerate(rows):
                case=dict(t=ti,count=len(labels),input=output_data(out,f"{pin['tag']}-ring-{j}.npz",labels,J),
                          candidates=[])
                obj['rings'].append(case);save()
                for rad in cfg['radius_scenarios']:
                    for eps in cfg['cartesian_boxes']:
                        if rad=='actual_antipodes':
                            diam=exact_diameter(D['X'],eps[0]);r=diam/10
                        else:r=Q(rad)
                        if r<=0:raise ValueError('Vacuous required radius')
                        n=len(labels);shifts=list(cfg['index_separations'])+[n//8,n//6,n//4,n//3,n//2]
                        result=rat.verify(*J,r,eps,shifts,cfg['slope_cells'],cfg['pair_budget'])
                        f=out/f"{pin['tag']}-ring-{j}-check-{len(case['candidates'])}.json"
                        f.write_text(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n')
                        case['candidates'].append(dict(radius=str(r),radius_scenario=rad,box=eps,status=result['status'],
                          unresolved=result.get('unresolved'),single_chord_cells=sum(v['status']=='single physical chord' for v in result['cells']),
                          graph_cells=sum(v['status']=='inconsistent sign graph' for v in result['cells']),evidence=sha(f)))
                        save()
        doc['status']='complete';doc['scope']='Exact binary/rational centered boxes are the inputs. A positive-width obstruction concerns any exact C2 target satisfying these position, first- and second-material-derivative boxes and the displayed lower reach. The actual-antipodes scenario also requires the two antipodal material position boxes. No enclosure of an unregistered continuous parent is assumed. An unresolved test is not an existence result.';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
