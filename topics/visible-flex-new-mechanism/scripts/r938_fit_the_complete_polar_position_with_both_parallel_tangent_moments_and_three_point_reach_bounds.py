"""One actual clamped Cartesian map, its full covariant accelerations and independently measured tube conditions."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import r938_measure_joint_displacement_and_parallel_tangent_moments_on_the_whole_material_grid_of_a_polar_surface as net
import r938_control_the_entire_covariant_hessian_of_one_cartesian_material_map_while_varying_all_three_true_position_fields as cov
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
from r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface import compose, metric_read


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];r=op['tube_radius']
    world,_,hard,*_=ring.previous.reconstruct(src,op);metric=world.selected;t0=time.perf_counter_ns()
    pos=net.Position(op['material_position_knots'],op['actual_mode_count']);c=np.zeros(pos.size)
    report=dict(batches=[],held=[])
    def emit(k,v):print('POLAR_PARALLEL_MATERIAL_NET',k,json.dumps(v,allow_nan=False),flush=True)
    def save():
        report['inner_ns']=time.perf_counter_ns()-t0;p=out/'pending.json';p.write_text(json.dumps(report,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def write(name,**data):
        p=out/name;np.savez_compressed(p,**data)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    sites=[]
    for k in op['last_surfaces']:
        p=src/k['name']
        with p.open('rb') as f:
            if p.stat().st_size!=k['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=k['sha256']:raise ValueError(p)
        with np.load(p) as f:
            sites.append([f['material_six'],f['material_x_jet'],f['material_u_jet'],f['working_x'],f['working_u']])
    nets=[net.Net(st,metric,r,na,nq) for st,na,nq in zip(sites,(40,52),(65,97))]
    report['field_definition']={'donor_height_bound':.50,'zero_gate_height':.5005,'full_gate_height':.516,
        'radial_knots':pos.knots.tolist(),'parent_world_seam_x':float(world.xh) if hasattr(world,'xh') else None}
    def net_read(y):
        return [g.read(pos,y) for g in nets]
    def net_merit(info):
        return max(.52*max(h['frame_excess'],0.)+1.35*max(h['triple_excess'],0.) for h in info)
    def packet(st,y,derivatives=False):
        orig,Q,U,x,u=st;q=Q[0];a=U[0];args=pos.move(orig,q,a,y,derivatives)
        if derivatives:
            Y,D=args;k,N,dk,dN=ring.physical.curvature(Y,D)
        else:
            Y=args;D=dk=dN=None;k,N=ring.physical.curvature(Y)
        H=cov.acceleration(Y,metric,q);lower,upper,angles=cov.angular_maximum(H,32,derivatives)
        horizon=np.einsum('ni,ni->n',Y[0,:,:2],N[:,:2])-r*np.sum(N[:,:2]**2,axis=1)
        mu,eta=cov.metric_window(Y,metric,q,orig)
        N0=np.cross(orig[2],orig[1]);N0/=np.linalg.norm(N0,axis=1)[:,None]
        oldplane=np.einsum('ni,ni->n',Y[0,:,:2],N0[:,:2])-r*np.sum(N0[:,:2]**2,axis=1)
        safe=oldplane-eta*(np.linalg.norm(Y[0,:,:2],axis=1)+2*r)
        return (Y,k,N,lower,upper,horizon,mu,safe,angles),(H,D,dk,dN)
    def read(st,y,details=False):
        rows=[]
        for i in range(0,len(st[3]),576):
            part=ring.subset(st,np.arange(i,min(i+576,len(st[3]))))
            rows.append(packet(part,y)[0])
        Y,k,N,low,up,horiz,mu,safe,angles=[np.concatenate(g,axis=a) for g,a in zip(zip(*rows),(1,0,0,0,0,0,0,0,0))]
        q=st[1][0];free=(q>pos.knots[0])&(q<pos.knots[-1])&(st[0][0,:,2]>.5005);cur=np.max(abs(k),axis=1)
        gram,(T,e,Q)=metric_read(Y,metric,q);hits=ring.contacts(Y,N,hard,r,65);norm=np.linalg.norm(Y[0],axis=1)
        def loc(i):return [float(q[i]),float(st[2][0,i]),*Y[0,i].tolist()]
        hardmask=~free
        rep=dict(**gram,k=float(cur.max()),k_site=loc(cur.argmax()),gauss=float(abs(k.prod(axis=1)-metric.gauss(q)[0]).max()),
                 covariance_lower=float(low.max()),covariance_upper=float(up.max()),covariance_site=loc(low.argmax()),
                 free_lower=float(low[free].max()),free_upper=float(up[free].max()),
                 fixed_lower=float(low[hardmask].max()) if np.any(hardmask) else None,
                 fixed_upper=float(up[hardmask].max()) if np.any(hardmask) else None,
                 horizontal=float(horiz.min()),reference_lower_singular=float(mu.min()),sufficient_horizontal=float(safe.min()),
                 radius=float(norm.max()),max_displacement=float(np.linalg.norm(Y[0]-st[0][0],axis=1).max()),
                 points=len(k),signs=[dict(sign=p['sign'],penetration=float(p['depth'][0]),pair=[int(p['i'][0]),int(p['j'][0])]) for p in hits])
        if details:return rep,(Y,k,N,low,up,horiz,mu,safe,angles),hits,[up,cur,abs(np.log(e[:,0])),abs(np.log(e[:,1])),-safe,norm]
        return rep
    def active(st,f,count,random):
        rep,cols,hits,vals=f
        free=(st[1][0]>pos.knots[0])&(st[1][0]<pos.knots[-1])&(st[0][0,:,2]>.5005);Y=cols[0]
        ids=[ring.diverse(np.where(free,a,-1e4),Y,count) for a in vals]
        for h in hits:
            for nm in ('i','j'):
                i=h[nm]%h['base'];ids.append(i[(i<len(st[3]))])
        ids.append(rng.choice(len(st[3]),min(random,len(st[3])),replace=False))
        return np.unique(np.concatenate(ids))
    rng=np.random.default_rng(724931)
    report["initial_net"]=net_read(c);emit("initial_net",report["initial_net"]);save()
    base=[read(st,c,True) for st in sites];report['initial']=[v[0] for v in base];emit('initial',report['initial']);save()
    probes=[ring.subset(st,active(st,v,205,1050)) for st,v in zip(sites,base)]
    def rows(st,c):
        values,cols=packet(st,c,True);Y,k,N,low,upper,horiz,lo,safe,t=values
        H,D,dk,dN=cols;q=st[1][0];groups=[]
        for val,J in cov.proper_tangent_rows(Y,D,metric,q):groups.append((0,val,J))
        h,slope=cov.acceleration_gradient(H,cov.acceleration(D,metric,q),t)
        groups.append((1,r*h-1,r*slope))
        for j in (0,1):
            for sign in (-1,1):groups.append((2,sign*r*k[:,j]-1,sign*r*dk[:,j]))
        xx=Y[0];nh=N[:,:2];xh=xx[:,:2]
        dh=np.einsum('ni,nij->nj',nh,D[0,:,:2])+np.einsum('ni,nij->nj',xh-2*r*nh,dN[:,:2])
        groups.append((3,-horiz/r,-dh/r))
        norm=np.linalg.norm(xx,axis=1);groups.append((3,(norm-5*r)/r,np.einsum('ni,nij->nj',xx,D[0])/norm[:,None]/r))
        for j,vs in enumerate(ring.contacts(Y,N,hard,r,60)):
            groups.append((4+j,vs['depth']/r,ring.hit_columns(vs,D,dN,r)/r))
        return groups
    def merit(f):
        # A terminally clamped point cannot move in this space. Compare the
        # free tube/Hessian excess while retaining every hard reading separately.
        return (.66*f['log_error']+.58*np.log1p(r*f['free_upper'])+
                1.13*max(0.,r*f['k']-1)+2.0*max(0.,-f['sufficient_horizontal'])+
                .75*sum(max(0.,s['penetration'])/r for s in f['signs'])+2.8*max(0.,f['radius']-5*r))
    def derivative_check():
        st=sites[0];q=st[1][0];a=st[2][0]
        ids=np.flatnonzero((q>.29)&(q<.84)&(abs(np.sin(2*a))>.30))
        st=ring.subset(st,ids[np.linspace(0,len(ids)-1,73,dtype=int)])
        y=np.cos(.719*np.arange(pos.size)+.19)*.003;eps=3e-5
        V,C=packet(st,c,True);P=packet(st,c+eps*y)[0];M=packet(st,c-eps*y)[0]
        actual=(P[0]-M[0])/(2*eps);pred=C[1]@y
        if np.max(abs(actual[0]))<1e-4 or np.max(abs(C[2]@y))<1e-4:raise ArithmeticError('Derivative test missed the active physical fields')
        H=cov.acceleration(V[0],metric,st[1][0]);cols=cov.acceleration(C[1],metric,st[1][0])
        _,d=cov.acceleration_gradient(H,cols,V[-1])
        def mag(W):
            h=cov.acceleration(W,metric,st[1][0]);ang=V[-1]
            vv=np.stack(((1+np.cos(ang))/2,np.sin(ang),(1-np.cos(ang))/2))
            return np.linalg.norm(np.einsum('kn,knj->nj',vv,h),axis=1)
        rep=dict(nonzero_position=float(abs(actual[0]).max()),nonzero_curvature=float(abs(C[2]@y).max()),
                 all_six_error=float(abs(actual-pred).max()),
                 principal_error=float(abs((P[1]-M[1])/(2*eps)-C[2]@y).max()),
                 normal_error=float(abs((P[2]-M[2])/(2*eps)-C[3]@y).max()),
                 acceleration_ray_error=float(abs((mag(P[0])-mag(M[0]))/(2*eps)-d@y).max()))
        report['nonzero_center_difference']=rep;emit('derivative',rep);save()
    derivative_check()
    # Recheck active scalar moment rows on their original nodes against both physical perturbations.
    checknet=nets[0]
    testdir=.001*np.sin(.619*np.arange(pos.size)+.21)
    eps=1e-5
    def active_indices(values,sites):
        used={};selected=[]
        for i in np.argsort(values)[::-1]:
            key=tuple(np.floor(checknet.q[sites[i]]*12).astype(int))
            if used.get(key,0)>=4:continue
            selected.append(i);used[key]=used.get(key,0)+1
            if len(selected)==70:break
        return selected
    raw=checknet.metrics(pos.move(checknet.work,checknet.q,checknet.a,c))
    plus=checknet.metrics(pos.move(checknet.work,checknet.q,checknet.a,c+eps*testdir))
    minus=checknet.metrics(pos.move(checknet.work,checknet.q,checknet.a,c-eps*testdir))
    checks=[]
    for ix,((grp,val,J),pairs) in enumerate(zip(checknet.rows(pos,c,70),(checknet.edges,checknet.triples))):
        idx=active_indices(raw[ix],pairs)
        fd=(plus[ix][idx]-minus[ix][idx])/(2*eps);checks.append([float(max(abs(fd))),float(max(abs(fd-J@testdir)))])
    report['net_center_differences']=checks;emit('net_derivative',checks);save()
    comparison=max(merit(v[0]) for v in base)+net_merit(report["initial_net"]);del base
    scale=np.full(pos.size,.0025);scales=[1.,.76,.58,.44,.32]
    previous_direction=set()
    for step in range(len(scales)):
        detail=[read(st,c,True) for st in probes];before=max(merit(v[0]) for v in detail)+net_merit(net_read(c))
        work=[ring.subset(st,active(st,v,39,40)) for st,v in zip(probes,detail)]
        allrows=[row for st in work for row in rows(st,c)]
        for g in nets:allrows.extend(g.rows(pos,c,72))
        dx,eps=ring.physical.linear_step(allrows,scales[step]*scale,[1.05,.36,1.75,.85,.85,.85,.76,1.15],76)
        key=hashlib.sha256(c.tobytes()+dx.tobytes()).hexdigest()
        if key in previous_direction:break
        previous_direction.add(key)
        tr=[];candidates=[]
        for amp in (1.,.56,.27,.125,.052):
            cur=c+amp*dx
            reps=[read(st,cur) for st in probes];link=net_read(cur);grade=max(merit(z) for z in reps)+net_merit(link)
            tr.append(dict(amplitude=amp,net=link,grade=grade,gram=[z['gram'] for z in reps],k=[z['k'] for z in reps],H=[z['free_upper'] for z in reps]))
            if grade<before-2e-6:candidates.append((grade,amp,cur))
        rec=dict(step=step,origin_and_direction=key,epigraph=eps.tolist(),probe_before=before,all_mesh_before=comparison,trials=tr)
        if candidates:
            grade,amp,cur=min(candidates,key=lambda x:x[0])
            final=[read(st,cur,True) for st in sites];after=max(merit(v[0]) for v in final)+net_merit(net_read(cur))
            rec['all_mesh_proposal']=dict(grade=after,metrics=[v[0] for v in final])
            if after<comparison-2e-6:
                c=cur;comparison=after;rec['accepted']=amp
            probes=[ring.subset(st,active(st,v,230,1050)) for st,v in zip(sites,final)]
        report['batches'].append(rec);emit('batch',dict(step=step,before=before,accepted=rec.get('accepted'),full_merit=comparison,
                                                       full_proposal=rec.get('all_mesh_proposal',{}).get('grade')));save()
        if not candidates and step>=1:break
    report['final_net']=net_read(c);emit('final_net',report['final_net']);save()
    for ni,gn in enumerate(nets):
        R=gn.metrics(pos.move(gn.work,gn.q,gn.a,c))
        info=write('parallel-frame-links-and-material-triples-'+str(ni)+'.npz',material_q=gn.q,material_u=gn.a,
                   original_station=gn.ids,edges=gn.edges,triples=gn.triples,path_length=gn.length,end_rotation=gn.O,
                   local_displacement=gn.w,average_tail=gn.m,tail_deviation=gn.sd,barycentric_first=gn.weight,
                   barycentric_radius=gn.limit,frame_excess=R[0],triple_excess=R[1])
        report['final_net'][ni]['object']=info
    report['definition']=write('parallel-frame-and-three-point-control-of-the-complete-material-position.npz',knots=pos.knots,angular_count=pos.count,
                physical_coefficients=c,parent_files=[v['name'] for v in op['last_surfaces']],
                parent_hashes=[v['sha256'] for v in op['last_surfaces']],metric_sha256=op['clock']['sha256'],gate_height=[.5005,.516])
    for i,st in enumerate(sites):
        info,data,hits,_=read(st,c,True);Y,k,N,low,up,hor,mu,safe,t=data;Q,A=st[1:3]
        W=np.stack([compose(Y[:,:,j],Q,A) for j in range(3)],axis=2)
        info['object']=write('complete-polar-parallel-tangent-moment-field-'+str(i)+'.npz',working_x=st[3],working_u=st[4],
                    working_six=W,material_six=Y,material_x_jet=Q,material_u_jet=A,actual_normal=N,principal_curvatures=k,
                    acceleration_ray_lower=low,acceleration_all_angle_upper=up,reference_lower_singular=mu,horizontal=safe,
                    true_horizontal=hor,definition_sha256=report['definition']['sha256'])
        report['held'].append(info);emit('held',info);save()
    report['scope']='Complete physical map and both inherited material coordinates, with finite material-station acceleration bounds, true curvature and ordered-ball readings. The directional interpolation bound covers every tangent angle only at the evaluated points.'
    save();emit('complete',dict(held=report['held'],definition=report['definition'],nets=report['final_net'],inner_ns=report['inner_ns']))

if __name__=='__main__':main()
