"""Restore five accepted outer surfaces and move their physical off-mirror bends and their material registrations."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
import r939_compose_two_positive_whole_meridian_mass_maps_with_the_saved_material_registration_and_its_complete_bounded_physical_shape_derivative as mix
import r939_realize_five_positive_outer_height_supports_after_the_two_true_mirror_arcs_and_the_initial_diameter_move_together_then_update_the_material_metric as parent

old=parent.old;arcs=parent.arcs;models=parent.models;clock=mix.clock;PER=2*np.pi

def restore(src,i,cfg,settings):
    op=cfg['outer'];t=i/4
    with np.load(src/cfg['hard_inputs'][i]['name']) as m:
        shoulder=parent.native.Shoulder(m);sh=(m['hardX'],m['hardN'])
    with np.load(src/f'outer-real-meridians-{i}.npz') as m:
        p=arcs.Pair(parent.native.Pair(shoulder,t,m['cap'],float(m['cut']),op['r']),op)
        b=object.__new__(arcs.Meridians);b.p=p;b.smooth=np.array([.00047,.00255]);b.stops=np.asarray(op['stops'])
        b.z=p.lo+(p.hi-p.lo)*b.stops;b.nseg=len(b.z)-1;b.width=op['cut_padding']
        b.rk=np.r_[np.zeros(6),[.12,.3,.5,.7,.9],np.ones(6)]
        b.raw_breaks=m['breaks'];b.poly=BPoly(m['coeff'],b.raw_breaks)
    w=models.World(b,op,np.empty((0,0)));f=blank(cfg)
    with np.load(src/f'outer-positive-field-{i}.npz') as m:
        if not np.array_equal(w.knots,m['knots']):raise ValueError('Parent physical knot vector changed')
        for side in (0,1):
            if not np.array_equal(w.freeze[side].poly.c,m[f'fixed_angular_patches_{side}']):
                raise ValueError('Frozen donor interpolation differs on restore')
        w.weights[:]=m['weights'];f.c[:]=m['graded']
    w=mix.Independent(w,settings);return w,mix.PreciseOuter(w),f,parent.hard_cloud(p,sh)

def blank(cfg):
    o=cfg['outer'];return old.graded.GradedField(old.flow.Field(*cfg['bounded_slopes']['flow_size']),o['material_knots'],o['angular'])

def prefitted_speed(body,previous,x,u):
    return np.linalg.norm(old.bearing.material(body,previous,x,u)['T'][:,0],axis=1)

def measure(G,I):
    m=old.flow.measure(G,I);rat=I[:,0,0]/G[:,0,0];m['radial_ratio']=[rat.min(),rat.max()]
    m['radial_rms']=np.sqrt(np.mean(np.log(rat)**2))
    m['normalized_mixed_difference']=np.max(abs(I[:,0,1]-G[:,0,1])/np.sqrt(G[:,0,0]*G[:,1,1]))
    return m

def geometry_rows(w,op,derivative=True):
    # Combine the standard seam and interior search with small patches around each saved physical maximum.
    R,A,summary=old.bend_rows(w,op,True) if derivative else (None,None,old.bend_rows(w,op,False))
    i=int(round(4*w.p.t));sites=np.asarray(op['parent_peaks'][i])
    centers=np.unique(np.r_[sites,np.array([summary['site']])],axis=0);d=np.linspace(-1,1,9)
    z,u=np.meshgrid(d*.020,d*.055,indexing='ij')
    z=np.clip((centers[:,0,None]+z.ravel()).ravel(),w.p.lo,w.p.hi);u=(centers[:,1,None]+u.ravel()).ravel()%PER
    H=w.support(z,u);F=old.direct.actual(H,z,u,0.);K=abs(F['K']).max(axis=1);j=K.argmax()
    if K[j]>summary['peak']:summary.update(peak=K[j],site=[z[j],u[j]])
    if not derivative:return summary
    # Several active samples around each peak prevent a switch to its immediate neighbor.
    priority=np.argsort(-K);pick=[];seen=set()
    for j in priority:
        key=(int(z[j]/.006),int(u[j]/.017))
        if key not in seen and K[j]>op['bending_target'] and w.p.lo<z[j]<w.p.hi:
            pick.append(j);seen.add(key)
        if len(pick)>=24:break
    if pick:
        h=H[:,pick];V=np.asarray(w.variation(z[pick],u[pick]));g,ii=old.scalar_forms(h,0.)
        mat=lambda v:np.stack((v[0],v[1],v[1],v[2]),axis=-1).reshape(-1,2,2)
        inv=np.linalg.inv(np.linalg.cholesky(mat(g)));ev,E=np.linalg.eigh(inv@mat(ii)@inv.transpose(0,2,1))
        n=np.arange(len(pick));branch=abs(ev).argmax(axis=1);val=ev[n,branch];v=(inv.transpose(0,2,1)@E)[n,:,branch]
        dg,di=[a.imag/1e-28 for a in old.scalar_forms(h[:,:,None]+1j*1e-28*V,0.)]
        dv=np.einsum('ij,ijk->jk',np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2)),di-val[None,:,None]*dg)
        wt=op['bend_weight']*np.sqrt(np.prod(op['work'][:2])/len(n));R=np.r_[R,wt*(abs(val)-op['bending_target'])]
        A=np.vstack((A,wt*np.sign(val)[:,None]*dv))
    zz,uu=old.compare.angular_grid(w,*op['radius_grid']);h=w.support(zz,uu)
    rad=np.sqrt(zz**2+h[0]**2+h[3]**2);budget=op['r0']*(1-w.p.t)+op['r1']*w.p.t
    ix=np.flatnonzero((rad>budget-.002)&(zz>w.p.lo)&(zz<w.p.hi))
    if len(ix):
        ix=ix[np.argsort(rad[ix])[-65:]];V=w.variation(zz[ix],uu[ix]);dr=(h[0,ix,None]*V[0]+h[3,ix,None]*V[3])/rad[ix,None]
        xx=np.sqrt(np.prod(op['work'][:2])/len(ix))*op['size_weight']
        R=np.r_[R,xx*(rad[ix]-(budget-.002))];A=np.vstack((A,xx*dr))
    return R,A,summary

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=dict(cfg['outer'],**cfg['transport']);started=time.perf_counter();book={'rows':[]}
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));st=json.dumps(book,default=old.compare.old.convert,allow_nan=False)
        (out/'summary.tmp').write_text(st);(out/'summary.tmp').replace(out/'summary.json')
        print('MERIDIAN_TRANSPORT',k,json.dumps(row,default=old.compare.old.convert,allow_nan=False),flush=True)
    ws=[];ss=[];fs=[];cloud=[];dens=[];maps=[];saved=[]
    internal=np.unique(np.r_[np.linspace(0,1,op['radial_cells']+1)[1:-1],op['material_knots']])
    base=clock.Basis(internal,op['window']);x,u=old.compare.old.layout(*op['work']);reference=None
    for i in range(5):
        w,body,previous,hard=restore(src,i,cfg,op);ws.append(w);cloud.append(hard);f=blank(cfg);fs.append(f)
        D,fit=clock.Density.restore(base,lambda x,u:prefitted_speed(body,previous,x,u),op['density_angles'],.08);dens.append(D)
        with np.load(src/f'outer-held-0-{i}.npz') as previous_points:
            xx,uu=previous_points['x'],previous_points['u'];P=old.bearing.material(body,previous,xx,uu)
            qold,aold,Jold=previous.read(xx,uu);archive=body.eval(qold,aold,False,previous_points['phi'])
            Ta=Jold@archive['frame'];A={'X':archive['X'],'T':Ta,'g':Ta@Ta.transpose(0,2,1)}
            fields=[('X','X','X'),('T','T','T'),('I','g','I')]
            replay={k:np.max(abs(A[a]-previous_points[b])) for k,a,b in fields}
            refined={k:np.max(abs(P[a]-previous_points[b])) for k,a,b in fields}
            restored={'same_archived_normal_angle':replay,'independently_polished_angle':refined,
                 'archived_bearing_residual':archive['bearing_error'],'polished_bearing_residual':P['bearing_error']}
            if max(replay.values())>3e-10:raise ArithmeticError(f'Archived coordinates differ on replay {restored}')
            truev=np.linalg.norm(P['T'][:,0],axis=1);dv=D.primitive(xx,D.angular(uu))[1]
            fit['held_log_density']=np.max(abs(np.log(dv/truev)))
        allamps=[];best=None
        for a in ([0.] if i==0 else op['clock_amplitudes']):
            tr=clock.Transport(dens[0],D,a);body2=mix.Surface(body,previous,tr);body2.p=w.p
            F=old.bearing.material(body2,f,x,u)
            if i==0:reference=F['g'].copy()
            m=measure(reference,F['g']);cost=m['sup_log']+2*m['rms_log']+.55*m['radial_rms']
            allamps.append(dict(amplitude=a,metric=m,score=cost))
            if best is None or cost<best[0]:best=cost,a,body2
        ss.append(best[2]);maps.append(best[1]);saved.append(previous)
        np.savez_compressed(out/f'meridian-map-{i}.npz',coeff=D.c,knots=base.knots,cut=base.cuts,amplitude=best[1],previous=previous.c)
        emit('transport',dict(time=i/4,parent_error=restored,density=fit,alternatives=allamps,selected=best[1]))
    def save():
        for i,(w,f) in enumerate(zip(ws,fs)):
            np.savez_compressed(out/f'new-outer-and-material-{i}.npz',shape=w.co,labels=f.c,parent_weights=w.inner.weights,
                 center_knots=w.inner.knots,frequencies=w.fq)
    save()
    # Validate the physical registration derivatives at non-mirror points by central differences.
    i=3;s=ss[i];w=ws[i];q=np.array([.153,.387,.671,.818]);a=np.array([.232,.479,1.133,1.849])
    F=s.center_material_tangents(fs[i],q,a);vec=np.sin(np.arange(w.co.size)+.55).reshape(w.co.shape)*.073
    eps=8e-6;w.delta=eps*vec;plus=s.eval(q,a)['frame'];w.delta=-eps*vec;minus=s.eval(q,a)['frame'];w.delta=0*vec
    force=np.einsum('nijk,k->nij',F['shape'],vec.ravel());fd=(plus-minus)/(2*eps)
    ht=2e-6;err=[]
    for ax in (0,1):
        dx,du=(ht,0.) if ax==0 else (0.,ht)
        real=(s.eval(q+dx,a+du)['frame']-s.eval(q-dx,a-du)['frame'])/(2*ht)
        err.append(np.max(abs(real-F['acc'][:,ax])))
    emit('true_shape_and_material_derivatives',dict(step=eps,absolute=np.max(abs(force-fd)),relative=np.linalg.norm(force-fd)/max(1e-11,np.linalg.norm(fd)),hessian_errors=err))
    def value(mm,gg):
        peaks=[max(0.,g['peak']*op['r']-1) for g in gg]
        size=[max(0.,g['diameter']/2-(op['r0']*(1-i/4)+op['r1']*i/4)) for i,g in enumerate(gg)]
        return (max(m['sup_log'] for m in mm)+2*np.mean([m['rms_log'] for m in mm])
                   +op['geometry_weight']*(max(peaks)+np.mean(peaks))+op['size_weight']*(max(size)+np.mean(size)))
    for it in range(op['joint_steps']):
        mm=old.metric(ss,fs,x,u);gg=[geometry_rows(w,op,False) for w in ws];start=value(mm,gg)
        ds,dl,report=old.joint.step(ss,fs,x,u,dict(op,bends=lambda w:geometry_rows(w,op)[:2]))
        before=[w.co.copy() for w in ws];labels=[f.c.copy() for f in fs]
        scale=min(1.,.010/max(1e-12,max(abs(d).max() for d in ds)),.045/max(1e-12,max(abs(d).max() for d in dl)))
        def apply(rate):
            for w,f,c,l,d,v in zip(ws,fs,before,labels,ds,dl):w.delta=c+rate*scale*d;f.c=l+rate*scale*v
        choice=start,0.;trials=[]
        for rate in op['rates']:
            apply(rate);row=dict(rate=rate)
            try:
                row['material_bound']=max(f.norm_bound() for f in fs);row['rho_loss']=max(w.curvature_radius_perturbation()[0] for w in ws)
                if row['material_bound']>=.85:raise ValueError('Independent outer material displacement Jacobian bound')
                if row['rho_loss']>=.28:raise ValueError('Global perturbation of the positive section radius')
                geo=[geometry_rows(w,op,False) for w in ws];real=old.metric(ss,fs,x,u);cost=value(real,geo)
                row.update(value=cost,peak=[g['peak'] for g in geo],diameter=[g['diameter'] for g in geo],gram=[v['gram'] for v in real])
                if min(g['rho'] for g in geo)<=.025:raise ValueError('Measured physical horizontal curvature radius')
                if cost<choice[0]-5e-8:choice=cost,rate
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['rejection']=str(e)
            trials.append(row)
        apply(choice[1]);save()
        np.savez_compressed(out/f'direction-{it}.npz',shape=np.asarray(ds),labels=np.asarray(dl),scale=scale,selected=choice[1])
        emit('joint',dict(iteration=it,start=start,choice=choice,model=report,scale=scale,trials=trials))
        if not choice[1]:break
    for l,layout in enumerate(op['held']):
        x,u=old.compare.old.layout(*layout);G=None
        for i,(w,s,f) in enumerate(zip(ws,ss,fs)):
            F=old.bearing.material(s,f,x,u,True);g=F['g'];G=g if i==0 else G
            z,phi=old.compare.angular_grid(w,*op['held_geometry'][l]);H=w.support(z,phi);Y=old.direct.actual(H,z,phi,0.)
            with np.load(src/f'outer-held-{l}-{i}.npz') as m:
                delta=np.linalg.norm(F['X']-m['X'],axis=1)
            q,a,J,Hf=mix.previous_jet(f,x,u);tr=s.map.read(q,a);qold,aold,_=s.previous.read(tr[0],a)
            final_second=np.einsum('nri,nsj,nijk->nrsk',J,J,F['acc'])+np.einsum('nrsj,njk->nrsk',Hf,F['frame'])
            row=dict(time=i/4,layout=l,selected_transport=s.map.a,new_material_points=np.max(delta),min_transport_derivative=tr[1].min(),
              geometry=geometry_rows(w,dict(op,bend_grid=op['held_geometry'][l]),False),cloud=old.compare.old.geometry_cloud(cloud[i],Y),
              area=old.compare.footprint(w,79+l*26,5+l),arcs=old.compare.mirrors(w,13+l*4),metric=measure(G,g),
              hard_six=old.entry.previous.cap_boundary(s,f),perturbation=w.curvature_radius_perturbation())
            np.savez_compressed(out/f'cumulative-held-{l}-{i}.npz',x=x,u=u,X=F['X'],I=g,T=F['T'],N=F['N'],K=F['K'],Z=F['Z'],phi=F['phi'],
                      old_q=qold,old_u=aold,mass_q=tr[0],mass_derivatives=tr,new_labels=np.stack((q,a)),material_second=final_second)
            emit('held',row)
    emit('complete',dict(seconds=time.perf_counter()-started,files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
