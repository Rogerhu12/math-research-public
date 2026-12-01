"""Trace every load to the prescribed terminal chord, retaining the actual controls and complete intervening family."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.optimize import brentq
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT,D_UPPER,MARKS
from r935_regular_transverse_material_charts_on_both_stadium_poles import FullMesh
from r935_fit_both_coordinate_spheremaps_and_three_dimensional_fields_on_a_fixed_stadium import native,score
from r935_continue_the_witness_chord_in_a_common_rigid_frame import ChordWorld,INITIAL,INCREMENT,restored_direction
from r935_predict_and_correct_a_material_chord_on_the_full_closed_sphere import propose,blend,all_segment_grams,pole_report


def small(r):return {k:v for k,v in r.items() if k not in ('phases','short_long_partners')}


def exact_marker_velocities(W,q):
    # Constant terms from interpolating the two witness values cancel in each difference.
    # All solitary marked centers lie in the constant lower plateau, where all last twelve fields vanish.
    Q=Fraction
    def dy(x):return Q.from_float(float(x))
    def evaluate(points,canonical):
        h=Q(257,500) if canonical else dy(HEIGHT);z=-h
        def fields(x,y):
            a=x/2;b=y/2;c=z/h if canonical else z*dy(1./HEIGHT)
            row=[a,b,a*b,a*c,b*c,a*a,b*b,c*c]
            for f in ((1+c)/2,(1-c)/2):
                row.extend((f*a,f*b,f*(a*a-b*b),f*a*b))
            for cx,cy,cz,r in list(W.base.centers)+list(W.local):
                xx=x-dy(cx);yy=y-dy(cy);zz=z-dy(cz)
                invr=1/dy(r)**2 if canonical else dy(1./r**2)
                row.append(max(Q(0),1-(xx*xx+yy*yy+zz*zz)*invr)**4)
            return row+[Q(0)]*12
        vals=[fields(x,y) for x,y in points];co=np.asarray(q).reshape(W.rank,3)
        diff=[[sum((b-a)*dy(c) for a,b,c in zip(vals[0],r,co[:,axis])) for axis in range(3)] for r in vals[1:]]
        return {'first_center_relative_velocities':[[float(x) for x in v] for v in diff],
                'exact_nonzero_pair':next((j+1 for j,v in enumerate(diff) if any(v)),None)}
    return {'decimal_material':evaluate([(Q(x,50),Q(y,100)) for y in (-13,13) for x in (-59,-41)],True),
            'binary_marker_centers':evaluate([(dy(x),dy(y)) for x,y,*_ in MARKS],False)}


class LoadedPath:
    def __init__(self,W,knots,coefficients):
        self.W=W;self.t=np.asarray(knots);self.q=coefficients
        self.clock=self.t.copy()
    @staticmethod
    def step(s):return s**3*(10+s*(-15+6*s))
    def load_at(self,physical_time):
        y=float(physical_time)
        if not 0.<=y<=1.:raise ValueError('physical time is outside the trajectory')
        j=min(len(self.t)-1,max(1,np.searchsorted(self.clock,y)))
        a,b=self.clock[j-1:j+1];lo,hi=self.t[j-1:j+1]
        if y==a:return float(lo)
        if y==b:return float(hi)
        return float(lo+(hi-lo)*self.step((y-a)/(b-a)))
    def time_at(self,t):
        t=float(t)
        if not 0.<=t<=1.:raise ValueError('load is outside the trajectory')
        j=min(len(self.t)-1,max(1,np.searchsorted(self.t,t)))
        a,b=self.clock[j-1:j+1];lo,hi=self.t[j-1:j+1]
        if t==lo:return float(a)
        if t==hi:return float(b)
        return float(a+(b-a)*brentq(lambda s:self.step(s)-(t-lo)/(hi-lo),0.,1.))
    def physical_six(self,u,p,physical_time):
        return self.six(u,p,self.load_at(physical_time),None)
    def six(self,u,p,t,unused,der=False):
        if der:raise ValueError('a finished path has no jointly varied knot here')
        j=min(len(self.t)-1,max(1,np.searchsorted(self.t,t)))
        a,b=self.t[j-1:j+1];w=np.clip((t-a)/(b-a),0.,1.)
        tm,c=blend(a,self.q[j-1],b,self.q[j],w)
        return self.W.six(u,p,tm,c)


def main(cfg,src,out):
    out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic_ns();io_ns=0;costs={}
    def pay(k,f):
        t=time.monotonic_ns()
        try:return f()
        finally:
            v=costs.setdefault(k,[0,0]);v[0]+=1;v[1]+=time.monotonic_ns()-t
    def io(f):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return f()
        finally:io_ns+=time.monotonic_ns()-t
    par=io(lambda:json.loads((src/'summary.json').read_text()))
    target=hashlib.sha256(json.dumps(cfg['material_descriptor'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if par['fixed_sha256']!=target or target!=cfg['target'] or par['accepted_steps']!=cfg['parent_accepted']:
        raise ValueError('wrong fixed eight-cap input or H50 return')
    W=pay('construct chord fields and physical directions',lambda:ChordWorld(cfg))
    W.base.opt=tuple(par['sphere_parameters']);q0=np.zeros(W.dim)
    end=par['independent']['phases'];gram=max(end,key=lambda v:v['eta']);curv=max(end,key=lambda v:v['k_tau']);ball=min(end,key=lambda v:v['minimum_signed_squared_ball'])
    extra=[gram['gram_point'],curv['curvature_point'],*ball['ball'][:2],[1.,np.pi],[4.,0.]]
    yu,pa=curv['curvature_point']
    extra.extend([[yu+dy,(pa+dp)%(2*np.pi)] for dy in (-.012,-.004,0.,.004,.012) for dp in (-.065,0.,.065) if 0<yu+dy<5])
    meshes=[pay('training material and hard points',lambda v=v:FullMesh(W,q0,v,extra)) for v in cfg['training']]
    hold=pay('new validation material',lambda:FullMesh(W,q0,cfg['validation'],[]))
    doc=dict(identity=cfg['identity'],fixed_sha256=target,material_descriptor=cfg['material_descriptor'],
             parent_run=cfg['parent_run'],parent_accepted=par['accepted_steps'],parent_exclusive_ns=par['exclusive_ns'],
             parent_parameters=par['sphere_parameters'],parent_final=small(par['independent']),
             parent_role='true family projected in a proper co-moving frame as one proposal at each load',
             actual_spatial_corrections=0,stages=[],continuous_qualification=False,qualified=False,
             basis_centers=W.base.centers,extra_centers=W.local)
    def checkpoint():
        key='remaining numerical selection and setup'
        costs[key]=[1,max(0,time.monotonic_ns()-start-io_ns-sum(v[1] for j,v in costs.items() if j!=key))]
        doc.update(costs=costs,exclusive_science_ns=sum(v[1] for v in costs.values()))
        def save():
            tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
            tmp.replace(out/'summary.json')
        io(save)
    knots=[0.];qs=[q0]
    def metric(g,c,t,J,first):
        obs,rows=g.residuals(c,[t],J,cfg['active'])
        polar,p_rows=pole_report(W,c,t,J,g.tau)
        rows.extend(p_rows)
        obs['two_transverse_pole_charts']=polar
        obs['eta']=max(obs['eta'],polar['eta'])
        obs['k_tau']=max(obs['k_tau'],g.tau*polar['absolute_curvature_peak'])
        obs['material_lower_over_initial_upper_D']=float(t*INCREMENT/(2*D_UPPER))
        if first:obs['flat_velocity']=W.first_flat(g,c,1,False)[0]
        return obs,rows
    def value(obs,t,first):
        s=[score(r) for r,_ in obs]
        if first:
            s=[x+cfg['flat_merit']*t*np.log1p(r['flat_velocity']['peak']) for x,(r,_) in zip(s,obs)]
        return max(s)+.2*np.mean(s)
    for index,t in enumerate(cfg['loads']):
        first=index==0
        deadline=start/1e9+(cfg['seconds']-cfg['reserve'])*(index+1)/len(cfg['loads'])
        rec=dict(load=t,chord=INITIAL+t*INCREMENT,material_certificate_over_D_upper=t*INCREMENT/(2*D_UPPER),
                 seeds=[],steps=[],accepted=0)
        doc['stages'].append(rec)
        cache={}
        def read(c,J=False):
            k=(c.tobytes(),J)
            if k not in cache:
                if len(cache)>16:cache.clear()
                cache[k]=pay('compare both actual spatial shells, full Gram, curvature, two-sided balls and partner chords',
                    lambda:[metric(g,c,t,J,first) for g in meshes])
            return cache[k]
        candidates=[('keep the last actual displacement per load',qs[-1])]
        if len(qs)>1:
            prev=knots[-1]*qs[-1];old=knots[-2]*qs[-2]
            c=(prev+(t-knots[-1])/(knots[-1]-knots[-2])*(prev-old))/t
            candidates.append(('actual two-knot extrapolation',c))
        if index==0 or index in cfg['projection_levels']:
            try:
                p,info=pay('project the true H50 physical positions and tangents after an actual rigid motion',
                           lambda:restored_direction(W,W.base,par,meshes[0],t,cfg))
                rec['parent_projection']=info;candidates.append(('actual H50 projected shape',p))
            except (ValueError,np.linalg.LinAlgError,FloatingPointError) as e:rec['parent_projection_error']=str(e)
        candidates.append(('pure stress-free initial velocity with two plateau translations',q0))
        best=None
        for name,c in candidates:
            try:
                r=read(c);v=float(value(r,t,first));rec['seeds'].append(dict(name=name,merit=v,work=[small(a) for a,_ in r]))
                if best is None or v<best[0]:best=(v,c.copy(),name)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:rec['seeds'].append(dict(name=name,error=repr(e)))
        if best is None:
            checkpoint();raise ValueError('all real starts at a required chord were singular')
        v,c,rec['selected_seed']=best
        for it in range(cfg['iterations_per_load']):
            if time.monotonic()>deadline:break
            obs=read(c,True)
            dirs,inf=pay('material Cartesian predictor and flat first/second compatibility',lambda:propose(W,t,c,meshes,obs,cfg,first))
            step=dict(model=inf,trials=[]);rec['steps'].append(step);ok=False
            for name,d in dirs:
                for a in cfg['lengths']:
                    trial=c+a*d
                    try:
                        r=read(trial);val=float(value(r,t,first))
                        ok=bool(val<v-2e-9 and all(x['min_distinct_node_distance']>1e-11 for x,_ in r))
                        step['trials'].append(dict(method=name,scale=a,merit=val,work=[small(x) for x,_ in r],accepted=ok))
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:
                        step['trials'].append(dict(method=name,scale=a,error=repr(e)));continue
                    if ok:
                        v,c=val,trial;rec['accepted']+=1;doc['actual_spatial_corrections']+=1;break
                if ok:break
            if not ok:break
        rec['controls']=c.tolist();rec['work']=[small(a) for a,_ in read(c)]
        knots.append(t);qs.append(c.copy())
        rec['validation']=pay('independent complete knot geometry and original metric',lambda:metric(hold,c,t,False,first)[0])
        ta=knots[-2];ca=qs[-2]
        rec['actual_intermediate']=[]
        for w in cfg['validation_inside']:
            tm,cm=blend(ta,ca,t,c,w)
            rec['actual_intermediate'].append(pay('independent physical shell strictly between knots',
                                                  lambda tm=tm,cm=cm:metric(hold,cm,tm,False,False)[0]))
        rec['time_gram_bound']=pay('all interpolation times at retained independent materials',
                                   lambda:all_segment_grams(W,hold,ta,ca,t,c,cfg['gram_time_parts']))
        if first:doc['initial_marker_velocities']=pay('exact four-center velocity differences of the actual first segment',
                                                     lambda:exact_marker_velocities(W,c))
        checkpoint()
        print('CHORD_KNOT',index,t,rec['selected_seed'],rec['accepted'],small(rec['validation']),rec['time_gram_bound'],flush=True)
    times=np.unique(np.r_[knots,[(1-w)*a+w*b for a,b in zip(knots[:-1],knots[1:]) for w in cfg['validation_inside']]])
    hold.W=LoadedPath(W,knots,qs)
    doc['physical_time_clock']=dict(physical_knots=hold.W.clock.tolist(),load_knots=knots,
        bernstein_controls_per_normalized_piece=[0,0,0,1,1,1],endpoint_time_first_and_second_derivatives=[0,0],
        measured_load_to_physical_time=[dict(load=t,physical_time=hold.W.time_at(t)) for t in times])
    doc['multi_time_shared_partners']=pay('same two material labels compared over the full retained path',
                                        lambda:hold.shared_chords(q0,times,False,12)[0])
    doc['both_registrations']=pay('independent proper and improper registration at each true chord',lambda:hold.registered(q0,knots[1:]))
    def actual_positions():
        rows=[]
        for t in times:
            physical=hold.W.time_at(t)
            A=hold.W.physical_six(np.array([1.,4.]),np.array([np.pi,0.]),physical)[:,0]
            rows.append(dict(t=t,physical_time=physical,roundtrip_load=hold.W.load_at(physical),positions=A.tolist(),chord=float(np.linalg.norm(A[1]-A[0])),target=INITIAL+t*INCREMENT))
        return rows
    doc['actual_witnesses']=pay('original two material labels on the completed path',actual_positions)
    doc['terminal_chord_attained']=bool(abs(doc['actual_witnesses'][-1]['chord']-(INITIAL+INCREMENT))<1e-8)
    checkpoint()
    print('CHORD_FINAL',target,doc['actual_spatial_corrections'],doc['terminal_chord_attained'],len(knots)-1,
          doc['exclusive_science_ns'],small(doc['stages'][-1]['validation']),
          'intermediate eta',max(r['eta'] for st in doc['stages'] for r in st['actual_intermediate']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for j in ('config','parent','output'):p.add_argument('--'+j,type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.parent,a.output)
