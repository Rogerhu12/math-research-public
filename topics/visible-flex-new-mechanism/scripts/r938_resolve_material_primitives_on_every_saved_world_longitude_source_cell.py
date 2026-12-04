"""Resolve material angular primitives on every saved world-longitude source cell."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from r938_intersect_all_material_angle_gram_intervals_for_one_free_meridian_speed import ratio_minimum,norm
from r938_carry_the_first_short_turn_and_vary_the_complete_longitude_by_period_preserving_angular_functions import Shear

TAU=2*np.pi
def arrays(path):
    with np.load(path,allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}
def verify(path,record):
    with path.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
    if actual!=record['sha256'] or path.stat().st_size!=record['bytes']:raise ValueError('Different paid object '+str(path))
def archive(out,name,**data):
    p=out/(name+'.npz');np.savez_compressed(p,**data)
    with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=sha)
def plain(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,dict):return {k:plain(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [plain(x) for x in v]
    return v

def world_values(frame,y,theta,co):
    geom,raw=frame.station(float(y),np.asarray(theta),co)
    P,tau=geom;t=co[1];Z,Ztheta,j,phase,flow,U=raw
    # station uses periodic primitives; restore the integer lift of the material angle.
    U=U+np.floor(np.asarray(theta)/TAU)*TAU
    if np.min(j)<=0 or np.max(abs(Z))>=1:raise ValueError('The frozen angular field lost its chart')
    b=np.sqrt(1-Z*Z);a=np.stack((-np.sin(theta),np.cos(theta),np.zeros_like(theta)),axis=-1)
    N=np.stack((b*np.cos(theta),b*np.sin(theta),Z),axis=-1);z=np.cross(N,a)
    e=np.cos(phase)[:,None]*a+np.sin(phase)[:,None]*z;T=np.cross(N,e)
    Nu=(b[:,None]*a+(Ztheta/b)[:,None]*z)/j[:,None]
    Ny=(tau*j/b)[:,None]*z-flow[:,None]*Nu
    AN=np.sum(Nu*T,axis=-1)[:,None]*N
    CN=np.sum(Ny*e,axis=-1)[:,None]*N
    return dict(e=e,T=T,AN=AN,CN=CN,j=j,U=U,N=N,Nu=Nu,Ny=Ny)

def angular_integrals(frame,y,longitude,co,order,batch):
    theta=np.mod(longitude,TAU)
    edges=np.unique(np.r_[frame.base.h.x,theta,0.,TAU])
    if edges[0]!=0 or edges[-1]!=TAU or np.min(np.diff(edges))<=0:raise ValueError('Other source angular partition')
    end=world_values(frame,y,np.array([0.,TAU]),co);u0=end['U'][0];period=end['U'][1]-u0
    z,w=np.polynomial.legendre.leggauss(order);half=np.diff(edges)/2;mid=(edges[:-1]+edges[1:])/2
    # Nine vector columns: e, CN, AN and their angular first moments; T needs only its mean.
    total=np.empty((len(half),21));minimum_j=np.inf;maximum_height=0.;points=0
    cells=max(1,batch//order)
    for first in range(0,len(half),cells):
        sel=slice(first,min(first+cells,len(half)))
        q=(mid[sel,None]+half[sel,None]*z).ravel();read=world_values(frame,y,q,co)
        vectors=np.concatenate((read['e'],read['CN'],read['AN']),axis=1)
        values=np.concatenate((vectors,(read['U']-u0)[:,None]*vectors,read['T']),axis=1)
        values*=read['j'][:,None]
        total[sel]=half[sel,None]*np.einsum('ijk,j->ik',values.reshape(-1,order,21),w)
        minimum_j=min(minimum_j,float(np.min(read['j'])))
        maximum_height=max(maximum_height,float(np.max(abs(read['N'][:,2]))));points+=len(q)
    prefix=np.vstack((np.zeros(9),np.cumsum(total[:,:9],axis=0)))
    center=(period*prefix[-1]-np.sum(total[:,9:18],axis=0))/TAU
    idx=np.searchsorted(edges,theta)
    if not np.array_equal(edges[idx],theta):raise ValueError('A paid physical angle was omitted from the integration partition')
    primitives=prefix[idx]-center
    meanT=np.sum(total[:,18:21],axis=0)/TAU
    J,C,A=np.split(primitives,3,axis=1)
    return dict(J=J,C=C,A=A,meanT=meanT,edges=edges,cell_integrals=total,source_prefix=prefix,
        source_center=center),dict(order=order,source_cells=len(edges)-1,new_quadrature_points=points,
        positive_density_sample=minimum_j,height_sample=maximum_height,
        material_period_error=float(abs(period-TAU)),source_period_norms=list(map(float,norm(prefix[-1].reshape(3,3)))),
        meanT=meanT,scope='Complete source-cell quadrature in world longitude with du=j dTheta; no uniform angular transform.')

def pair_reads(data):
    N=data['N'];u=data['u'];n=len(u);rows=[]
    for i,y in enumerate(data['y']):
        other=np.roll(N[i],-1,axis=0);dot=np.sum(N[i]*other,axis=-1)
        distance=np.arctan2(norm(np.cross(N[i],other)),dot);du=TAU/n
        ratio=distance/du;k=int(np.argmax(ratio))
        rows.append(dict(y=float(y),u0=float(u[k]),u1=float(u[(k+1)%n]),
            material_arc=du,spherical_distance=float(distance[k]),spherical_distance_per_material_arc=float(ratio[k]),
            six_point_six_five_margin=float(distance[k]-6.65*du),
            scope='Binary64 two-point normal witness from paid values, not a directed enclosure.'))
    return rows

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',new_integral_rows=[],old_LP=0,old_amplitude=0,
        old_uniform_FFT=0,old_physical_peak_reads=0,new_metric_choices=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        for folder,key in [('framebase','frame_definition'),('periodic','hessian_frame'),('paid','paid_angle_functions')]:
            verify(tmp/folder/cfg[key]['name'],cfg[key])
        data=arrays(tmp/'paid'/cfg['paid_angle_functions']['name'])
        doc['paid_two_point_normal_reads']=pair_reads(data)
        frame=Shear.load(tmp/'framebase'/cfg['frame_definition']['name'],tmp/'periodic'/cfg['hessian_frame']['name'])
        co=frame.base.coefficients(data['y'])
        for i,y in enumerate(data['y']):
            row=dict(radial_index=i,y=float(y),levels=[]);doc['new_integral_rows'].append(row);save();levels=[]
            for order in cfg['world_angle_orders']:
                res,rec=angular_integrals(frame,float(y),data['longitude'][i],co[i],order,cfg['world_angle_batch'])
                V=res['meanT'][None,:]-co[i][1]*res['J']
                exactA=res['meanT'][None,:]-data['T'][i]-co[i][1]*res['J']
                rec['frame_identity_residual']=float(np.max(norm(res['A']-exactA)))
                rec['all_speed_gram']=ratio_minimum(V,res['C'],data['e'][i],cfg['ratio_bisections'])
                rec['all_speed_gram']['worst_u']=float(data['u'][rec['all_speed_gram']['worst_angle_index']])
                rec['whole_functions']=archive(out,'source-cell-material-primitives-'+str(i)+'-'+str(order),
                    y=np.array(y),u=data['u'],**res,V=V,physical_e=data['e'][i],physical_T=data['T'][i],
                    angular_source_sha256=np.array(cfg['paid_angle_functions']['sha256']))
                row['levels'].append(rec);levels.append(res);save()
            a,b=levels
            row['new_order_comparison']={k:float(np.max(norm(a[k]-b[k]))) for k in ('J','C','A','meanT')}
            row['comparison_to_paid_uniform_primitive']={
                'A':float(np.max(norm(b['A']-data['A_primitive'][i]))),
                'C':float(np.max(norm(b['C']-data['C_primitive'][i]))),
                'A_using_frame_identity':float(np.max(norm((b['meanT'][None,:]-data['T'][i]-co[i][1]*b['J'])-data['A_primitive'][i])))}
            save()
        doc['status']='complete_resolved_source_cell_primitives_of_the_same_stored_frame'
        doc['source_frame']=cfg['hessian_frame'];doc['paid_angles']=cfg['paid_angle_functions']
        doc['scope']='Only new world-longitude Gauss nodes are evaluated, using every original source cell and the exact material Jacobian. '
        doc['scope']+='The saved e/T values at the target material angles are reused. No old transform, fit, direction, amplitude or historical physical read is repeated. '
        doc['scope']+='Order agreement is numerical integration evidence. It is not an interval proof for the true field, a new carrier or a curvature/reach certificate.'
    finally:
        save();print('RESOLVED_WORLD_ANGLE_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
