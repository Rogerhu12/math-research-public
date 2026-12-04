"""Read the new transverse graph separately from its physical donor charts and its inherited material coordinates."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_join_the_two_wide_rims_over_true_spatial_transverse_distance_and_two_integrated_curvature_moments as F
import r938_join_the_selected_wide_canal_directly_to_its_two_archived_open_hard_pieces as prev
import r938_return_the_squared_transverse_distance_and_the_physical_wide_rim_slope_by_separate_moments as model
import r938_certify_the_full_tubular_coordinates_of_the_two_wide_fourier_rims as certify

join=F.J;paid=join.paid;geom=paid.geom

def setup(o,c,h,D,fd,ld,disk):
    L=o['material_length'];D['rim'][1,0,0,2]+=o['height']-float(D['height'])
    D['disk_nodes'][:,0,0,2]+=o['height']-float(D['height']);D['height']=np.array(o['height'])
    if not np.array_equal(D['rim'],c['rim']) or float(h['core'])!=.0017 or float(c['core'])!=.0017:raise ValueError('Wrong pose or original substrate')
    body=join.restore(o,c['rim'],c,h);raw=body.world.world.world
    rec=ld['new_positions'][3];end=rec['normalized_cauchy_extent'];extent=rec['physical_cauchy_extent'];use=fd['x']<=end*(1+1e-13)
    left=join.Collar(extent/end*fd['x'][use],fd['nodes'][use],L,0.,0)
    scale=float(D['scale']);cut=float(D['cut']);arc=scale*disk['arc'];v=disk['coefficients'].copy()
    v[:,0]*=scale;v[:,2]/=scale;v[:,0,0,2]+=o['height']-scale*float(disk['height'])
    if int(D['quarter']):
        modes=np.array([1.,-1j,-1.,1j])[np.arange(v.shape[2])%4];v=v[:,:,:,[1,0,2]]*modes[None,None,:,None]*np.array([-1.,1.,1.])
    right=join.Collar(arc,v,-L,cut,1)
    return body,[F.PhysicalRim(left,raw,0,L,extent),F.PhysicalRim(right,raw,1,L,(arc[-1]-cut)*.99)]

def physical_points(model,y,u):
    return np.concatenate([model.graph(y[i:i+64],u[i:i+64]) for i in range(0,len(y),64)],axis=1)

def main():
    p=argparse.ArgumentParser()
    for key in ('config','input','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='starting',joins=[],old_physical_open_widths_repeated=0,old_plane_point_trials_repeated=0,old_coordinate_optimizations=0,old_Cauchy_evolutions=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',doc)
    def load(group,key):
        info=cfg[group][key];f=a.input/group/info['name'];b=f.read_bytes()
        if len(b)!=info['bytes'] or hashlib.sha256(b).hexdigest()!=info['sha256']:raise ValueError('Incorrect '+str(info))
        if f.suffix=='.json':return json.loads(b)
        with np.load(f,allow_pickle=False) as ar:return {k:ar[k] for k in ar.files}
    def npz(name,**z):
        f=out/name;np.savez_compressed(f,**z);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    save()
    try:
        D=load('port','selected');c=load('prior','physical');h=load('prior','coordinates');ld=load('left','summary')
        previous=load('failed','summary');previous_graph=load('physical_graph','summary')
        if len(previous_graph['joins'])!=3 or previous_graph['selected']!=0 or not 3.93<previous_graph['joins'][0]['curvature_peak']<3.94:raise ValueError('Incorrect preceding physical return')
        if ld['new_positions'][3]['file']!=cfg['left']['field'] or previous['parent_coordinates']!=cfg['prior']['coordinates'] or previous['worlds'][0]['all_new_and_retained_peak_curvature']<1e8:raise ValueError('The identified failed material join or its original parent changed')
        body,ports=setup(o,c,h,D,load('left','field'),ld,load('disk','state'))
        original=[load('prior',n) for n in ('work','held')];witness=load('prior','witness')
        hard=geom.cloud(D,o['hard_angles']);r=o['design_reach'];L=o['material_length']
        doc.update(status='registered original two donor fields',preceding_actual=cfg['failed']['summary'],parent=cfg['prior']['physical'],
            recovered_left_right_six=previous['source_physical_seam_six_errors'],donors=previous['original_donors'])
        doc.update(previous_transverse_graph=cfg['physical_graph']['summary'],ordinary_transverse_trials_repeated=0,centerline_tubes=[])
        for side in range(2):
            doc['centerline_tubes'].append(certify.certificate(D['rim'][side,0],o['centerline_grid'],o['centerline_radii']));save()
        maps=[]
        for side,port in enumerate(ports):
            keep=witness['rows'][:,0]==side
            f=np.zeros((6,int(sum(keep)),3));f[0]=witness['X'][keep]
            Y,Q=port.project(f,witness['rows'][keep,3]);maps.append((np.flatnonzero(keep),Y[0],Q[0]))
        save();best=None
        for idx,recipe in enumerate(o['physical_transverse_scales']):
            core,extent=recipe
            rec=dict(core=core,outer_extent=extent,open_transverse_width=core/4,sections=[],material=[],status='reading physical charts')
            doc['joins'].append(rec);save()
            for p in ports:p.reset()
            graph=[model.MomentReturn(p,core,extent) for p in ports]
            X=[];N=[];peak=0.;R=0.;direct=[]
            try:
                for side,(gate,p0) in enumerate(zip(graph,ports)):
                    q=paid.S.tau*(np.arange(o['transverse_angles'])+.411)/o['transverse_angles']
                    levels=np.unique(np.r_[np.array(o['core_transverse_levels'])*core,np.array(o['outer_transverse_levels'])*extent,o['previous_peak_distances']])
                    y,u=np.meshgrid(p0.sign*levels,q,indexing='ij');y=y.ravel();u=u.ravel()
                    f=physical_points(gate,y,u)
                    z=prev.stats(f,y,u,r);z['side']=side;rec['sections'].append(z)
                    P,V,k,aa,*_=prev.measures(f);X.append(P);N.append(V);peak=max(peak,float(max(k)));R=max(R,float(max(geom.norm(P))))
                    direct.append((y,u,f));rec['rim_charts']=[v.report for v in ports];save()
                for side,(inds,y,q) in enumerate(maps):
                    inside=ports[side].sign*y<extent
                    keep=inds[~inside]
                    if len(keep):
                        X.append(witness['X'][keep]);N.append(witness['N'][keep])
                        peak=max(peak,float(np.max(abs(witness['rows'][keep,-2:]))));R=max(R,float(max(geom.norm(witness['X'][keep]))))
                    ids=np.flatnonzero(inside)
                    if len(ids):
                        wk=np.max(abs(witness['rows'][inds[ids],-2:]),axis=1)
                        ids=np.unique(np.r_[ids[::o['tube_witness_stride']],ids[np.argsort(wk)[-16:]]])
                        f=physical_points(graph[side],y[ids],q[ids]);rec.setdefault('changed_tube_witnesses',[]).append(prev.stats(f,y[ids],q[ids],r))
                        P,V,k,_,*_=prev.measures(f);X.append(P);N.append(V);peak=max(peak,float(max(k)));R=max(R,float(max(geom.norm(P))))
                    rec.setdefault('retained_prior_tube_count',[]).append(len(keep))
                rec['status']='both new physical charts resolved';save()
                mats=[]
                for st in original:
                    xx,uu=np.meshgrid(st['fraction'],st['u'],indexing='ij');xx=xx.ravel();uu=uu.ravel()
                    f=st['six'].reshape(6,-1,3).copy()
                    for side,p0 in enumerate(ports):
                        # The outer raw image is retained. The same material atlas is
                        # used on a collar chart within this previously fixed neighborhood.
                        use=np.flatnonzero(p0.sign*(xx-side)<o['material_chart_extent'])
                        for a0 in range(0,len(use),64):
                            ids=use[a0:a0+64];f[:,ids]=graph[side].registered(xx[ids],uu[ids],f[:,ids])
                    rec['material'].append(prev.stats(f,xx,uu,r,len(st['u'])))
                    P,V,k,_,*_=prev.measures(f);X.append(P);N.append(V);R=max(R,float(max(geom.norm(P))));peak=max(peak,float(max(k)))
                    mats.append(f.reshape(st['six'].shape))
                rec['material_overlap']=[]
                for side,p0 in enumerate(ports):
                    q=(np.arange(o['material_probe_angles'])+.277)*2*np.pi/o['material_probe_angles']
                    # For the material-chart switch check a displaced ring exactly on the outer material cut.
                    x=np.full_like(q,side+p0.sign*o['material_chart_extent']);old=body.geometry(x,q)[2];Y,Q=p0.project(old,q)
                    switch=float(min(p0.sign*Y[0]))
                    if switch<=extent:raise ValueError('The prescribed outer material chart cut meets the changed physical annulus')
                    levels=core*np.array([0.,.012,.025,.029,.038,.049,.054,.082,.16,.27,.58,1.08,1.7])
                    x,u=np.meshgrid(side+p0.sign*levels/L,q,indexing='ij');x=x.ravel();u=u.ravel();a0=body.geometry(x,u)[2]
                    f=np.concatenate([graph[side].registered(x[i:i+64],u[i:i+64],a0[:,i:i+64]) for i in range(0,len(x),64)],axis=1)
                    z=prev.stats(f,x,u,r);z['physical_distance_at_outer_material_cut_lower']=switch
                    z['literal_open_core_six']=np.max(abs(f[:,:2*len(q)]-p0.hard(x[:2*len(q)],u[:2*len(q)])),axis=(1,2)).tolist()
                    rec['material_overlap'].append(z)
                    P,V,k,_,*_=prev.measures(f);X.append(P);N.append(V);R=max(R,float(max(geom.norm(P))));peak=max(peak,float(max(k)))
                X=np.concatenate(X);N=np.concatenate(N);ordered=paid.probe.test_contacts(X,N,hard,[o['height']/5,r,o['auxiliary_radius']])
                rec.update(status='whole spatial and material reads complete',curvature_peak=peak,maximum_origin_radius=R,contacts=ordered,
                    new_signed_offset_flows=geom.flow(X,N,r),rim_charts=[p.report for p in ports])
                score=max(r*peak,R/(5*r),1+max(v['penetration'] for v in ordered[1]['ordered'])/r)
                if best is None or score<best:
                    best=score;doc['selected']=idx
                    doc['whole_fields']=[npz('wide-compact-return-material-'+str(i)+'.npz',fraction=st['fraction'],u=st['u'],six=z,core=core,extent=extent)
                        for i,(z,st) in enumerate(zip(mats,original))]
                    doc['physical_sections']=[npz('wide-compact-return-section-'+str(i)+'.npz',y=y,q=q,six=f,core=core,extent=extent) for i,(y,q,f) in enumerate(direct)]
            except (ValueError,np.linalg.LinAlgError,FloatingPointError) as er:rec.update(status='unresolved',error=repr(er),rim_charts=[p.report for p in ports])
            save()
        doc['status']='complete'
        doc['scope_centerline_tubes']='The rational centerline calculation concerns every angle on the two finite primary Fourier rim curves. Its radius is not a reach bound on the two-dimensional surface.'
        doc['scope']='Each constructed physical chart uses the original donor as an open set and the old real spatial surface past its outer extent. The numbers are finite readings of the archived material positions. Local and global chart validity, all pairs of the joined ODE surface and a common rotational metric require separate enclosures.'
        save()
    except BaseException as e:doc.update(status='failure',error=repr(e));save();raise
if __name__=='__main__':main()
