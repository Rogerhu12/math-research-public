"""Measure the first remaining elliptic transition using the actual saved negative Cauchy state on either angular resolution."""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import ctx
import r938_follow_the_new_half_shoulder_cauchy_state_across_the_rest_of_its_first_strictly_negative_material_band as follow
import r938_enclose_the_common_pole_height_of_the_extended_shoulder_from_registered_clairaut_lengths_and_both_spatial_end_turns as endrun


def main(cfg,src,out):
    ctx.prec=128;op=cfg['operator']
    with np.load(src/op['parent_world']['name']) as z:
        fields={k:z[k] for k in ('parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights')}
        ex,q,ret=(float(z[k]) for k in ('extension','hyperbolic_q','return_at'))
    model=endrun.extended.Radius(endrun.profiles.Model(fields),ex,q,ret)
    end,sign=follow.negative_prefix(model,op['margin'])
    tail=SimpleNamespace(p=model.p,L=model.L,xh=end,rk=np.unique(np.r_[model.rk,end]))
    b,q,h,H,L=fields['parameters'][:5]
    doc=dict(sign=sign,prior_station=model.xh,levels=[],right=[],comparisons=[])
    def emit(name,value):print('RESTORED_NEGATIVE_PREFIX',name,json.dumps(value,allow_nan=False),flush=True)
    def save():(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    emit('sign',sign);save();both=[]
    pr=op['full_world'];p=src/pr['name']
    with np.load(p) as z:
        x=z['material_x_jet'][0];u=z['material_u_jet'][0]
        ids=np.flatnonzero((x>=model.xh)&(x<=end))
        sample=ids[::max(1,len(ids)//12000)]
        actual=z['material_six'][:,sample];wx=x[sample];wu=u[sample]
    for i,source in enumerate(op['ends']):
        obj=follow.Continue(model,src/source['name'],end,op['stations'][i],op['max_step'],op['cfl'])
        both.append(obj);N=len(obj.u)
        f=out/f'new-blended-negative-prefix-{N}.npz'
        np.savez_compressed(f,x=obj.history,u=obj.u,rho=obj.rho,rhot=obj.rhot,L=L,
            radial_position_velocity_acceleration=obj.raw,terminal_residual=obj.state,terminal_frame=obj.frame,
            previous_state_sha256=source['sha256'],original_world_sha256=op['parent_world']['sha256'],end=end)
        Y=obj.evaluate(wx,wu)
        err=np.linalg.norm(Y-actual,axis=-1)
        native=np.full(N,end);W=obj.evaluate(native,obj.u)
        rim=SimpleNamespace(X=W[0],T=W[1]/L,U=W[2],u=obj.u)
        record=dict(n=N,steps=obj.steps,max_cfl=obj.maxcfl,terminal=obj.stats[-1],
            maximum_gram=max(v['gram'] for v in obj.stats),maximum_curvature=max(v['k'] for v in obj.stats),
            restart_error=obj.restart_error,cartesian_region_against_world=err.max(axis=1).tolist(),
            position_witness=[float(wx[np.argmax(err[0])]),float(wu[np.argmax(err[0])])],interior_points=len(wx),
            object=dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        doc['levels'].append(record);save();emit('level',record)
        result=endrun.cut(tail,b,h,H,h*q,rim,np.array(op['slope_fractions'])*min(model.p(end)[0],model.p(1.)[0]),
                          1/.36,[float(H),1.58,1.66,1.79],op['angular_stride'][i],op['quadrature'][i],out,'new-'+str(N))
        doc['right'].append(result);save();emit('end',result)
    xr,ur=np.meshgrid(np.linspace(model.xh,end,15),2*np.pi*(np.arange(521)+.367)/521,indexing='ij')
    X=[z.evaluate(xr.ravel(),ur.ravel()) for z in both]
    diff=np.linalg.norm(X[0]-X[1],axis=-1).max(axis=1)
    doc['comparisons']=diff.tolist();save();emit('cross',doc['comparisons'])

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
