"""Retain the physical collars and phase-specific labels while changing their post-graft height acceleration."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r939_apply_a_true_curvature_and_metric_step_to_five_saved_spatial_center_bridges_and_both_material_grids as before
import r939_repair_the_true_center_acceleration_after_the_donor_grafts_with_two_exact_zero_moments_at_every_normal_longitude as change
source=before.source;p,w,base=source.p,source.w,source.base

def planes(B,r,widths,held):
    off=.397 if held else .17
    y=(np.arange(99 if held else 74)+off)/(99 if held else 74)
    narrow=np.r_[0.,1.,np.linspace(.013,.986,37 if held else 28),.125,.1251,.126,.13]
    knots=np.unique(B.t)
    z=np.unique(np.r_[B.z0+B.span*y,B.z0+B.span*knots,B.z0+widths[0]*narrow,B.z1-widths[1]*narrow])
    n=103 if held else 50
    u=np.r_[0.,(np.arange(n)+off)*np.pi/(2*n),np.pi/2]
    z,u=np.meshgrid(z,u,indexing='ij');return z.ravel(),u.ravel()

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());pin=cfg['joint_return'];new=cfg['moment_correction']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns();r0=.2997;r=new['radius'];L=1.68;states=[]
    doc=dict(status='constructing five moment-closed corrections',source_run=pin['run'],center_offset=r0,normal_test_radius=r,worlds=[],actual_families=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**kw):
        f=a.out/name;np.savez_compressed(f,**kw);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        data=before.read(a.input/'native',cfg['native']['samples']);folder=a.input/'joint_return'
        wide=p.ExtendedWide(data,cfg['shifted']['ring']);left=p.ports.Donor(wide,False,r0)
        for i,t in enumerate(cfg['velocity_motion']['times']):
            row=dict(t=t);doc['worlds'].append(row);write()
            net=before.read(folder,pin['net'+str(i)]);fields=[before.read(folder,pin['world'+str(i)+str(j)]) for j in range(2)]
            b=w.Body(wide,t,L);b.H=float(net['real_pole']);source_d=w.previous.donor
            b.cap.cp=source_d.source.Cap([b.S,b.H,b.q,b.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],source_d.Identity(),0.,0.,0.);b.sp=w.Spindle(b.S,b.h,b.H,b.q)
            B=change.geom.restore(net);wd=cfg['moving_center_spectra']['widths'];br=change.Bridge(B,net['C'],left,p.SpindleCenter(b.sp,r0),b,r0,wd)
            P=change.Moments(B,wd);hx,hn=base.earlier.cloud(wide,b,data);cz=hx[:,2]-r0*hn[:,2];keep=(cz<=B.z0)|(cz>=B.z1);hard=(hx[keep],hn[keep])
            z,u=planes(B,r0,wd,False);W=fields[0]['W'];v=W.reshape(6,-1,3);N=np.cross(v[2],v[1]);N/=np.linalg.norm(N,axis=1)[:,None]
            zz=v[0,:,2]-r0*N[:,2];ang=np.arctan2(N[:,1],N[:,0]);inside=(zz>B.z0)&(zz<B.z1)
            z=np.r_[z,zz[inside]];u=np.r_[u,ang[inside]]
            H=br.center(z,u);m=w.previous.parent.smooth(t)
            budget=5*r+.29*m;slab=.740+.28*m
            coef,trace=change.solve(P,H,z,u,W,hard,r0,r,budget,slab,new['passes'],new['metric_step_budget'])
            zv,uv=planes(B,r0,wd,True);Hv=br.center(zv,uv)
            dH=P.evaluate(z,u,coef);dv=P.evaluate(zv,uv,coef);row.update(controls=P.size,trace=trace,working_points=len(z),independent_points=len(zv),
                physical_cut=[P.lo,P.hi],exact_moments=2,roundoff_at_upper_integrals=float(P.tail),parent_center=[before.sample(H,z,u),before.sample(Hv,zv,uv)],
                original_two_ball_tests=[base.earlier.old.earlier.energy.metrics(f['W'],hard,r) for f in fields],
                amplitude_field=save(f'post-graft-acceleration-{i}.npz',amp=coef,cut=[P.lo,P.hi],radial_knots=P.A.t,angular_matrix=P.ang,rational_null_float=P.N))
            choices=[]
            for alpha in new['amplitudes']:
                q=[]
                for Z,theta,old,incr in ((z,u,H,dH),(zv,uv,Hv,dv)):
                    S=old+alpha*incr
                    try:q.append(before.sample(S,Z,theta))
                    except np.linalg.LinAlgError:q.append(dict(peak=1e12,rho=float(S[5].min()),min_outer_height_rate=-1.))
                choices.append(q)
            row['geometry']=choices
            states.append(dict(br=br,P=P,coef=coef,fields=fields,labels=net['labels'],body=b,hard=hard));write()
        cand=[]
        for ai,alpha in enumerate(new['amplitudes']):
            V=[v for row in doc['worlds'] for v in row['geometry'][ai]]
            if min(v['rho'] for v in V)>0 and min(v['min_outer_height_rate'] for v in V)>1.e-5:
                cand.append((max(v['peak'] for v in V),ai,alpha))
        if not cand:raise ArithmeticError('No common finite amplitude retained every center and height chart')
        chosen=[min(cand)]
        rest=[v for v in cand if v!=chosen[0]]
        if rest:chosen.append(max(rest,key=lambda z:z[2]) if chosen[0][2]<.8 else min(rest,key=lambda z:abs(z[2]-.55)))
        for peak,ai,alpha in chosen:
            family=dict(amplitude=alpha,maximal_center_grid_curvature=peak,frames=[]);doc['actual_families'].append(family);reference={};ext=[0.,0.]
            try:
                for i,s in enumerate(states):
                    result=[];family['frames'].append(result)
                    b=s['body'];br=s['br'];br.install(s['P'],alpha*s['coef'])
                    for j,f in enumerate(s['fields']):
                        x,u=f['x'],f['u'];A,margin=change.geom.labels.material(x,u,s['labels'])
                        W,info=br.field(A[0,0].reshape(x.shape),A[1,0].reshape(x.shape));W=change.geom.labels.pull(W,A)
                        G=base.earlier.gram(W)
                        if i==0:reference[j]=G
                        rel=base.earlier.relative(reference[j],W);ext[j]=max(ext[j],float(max(abs(np.log(rel)))))
                        score=base.earlier.old.earlier.energy.metrics(W,s['hard'],r)
                        WL=wide.raw(np.full(u.shape[1],wide.ta),u[0]+b.beta);WR=b.cap.upper(np.full(u.shape[1],L),u[0],L)
                        scale=np.array([1,L,1,L*L,L,1])[:,None,None]
                        err=[np.max(abs(W[:,jj]-V*scale),axis=(1,2)).tolist() for jj,V in ((0,WL),(-1,WR))]
                        result.append(dict(relative=rel,geometry=score,hard_six=err,chart=info,
                            field=save(f'center-acceleration-family-{alpha}-{i}-{j}.npz',W=W,G=G,x=x,u=u)));write()
                family['max_log']=ext;family['status']='complete';write()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:family.update(status='partial',issue=repr(e));write()
        doc['status']='complete with per-family status';doc['scope']='Signed acceleration and both exact null moments refer to the same new physical center support. Every completed five-time family is checked against its own actual initial metric. Finite bending and contact readings do not imply a continuous normal tube.';write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
