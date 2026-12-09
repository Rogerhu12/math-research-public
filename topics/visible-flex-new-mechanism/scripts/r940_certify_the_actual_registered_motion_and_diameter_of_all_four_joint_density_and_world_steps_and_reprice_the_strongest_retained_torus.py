"""Evaluate four distinct jointly varied physical torus endpoints directly and refine the largest retained fractional step."""
from pathlib import Path
import json
import numpy as np
from forward_bounds import I,box,linear,mob,normlast
from adaptive_actual_accepted_diameter import ReturnedEndpoint,Patches,sqrt_lower
from original_marked_feet import shear,inverse_points,signed_lower
from dense_genuine_contacts import ForwardTorus,grid,measure


class Endpoint(ReturnedEndpoint):
    def at(self,x):
        x=box(x);q=x+self.F.disp.at(x)+self.F.shift
        p=self.F.at(x)+self.S.at(q)
        u=mob(p,-self.ret)
        return self.scale*mob(linear(u,I(self.M.l.T,self.M.h.T)),self.ret)


class Foot:
    def __init__(self,f):
        self.disp=f.disp;self.shift=f.shift;self.qfirst=f.qfirst
    def at(self,x):return x


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    frame=np.load(p/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz')
    raw=np.load(p/'new-common-density-and-returned-physical-torus-direction.npz')
    desc=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    prices=json.loads((p/'whole-joint-nonlinear-physical-and-intrinsic-torus-results.json').read_text())
    base=[dict(np.load(p/f'forward-coordinates-and-all-composed-physical-endpoint-fields-{i}.npz')) for i in (0,1)]
    tags=np.array(desc['material_sites'])
    records=[];feet=[];details=[]
    for index in range(1,len(frame['steps'])):
        parent=prices['rows'][index]
        E=[Endpoint(frame,raw,base[i],index,i) for i in (0,1)]
        if not feet:
            for i,j in ((0,0),(1,-1)):
                target,der=shear(tags,frame['material_shear'][j].reshape(2,13))
                cj=E[i].F.positive_chart()
                q,err,lip=inverse_points(Foot(E[i].F),target,cj['minimum_lower'])
                feet.append(q);details.append([der,cj,err,lip])
        X=[e.at(q) for e,q in zip(E,feet)]
        engine=Patches(E[0]);upper=engine.evaluate()
        lower=float((I(sqrt_lower(engine.best))/engine.Q-2*engine.err).l)
        mark=[]
        for w in desc['measures']:
            ids=np.array(w['labels'],int);sg=int(w['sign'])
            v,eig=signed_lower(X[0][ids],X[1][ids],w['weights'],sg)
            mark.append([sg,v,float((I(v)/upper).l)])
        ew=E[1].at(base[1]['witness_raw_points']);ch=float(normlast(ew[0]-ew[1]).l)
        de=float(((I(ch)-upper)/2).l)
        r=float((I(upper)/10.).h)
        scl=r/(float(parent['cap'])/10)
        gg=(np.array(parent['geometry'])*scl).tolist()
        row=dict(index=index,step=float(frame['steps'][index]),metric=parent['registered_global_target_error'],
            diameter=[lower,upper],initial_diameter_pair_boxes=engine.levels,signed=mark,
            terminal_material_chord=ch,unmarked_lower=de,required_radius=r,
            coarse_geometry_at_required_radius=gg,inside_selected_cap=upper<=parent['cap'],
            intrinsic_pass=bool(parent['positive_controls']['curvature_and_positive_mass']['intrinsic_pass']))
        print('direct diameter and both material motions of one joint physical and metric torus step',row,flush=True)
        records.append(row)
    selected=[x for x in records if min(a[2] for a in x['signed'])>.30 and max(x['coarse_geometry_at_required_radius'])<1.
              and x['inside_selected_cap'] and x['intrinsic_pass'] and x['unmarked_lower']>0]
    picks=sorted(selected,key=lambda x:x['metric'])[:1]
    if not picks:picks=[min(records,key=lambda x:max(max(x['coarse_geometry_at_required_radius']),.3/min(a[2] for a in x['signed'])))]
    price=picks[0];F=ForwardTorus(p,price['index']);ts=np.sort(np.r_[F.t,(F.t[1:]+F.t[:-1])/2])
    r=price['required_radius'];z=grid(101,111,.371);rows=[]
    for t in ts:rows.append(measure(F,float(t),z,r)[0])
    ids=set(np.argsort([v['curvature'] for v in rows])[-7:])|set(np.argsort([v['ball_test_witness'] for v in rows])[-7:])
    z=grid(193,209,.213)
    fine=[measure(F,float(ts[i]),z,r)[0] for i in sorted(ids)]
    dp=dict(index=price['index'],step=price['step'],r=r,rows=rows,refined=fine,endpoint_tests=records)
    (out/'dense-interpolated-torus-contact-witnesses.json').write_text(json.dumps(dp,indent=2)+'\n')
    (out/'true-directed-signed-motions-and-diameters-of-each-joint-density-and-world-return.json').write_text(
        json.dumps(dict(physical_material_feet=details,rows=records),indent=2)+'\n')
    print('new joint field on refined actual torus contact grids',price['index'],price['step'],len(ts),len(fine),
        max(v['curvature'] for v in rows+fine),max(v['ball_test_witness'] for v in rows+fine),flush=True)


if __name__=='__main__':main()
