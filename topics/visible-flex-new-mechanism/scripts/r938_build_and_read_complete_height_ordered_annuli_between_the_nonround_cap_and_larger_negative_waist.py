"""Develop complete height graphs with measured full material metrics, hard rim two-jets, shape operators and ordered contacts."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from scipy.spatial import cKDTree
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as graph

def plain(o):
    if isinstance(o,dict):return {k:plain(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [plain(v) for v in o]
    if isinstance(o,np.ndarray):return plain(o.tolist())
    if isinstance(o,np.generic):return o.item()
    return o

def metric(L,Pj,vj,ppj,S,cut):
    p=S*np.sin(cut);v=-np.cos(cut);a=-p/S**2
    def jet(p,v,acc):
        return [np.log(p),L*v/p,L**2*(acc/p-(v/p)**2)]
    return BPoly.from_derivatives([0.,1.],[jet(Pj,vj,ppj),jet(p,v,a)])

def balls(X,N,r):
    tree=cKDTree(X);out=[]
    for sign in [-1,1]:
        distance,idx=tree.query(X+sign*r*N,k=8)
        l2=np.einsum('ijk,ijk->ij',X[idx]-X[:,None],X[idx]-X[:,None])
        distance=np.where(l2>1e-16,distance,np.inf);j=np.argmin(distance,axis=1)
        gaps=r-distance[np.arange(len(j)),j];i=int(np.argmax(gaps));to=int(idx[i,j[i]])
        out.append(dict(sign=sign,penetration=gaps[i],source=i,target=to,from_xyz=X[i],to_xyz=X[to]))
    return out

def measure(model,clock,rad,angles,hard,S,h,H,cut,r,ngcap):
    x,u=np.meshgrid(rad,angles,indexing='ij');field,info=model.field(x,u)
    X,T,U,A,B,C=field;L=model.L;P=np.exp(clock(rad))
    rel=np.stack((T/L,U/P[:,None,None]),axis=-2)
    gram=rel@np.swapaxes(rel,-1,-2);eig=np.linalg.eigvalsh(gram)
    loc=np.unravel_index(np.abs(eig-1).argmax(),eig.shape)
    cross=np.cross(U,T);area=np.linalg.norm(cross,axis=-1);N=cross/np.maximum(area[...,None],1e-300)
    # R(z,phi) with positive radial lapse has the standard outward orientation Xu cross Xx.
    radii=np.linalg.norm(X[:,:,:2],axis=-1);er=X[:,:,:2]/radii[...,None]
    normal_support=np.einsum('ijk,ijk->ij',N[:,:,:2],er)
    # The world shape is measured in regular physical coordinates t,phi, independent of material folds.
    t=graph.Jet(info['t'][0],1,0);ph=graph.Jet(info['phase'][0],0,1)
    raw=model.radial_graph(t,ph)
    W,Tx,Up,Ax,Bx,Cp=raw
    cr=np.cross(Up,Tx);m=np.linalg.norm(cr,axis=-1);Nphysical=cr/m[...,None]
    unit=np.stack((Tx,Up),axis=-2);I=unit@np.swapaxes(unit,-1,-2)
    diag=[-np.einsum('ijk,ijk->ij',Nphysical,z) for z in (Ax,Bx,Cp)]
    II=np.stack((np.stack(diag[:2],axis=-1),np.stack(diag[1:],axis=-1)),axis=-2)
    J=np.linalg.inv(np.linalg.cholesky(I));kap=np.linalg.eigvalsh(J@II@np.swapaxes(J,-1,-2))
    peak=np.unravel_index(abs(kap).argmax(),kap.shape)
    # Match a static cap/shoulder cloud with both real annular halves; labels are archived with this read.
    angle=np.unique(np.r_[graph.PER*(np.arange(ngcap)+.271)/ngcap,np.arange(4)*np.pi/2])
    beta=np.unique(np.r_[0,cut*(np.arange(12)+.19)/12,cut]);bc,uc=np.meshgrid(beta,angle,indexing='ij')
    cap=graph.cap_six(S,h,H,bc,uc)
    # X_u cross X_s, with s directed toward the regular pole, points outward.
    nor=np.cross(cap[2],cap[1]);nn=np.linalg.norm(nor,axis=-1);nor[1:]/=nn[1:,:,None];nor[0]=[0,0,1]
    hdX,hdN=hard
    world=np.vstack((hdX,cap[0,0,:1],cap[0,1:].reshape(-1,3),W.reshape(-1,3)))
    normal=np.vstack((hdN,nor[0,:1],nor[1:].reshape(-1,3),Nphysical.reshape(-1,3)))
    flip=np.array([1,1,-1]);world=np.vstack((world,world*flip));normal=np.vstack((normal,normal*flip))
    ix=np.linalg.norm(world,axis=1).argmax();R=float(np.linalg.norm(world[ix]))
    data=dict(grid=[len(rad),len(angles)],scope='complete Cartesian function evaluated on these original-material grids',
        normalized_gram_extremes=[eig.min(),eig.max()],gram=float(np.max(abs(eig-1))),gram_peak=[rad[loc[0]],angles[loc[1]]],
        absolute_shape=float(abs(kap[peak])),shape_peak=[rad[peak[0]],angles[peak[1]],info['t'][0][peak[:2]],info['phase'][0][peak[:2]]],
        shape_range=[kap.min(),kap.max()],measured_bend_excess=r*abs(kap[peak])-1,
        material_minimum_jacobian=info['chart_jacobian'].min(),minimum_radial_density_control=info['density_controls'].min(),
        minimum_signed_radial_normal_component=normal_support.min(),height_coordinate_range=[info['t'][0].min(),info['t'][0].max()],
        source_radius=R,required_radius_if_physically_antipodal=R/5,extreme_world=world[ix],balls=balls(world,normal,r),
        raw_material_position_consistency=np.max(np.abs(W-X)),min_actual_radius=radii.min(),
        minimum_physical_area=m.min(),field_coefficient_ranges=[P.min(),P.max()])
    return data,field,kap,eig,info

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());arena=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    o=cfg['operator'];start=time.perf_counter_ns();doc=dict(status='entered',cases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        tmp=out/'next.json';tmp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def emit(k,row):print('FULL_LARGE_SHOULDER_POLAR_HEIGHT_GRAPH',k,json.dumps(plain(row),allow_nan=False),flush=True)
    def arc(name,**data):
        p=out/name;np.savez_compressed(p,**data)
        with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        return dict(name=p.name,bytes=p.stat().st_size,sha256=sha)
    save()
    try:
        with np.load(arena/o['restart']) as f:
            native_u=f['u'];native_six=f['native_six_physical_jets'];Pj,vj,ppj,_=f['metric']
            old_u=f['registered_u'];old_W=f['registered_six_physical_jets']
            left=graph.Edge(native_u,native_six)
        hard=[[],[]]
        for k in o['cloud_stations']:
            with np.load(arena/f'larger-shoulder-16384-station-{k:03}.npz') as f:
                for j,m in enumerate([0,3]):
                    hard[j].append(f['frame'][m,::o['cloud_stride']]*(1 if j==0 else -1))
        hard=tuple(np.vstack(g) for g in hard)
        doc['source']=dict(left=left.minimum_source_determinant,Pj=Pj,vj=vj,ppj=ppj,
                native_reference=o['restart_sha256']);save()
        S,h,r=o['S'],o['h'],o['r'];pool=[]
        for i,params in enumerate(o['designs']):
            cut,H,L=params[:3];sw=params[3:5];angle=graph.PER*np.arange(o['cap_native'])/o['cap_native']
            core_W=graph.cap_six(S,h,H,cut,angle);right=graph.Edge(angle,core_W)
            chart=graph.Cylinder(left,right,L,sw,o['angle_width'],o['density_width'],params[5:])
            clock=metric(L,Pj,vj,ppj,S,cut)
            c=dict(index=i,parameters=params,r=r,right_source_determinant=right.minimum_source_determinant);doc['cases'].append(c)
            # A literal replay of both complete two-jets, including every nonuniform stored native angle.
            def boundary(x,u):
                ww,_=chart.field(np.full_like(u,x),u)
                return ww/np.array([1,L,1,L**2,L,1])[:,None,None]
            c['left_native_max']=np.max(abs(boundary(0.,native_u)-native_six),axis=(1,2))
            c['left_original_check']=np.max(abs(boundary(0.,old_u)-old_W),axis=(1,2))
            c['core_native_max']=np.max(abs(boundary(1.,angle)-core_W),axis=(1,2))
            if max(c['left_native_max'])>2e-5 or max(c['core_native_max'])>2e-6:
                raise ValueError('Full native physical rim two-jet failed to restore: '+str(c))
            profile=arc(f'complete-height-graph-{i:02}-definition.npz',design=params,S_h_r=[S,h,r],phase_width=o['angle_width'],
                density_width=o['density_width'],cap_native=o['cap_native'],metric_logbernstein=clock.c,metric_knots=clock.x,
                native_source_sha=np.array(o['restart_sha256']))
            c['definition']=profile;save()
            def layout(spec):
                nr,na,offset=spec
                t=np.unique(np.r_[np.linspace(0,1,nr),np.array([.006,.017,.032,.071,.117,.231,.499,.777,.913,.974,.993]),
                               o['density_width'][0],1-o['density_width'][1],o['angle_width'][0],1-o['angle_width'][1]])
                u=np.unique(np.r_[graph.PER*(np.arange(na)+offset)/na,np.arange(4)*np.pi/2,native_u[::o['extra_native_stride']]])
                return t,u
            for j,spec in enumerate(o['layouts']):
                rad,ang=layout(spec);stats,F,kappa,eig,info=measure(chart,clock,rad,ang,hard,S,h,H,cut,r,o['cap_cloud_angles']+j*31)
                obj=arc(f'complete-height-graph-{i:02}-layout-{j}.npz',x=rad,u=ang,six=F,principal_curvatures=kappa,
                        relative_metric_eigenvalues=eig,material_t=info['t'][0],material_phi=info['phase'][0])
                stats['object']=obj;c.setdefault('layouts',[]).append(stats);save()
            emit('case',dict(index=i,parameters=params,left_native=c['left_native_max'],left_registered=c['left_original_check'],
                    core_native=c['core_native_max'],definition=profile,held=stats))
            pool.append(stats['gram'])
        doc.update(status='complete');save();emit('counts',dict(worlds=len(pool),full_layouts=2*len(pool)))
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
