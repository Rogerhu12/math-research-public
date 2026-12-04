"""One actual clamped Cartesian map, its full covariant accelerations and independently measured tube conditions."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import r938_control_the_entire_covariant_hessian_of_one_cartesian_material_map_while_varying_all_three_true_position_fields as cov
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
from r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface import compose, metric_read


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];r=op['tube_radius']
    world,_,hard,*_=ring.previous.reconstruct(src,op);metric=world.selected;t0=time.perf_counter_ns()
    pos=cov.Position(op['material_position_knots'],op['actual_mode_count']);c=np.zeros(pos.size)
    report=dict(batches=[],held=[])
    def emit(k,v):print('POLAR_COVARIANT_POSITION',k,json.dumps(v,allow_nan=False),flush=True)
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
        q=st[1][0];free=(q>pos.knots[0])&(q<pos.knots[-1]);cur=np.max(abs(k),axis=1)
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
        free=(st[1][0]>pos.knots[0])&(st[1][0]<pos.knots[-1]);Y=cols[0]
        ids=[ring.diverse(np.where(free,a,-1e4),Y,count) for a in vals]
        for h in hits:
            for nm in ('i','j'):
                i=h[nm]%h['base'];ids.append(i[(i<len(st[3]))])
        ids.append(rng.choice(len(st[3]),min(random,len(st[3])),replace=False))
        return np.unique(np.concatenate(ids))
    rng=np.random.default_rng(812345)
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
        # A terminally clamped hard point cannot move in this space. Compare the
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
    comparison=max(merit(v[0]) for v in base);del base
    scale=np.full(pos.size,.004);scales=[1.,.73,.53,.42,.31,.25]
    previous_direction=set()
    for step in range(6):
        detail=[read(st,c,True) for st in probes];before=max(merit(v[0]) for v in detail)
        work=[ring.subset(st,active(st,v,39,40)) for st,v in zip(probes,detail)]
        allrows=[row for st in work for row in rows(st,c)]
        dx,eps=ring.physical.linear_step(allrows,scales[step]*scale,[1.32,.45,1.13,.85,.75,.75],70)
        key=hashlib.sha256(c.tobytes()+dx.tobytes()).hexdigest()
        if key in previous_direction:break
        previous_direction.add(key)
        tr=[];candidates=[]
        for amp in (1.,.56,.27,.125,.052):
            cur=c+amp*dx
            reps=[read(st,cur) for st in probes];grade=max(merit(z) for z in reps)
            tr.append(dict(amplitude=amp,grade=grade,gram=[z['gram'] for z in reps],k=[z['k'] for z in reps],H=[z['free_upper'] for z in reps]))
            if grade<before-2e-6:candidates.append((grade,amp,cur))
        rec=dict(step=step,origin_and_direction=key,epigraph=eps.tolist(),probe_before=before,all_mesh_before=comparison,trials=tr)
        if candidates:
            grade,amp,cur=min(candidates,key=lambda x:x[0])
            final=[read(st,cur,True) for st in sites];after=max(merit(v[0]) for v in final)
            rec['all_mesh_proposal']=dict(grade=after,metrics=[v[0] for v in final])
            if after<comparison-2e-6:
                c=cur;comparison=after;rec['accepted']=amp
            probes=[ring.subset(st,active(st,v,230,1050)) for st,v in zip(sites,final)]
        report['batches'].append(rec);emit('batch',dict(step=step,before=before,accepted=rec.get('accepted'),full_merit=comparison,
                                                       full_proposal=rec.get('all_mesh_proposal',{}).get('grade')));save()
        if not candidates and step>=1:break
    report['definition']=write('covariant-acceleration-controlled-complete-material-position.npz',knots=pos.knots,angular_count=pos.count,
                physical_coefficients=c,parent_files=[v['name'] for v in op['last_surfaces']],
                parent_hashes=[v['sha256'] for v in op['last_surfaces']],metric_sha256=op['clock']['sha256'])
    for i,st in enumerate(sites):
        info,data,hits,_=read(st,c,True);Y,k,N,low,up,hor,mu,safe,t=data;Q,A=st[1:3]
        W=np.stack([compose(Y[:,:,j],Q,A) for j in range(3)],axis=2)
        info['object']=write('complete-polar-covariant-hessian-cartesian-field-'+str(i)+'.npz',working_x=st[3],working_u=st[4],
                    working_six=W,material_six=Y,material_x_jet=Q,material_u_jet=A,actual_normal=N,principal_curvatures=k,
                    acceleration_ray_lower=low,acceleration_all_angle_upper=up,reference_lower_singular=mu,horizontal=safe,
                    true_horizontal=hor,definition_sha256=report['definition']['sha256'])
        report['held'].append(info);emit('held',info);save()
    report['scope']='Complete physical map and both inherited material coordinates, with finite material-station acceleration bounds, true curvature and ordered-ball readings. The directional interpolation bound covers every tangent angle only at the evaluated points.'
    save();emit('complete',dict(held=report['held'],definition=report['definition'],inner_ns=report['inner_ns']))

if __name__=='__main__':main()
