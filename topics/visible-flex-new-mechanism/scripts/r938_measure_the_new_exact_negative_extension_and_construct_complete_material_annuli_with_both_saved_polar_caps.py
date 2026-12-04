"""Evaluate two entirely registered constant-curvature continuations and four full polar annuli."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r938_continue_the_true_constant_negative_shoulder_and_splice_its_whole_material_position_and_metric_to_the_lowered_polar_world as extension
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
from r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface import compose,metric_read


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];r=op['tube_radius']
    tick=time.perf_counter_ns();world,_,hard,donor,*_=ring.previous.reconstruct(src,op);old=world.selected
    report=dict(tails=[],worlds=[],held=[])
    def emit(k,v):print('POLAR_LONGER_TRUE_SHOULDER',k,json.dumps(v,allow_nan=False),flush=True)
    def save():
        report['inner_ns']=time.perf_counter_ns()-tick;t=out/'pending.json';t.write_text(json.dumps(report,allow_nan=False)+'\n');t.replace(out/'summary.json')
    def write(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    def verified(obj):
        p=src/obj['name']
        with p.open('rb') as f:
            if p.stat().st_size!=obj['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=obj['sha256']:raise ValueError(p)
        return p
    with (src/'continued-summary.json').open() as f:prev=json.load(f)
    rejected=[]
    for row in prev['batches']:
        if row['accepted']:continue
        trials=[dict(amplitude=v['amplitude'],score=v['score'],
                    metric=max(t['log_error'] for t in v['geometry']),
                    curvature=max(t['k'] for t in v['geometry']),
                    sufficient_horizontal=min(t['sufficient_horizontal'] for t in v['geometry']),
                    actual_horizontal=min(t['horizontal'] for t in v['geometry']),
                    free_acceleration=max(t['free_upper'] for t in v['geometry']),
                    balls=[max(t['signs'][i]['penetration'] for t in v['geometry']) for i in range(2)],
                    radius=max(t['radius'] for t in v['geometry']),
                    frame=max(t['frame_excess'] for t in v['links']),triple=max(t['triple_excess'] for t in v['links']))
                for v in row['full_trials']]
        rejected.append(dict(index=row['step'],before=row['comparison_before'],trials=trials))
    report['prior_rejected_trials']=rejected;emit('prior_rejections',rejected);save()
    # The initial row in both inputs is the already-measured s=.50. Every evolution step begins there.
    tails=[];at=[.50,.528,.55,.56,.58,.60,.617,.638]
    for j,obj in enumerate((op['coarse_collar'],op['collar'])):
        hr=np.unique(np.r_[np.linspace(.5,.638,27+16*j),at])
        tab,ev,diag,err=extension.extend(verified(obj),hr,.44,.00065)
        tails.append(tab)
        info=write('actual-constant-curvature-shoulder-extension-'+str(tab.n)+'.npz',x=tab.history,u=tab.u,rho=tab.rho,rhot=tab.rhot,
                   initial_six=tab.source,radial_position_velocity_acceleration=tab.raw,terminal_residual=ev.state,
                   terminal_frame=ev.body,physical_s=hr,L=tab.L,p_at_030=ev.clock.p,v_at_030=ev.clock.v,k=ev.clock.k,
                   original_sha256=obj['sha256'],frame_diagnostics=diag)
        checks=[]
        for target in at:
            angle=np.unique(np.r_[tab.u[::4],2*np.pi*(np.arange(427)+.317)/427,np.arange(4)*np.pi/2])
            x=np.full(len(angle),(target-.30)/tab.L);Z=tab.evaluate(x,angle)
            P,_,_,_=ev.clock.data(target-.30);F=np.stack((Z[1]/tab.L,Z[2]/P),axis=1)
            met=np.linalg.eigvalsh(F@F.transpose(0,2,1));ki,N=ring.physical.curvature(Z)
            horiz=np.sum(Z[0,:,:2]*N[:,:2],axis=1)-r*np.sum(N[:,:2]**2,axis=1)
            checks.append(dict(physical_s=target,gram=float(abs(met-1).max()),k=float(abs(ki).max()),horizontal=float(min(horiz)),
                               max_norm=float(np.linalg.norm(Z[0],axis=1).max())))
        rec=dict(size=tab.n,steps=ev.steps,max_cfl=ev.max_cfl,recovered_initial=err,physical_reads=checks,object=info)
        report['tails'].append(rec);emit('tail',rec);save()
    L=tab.L;fine=tails[-1]
    x,a=np.meshgrid(np.linspace(.50,.638,35),2*np.pi*(np.arange(443)+.627)/443,indexing='ij')
    x=(x.ravel()-.30)/L;a=a.ravel()
    delta=(tails[0].evaluate(x,a)-fine.evaluate(x,a))/np.array([1,L,1,L**2,L,1])[:,None,None]
    report['cross_layer_six']=abs(delta).max(axis=(1,2)).tolist();emit('cross_layer',report['cross_layer_six']);del tails[0]
    sites=[]
    for obj in op['last_surfaces']:
        with np.load(verified(obj)) as z:sites.append([z['material_six'],z['material_x_jet'],z['material_u_jet'],z['working_x'],z['working_u']])
    def measure(st,start,end,roll,fulldata=False):
        parent,Q,U,x,u=st;q=Q[0];a=U[0];newg=extension.Reference(old,ev.clock,L,start,end)
        pieces=[]
        for j in range(0,len(q),360):
            k=slice(j,j+360)
            pieces.append(extension.full_position(parent[:,k],q[k],a[k],donor,fine,start,end,roll))
        Z=np.concatenate(pieces,axis=1);gram,(_,eig,_)=metric_read(Z,newg,q);K,N=ring.physical.curvature(Z)
        mink=np.max(abs(K),axis=1);H=np.einsum('ni,ni->n',Z[0,:,:2],N[:,:2])-r*np.sum(N[:,:2]**2,axis=1)
        kd=newg.gauss(q)[0];at0=q<=(start-.30)/L
        join=(q>(start-.30)/L)&(q<end);oldcap=q>=end
        phases={}
        for name,mask in (('true_shoulder',at0),('free_join',join),('retained',oldcap)):
            if np.any(mask):
                phases[name]=dict(points=int(mask.sum()),gram=float(abs(eig[mask]-1).max()),k=float(mink[mask].max()),
                                  horizontal=float(min(H[mask])),target_K=[float(min(kd[mask])),float(max(kd[mask]))])
        b=ring.contacts(Z,N,hard,r,80);i=int(mink.argmax())
        ret=dict(start=start,end=end,roll=roll,gram=gram['gram'],log_error=gram['log_error'],eigen=[gram['min_eigen'],gram['max_eigen']],
                 k=float(mink[i]),k_site=[float(q[i]),float(a[i])],radius=float(np.linalg.norm(Z[0],axis=1).max()),horizontal=float(np.min(H)),
                 K_range=[float(kd.min()),float(kd.max())],gauss_error=float(abs(K.prod(axis=1)-kd).max()),regions=phases,
                 ball=[float(t['depth'][0]) for t in b],points=len(q),max_displacement=float(np.linalg.norm(Z[0]-parent[0],axis=1).max()))
        return (ret,(Z,N,K,H,kd)) if fulldata else ret
    layouts=[[.56,.34,.038],[.56,.48,.038],[.60,.38,.044],[.60,.52,.044]]
    # Work only on new geometries while choosing the join; no old steps or old amplitude searches are repeated.
    rng=np.random.default_rng(94117);probe=[]
    for st in sites:
        q=st[1][0];a=st[2][0];z=st[0][0];ids=np.unique(np.r_[rng.choice(len(q),4400,False),
            np.flatnonzero((q>.10)&(q<.57)&(abs(np.sin(2*a))<.06))[::3],
            np.flatnonzero(abs(q-.125)<.000001)[::3],np.flatnonzero(q>.92)[::19]])
        probe.append(ring.subset(st,ids))
    def score(v):
        return 1.15*v['log_error']+1.2*max(0.,r*v['k']-1)+sum(max(0.,d)/r for d in v['ball'])+max(0.,-v['horizontal']/r)
    for row in layouts:
        reads=[measure(st,*row) for st in probe];v=dict(input=row,read=reads,score=max(score(z) for z in reads))
        report['worlds'].append(v);emit('new_world',v);save()
    best=min(report['worlds'],key=lambda w:w['score']);sett=best['input'];G=extension.Reference(old,ev.clock,L,*sett[:2])
    qref=np.unique(np.r_[np.linspace(0,1,12289),0,1,G.cut,G.end]);p,l,pl,ll,K=G.components(qref)
    report['definition']=write('complete-extended-polar-clock-and-material-splice.npz',baseline=[f['sha256'] for f in op['last_surfaces']],
                input_tuple=sett,L=L,original_cap_height=op['height'],new_xh=G.cut,old_clock_hash=op['clock']['sha256'],
                new_cauchy=info['sha256'],q=qref,p=p,lapse=l,dlogp=pl,dloglapse=ll,K=K)
    for i,st in enumerate(sites):
        rep,(Z,N,ks,H,kd)=measure(st,*sett,True);Q,A=st[1:3];W=np.stack([compose(Z[:,:,j],Q,A) for j in range(3)],axis=2)
        rep['object']=write('whole-polar-material-position-with-extended-donor-'+str(i)+'.npz',material_six=Z,working_six=W,
                           material_x_jet=Q,material_u_jet=A,working_x=st[3],working_u=st[4],actual_normal=N,
                           principal_curvatures=ks,actual_horizontal_support=H,target_gauss=kd,
                           definition=report['definition']['sha256'])
        report['held'].append(rep);emit('held',rep);save()
    emit('complete',dict(definition=report['definition'],held=report['held'],inner_ns=report['inner_ns']))

if __name__=='__main__':main()
