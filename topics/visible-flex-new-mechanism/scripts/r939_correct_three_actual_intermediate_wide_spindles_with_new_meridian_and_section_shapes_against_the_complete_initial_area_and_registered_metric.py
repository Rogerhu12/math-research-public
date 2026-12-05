"""Correct three interstitial bodies with a full additional center shape and the same initial material metric."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r939_move_the_real_wide_meridians_by_independent_positive_minkowski_summands_and_a_contraction_while_constraining_the_signed_center_schur_form as m
import r939_measure_the_new_interstitial_times_of_the_wide_spindle_motion_at_the_two_actual_material_openings_and_both_required_rolling_ball_radii as times
p=m.p;old=m.old;mix=m.mix;yaw=m.yaw


def layout(order,n,phase):
    edges=np.array([0,.001,.0027,.004,.018,.035,.055,.08,.23,.42,.62,.81,.95,.976,.988,.996,.9973,.999,1.])
    pts=np.polynomial.legendre.leggauss(order)[0]
    x=np.unique(np.r_[edges,(edges[:-1,None]+np.diff(edges)[:,None]*(1+pts)/2).ravel()])
    return np.meshgrid(x,yaw.PER*(np.arange(n)+phase)/n,indexing='ij')


def start(a,cfg):
    make,wide,n=old.fetch_inputs(a,cfg)
    ar=yaw.outer.before.Archive(a.input/'joint_source');new={row['time']:row for row in ar.summary['frames']}
    def state(t):
        law,lab,_=make(t);s=law.source
        if t in new:
            v=ar.member(new[t]['file']);s.co=v['sections'];law.c=v['height'];lab.co=v['labels']
        return dict(body=s.src,yaw=s.source.co.copy(),density=s.co.copy(),height=law.c.copy(),labels=lab.co.copy())
    ts=np.arange(9)/8;prior={t:state(t) for t in ts}
    return times.continuous.Path(prior.get,make.physical_family,ts),wide,n


def main(a,cfg):
    path,wide,n=start(a,cfg);arc=yaw.outer.before.Archive(a.input/'interstitial')
    frames={x['time']:x for x in arc.summary['frames']}
    initial,lab0,_=path.actual(0.)
    layouts=[layout(2,37,.257),layout(3,59,.733)]
    ref=[mix.material(initial,wide,lab0,x,u)[1] for x,u in layouts]
    samples=[(3,77,.219),(4,101,.677)]
    goals=[p.Quadrature(initial,*g).area(initial.c,'parts') for g in samples]
    doc=dict(status='running',target_area=goals,frames=[]);tic=time.perf_counter()
    def write():
        doc['seconds']=time.perf_counter()-tic
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**data):
        f=a.out/name;np.savez_compressed(f,**data);d=f.read_bytes()
        return dict(name=name,bytes=len(d),sha256=hashlib.sha256(d).hexdigest())
    for i,t in enumerate(cfg['added_shape']['times']):
        original,lab,base=path.actual(t);fr=frames[t];coeff=arc.member(fr['controls'])
        if not (np.array_equal(original.source.co,coeff['density']) and np.array_equal(base.weights,coeff['old_frame_weights']) and np.array_equal(original.source.source.co,coeff['yaw'])):
            raise ArithmeticError('A temporal source control changed upon restoration')
        original.c=coeff['height'];lab.co=coeff['labels'];s=m.Added(original.source);law=p.Law(s);law.c=original.c.copy()
        row=dict(time=t,prior_positive_penetration_0298=fr['ordered'][0][1]['depth'],prior_refined_center=fr['focus']['refined'],steps=[])
        doc['frames'].append(row);write()
        w=old.Pool(law,*samples[0],True);h=old.Pool(law,*samples[1],True)
        for q in (w,h):q.update(law)
        if i==0:row['derivative_test']=old.validate(law,lab,w,wide)
        score,price=old.calcs(law,lab,w,h,layouts,ref,goals[1],wide,n);row['baseline']=score;write()
        for turn in range(cfg['added_shape']['steps']):
            dc,du,d=m.solve(law,lab,w,h,*layouts[0],ref[0],goals[0],wide,n)
            c=s.co.copy();l=law.c.copy();u=lab.co.copy();d['amplitudes']=[];row['steps'].append(d);ok=False
            for alpha in (1.,.61,.32,.15):
                s.co=c+alpha*dc.reshape(c.shape);s.co=np.maximum(0.,s.co)
                if np.any(s.co[:,-1]>.180000001) or np.any(s.co[:,:-1]>.068000001):raise ArithmeticError('Lost the global support contractivity box')
                lab.co=u+alpha*du.reshape(u.shape)
                if lab.jac_bound(lab.co).max()>=.86:continue
                for pool in (w,h):pool.update(law)
                adj=p.close_area(law,w.q,l,goals[0])
                if adj is None:continue
                law.c,k=adj
                if h.q.curvature(law.c)['center']<min(-m.B-.025,score['curvature']['center']-.018):continue
                try:state,value=old.calcs(law,lab,w,h,layouts,ref,goals[1],wide,n)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                d['amplitudes'].append(dict(fraction=alpha,price=value,actual=state,clock_root=k))
                if value<price-1e-6 and abs(state['area'])<max(.0004,abs(score['area'])+.00002):
                    d['accepted']=alpha;price=value;score=state;ok=True;break
            if not ok:
                s.co=c;law.c=l;lab.co=u
                for pool in (w,h):pool.update(law)
                break
            write()
        row['accepted_shape']=s.co.tolist();row['accepted_work']=score;row['cap_translation']=float(law.shift())
        row['controls']=save('actual-additive-controls-'+str(i)+'.npz',coefficients=s.co,knots=s.t,height=law.c,labels=lab.co)
        if any('accepted' in d for d in row['steps']):
            row['focus']=times.focus(law)
            cloud,data,pairs=times.both(law,n,wide,t);row['physical']=cloud;row['ordered']=pairs
            row['world']=save('new-physical-world-'+str(i)+'.npz',**data)
            x,u=layout(4,71,.411);W,G,info=mix.material(law,wide,lab,x,u);G0=mix.material(initial,wide,lab0,x,u)[1]
            row['held_spectrum']=old.error_spectrum(G0,G)[0];row['held_material']=save('remaining-material-'+str(i)+'.npz',W=W,G=G,x=x,u=u)
            row['held_chart']=info;row['independent_area']=p.Quadrature(law,6,163,.711).area(law.c,'parts')-p.Quadrature(initial,6,163,.711).area(initial.c,'parts')
        write()
    doc['status']='complete';write()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for flag in ('input','config','out'):cli.add_argument('--'+flag,type=Path,required=True)
    a=cli.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
