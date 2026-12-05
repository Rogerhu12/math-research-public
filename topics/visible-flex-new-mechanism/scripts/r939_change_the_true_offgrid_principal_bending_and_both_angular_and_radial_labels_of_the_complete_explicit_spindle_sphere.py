"""Two physical curvature steps and a full positive two-coordinate fit on a previously exported C2 map."""
import json,sys
from pathlib import Path
import numpy as np
import r939_solve_and_compose_two_positive_native_material_coordinates_on_the_exact_two_cap_spindle_movie as label
import r939_read_an_explicit_whole_spindle_movie_on_three_independent_meshes_and_check_every_recovered_spatial_derivative as initial


shape=label.shape
prev=initial.prev
mod=prev.mod


def loadz(path):
    with np.load(path) as a:return {k:a[k] for k in a.files}


def corrected(z,rs,coefs):
    w=z['world'].copy()
    for t,j in enumerate(w):w[t]=shape.apply(j,z['times'][t],z['s'],z['u'],rs,coefs)
    return w


def quick(z,w,ts):
    k=0.
    for i in ts:
        k=max(k,float(abs(shape.principal(w[i])[0]).max()))
    return k


def endpoint(rows,c,t):
    if not len(rows):return 0.
    weights=np.maximum(0.,1-((t-rows[:,2])/rows[:,5])**2)**4
    return float(.5*.2*.8**4*np.sum(abs(c)*np.linalg.norm(rows[:,8:11],axis=1)*weights*
                                    ((rows[:,6]*rows[:,3])**2+(rows[:,7]*rows[:,4])**2)))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    mod.native.fit.f.wide.setup(.048)
    info=json.loads(Path('input/summary.json').read_text())
    X=shape.base.Movie.load(Path('input')/f"movie-{info['selected']}.npz")
    src=[loadz(Path('input')/f'final-six-{i}.npz') for i in range(3)]
    fine=loadz(Path('input/offgrid.npz'))
    r=cfg['target_reach']
    report=dict(parent=cfg['source_run'],shape_steps=[],label_trials=[],final=[])
    rows=np.zeros((0,12));weights=np.zeros(0)
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda v:v.item())+'\n')
        np.savez_compressed(out/'normal-fields.npz',rows=rows,coefficients=weights)
    save()
    # The paired query, indispensable for material changes, is checked against the independently computed product evaluation.
    i=np.arange(0,len(fine['s']),max(1,len(fine['s'])//157))
    for t in [0,len(fine['times'])//2,-1]:
        discr=np.max(np.abs(shape.paired(X,float(fine['times'][t]),fine['s'][i],fine['u'][i])-fine['world'][t][:,i]))
        if discr>5e-9:raise ValueError(('scattered versus product two jets',float(discr)))
        report.setdefault('scattered_audit',[]).append(float(discr))
    for stage,limit in enumerate(cfg['bend_limits']):
        current=corrected(fine,rows,weights)
        orig=fine['world'];fine['world']=current
        try:
            rr=shape.locate(fine,X,cfg['hotspots'],cfg['bend_trigger'])
            cc,lp=shape.repair(fine,rr,limit)
        finally:fine['world']=orig
        rec=dict(lp=lp,rows=rr.tolist(),sol=cc.tolist(),tests=[],selected=None)
        report['shape_steps'].append(rec);save()
        best=max(quick(fine,current,range(len(current))),quick(src[0],corrected(src[0],rows,weights),range(len(src[0]['times']))))
        for a in cfg['bend_amplitudes']:
            R=np.vstack((rows,rr));c=np.r_[weights,a*cc]
            h0=endpoint(R,c,0.);h1=endpoint(R,c,1.)
            if h0>.013 or h1>.030:
                rec['tests'].append(dict(amplitude=a,endpoint0=h0,endpoint1=h1,status='position_budget'))
                continue
            J=corrected(fine,R,c);k=quick(fine,J,range(len(J)))
            K=corrected(src[0],R,c);ks=quick(src[0],K,range(len(K)))
            gap=prev.all_gaps((J,fine['poles'],fine['pole_normals']),r)
            rec['tests'].append(dict(amplitude=a,endpoint0=h0,endpoint1=h1,k=k,k_other=ks,opposed=gap))
            if max(k,ks)<best-1e-6 and gap<=2e-8:
                best=max(k,ks);rec['selected']=a
        if rec['selected'] is not None:
            rows=np.vstack((rows,rr));weights=np.r_[weights,rec['selected']*cc]
        save();print('REAL_BEND',stage,json.dumps([lp,rec['tests'],rec['selected']]),flush=True)
    del current
    # Each layout carries the identical newly chosen reference immersion X_(1/2), before the two coordinate changes.
    work=src[:2];G={};wphys={}
    for z in [*src,fine]:
        j=corrected(z,rows,weights);wphys[id(z)]=j
        it=np.flatnonzero(z['times']==.5)[0];G[id(z)]=mod.metrics(j[it:it+1])[0]
    plan=cfg['label_plan']
    coeff,res=label.fit(X,work,plan,.5,lambda z:G[id(z)],lambda z,i:wphys[id(z)][i])
    np.savez_compressed(out/'label-solve.npz',coefficients=coeff)
    report['label_solve']=dict(residual=res,controls=coeff.size)
    save()
    best=None;chosen=0.
    for amp in cfg['label_amplitudes']:
        c=amp*coeff;guard=label.guarded(c,plan,X);peaks=[]
        if max(guard['max_radial_derivative'],guard['max_angular_derivative'])>=.95:
            report['label_trials'].append(dict(amplitude=amp,guard=guard,accepted_guard=False));continue
        for z in work:
            vals=[]
            for i in range(0,len(z['times']),2):
                t=float(z['times'][i])
                j=label.evaluate(X,z['s'],z['u'],t,rows,weights,c,plan)
                vals.append(mod.read(j[None],G[id(z)])[0]['max'])
            peaks.append(float(max(vals)))
        report['label_trials'].append(dict(amplitude=amp,guard=guard,metric=peaks))
        if best is None or max(peaks)<best:
            best=max(peaks);chosen=amp
        print('LABEL_FINITE',amp,json.dumps([guard,peaks]),flush=True)
    chosen_coef=chosen*coeff
    report['selected_label']=chosen
    report['endpoint_max_displacement']=[endpoint(rows,weights,t) for t in [0,1]]
    np.savez_compressed(out/'used-labels.npz',coefficients=chosen_coef)
    save()
    for i,z in enumerate([*src,fine]):
        J=np.stack([label.evaluate(X,z['s'],z['u'],float(t),rows,weights,chosen_coef,plan) for t in z['times']])
        b=prev.field.Block(z,cfg,1)
        result=b.evaluate((J,z['poles'],z['pole_normals']),.5)
        actual_mid=mod.metrics(J[np.flatnonzero(z['times']==.5)])[0]
        result['midpoint_consistency']=float(np.max(np.abs(actual_mid-G[id(z)])))
        result['physical_opposed']=prev.all_gaps((wphys[id(z)],z['poles'],z['pole_normals']),r)
        result['physical_peak_k']=quick(z,wphys[id(z)],range(len(J)))
        result['relabelled_opposed']=prev.all_gaps((J,z['poles'],z['pole_normals']),r)
        result['time_metric_peaks']=[mod.read(j[None],actual_mid)[0]['max'] for j in J]
        report['final'].append(result)
        np.savez_compressed(out/f'final-six-{i}.npz',world=J,poles=z['poles'],pole_normals=z['pole_normals'],
                            s=z['s'],u=z['u'],times=z['times'],reference=actual_mid,reference_time=.5)
        save();print('NATIVE_END',i,json.dumps(result),flush=True)

if __name__=='__main__':main()
