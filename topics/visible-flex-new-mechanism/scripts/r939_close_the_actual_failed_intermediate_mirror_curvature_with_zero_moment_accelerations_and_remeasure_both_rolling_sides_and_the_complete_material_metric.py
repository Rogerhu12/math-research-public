"""Apply compact physical acceleration changes to the retained failed intermediate spindle."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r939_install_compactly_supported_two_moment_meridian_accelerations_in_the_failed_physical_center_with_curvature_and_contact_separation as m

prev=m.prev;times=prev.times;yaw=prev.yaw;p=prev.p;mix=prev.mix

def save(out,name,**fields):
    fp=out/name;np.savez_compressed(fp,**fields)
    with fp.open('rb') as f:return dict(name=name,bytes=fp.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())

def audit(law):
    s=law.source
    pts=np.linspace(.003,.997,29);z=s.zl+s.L*pts;u=pts*6.733
    c=s.co.copy();direction=.4*np.sin(np.arange(s.size)*.674).reshape(c.shape)
    _,D=s.table(z,u);direct=np.einsum('knj,j->kn',D,direction.ravel())
    h=1e-5;a=[]
    for sign in (1.,-1.):
        s.co=c+h*sign*direction;a.append(s.center(z,u))
    s.co=c
    err=np.max(np.abs((a[0]-a[1])/(2*h)-direct)/(1+np.abs(direct)))
    ds=s.radial(np.array([s.zl,s.zr]))
    if max(abs(v).max() for v in ds)>0 or err>1e-6:raise ArithmeticError('The actual compact acceleration columns disagree with the support')
    return dict(relative_jet_fd=float(err),hard_end_jet_defect=0.,n_controls=s.size,
                min_atom_curvature_radius=.1,min_atom_support=.12)

def main(args,cfg):
    path,wide,n=prev.start(args,cfg);t=cfg['compact_acceleration']['time'];out=args.out
    receipt=yaw.outer.before.Archive(args.input/'interstitial')
    prior=next(q for q in receipt.summary['frames'] if q['time']==t)
    controls=receipt.member(prior['controls'])
    orig,lab,base=path.actual(t);initial,lab0,_=path.actual(0.)
    if not (np.array_equal(base.weights,controls['old_frame_weights']) and np.array_equal(orig.source.co,controls['density'])
            and np.array_equal(orig.source.source.co,controls['yaw'])):raise ArithmeticError('A retained intermediate body changed')
    s=m.Field(orig.source,prior['focus']['original_height']);law=p.Law(s);law.c=controls['height'].copy()
    lab.co=controls['labels'].copy()
    doc=dict(status='working',time=t,old_focus=prior['focus'],old_contacts=prior['ordered'],steps=[],shape_audit=audit(law))
    start=time.perf_counter()
    def flush():
        doc['seconds']=time.perf_counter()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    grids=[(3,71,.349),(4,103,.675)]
    target=p.Quadrature(initial,*grids[0]).area(initial.c,'parts')
    work,held=(m.Grid(law,*g) for g in grids)
    anchors=[[prior['focus']['original_height'],prior['focus']['angle']]]
    def read():
        for q in (work,held):q.update(law)
        sc=[]
        for q in (work,held):sc.append(q.q.curvature(law.c)['center'])
        z,u=np.asarray(anchors).T;h=s.center(z,u);bs,dd,_=law.tables(z)
        e=yaw.spectra(law.transform(h,bs@law.c,dd@law.c),law.r)[0]
        return min(*sc,float(e.min())),sc,float(e.min())
    old=read();doc['baseline_center']=old;doc['work_target_area']=target;flush()
    for j in range(cfg['compact_acceleration']['stages']):
        corr,step=m.direction(law,work,held,anchors,wide,n,target)
        c=s.co.copy();l=law.c.copy();step['amplitudes']=[];doc['steps'].append(step)
        best=None
        for alpha in (1.,.64,.36,.16,.075):
            s.co=np.maximum(0.,c+alpha*corr)
            for q in (work,held):q.update(law)
            a=p.close_area(law,work.q,l,target)
            if a is None:
                step['amplitudes'].append(dict(scale=alpha,area_root=False));continue
            law.c,delta=a
            test=read()
            step['amplitudes'].append(dict(scale=alpha,center=test,area_root=delta))
            if test[0]>old[0]+1e-5:
                best=alpha;old=test;break
        if best is None:
            s.co=c;law.c=l;read();break
        step['accepted']=best
        focus=times.focus(law);step['new_focus']=focus
        anchors.append([focus['original_height'],focus['angle']])
        old=read();doc['controls']=save(out,'current-acceleration.npz',coefficients=s.co,knots=s.t,
                                    scale=s.scale,height=law.c,labels=lab.co,source_controls=controls['density'])
        flush()
        if old[0]>=-m.B+.0008:break
    if any('accepted' in q for q in doc['steps']):
        doc['actual_focus']=times.focus(law);cloud,w,pairs=times.both(law,n,wide,t)
        doc['actual_world']=save(out,'acceleration-outer-world.npz',**w);doc['physical']=cloud;doc['ordered']=pairs
        for i,(order,angles,phase) in enumerate(((3,53,.125),(4,79,.651))):
            x,u=prev.layout(order,angles,phase)
            W,G,aux=mix.material(law,wide,lab,x,u);_,G0,_=mix.material(initial,wide,lab0,x,u)
            vals=prev.old.error_spectrum(G0,G)[0]
            doc.setdefault('material',[]).append(dict(extrema=vals,aux=aux,member=save(out,f'actual-material-{i}.npz',x=x,u=u,W=W,G=G,G0=G0)))
        doc['independent_area_difference']=p.Quadrature(law,6,167,.431).area(law.c,'parts')-p.Quadrature(initial,6,167,.431).area(initial.c,'parts')
    doc['status']='completed';flush()

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','input','out'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
