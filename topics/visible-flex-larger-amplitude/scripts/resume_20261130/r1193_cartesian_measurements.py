"""Run152: complete physical replays against the independent fixed R1193 metric.

Every original closed-mesh normal pair, phase and saved whole mesh is retained.
Actual current pulse/taper material probes evaluate all Gram rows and curvature.
Every replay measures its own actual corrected initial surface separately from g. All outputs are finite measurements, not continuum bounds.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'resume_20261129'))
import r1036_wide_whole_sphere_terminal as prev
from r1193_sparse_cartesian_world import (Mesh,Tiled,joins,base,target,CARRIER,CLOCK,FEATURE,
    GRIP_MATERIAL_X,GRIP_MATERIAL_Y,current_probes,digest,native)
from r1165_whole_initial_pl_distance import point_to_surface
common,geom=prev.common,prev.geom


def fixed_data(mesh):
    a=target(mesh.labels,mesh.a,mesh.u)
    return (a[:,0],a[:,1],a[:,2],np.sqrt(a[:,0]*a[:,2]-a[:,1]**2),np.zeros((len(a),3)))

def fixed_gauss(mesh):
    result=np.empty(len(mesh.a))
    top=mesh.labels=="top"
    if np.any(top):
        a,ap,app,*_=native.taper(mesh.a[top])
        r=native.profile(mesh.u[top],0.)[3]
        result[top]=-(ap*ap+a*app)*r/(1+.5*a*a*r)
    other=np.flatnonzero(~top)
    if len(other):
        jets=base(mesh.labels[other],mesh.a[other],mesh.u[other],0.)
        g=common.metric_data(jets)
        normal=g[4]/g[3][:,None]
        b=[np.einsum("ni,ni->n",normal,jets[:,k]) for k in (3,4,5)]
        result[other]=(b[0]*b[2]-b[1]**2)/g[3]**2
    return result

def metric(mesh,j,actual_initial):
    own=common.metric_data(actual_initial);fixed=fixed_data(mesh)
    normal,forms=prev.material_forms(j,own,fixed,mesh)
    g=common.metric_data(j)
    def tensor(a,b,c):
        return np.stack((np.stack((a,b),axis=-1),np.stack((b,c),axis=-1)),axis=-2)
    inverse=np.linalg.inv(np.linalg.cholesky(tensor(*fixed[:3])))
    diff=inverse@tensor(g[0]-fixed[0],g[1]-fixed[1],g[2]-fixed[2])@inverse.transpose(0,2,1)
    entries={}
    for a,b in ((0,0),(0,1),(1,1)):
        values=diff[:,a,b];at=int(np.argmax(abs(values)))
        entries[str(a)+str(b)]=dict(value=float(values[at]),address=mesh.address(at))
    forms["all_three_fixed_rows"]=entries
    for chart,piece in forms["pieces"].items():
        ids=np.flatnonzero(mesh.labels==chart)
        ratios=g[3][ids]/fixed[3][ids];at=int(ids[np.argmin(ratios)])
        piece["actual_initial_area_ratio_minimum"]=piece["area_ratio_minimum"]
        piece["area_ratio_minimum"]=dict(value=float(g[3][at]/fixed[3][at]),address=mesh.address(at),undefined=0)
    forms["actual_initial_area_ratio_minimum"]=forms["area_ratio_minimum"]
    area=g[3]/fixed[3];at=int(np.argmin(area))
    forms["area_ratio_minimum"]=dict(value=float(area[at]),address=mesh.address(at),undefined=0)
    second=[np.einsum("ni,ni->n",normal,j[:,k]) for k in (3,4,5)]
    current=(second[0]*second[2]-second[1]**2)/g[3]**2
    frozen=fixed_gauss(mesh);indices=np.flatnonzero(abs(frozen)>1e-6)
    forms["intrinsic_sign_samples"]=dict(nonzero_reference=len(indices),
        opposite_or_zero=int(np.sum(frozen[indices]*current[indices]<=0)))
    point=int(np.argmin(np.where(mesh.labels=="top",
        (mesh.a-(.1405+.127*np.sqrt(2/3)))**2+(mesh.u+2*native.W)**2,np.inf)))
    forms["fixed_packet_station"]=dict(address=mesh.address(point),matrix=diff[point].tolist(),
        requested_material=dict(chart="top",x=float(.1405+.127*np.sqrt(2/3)),y=float(-2*native.W)),
        scope="Nearest actual material sample; not an asserted continuum maximum")
    forms["fixed_target_scope"]="Independent prescribed R1193 metric, never reset to the corrected t=0 form"
    return normal,forms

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
        ref=direct_jets(w,probe,0.)
        _,row=metric(probe,direct_jets(w,probe,t),ref)
        reports.append(dict(topology=probe.facts,forms=row))
        merge_forms(forms,row)
    forms['probe_reports']=reports
    forms['finite_sampling_scope']='closed material mesh plus actual current physical pulse and taper probes; each address identifies its own grid'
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
    grip=w.direct('top',x,y,t)[:,0]
    original=w.direct('top',x,y,0.)[:,0]
    tip=w.direct('bottom',[0.],[.75],t)[0,0]
    return dict(grip_pair_diameter=float(np.linalg.norm(grip[1]-grip[0])),
        grip_pair_material_motion=float(np.linalg.norm(grip-original,axis=1).max()),
        grip_material_xy=list(zip(x.tolist(),y.tolist())),current_bottom_tip=tip.tolist())


class Replay:
    def __init__(self,w,nr,nq):
        self.mesh=Mesh(nr,nq);self.table=Tiled(w,self.mesh);self.w=w;self.nq=int(nq)
        self.p0=self.table.initial[:,0];self.tree0=cKDTree(self.p0)
        self.d0=geom.diameter(self.p0);n0,_=metric(self.mesh,self.table.initial,self.table.initial)
        self.edge0=common.triangle_geometry(self.p0,n0,self.mesh)['largest_edge']
        self.h0=(float(ConvexHull(self.p0).volume),float(np.linalg.norm(self.p0-self.p0.mean(0),axis=1).max()))
    def forms(self,t,probes=True):
        j=self.table.initial if t==0. else self.table.field(t);n,f=metric(self.mesh,j,self.table.initial)
        if probes:f=with_current_probes(self.w,self.mesh,t,self.nq,f)
        row=dict(phase=float(t),fixed_gram=f['original_initial_relative_gram']['value'],
            principal_absmax=f['principal_absmax']['value'],area_min=f['area_ratio_minimum']['value'],
            invalid_normals=f['invalid_normals'],
            position_departure=float(np.linalg.norm(self.table.correction(float(t))[:,0],axis=-1).max()))
        return j,n,f,row
    def body(self,t,j,n,contacts,join_jets):
        m=self.mesh;p=j[:,0];tree=cKDTree(p);d=geom.diameter(p)
        poly=common.triangle_geometry(p,n,m)
        norm=geom.ordered_chords(p,n,m.edges)
        hb=common.held_distance(p,self.p0,self.tree0,poly['largest_edge'],self.edge0)
        supports=(p.max(0)-self.p0.max(0)).tolist()+(p.min(0)-self.p0.min(0)).tolist()
        q=prev.quotient(p,self.p0,d['value'],self.d0['value'],self.h0)
        mark=marks(self.w,t)
        witness=point_to_surface(np.asarray(mark['current_bottom_tip']),self.p0,m.faces)
        held=max(hb['finite_mesh_lower'],max(abs(v) for v in supports),witness['reported_lower'])
        row=dict(
            required_radius_from_sampled_D=.1*self.d0['value'],required_radius_from_design_D_upper=.140,
            marked_whole_PL_distance=witness['reported_lower'],ordered_inverse=norm['maximum'],coincident=norm['distinct_material_coincident_pairs'],
            diameter=d['value'],held_lower=held,held_upper=hb['finite_mesh_upper'],held_ratio=held/self.d0['value'],
            grip_ratio=mark['grip_pair_diameter']/self.d0['value'],grip_motion=mark['grip_pair_material_motion'],
            quotient_lower=q['finite_PL_lower'],quotient_upper=q['actual_corresponding_triangles_upper'],
            volume=poly['signed_volume'],face_orientation_errors=poly['faces_with_nonpositive_normal_alignment'])
        fact=dict(polyhedron=poly,diameter=d,ordered=norm,held=hb,supports=supports,quotient=q,marks=mark,
            whole_initial_PL_witness=witness,geometry_design=dict(D_upper=1.40,radius=.140,
                scope='design thresholds; finite corrected R1193 evaluator has no proved whole-diameter or uniform tube bound'))
        if norm['ordered_vertices'] is not None:
            fact['ordered_witness']=[m.address(v) for v in norm['ordered_vertices']]
        if contacts:
            probe=geom.triangle_contacts(p,m.faces);fact['contacts']=probe
            row['possible_contacts']=sum(probe['possible_contacts_by_shared_vertex_count'])
            fact['normal_balls']=prev.balls(p,n,tree,.10*self.d0['value'],m)
            fact['normal_balls_design_D_upper']=prev.balls(p,n,tree,.140,m)
            row['largest_ball_shortfall']=max(a['shortfall'] for a in fact['normal_balls'].values() if isinstance(a,dict))
            row['largest_ball_shortfall_at_design']=max(a['shortfall'] for a in fact['normal_balls_design_D_upper'].values() if isinstance(a,dict))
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
            j=tab.field(float(t));_,f=metric(mesh,j,tab.initial)
            f=with_current_probes(w,mesh,float(t),nq,f)
            jw,n,_,_=physical.forms(float(t),probes=False)
            fact,val=physical.body(float(t),jw,n,False,False)
            row=dict(phase=float(t),fixed_gram=f['original_initial_relative_gram']['value'],
                principal_absmax=f['principal_absmax']['value'],area_min=f['area_ratio_minimum']['value'],
                invalid_normals=f['invalid_normals'],
                position_departure=float(np.linalg.norm(tab.correction(float(t))[:,0],axis=-1).max()),**val)
            rows.append(row);records.append(dict(phase=float(t),whole=f['original_initial_relative_gram'],
                principal=f['principal_absmax'],pieces=f['pieces'],rows=f['all_three_fixed_rows'],
                station=f['fixed_packet_station'],ordered=fact.get('ordered_witness'),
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
             fixed_metric='Independent target; each actual corrected F0 is measured separately',
             sampling_scope='Every closed-mesh pair and every original phase, with additional actual moving pulse/taper Gram and curvature probes',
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
