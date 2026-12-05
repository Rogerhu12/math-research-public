"""Read intermediate physical times of the actual positive-width path on both sides and on the full marked tensor."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np

import r939_continue_the_true_wide_center_sections_and_their_moving_spindle_donors_between_all_supplied_times_by_positive_widths_and_exact_two_jet_closure as continuous
import r939_fit_the_outer_curvature_area_and_two_material_spectra_of_the_translated_enlarged_wide_spindle_with_positive_new_angular_curvature_fields as joint

p=continuous.pacing
yaw=p.yaw
response=continuous.response


def focus(law):
    s=law.source;old=s.src
    t=lambda z:(np.asarray(z)-s.zl)/s.L
    knots=np.unique(np.clip(np.r_[t(old.curve.x),s.knots,old.spline.t,law.spline_t,
                                   old.d/s.L,1-old.d/s.L],0.,1.))
    knots=knots[np.r_[True,np.diff(knots)>2e-11]]
    g=np.array([.025,.19,.50,.81,.975])
    x=np.unique(np.r_[knots,(knots[:-1,None]+np.diff(knots)[:,None]*g).ravel()])
    ph=yaw.PER*(np.arange(97)+.317)/97
    X,U=np.meshgrid(x,ph,indexing='ij')
    def value(x,u):
        z=s.zl+s.L*x.ravel();phi=u.ravel();b,d,A=law.tables(z)
        H=law.transform(s.center(z,phi),b@law.c,d@law.c)
        ev,ko,E=yaw.spectra(H,law.r)
        return ev,ko,E
    ev,_,_=value(X,U);xx=X.ravel();uu=U.ravel();seeds=[]
    for j in np.argsort(ev):
        if not seeds or min((xx[j]-xx[i])**2+np.sin((uu[j]-uu[i])/2)**2 for i in seeds)>.023**2:seeds.append(int(j))
        if len(seeds)==8:break
    xx=xx[seeds];uu=uu[seeds];initial=ev[seeds[0]];a,b=np.meshgrid([-1.,0.,1.],[-1.,0.,1.]);a=a.ravel();b=b.ravel()
    for k in range(7):
        az=np.clip(xx[:,None]+(.009*.55**k)*a,0,1);ap=uu[:,None]+(.045*.55**k)*b
        vals=value(az,ap)[0].reshape(len(xx),9);sel=np.argmin(vals,axis=1)
        xx=az[np.arange(len(sel)),sel];uu=ap[np.arange(len(sel)),sel]
    ev,ko,E=value(xx,uu);i=int(ev.argmin());z=s.zl+s.L*xx[i]
    return dict(grid_sites=int(X.size),initial=float(initial),refined=float(ev[i]),
        original_height=float(z),angle=float(uu[i]%yaw.PER),outer_principal=ko[i].tolist(),
        focal_radius=float(1/max(abs(ko[i]))),required_center_margin=float(ev[i]+1/.598))


def both(law,n,wide,t):
    s=p.Surface(law)
    row,d=yaw.outer.paid.measures(s,n,wide,t,.30,65,117,.733)
    X=d['X'];N=d['N'];C=d['C'];hard,upper=joint.hb(law,wide,n,83)
    out=[]
    for r in (.298,.30):
        pieces=[]
        for sign,ii,jj,_,gap,nc in yaw.receiver.op.contacts(X,N,hard,r):
            k=int(np.argmax(gap));i=int(ii[k]);j=int(jj[k])
            allx=np.concatenate((X,hard[0]));alln=np.concatenate((N,hard[1]))
            mult=lambda ix:np.array([1.,1.,-1. if ix>=nc else 1.])
            a=allx[i%nc]*mult(i);normal=alln[i%nc]*mult(i);v=allx[j%nc]*mult(j)-a
            den=2*sign*(normal@v);cut=float(v@v/den) if den>0 else None
            pieces.append(dict(sign=sign,depth=float(gap[k]),pair_radius=cut,free=[i%nc<len(X),j%nc<len(X)],positions=[a.tolist(),(a+v).tolist()]))
        out.append(pieces)
    return row,d,out


def run(a,cfg):
    make,wide,n=joint.fetch_inputs(a,cfg);ar=yaw.outer.before.Archive(a.input/'joint_source')
    new={row['time']:row for row in ar.summary['frames']}
    times=np.arange(9)/8
    def get(t):
        law,lab,j=make(t);s=law.source
        if t in new:
            c=ar.member(new[t]['file']);s.co=c['sections'];law.c=c['height'];lab.co=c['labels']
        return dict(body=s.src,yaw=s.source.co.copy(),density=s.co.copy(),height=law.c.copy(),labels=lab.co.copy())
    cached={t:get(t) for t in times}
    path=continuous.Path(cached.get,make.physical_family,times)
    raw,lab,_=make(0.);initial,labels,b=path.actual(0.)
    x,u=yaw.nodes(24,53,.611);_,G0,_=response.material(initial,wide,labels,x,u)
    _,oldG,_=response.material(raw,wide,lab,x,u)
    q0=p.Quadrature(initial,3,103,.271);q1=p.Quadrature(initial,5,149,.619)
    target=[q.area(initial.c,'parts') for q in (q0,q1)]
    start=time.perf_counter_ns()
    doc=dict(status='running',anchor_times=times.tolist(),initial_cap_donor_jet_corrections=b.curve.endpoint_log_jet_error.tolist(),
             initial_width_saturation=b.curve.scale.tolist(),initial_g_difference=float(abs(G0-oldG).max()),initial_area=target,
             initial_old_metric_spectrum=yaw.err(oldG,G0),frames=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(tag,**data):
        file=a.out/tag;np.savez_compressed(file,**data);v=file.read_bytes()
        return dict(name=tag,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    write()
    for i,t in enumerate(cfg['time_path']['times']):
        law,labels,base=path.actual(t);row=dict(time=t);doc['frames'].append(row)
        work=p.Quadrature(law,3,103,.271);held=p.Quadrature(law,5,149,.619)
        row['unclosed_area']=[q.area(law.c,'parts')-s for q,s in zip((work,held),target)]
        adj=p.close_area(law,work,law.c,target[0])
        if adj is not None:law.c,row['area_correction']=adj
        row['area_gap']=[q.area(law.c,'parts')-s for q,s in zip((work,held),target)]
        row['true_cap_translation']=float(law.shift())
        row['end_value_log_error']=float(abs(base.curve.endpoint_log_jet_error[:,0]).max())
        row['positive_speed']=[float(law.c.min()),float(law.c.max())]
        row['focus']=focus(law);row['phase']=float(law.source.angle);write()
        h,d,ordered=both(law,n,wide,t)
        row['cloud']=h;row['ordered']=ordered;row['physical_file']=save('interstitial-world-'+str(i)+'.npz',**d)
        try:
            W,G,info=response.material(law,wide,labels,x,u);row['spectrum']=yaw.err(G0,G);row['chart']=info
            row['material_file']=save('interstitial-registered-'+str(i)+'.npz',W=W,G=G,x=x,u=u)
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['material_issue']=repr(e)
        row['controls']=save('interstitial-controls-'+str(i)+'.npz',old_frame_weights=base.weights,
                 yaw=law.source.source.co,density=law.source.co,height=law.c,labels=labels.co)
        write()
    doc['status']='complete';write()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for name in ('input','config','out'):cli.add_argument('--'+name,type=Path,required=True)
    a=cli.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
