"""Run148: full independent physical replays on the actual finite R1165 metric.

Every original closed-mesh normal pair, phase and saved whole mesh is retained.
Additional current-front/current-prebend material probes evaluate all Gram rows
and principal curvature. All outputs are finite measurements, not continuum bounds.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'resume_20261129'))
import r1036_wide_whole_sphere_terminal as prev
from r1165_cartesian_world import (Mesh,Tiled,joins,base,CARRIER,CLOCK,FEATURE,
    GRIP_MATERIAL_X,GRIP_MATERIAL_Y,front_probe,front_knots,physical_phase,Y_KNOTS,digest)
from r1165_whole_initial_pl_distance import point_to_surface
common,geom=prev.common,prev.geom


def metric(mesh,j,ref):
    old=common.metric_data(ref);n,forms=prev.material_forms(j,old,old,mesh)
    g=common.metric_data(j);inv=np.linalg.inv(np.linalg.cholesky(np.stack((
        np.stack((old[0],old[1]),axis=-1),np.stack((old[1],old[2]),axis=-1)),axis=-2)))
    def tensor(a,b,c):
        return np.stack((np.stack((a,b),axis=-1),np.stack((b,c),axis=-1)),axis=-2)
    diff=inv@tensor(g[0]-old[0],g[1]-old[1],g[2]-old[2])@inv.transpose(0,2,1)
    rows={}
    for i,k in ((0,0),(0,1),(1,1)):
        vals=diff[:,i,k];arg=int(np.argmax(np.abs(vals)))
        rows[str(i)+str(k)]=dict(value=float(vals[arg]),address=mesh.address(arg))
    forms['all_three_fixed_rows']=rows
    oldn=old[4]*mesh.sign[:,None]/old[3][:,None]
    def second(j,n):
        return tuple(np.einsum('ni,ni->n',j[:,k],n) for k in (3,4,5))
    bs=second(j,n);br=second(ref,oldn)
    kc=(bs[0]*bs[2]-bs[1]**2)/g[3]**2
    kr=(br[0]*br[2]-br[1]**2)/old[3]**2
    ids=np.flatnonzero(abs(kr)>1e-6)
    forms['intrinsic_sign_samples']=dict(nonzero_reference=len(ids),opposite_or_zero=int(np.sum(kr[ids]*kc[ids]<=0)))
    mark=int(np.argmin(np.where(mesh.labels=='outgoing',(mesh.a-2.85/2)**2+(mesh.u-np.pi/2)**2,np.inf)))
    forms['registered_channel_station']=dict(address=mesh.address(mark),matrix=diff[mark].tolist(),
        requested_material=dict(chart='outgoing',a=2.85/2,u=float(np.pi/2)),
        scope='nearest actual sample to this fixed material mark, not an asserted global maximum')
    return n,forms


class CurrentPrebendProbe:
    """Actual current Y knots, not their initial material-angle approximations."""
    def __init__(self,mesh,t):
        self.phase=float(t);labels=[];aa=[];uu=[];counts={}
        for chart in ('outgoing','turn','returning'):
            radial=np.unique(mesh.a[mesh.labels==chart])
            required=([0.,.5,1.] if chart=='turn' else [0.,2.85,*front_knots(t)])
            radial=np.unique(np.r_[radial,required])
            radius=CARRIER._profile(chart,radial,physical_phase(t))[0][:,0]
            total=0
            for a,r in zip(radial,radius):
                ratio=np.asarray(Y_KNOTS)/(.997*r)
                valid=abs(ratio)<=1.+8*np.finfo(float).eps
                theta=np.arcsin(np.clip(ratio[valid],-1.,1.))
                angles=np.unique(np.mod(np.r_[theta,np.pi-theta],2*np.pi))
                labels.extend([chart]*len(angles));aa.extend([float(a)]*len(angles))
                uu.extend(angles.tolist());total+=len(angles)
            counts[chart]=dict(radial_nodes=len(radial),nodes=total)
        self.labels=np.asarray(labels);self.a=np.asarray(aa);self.u=np.asarray(uu)
        self.sign=np.where(self.labels=='returning',1.,-1.)
        word=('\n'.join(labels)).encode()+self.a.astype('<f8').tobytes()+self.u.astype('<f8').tobytes()
        self.facts=dict(sample='actual current pre-bend Y intersections on every sampled side/turn ring',
            material_phase=self.phase,carrier_phase=float(physical_phase(t)),current_y_knots=list(Y_KNOTS),
            counts=counts,nodes=len(self.a),material_address_sha256=digest(word),
            scope='finite extra material probes; not a closed mesh or continuous coverage certificate')
    def address(self,i):
        i=int(i)
        return dict(vertex=i,probe_vertex=i,grid='current_prebend_probe',chart=str(self.labels[i]),
            a=float(self.a[i]),u=float(self.u[i]),t=self.phase)


def current_probes(mesh,t,nq):
    return (front_probe(t,nq),CurrentPrebendProbe(mesh,t))


def direct_jets(w,mesh,t):
    out=np.empty((len(mesh.a),6,3))
    for chart in np.unique(mesh.labels):
        ids=np.flatnonzero(mesh.labels==chart)
        for start in range(0,len(ids),1024):
            take=ids[start:start+1024]
            out[take]=w.direct(str(chart),mesh.a[take],mesh.u[take],float(t))
    return out


def merge_forms(target,extra):
    keys=('own_initial_relative_gram','original_initial_relative_gram','principal_absmax','area_ratio_minimum')
    def merge_row(a,b,small=False):
        av,bv=a.get('value'),b.get('value')
        choose=bv is not None and (av is None or (bv<av if small else bv>av))
        out=dict(b if choose else a);out['undefined']=a.get('undefined',0)+b.get('undefined',0)
        return out
    old=target['own_initial_relative_gram']['value'];new=extra['own_initial_relative_gram']['value']
    if new is not None and (old is None or new>old):
        target['worst_own_gram_in_radial_orthonormal_frame']=extra.get('worst_own_gram_in_radial_orthonormal_frame')
    for k in keys:target[k]=merge_row(target[k],extra[k],k=='area_ratio_minimum')
    for chart,rows in extra['pieces'].items():
        if chart not in target['pieces']:target['pieces'][chart]=rows
        else:
            for k in keys:target['pieces'][chart][k]=merge_row(target['pieces'][chart][k],rows[k],k=='area_ratio_minimum')
    for k,row in extra['all_three_fixed_rows'].items():
        if abs(row['value'])>abs(target['all_three_fixed_rows'][k]['value']):
            target['all_three_fixed_rows'][k]=dict(row)
    target['invalid_normals']+=extra['invalid_normals']
    for k in ('nonzero_reference','opposite_or_zero'):
        target['intrinsic_sign_samples'][k]+=extra['intrinsic_sign_samples'][k]


def with_current_probes(w,mesh,t,nq,forms):
    reports=[]
    for probe in current_probes(mesh,t,nq):
        ref=base(probe.labels,probe.a,probe.u,0.)
        _,row=metric(probe,direct_jets(w,probe,t),ref)
        reports.append(dict(topology=probe.facts,forms=row))
        merge_forms(forms,row)
    forms['probe_reports']=reports
    forms['finite_sampling_scope']='closed material mesh plus current front and current pre-bend probes; each address identifies its own grid'
    return forms


def extremes(rows):
    out={}
    for k in sorted({k for r in rows for k in r if k!='phase'}):
        pairs=[(r[k],r['phase']) for r in rows if isinstance(r.get(k),(int,float,np.number)) and np.isfinite(r[k])]
        if pairs:
            lo,hi=min(pairs),max(pairs)
            out[k]=dict(minimum=float(lo[0]),minimum_phase=float(lo[1]),maximum=float(hi[0]),maximum_phase=float(hi[1]))
    return out


def marks(w,t):
    x=np.asarray(GRIP_MATERIAL_X);y=np.asarray(GRIP_MATERIAL_Y)
    grip=w.direct('lower_cap',x,y,t)[:,0]
    original=base(np.full(2,'lower_cap'),x,y,0.)[:,0]
    tip=w.direct('upper_cap',[0.],[0.],t)[0,0]
    return dict(grip_pair_diameter=float(np.linalg.norm(grip[1]-grip[0])),
        grip_pair_material_motion=float(np.linalg.norm(grip-original,axis=1).max()),
        grip_material_xy=list(zip(x.tolist(),y.tolist())),current_upper_pole=tip.tolist())


class Replay:
    def __init__(self,w,nr,nq):
        self.mesh=Mesh(nr,nq);self.table=Tiled(w,self.mesh);self.w=w;self.nq=int(nq)
        self.p0=self.table.ref[:,0];self.tree0=cKDTree(self.p0)
        self.d0=geom.diameter(self.p0);n0,_=metric(self.mesh,self.table.ref,self.table.ref)
        self.edge0=common.triangle_geometry(self.p0,n0,self.mesh)['largest_edge']
        self.h0=(float(ConvexHull(self.p0).volume),float(np.linalg.norm(self.p0-self.p0.mean(0),axis=1).max()))
    def forms(self,t,probes=True):
        j=self.table.field(t);n,f=metric(self.mesh,j,self.table.ref)
        if probes:f=with_current_probes(self.w,self.mesh,t,self.nq,f)
        row=dict(phase=float(t),fixed_gram=f['original_initial_relative_gram']['value'],
            principal_absmax=f['principal_absmax']['value'],area_min=f['area_ratio_minimum']['value'],
            invalid_normals=f['invalid_normals'])
        return j,n,f,row
    def body(self,t,j,n,contacts,join_jets):
        m=self.mesh;p=j[:,0];tree=cKDTree(p);d=geom.diameter(p)
        poly=common.triangle_geometry(p,n,m)
        norm=geom.ordered_chords(p,n,m.edges)
        hb=common.held_distance(p,self.p0,self.tree0,poly['largest_edge'],self.edge0)
        supports=(p.max(0)-self.p0.max(0)).tolist()+(p.min(0)-self.p0.min(0)).tolist()
        q=prev.quotient(p,self.p0,d['value'],self.d0['value'],self.h0)
        mark=marks(self.w,t)
        witness=point_to_surface(np.asarray(mark['current_upper_pole']),self.p0,m.faces)
        held=max(hb['finite_mesh_lower'],max(abs(v) for v in supports),witness['reported_lower'])
        row=dict(
            required_radius_from_sampled_D=.1*self.d0['value'],required_radius_from_design_D_upper=.990,
            marked_whole_PL_distance=witness['reported_lower'],ordered_inverse=norm['maximum'],coincident=norm['distinct_material_coincident_pairs'],
            diameter=d['value'],held_lower=held,held_upper=hb['finite_mesh_upper'],held_ratio=held/self.d0['value'],
            grip_ratio=mark['grip_pair_diameter']/self.d0['value'],grip_motion=mark['grip_pair_material_motion'],
            quotient_lower=q['finite_PL_lower'],quotient_upper=q['actual_corresponding_triangles_upper'],
            volume=poly['signed_volume'],face_orientation_errors=poly['faces_with_nonpositive_normal_alignment'])
        fact=dict(polyhedron=poly,diameter=d,ordered=norm,held=hb,supports=supports,quotient=q,marks=mark,
            whole_initial_PL_witness=witness,geometry_design=dict(D_upper=9.90,radius=.990,
                scope='design thresholds; finite R1165 evaluator has no proved whole-diameter or uniform tube bound'))
        if norm['ordered_vertices'] is not None:
            fact['ordered_witness']=[m.address(v) for v in norm['ordered_vertices']]
        if contacts:
            probe=geom.triangle_contacts(p,m.faces);fact['contacts']=probe
            row['possible_contacts']=sum(probe['possible_contacts_by_shared_vertex_count'])
            fact['normal_balls']=prev.balls(p,n,tree,.10*self.d0['value'],m)
            fact['normal_balls_design_D_upper']=prev.balls(p,n,tree,.990,m)
            row['largest_ball_shortfall']=max(a['shortfall'] for a in fact['normal_balls'].values() if isinstance(a,dict))
            row['largest_ball_shortfall_at_0990']=max(a['shortfall'] for a in fact['normal_balls_design_D_upper'].values() if isinstance(a,dict))
        if join_jets:
            fact['join_jets']=joins(self.w,m.q,t)
            row['largest_seam_jet_gap']=max(max(v) for v in fact['join_jets'].values())
        return fact,row


def measure(w,cfg,phases,progress=None):
    result={}
    for mode,factor in [('native',1),('doubled',2)]:
        nr=factor*cfg['validation_radial'];nq=factor*cfg['validation_angular']
        mesh=Mesh(nr,nq);tab=Tiled(w,mesh)
        physical=Replay(w,factor*cfg['world_radial'],factor*cfg['world_angular'])
        rows=[];records=[]
        for t in phases:
            j=tab.field(float(t));_,f=metric(mesh,j,tab.ref)
            f=with_current_probes(w,mesh,float(t),nq,f)
            jw,n,_,_=physical.forms(float(t),probes=False)
            fact,val=physical.body(float(t),jw,n,False,False)
            row=dict(phase=float(t),fixed_gram=f['original_initial_relative_gram']['value'],
                principal_absmax=f['principal_absmax']['value'],area_min=f['area_ratio_minimum']['value'],
                invalid_normals=f['invalid_normals'],**val)
            rows.append(row);records.append(dict(phase=float(t),whole=f['original_initial_relative_gram'],
                principal=f['principal_absmax'],pieces=f['pieces'],rows=f['all_three_fixed_rows'],
                station=f['registered_channel_station'],ordered=fact.get('ordered_witness'),
                probes=f['probe_reports'],whole_initial_PL_witness=fact['whole_initial_PL_witness'],
                sign=f['intrinsic_sign_samples']))
            if progress:progress(mode,row)
        result[mode]=dict(completed=len(rows),topology=mesh.facts,physical_topology=physical.mesh.facts,
            initial_mesh_D=physical.d0['value'],extrema=extremes(rows),phases=rows,actual_extreme_addresses=records)
    return result


def terminal(w,folder,settings,progress):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    ph=np.unique(np.r_[np.linspace(0,1,settings['regular_phase_count']),settings['additional_phase_fractions']])
    save=np.asarray(settings['mesh_phase_fractions'])
    modes=[('native',Replay(w,settings['radial']//2,settings['angular']//2)),
           ('doubled',Replay(w,settings['radial'],settings['angular']))]
    idx=dict(terminal_word=w.identity(),requested_phases=len(ph),requested_meshes=len(save),
             topologies={a:b.mesh.facts for a,b in modes},initial_mesh_D=modes[-1][1].d0['value'],
             clock=dict(CLOCK),feature=dict(FEATURE),
             sampling_scope='Every closed-mesh pair and every original phase, with additional actual moving front/pre-bend Gram and curvature probes',
             phases=[],meshes=[],detail_files=[],errors=[])
    histories={k:[] for k,_ in modes}
    for i,t in enumerate(ph):
        detail=dict(phase=float(t));errs=[]
        for name,rp in modes:
            try:
                j,n,f,row=rp.forms(float(t))
                if name=='doubled' and np.min(abs(save-t))<1e-13:
                    rec=common.write_mesh(folder/('phase-%03d.ply.gz'%i),j[:,0],rp.mesh.faces,w.identity()['sha256'],float(t))
                    idx['meshes'].append(dict(phase=float(t),**rec))
                geo,joined=rp.body(float(t),j,n,True,True);row.update(joined)
                detail[name]=dict(forms=f,geometry=geo,whole=row);histories[name].append(row)
            except Exception as error:
                errs.append(dict(mode=name,type=type(error).__name__,message=str(error)))
        detail['errors']=errs
        problems=[];clean=prev.json_ready(detail,problems)
        if problems:errs.append(dict(where='nonfinite',fields=problems))
        if errs:idx['errors'].append(dict(phase=float(t),errors=errs))
        rec=common.put_json(folder/('phase-%03d-geometry.json'%i),clean)
        idx['detail_files'].append(dict(phase=float(t),**rec))
        if 'native' in detail and 'doubled' in detail:idx['phases'].append(float(t))
        progress(dict(terminal_phase=float(t),completed_phases=len(idx['phases']),completed_meshes=len(idx['meshes']),
            native=detail.get('native',{}).get('whole'),doubled=detail.get('doubled',{}).get('whole'),errors=errs))
    idx['completed_phases']=len(idx['phases']);idx['extrema']={n:extremes(rows) for n,rows in histories.items()}
    idx['index_file']=common.put_json(folder/'closed-geometry-index.json',idx)
    return idx


# Shared formulas retain their caller-supplied dependencies.
def shared_point(BASELINE, CLOCK, FEATURE, GRIP_TRANSITION, identity, json, np, folder, name, world):
    path=folder/(name+'-field.npz')
    np.savez(path,family=world.family,order=world.order,time_degree=world.degree,
             keys=np.asarray(world.keys,dtype='<i4'),coefficients=world.z.astype('<f8'),
             basis='all three Cartesian components; t^2 times Chebyshev(2t-1)',
             current_carrier_git_blob_sha=BASELINE['git_blob_sha'],
             current_carrier_sha256=BASELINE['sha256'],
             grip_transition=json.dumps(GRIP_TRANSITION,sort_keys=True,separators=(',',':')),
             clock=json.dumps(CLOCK,sort_keys=True,separators=(',',':')),
             feature=json.dumps(FEATURE,sort_keys=True,separators=(',',':')))
    return dict(field_identity=world.identity(),archive=identity(path))


def shared_fixed_target(Mesh, base, hashlib, json, np, params):
    mesh=Mesh(29,40);h=hashlib.sha256()
    h.update(json.dumps(params['fixed_geometry'],sort_keys=True,separators=(',',':')).encode())
    jet=base(mesh.labels,mesh.a,mesh.u,0.)
    for name in np.unique(mesh.labels):
        i=mesh.labels==name;data=jet[i];tangent=data[:,1:3]
        gram=tangent@tangent.transpose(0,2,1)
        h.update(str(name).encode());h.update(gram.astype('<f8').tobytes())
        h.update(data.astype('<f8').tobytes())
    return dict(sha256=h.hexdigest(),source=params['fixed_geometry'],witness_grid=mesh.facts,
        definition='all three Gram rows from the actual order-22, eight-term R1165 t=0 Cartesian six-jet on all five charts; independent of every fitted coefficient')


def shared_compare(Mesh, Tiled, current_probes, direct_jets, np, first, last, cfg):
    mesh=Mesh(cfg['validation_radial'],cfg['validation_angular'])
    left,right=Tiled(first,mesh),Tiled(last,mesh);maxima=np.zeros(6)
    times=np.linspace(0,1,cfg['validation_phases'])
    for t in times:
        dj=left.field(float(t))-right.field(float(t))
        maxima=np.maximum(maxima,np.linalg.norm(dj,axis=-1).max(axis=0))
        for probe in current_probes(mesh,float(t),cfg['validation_angular']):
            delta=direct_jets(first,probe,float(t))-direct_jets(last,probe,float(t))
            maxima=np.maximum(maxima,np.linalg.norm(delta,axis=-1).max(axis=0))
    return dict(phases=len(times),six_jet_max=maxima.tolist(),current=first.identity(),other=last.identity(),
        scope='same original material six-jet on the entire fixed validation mesh plus actual current front/prebend probes at every original comparison phase')
