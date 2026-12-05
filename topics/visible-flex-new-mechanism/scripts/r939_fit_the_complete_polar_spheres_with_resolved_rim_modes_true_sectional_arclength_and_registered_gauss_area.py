"""Use saved angular turns to move all five complete surfaces and fit their actual reference metric."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import solve
import r939_fit_five_convex_sectional_radius_fields_and_their_true_material_maps_to_the_induced_metric_of_the_first_sphere as prev
import r939_preserve_the_rim_support_modes_and_control_the_true_narrow_axis_by_a_bounded_terminal_circle as modes
import r939_register_the_actual_positive_normal_angle_supports_by_the_arclength_of_each_spatial_level_without_moving_either_true_collar as arc

old=prev.old
def density(f):
    B=f['B']
    return -B[2]*np.linalg.det(f['J'])*f.get('jac',1.)/np.hypot(1.,B[1])**3

def measured(w,x,u,c):
    f=prev.stats(w,x,u,c);k=np.argmax(abs(f['K']))//2
    return dict(peak=prev.magnitude(f),site=[f['z'][k],f['u'][k],*f['B'][:,k]],rho=float(f['B'][5].min()),
                support=float(f['B'][0].min()),radius=float(np.max(np.linalg.norm(f['X'],axis=1))),width=float(np.max(abs(f['X'][:,1]))))

def signed_direction(worlds,F,i,x,u,settings):
    w=worlds[i];a=u+w.tau*old.PER/4;n=w.ns;j=w.nl;c=w.c
    basis=w.labels.values(x,a);q=x+basis[0]@c[n:n+j];v=a+basis[0]@c[n+j:]
    D=np.empty((len(x),2,2))
    for ix,b in enumerate((basis[1],basis[3])):
        D[:,ix,0]=(ix==0)+b@c[n:n+j];D[:,ix,1]=(ix==1)+b@c[n+j:]
    det=np.linalg.det(D);inv=np.linalg.inv(D);f=F[i];B=f['B'];S=f['S'];dz=np.linalg.det(f['J'])
    den=np.hypot(1.,B[1]);diff=np.zeros((len(x),w.size))
    diff[:,:n]=(dz*det)[:,None]*(-S[2]/den[:,None]**3+(3*B[2]*B[1]/den**5)[:,None]*S[1])
    raw=density(f);active=basis[0].any(axis=1);d=3e-6
    for k,(dq,da) in enumerate(((d,0),(0,d))):
        g=np.zeros(len(x))
        if np.any(active):
            pp=w.original(q[active]+dq,v[active]+da,c);mm=w.original(q[active]-dq,v[active]-da,c)
            g[active]=(density(pp)-density(mm))/(2*d)
        diff[:,n+k*j:n+(k+1)*j]=(det*g)[:,None]*basis[0]+raw[:,None]*(inv[:,k,0,None]*basis[1]+inv[:,k,1,None]*basis[3])
    root=np.sqrt(np.linalg.det(F[0]['g']));ref=density(F[0]);mu,V=prev.actual_g(F);R=[];J=[]
    dr=.5*np.einsum('nij,njid->nd',np.linalg.inv(F[0]['g']),f['dg']) if i==0 else np.zeros_like(diff)
    phases=range(1,len(F)) if i==0 else [i]
    for k in phases:
        log=np.log(mu[k]);ray=np.einsum('nia,nijd,nja->nad',V[k],f['dg'],V[k])
        dl=-ray if i==0 else ray/mu[k][:,:,None]
        wt=(.6+abs(log))/np.sqrt(log.size)
        R.append((wt*log).ravel());J.append((wt[:,:,None]*dl).reshape(-1,w.size))
        r=(density(F[k])-ref)/root
        dmu=(diff if i!=0 else -diff)/root[:,None]-r[:,None]*dr
        wt=.16/(np.sqrt(len(x))*np.sqrt(1+(r/4)**2))
        R.append(wt*r);J.append(wt[:,None]*dmu)
    A=np.vstack(J);r=np.concatenate(R);sc=np.maximum(np.linalg.norm(A,axis=0),.03)
    if i==0:A[:,n:]=0
    t=A/sc;d=solve(t.T@t+.12*np.eye(w.size),-t.T@r,assume_a='pos')/sc
    maxshape=.8*w.sec.floor/len(w.shape.k)
    lim=np.r_[np.full(n,maxshape),np.full(2*j,.08)]
    d=np.clip(c+d,-lim,lim)-c
    d*=min(1.,.042/max(np.max(abs(d)),1e-10))
    return d,diff

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    pth=Path(sys.argv[2]);gs=cfg['support_step'];opt=cfg['unfiltered']
    book=dict(shapes=[],charts=[],updates=[],held=[],status='started');t0=time.perf_counter_ns()
    def file(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    def emit(k,d):print('RESOLVED_SUPPORT',k,json.dumps(d,default=old.convert,allow_nan=False),flush=True)
    def save():
        f=out/'partial.json';f.write_text(json.dumps(book,default=old.convert,allow_nan=False)+'\n');f.replace(out/'summary.json')
    x,u=old.layout(*opt['working']);gx,gu=old.layout(*opt['guard']);ax,au=old.layout(*opt['second'])
    worlds=[];maps=[]
    for i,meta in enumerate(cfg['hard_inputs']):
        with np.load(pth/meta['name']) as data:w=old.World(data,i/4,gs)
        worlds.append(w);orig=w.sec;rest=np.load(pth/f'positive-registered-normal-support-{i}.npz');curve,L,R,err=modes.primitive_turn(orig,rest['turn_controls'])
        previous=np.load(pth/f'positive-radius-held-final-1-{i}.npz')
        j=np.argmax(abs(previous['principal']))//2
        broken=dict(registered_point=previous['X'][j],support_data=previous['B'][:,j],actual_bends=previous['principal'][j])
        oldc=np.load(pth/f'positive-radius-controls-final-{i}.npz')['coefficients']
        if i:w.c[w.ns:]=oldc[w.ns:]*.70
        choices=[];best=None
        for degree,tail in opt['mode_choices']:
            try:
                sec=modes.ExactModes(orig,curve,L,R,degree,tail,(opt['axis_budget'] if i==0 else None));w.sec=sec
                for squeeze in (opt['axis_squeeze'] if i==0 else [0.]):
                    sec.squeeze=squeeze
                    m=measured(w,gx,gu,w.c);p=m['peak'];limit=m['radius']-1.8;slab=m['width']-.56
                    score=np.log1p(p)+100*max(0,limit)+180*(i==0)*max(0,slab)
                    choices.append(dict(degree=degree,tail=tail,squeeze=squeeze,score=score,actual=m,control=sec.report))
                    if best is None or score<best[0]:best=(score,sec,squeeze)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:choices.append(dict(degree=degree,rejected=str(ex)))
        if best is None:raise ArithmeticError('No raw angular field retained its positive global curvature-radius certificate '+str(choices))
        _,w.sec,w.sec.squeeze=best[0],best[1],best[2]
        w.shape=prev.RadiusControls(w,gs);atlas=arc.Arc(w.sec);maps.append(atlas)
        w.amplitude=0.
        w.sec.chart=lambda x,u,q=w,a=atlas:a.chart(x,u,q.amplitude)
        kw=dict(knots=w.sec.t,coeff=w.sec.coeff,modes=w.sec.m,positive_radius_lower=w.sec.floor,
                squeeze=w.sec.squeeze,arc_knots=atlas.rad.t,arc_density=atlas.rho,arc_modes=atlas.m)
        if w.sec.ax is not None:kw.update(axis_knots=w.sec.ax.t,axis_coeff=w.sec.ax.c)
        rec=dict(time=w.tau,previous_point=broken,reintegrated_turn=err,chosen=w.sec.report,squeeze=w.sec.squeeze,
                 measurements=choices,arclength_slope_lower=atlas.lower,definition=file(f'resolved-support-profile-{i}.npz',**kw))
        book['shapes'].append(rec);emit('shape',rec);save()
    # Select an actual initial gauge once; each of the other four maps can choose its own release.
    best=None;allfields=[]
    for i,w in enumerate(worlds):
        ff=[]
        for a in opt['registrations']:
            w.amplitude=a
            try:ff.append((w.read(gx,gu),w.read(ax,au)))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):ff.append(None)
        allfields.append(ff)
    for j,a0 in enumerate(opt['registrations']):
        F0=allfields[0][j]
        if F0 is None:continue
        selected=[j];rooms=[]
        for i in range(1,len(worlds)):
            err=[]
            for k,fi in enumerate(allfields[i]):
                if fi is None:err.append(1e6);continue
                v=[np.max(abs(np.log(prev.actual_g([s,t])[0][1]))) for s,t in zip(F0,fi)]
                err.append(max(v))
            selected.append(int(np.argmin(err)));rooms.append(min(err))
        score=max(rooms)+.10*np.mean(rooms)
        d=dict(initial_amplitude=a0,indices=selected,log_stretches=rooms,score=score);book['charts'].append(d);emit('chart',d)
        if best is None or score<best[0]:best=score,selected
    if best is None:raise ValueError('No positive registered arclength gauge')
    for w,j in zip(worlds,best[1]):w.amplitude=opt['registrations'][j]
    book['selected_arclength']=[w.amplitude for w in worlds];save();del allfields
    def full(stage):
        for j,q in enumerate(opt['held']):
            xx,uu=old.layout(*q);fields=[w.read(xx,uu) for w in worlds];ev,_=prev.actual_g(fields);ref=density(fields[0]);area=np.sqrt(np.linalg.det(fields[0]['g']))
            tensor=file(f'actual-first-material-metric-{stage}-{j}.npz',x=xx,u=uu,G=fields[0]['g'],gauss_density=ref)
            for i,(w,f) in enumerate(zip(worlds,fields)):
                # Reparametrizing a physical image may shift a sampled peak; use the same independent old chart at every stage.
                a=w.amplitude;w.amplitude=0.;P=prev.stats(w,xx,uu,w.c);w.amplitude=a
                m=int(np.argmax(abs(P['K']))//2);depth=old.geometry_cloud(w,P)
                v=dict(stage=stage,layout=j,time=w.tau,g=float(abs(ev[i]-1).max()),extrema=[ev[i].min(),ev[i].max()],
                       k=prev.magnitude(P),peak=[P['z'][m],P['u'][m],*P['B'][:,m]],min_rho=P['B'][5].min(),
                       min_support=P['B'][0].min(),chart=f['jac'].min(),physical_chart=f['world_jac'].min(),cloud=depth,
                       gauss_rms=float(np.sqrt(np.mean(((density(f)-ref)/area)**2))),reference=tensor,
                       field=file(f'resolved-world-{stage}-{j}-{i}.npz',x=xx,u=uu,X=f['X'],N=f['N'],I=f['g'],B=f['B'],principal=f['K'],gauss_density=density(f)))
                book['held'].append(v);emit('held',v)
            save()
    full('initial')
    for sweep in range(opt['sweeps']):
        for i in ([0,4,2,1,3] if sweep%2==0 else [3,1,2,4,0]):
            w=worlds[i];F=[v.read(x,u,derivative=j==i) for j,v in enumerate(worlds)]
            H=[v.read(gx,gu) for v in worlds];A=[v.read(ax,au) for v in worlds]
            p=w.amplitude;w.amplitude=0.;zc=w.c.copy();zc[w.ns:]=0
            P=w.read(x,u,zc,derivative=True);wp=prev.stats(w,gx,gu,w.c);ap=prev.stats(w,ax,au,w.c);w.amplitude=p
            prevs=[prev.true_cost(worlds,ff,i,gg) for ff,gg in ((H,wp),(A,ap))]
            v,fd=signed_direction(worlds,F,i,x,u,opt)
            qp,diagn=prev.solve_rows(worlds,F,i,P,max(1/.36,.81*max(prevs[0][2],prevs[1][2])),opt)
            measured_fd=None
            if sweep==0:
                ind=np.flatnonzero((x>.23)&(x<.78))[::19];t=4e-6
                rng=np.random.default_rng(302+i);d=rng.normal(size=w.size);d/=np.linalg.norm(d)
                a=w.read(x[ind],u[ind],w.c+t*d);b=w.read(x[ind],u[ind],w.c-t*d)
                measured_fd=float(np.max(abs((density(a)-density(b))/(2*t)-fd[ind]@d)))
                if measured_fd>.02:raise ArithmeticError('Signed area variation '+str(measured_fd))
            trials=[];winner=None
            for label,d in (('signed',v),('cone',qp)):
                if d is None:continue
                for amp in opt['amplitudes']:
                    cand=w.c+amp*d
                    try:
                        scores=[]
                        for ff,xx,uu in ((H,gx,gu),(A,ax,au)):
                            fs=ff.copy();fs[i]=w.read(xx,uu,cand);w.amplitude=0.
                            try:g=prev.stats(w,xx,uu,cand)
                            finally:w.amplitude=p
                            c,e,k=prev.true_cost(worlds,fs,i,g)
                            scores.append([c,e,k,g['B'][0].min(),np.max(np.linalg.norm(g['X'],axis=1)),np.max(abs(g['X'][:,1]))])
                        ok=all(r[0]<b[0]-1e-6 and r[2]<b[2]*1.025 and r[3]>.36 and r[4]<1.8 and (i or r[5]<.56) for r,b in zip(scores,prevs))
                        trials.append(dict(name=label,amp=amp,gates=scores,eligible=bool(ok)))
                        if ok:
                            score=max(q[0]/d0[0] for q,d0 in zip(scores,prevs))
                            if winner is None or score<winner[0]:winner=score,cand,label,amp
                            break
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:trials.append(dict(name=label,amp=amp,error=str(ex)))
            if winner:w.c=winner[1]
            row=dict(sweep=sweep,time=w.tau,base=prevs,fd=measured_fd,selected=None if not winner else [winner[2],winner[3]],
                     cone=diagn,trials=trials,update=file(f'resolved-coefficients-{i}.npz',coefficients=w.c,arclength_amplitude=w.amplitude))
            book['updates'].append(row);emit('update',row);save()
    full('final');book.update(status='completed',inner_ns=time.perf_counter_ns()-t0);save();emit('complete',dict(inner_ns=book['inner_ns']))

if __name__=='__main__':main()
