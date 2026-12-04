"""One actual clamped Cartesian map, its full covariant accelerations and independently measured tube conditions."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import r938_eliminate_the_free_endpoint_position_and_frame_of_many_paths_from_the_registered_shoulder as hardfan
import r938_measure_joint_displacement_and_parallel_tangent_moments_on_the_whole_material_grid_of_a_polar_surface as net
import r938_control_the_entire_covariant_hessian_of_one_cartesian_material_map_while_varying_all_three_true_position_fields as cov
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
from r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface import compose, metric_read


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];r=op['tube_radius']
    world,_,hard,donor,*_=ring.previous.reconstruct(src,op);metric=world.selected;t0=time.perf_counter_ns()
    pos=net.Position(op['material_position_knots'],op['actual_mode_count']);c=np.zeros(pos.size)
    report=dict(batches=[],held=[])
    def emit(k,v):print('POLAR_CONTINUED_MATERIAL_POSITION',k,json.dumps(v,allow_nan=False),flush=True)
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
    def restore_net(st,meta,nquad):
        p=src/meta['name']
        with p.open('rb') as f:
            if p.stat().st_size!=meta['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=meta['sha256']:raise ValueError(p)
        g=net.Net.__new__(net.Net)
        with np.load(p) as f:
            fields={'ids':'original_station','edges':'edges','triples':'triples','q':'material_q','a':'material_u',
                    'length':'path_length','O':'end_rotation','w':'local_displacement','m':'average_tail',
                    'sd':'tail_deviation','weight':'barycentric_first','limit':'barycentric_radius'}
            for to,key in fields.items():setattr(g,to,f[key])
        if not np.array_equal(st[1][0,g.ids],g.q) or not np.array_equal(st[2][0,g.ids]%(2*np.pi),g.a):
            raise ValueError('The saved transport nodes have different material labels')
        g.r=r;g.p,g.l=metric.first(g.q)[:2];g.work=st[0][:,g.ids];g.quadrature=nquad
        g.q_error=float(np.max(abs(g.sd[abs(g.w[:,1])<1e-12]-g.length[abs(g.w[:,1])<1e-12]/np.sqrt(12)),initial=0))
        g.bad_lower=float(min(g.limit**2))
        return g
    nets=[restore_net(st,m,q) for st,m,q in zip(sites,op['net_files'],(65,97))]
    fans=[hardfan.run(donor,metric,g,order,r) for g,order in zip(sites,(65,97))]
    report['hard_fans']=[]
    for i,ob in enumerate(fans):
        fb=hardfan.summary(ob);fb['object']=write('multi-origin-shoulder-endpoint-constraints-'+str(i)+'.npz',**ob)
        report['hard_fans'].append(fb);emit('hard_fan',fb);save()
    def fan_constraints(ob,st,y,columns=False):
        ids=ob['station'];q=st[1][0,ids];a=st[2][0,ids];P,l=metric.first(q)[:2]
        Y=pos.move(st[0][:,ids],q,a,y,columns)
        if columns:Y,D=Y
        F=np.stack((Y[1]/l[:,None],Y[2]/P[:,None]),axis=-1)
        dg=F[:,None]@ob['end_rotation']-ob['hard_frame'];m=ob['mean_tail'];sd=ob['tail_deviation']
        dr=(Y[0,:,None]-ob['hard_X']-(ob['hard_frame']@ob['developed_path'][...,None])[...,0]
            -(dg@m[...,None])[...,0])/sd[:,:,None]
        scale=ob['mixture']*(r/ob['path_length'])**2
        v=np.sqrt(np.sum(scale*(np.sum(dg**2,axis=(2,3))+np.sum(dr**2,axis=2)),axis=1))
        if not columns:return float(v.max()-1)
        df=np.stack((D[1]/l[:,None,None],D[2]/P[:,None,None]),axis=2)
        dG=np.einsum('ncip,nfij->nfcjp',df,ob['end_rotation'])
        dR=(D[0,:,None]-np.einsum('nfcip,nfi->nfcp',dG,m))/sd[:,:,None,None]
        grad=np.einsum('nf,nfcj,nfcjp->np',scale,dg,dG)+np.einsum('nf,nfc,nfcp->np',scale,dr,dR)
        return (6,v-1,grad/np.maximum(v,1e-13)[:,None])
    report['field_definition']={'donor_height_bound':.50,'zero_gate_height':.5005,'full_gate_height':.516,
        'radial_knots':pos.knots.tolist(),'parent_world_seam_x':float(world.xh) if hasattr(world,'xh') else None}
    def net_read(y):
        out=[g.read(pos,y) for g in nets]
        for v,f,st in zip(out,fans,sites):v['hard_fan']=fan_constraints(f,st,y)
        return out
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
        for code,(val,J) in enumerate(cov.proper_tangent_rows(Y,D,metric,q)):
            sign=1 if code%2==0 else -1;sv=np.maximum(1+sign*val,1e-12)
            groups.append((0,sign*2*np.log(sv),2*J/sv[:,None]))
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
    def grade(infos,links):
        R=[v[0] for v in infos]
        g=max(f['log_error'] for f in R);h=max(f['free_upper'] for f in R)
        k=max(f['k'] for f in R);z=max(0.,max(f['radius'] for f in R)-5*r)/r
        box=max(0.,-min(f['sufficient_horizontal'] for f in R))/r
        ball=sum(max(0.,max(f['signs'][i]['penetration'] for f in R))/r for i in (0,1))
        frame=max(0.,max(max(f['frame_excess'],f['hard_fan']) for f in links))
        tri=max(0.,max(f['triple_excess'] for f in links))
        return .82*g+1.38*max(0.,r*k-1)+.44*np.log1p(r*h)+.92*ball+1.7*z+box+.60*frame+1.15*tri
    def row_ids(st,det,count):
        roots=active(st,det,count,50)
        ids=[]
        for val in det[3]:ids.extend(np.argsort(val)[-35:])
        return np.unique(np.r_[roots,ids])
    rng=np.random.default_rng(928127)
    baseline=[read(st,c,True) for st in sites];links=net_read(c)
    report['initial']=[d[0] for d in baseline];emit('initial',report['initial']);emit('initial_net',links);save()
    score=grade(baseline,links)
    # Scale each coefficient from actual covariant responses, including derivatives of the fixed height gate.
    maxima=np.zeros(pos.size);first=np.zeros(pos.size)
    for st,det in zip(sites,baseline):
        ids=np.unique(np.r_[row_ids(st,det,130),rng.choice(len(st[3]),2400,replace=False)])
        for off in range(0,len(ids),100):
            ix=ids[off:off+100];q=st[1][0,ix];a=st[2][0,ix]
            _,D=pos.move(st[0][:,ix],q,a,c,True);H=cov.acceleration(D,metric,q)
            maxima=np.maximum(maxima,np.linalg.norm(H,axis=2).max(axis=(0,1)))
            P,lam=metric.first(q)[:2]
            first=np.maximum(first,np.maximum((np.linalg.norm(D[1],axis=1)/lam[:,None]).max(axis=0),
                                              (np.linalg.norm(D[2],axis=1)/P[:,None]).max(axis=0)))
    scale=np.minimum(.003,np.minimum(.45/np.maximum(maxima,1.),.028/np.maximum(first,.5)))
    report['column_scale']={'minimum':float(min(scale)),'maximum':float(max(scale)),
                            'quantiles':np.quantile(scale,[.1,.25,.5,.75,.9]).tolist()}
    emit('column_scale',report['column_scale']);save()
    extra=[np.array([],dtype=int) for _ in sites];trust=1.;stale=0;accepted=0
    previous_direction=set()
    def state_read(st,y):
        return read(st,y,True)
    for step in range(32):
        source=[];ids_by_mesh=[]
        for i,(st,det) in enumerate(zip(sites,baseline)):
            ids=np.unique(np.r_[row_ids(st,det,65),extra[i]])
            ids_by_mesh.append(ids)
            for qpart in np.array_split(ids,max(1,int(np.ceil(len(ids)/180)))):
                # The local contact rows from these batches are superseded by the full contact witnesses below.
                source.extend(g for g in rows(ring.subset(st,qpart),c) if g[0]<4)
            pairids=np.unique(np.concatenate([(hs[nm]%hs['base']) for hs in det[2] for nm in ('i','j')]))
            move=pairids[pairids<len(st[3])]
            if len(move):
                Y,D=pos.move(st[0][:,move],st[1][0,move],st[2][0,move],c,True)
                _,_,_,dn=ring.physical.curvature(Y,D)
                for jj,hs in enumerate(det[2]):
                    h=dict(hs);mapping={}
                    for nm in ('i','j'):
                        id0=hs[nm]%hs['base'];local=np.searchsorted(move,id0)
                        local=np.where(id0<len(st[3]),local,len(move))
                        mapping[nm]=local+(hs[nm]>=hs['base'])*(len(move)+1)
                    h.update(**mapping,base=len(move)+1)
                    source.append((4+jj,h['depth']/r,ring.hit_columns(h,D,dn,r)/r))
            source.extend(nets[i].rows(pos,c,100))
            source.append(fan_constraints(fans[i],st,c,True))
        maxH=max(v[0]['free_upper'] for v in baseline)
        weights=[.82,.44/(1+r*maxH),1.38,1.7,.92,.92,.60,1.15]
        dx,eps=ring.physical.linear_step(source,scale*trust,weights,85)
        key=hashlib.sha256(c.tobytes()+dx.tobytes()).hexdigest()
        if key in previous_direction:break
        previous_direction.add(key)
        # Test on compact sets which include the latest full violations and both moving ends.
        probes=[ring.subset(st,np.unique(np.r_[ix,rng.choice(len(st[3]),540,replace=False)])) for st,ix in zip(sites,ids_by_mesh)]
        def probe_score(z):
            det=[read(st,z,True) for st in probes]
            return grade(det,net_read(z))
        before=probe_score(c)
        amps=(1.,.50,.25,.10,.04,.016)
        trials=[(probe_score(c+a*dx),a) for a in amps]
        selected=sorted(trials,key=lambda p:p[0])
        # At least one full trial is always measured. A rejected full trial supplies the next cuts.
        cols=[];wins=False;oldscore=score;badcuts=[[] for _ in sites]
        for _,amp in selected[:2]:
            cand=c+amp*dx;full=[state_read(st,cand) for st in sites];clinks=net_read(cand);newscore=grade(full,clinks)
            cols.append(dict(amplitude=amp,score=newscore,geometry=[d[0] for d in full],links=clinks))
            for i,(st,d) in enumerate(zip(sites,full)):
                badcuts[i].extend(row_ids(st,d,55))
            if newscore<score-max(3e-7,1e-7*abs(score)):
                c=cand;score=newscore;baseline=full;links=clinks;accepted+=1;wins=True
                trust=min(3.,trust*(1.32 if amp>=.5 else .88 if amp<.10 else 1.03))
                break
        for i in range(len(sites)):
            sel=np.unique(np.r_[extra[i][-520:],np.asarray(badcuts[i],int)])
            # Keep recent complete-geometry violations, including those absent in the base active set.
            extra[i]=sel if len(sel)<=1300 else rng.choice(sel,1300,replace=False)
        if wins:stale=0
        else:stale+=1;trust*=.46
        item=dict(step=step,direction_identity=key,comparison_before=oldscore,comparison_after=score,trust_next=trust,
                  ambient_step_max=float(abs(dx).max()),epigraph=eps.tolist(),probes=trials,full_trials=cols,accepted=wins)
        report['batches'].append(item)
        emit('batch',dict(step=step,accepted=wins,full_score=score,trust=trust,
             gram=[d[0]['gram'] for d in baseline],k=[d[0]['k'] for d in baseline],
             H=[d[0]['free_upper'] for d in baseline],ball=[[h['penetration'] for h in d[0]['signs']] for d in baseline],
             frame=[d['frame_excess'] for d in links],fan=[d['hard_fan'] for d in links]))
        if wins:
            report['checkpoint']=write('current-accepted-polar-position.npz',coefficients=c,knots=pos.knots,
                                       accepted=accepted,objective=score,step=step)
        save()
        if stale>=4 or trust<.003:break
    report['final_net']=net_read(c);emit('final_net',report['final_net']);save()
    for ni,gn in enumerate(nets):
        R=gn.metrics(pos.move(gn.work,gn.q,gn.a,c))
        info=write('parallel-frame-links-and-material-triples-'+str(ni)+'.npz',material_q=gn.q,material_u=gn.a,
                   original_station=gn.ids,edges=gn.edges,triples=gn.triples,path_length=gn.length,end_rotation=gn.O,
                   local_displacement=gn.w,average_tail=gn.m,tail_deviation=gn.sd,barycentric_first=gn.weight,
                   barycentric_radius=gn.limit,frame_excess=R[0],triple_excess=R[1])
        report['final_net'][ni]['object']=info
    report['definition']=write('continued-full-material-polar-position-after-constraint-exchange.npz',knots=pos.knots,angular_count=pos.count,
                physical_coefficients=c,parent_files=[v['name'] for v in op['last_surfaces']],
                parent_hashes=[v['sha256'] for v in op['last_surfaces']],metric_sha256=op['clock']['sha256'],gate_height=[.5005,.516])
    for i,st in enumerate(sites):
        info,data,hits,_=read(st,c,True);Y,k,N,low,up,hor,mu,safe,t=data;Q,A=st[1:3]
        W=np.stack([compose(Y[:,:,j],Q,A) for j in range(3)],axis=2)
        info['object']=write('continued-polar-material-position-and-physical-curvature-'+str(i)+'.npz',working_x=st[3],working_u=st[4],
                    working_six=W,material_six=Y,material_x_jet=Q,material_u_jet=A,actual_normal=N,principal_curvatures=k,
                    acceleration_ray_lower=low,acceleration_all_angle_upper=up,reference_lower_singular=mu,horizontal=safe,
                    true_horizontal=hor,definition_sha256=report['definition']['sha256'])
        report['held'].append(info);emit('held',info);save()
    report['scope']='Complete physical map and both inherited material coordinates, with finite material-station acceleration bounds, true curvature and ordered-ball readings. The directional interpolation bound covers every tangent angle only at the evaluated points.'
    save();emit('complete',dict(held=report['held'],definition=report['definition'],nets=report['final_net'],hard_fans=report['hard_fans'],inner_ns=report['inner_ns']))

if __name__=='__main__':main()
