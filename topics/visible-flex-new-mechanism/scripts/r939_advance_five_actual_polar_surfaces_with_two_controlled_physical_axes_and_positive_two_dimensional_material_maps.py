"""Resume the true five-sphere fields, repair the physical long axis and move each surface and its material coordinates."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_fit_the_complete_polar_spheres_with_resolved_rim_modes_true_sectional_arclength_and_registered_gauss_area as parent
import r939_close_the_actual_long_axis_of_a_horizontal_support_by_a_bounded_turn_and_restore_both_spatial_axis_profiles as strong
import r939_register_a_complete_spatial_metric_to_a_fixed_induced_metric_by_positive_sparse_two_dimensional_spline_flows as flow

old=parent.old;prev=parent.prev

def apply(w,fields,x,u,derivative=False):
    P=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
    for a in reversed(fields):
        x,u,J=a.read(x,u);P=P@J
    f=w.read(x,u,derivative=derivative)
    f['g']=P@f['g']@P.transpose(0,2,1)
    if derivative:f['spatial']=np.einsum('nai,nijd,nbj->nabd',P,f['dg'][:,:,:,:w.ns],P)
    f['jac']*=np.linalg.det(P)
    return f

def physical(w,x,u,derivative=False):
    a=w.amplitude;w.amplitude=0.
    try:
        if not derivative:return prev.stats(w,x,u,w.c)
        c=w.c.copy();c[w.ns:]=0
        return w.read(x,u,c,derivative=True)
    finally:w.amplitude=a

def geometry(w,x,u):
    f=physical(w,x,u);b=old.geometry_cloud(w,f)
    k=abs(f['K']);i=np.argmax(k)//2
    return dict(k=k.max(),D=b['D'],width=b['width'],balls=np.array(b['signed_depth'])[:,0],rho=f['B'][5].min(),support=f['B'][0].min(),
                peak=[f['z'][i],f['u'][i]],x=f['X'][i])

def shape_rows(w,x,u):
    f=physical(w,x,u,True);S=f['S'];p=f['B'][1];phi=f['u'];X=f['X'];N=f['N'];nfree=len(X)
    n=np.c_[np.cos(phi),np.sin(phi),0*phi];e=np.c_[-n[:,1],n[:,0],0*phi]
    dX=n[:,:,None]*S[0,:,None,:]+e[:,:,None]*S[3,:,None,:]
    dN=-(p[:,None]*n+[0,0,1])[:,:,None]*S[1,:,None,:]/np.hypot(1,p)[:,None,None]**3
    norm=np.linalg.norm(X,axis=1);R=[];A=[]
    def collect(val,der,num,weight):
        ids=np.argsort(val)[-min(num,len(val)):]
        R.extend(weight*val[ids]);A.extend(weight*der[ids])
    for j in range(2):
        k=f['K'][:,j];collect(.36*abs(k)-1.,.36*np.sign(k[:,None])*f['dk'][:,j],32,1.)
    collect(norm-1.795,np.einsum('ni,nid->nd',X/norm[:,None],dX),30,7.)
    if w.tau==0:collect(abs(X[:,1])-.558,np.sign(X[:,1,None])*dX[:,1],12,12.)
    z=np.r_[X,w.hardX];v=np.r_[N,w.hardN];nc=len(z);refl=np.array([1.,1.,-1.])
    z=np.r_[z,z*refl];v=np.r_[v,v*refl];tree=cKDTree(z)
    def selected(d,ids):
        j=ids%nc;out=np.zeros((len(ids),3,w.ns));live=j<nfree
        out[live]=d[j[live]];out[ids>=nc]*=refl[None,:,None]
        return out
    for sign in (-1,1):
        center=z+sign*.36*v
        dst,ind=tree.query(center,k=9)
        close=np.linalg.norm(z[ind]-z[:,None,:],axis=2)<.04
        dst[close]=np.inf;jj=dst.argmin(axis=1);target=ind[np.arange(len(z)),jj]
        ds=dst[np.arange(len(z)),jj];mask=np.isfinite(ds)&((np.arange(len(z))%nc<nfree)|(target%nc<nfree))
        src=np.flatnonzero(mask);src=src[np.argsort(ds[src])[:32]];tgt=target[src]
        if not len(src):continue
        ray=(center[src]-z[tgt])/np.maximum(ds[src,None],1e-13)
        dx=selected(dX,src)-selected(dX,tgt)+sign*.36*selected(dN,src)
        collect(.36-ds[src],-np.einsum('ni,nid->nd',ray,dx),len(src),9.)
    return np.asarray(A),np.asarray(R)

def quality(g,i):
    return (max(0,.36*g['k']-1.)+8*max(0,g['D']-3.60)+8*max(0,float(np.max(g['balls'])))+
            12*(i==0)*max(0,g['width']-.56)+8*max(0,.36-g['support']))

def env(g,base,i):
    return (g['support']>.36 and g['rho']>0 and g['k']<=max(1/.36+.004,base['k']+.014) and
            g['D']<=max(3.60,base['D']+.0004) and
            np.all(g['balls']<=np.maximum(.00015,np.asarray(base['balls'])+.0007)) and
            (i or g['width']<=max(.56,base['width']+.0001)))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    gs=cfg['support_step'];opt=cfg['two_axes'];t0=time.perf_counter_ns()
    book=dict(status='running',axes=[],updates=[],held=[])
    def emit(k,row):print('TWO_PHYSICAL_AXES',k,json.dumps(row,default=old.convert,allow_nan=False),flush=True)
    def save():
        p=out/'partial.json';p.write_text(json.dumps(book,default=old.convert,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def file(name,**items):
        p=out/name;np.savez_compressed(p,**items)
        with p.open('rb') as f:return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    xx,uu=old.layout(*opt['work']);checks=[old.layout(*r) for r in opt['check']]
    worlds=[];fields=[[] for _ in cfg['hard_inputs']];atlases=[]
    for i,hard in enumerate(cfg['hard_inputs']):
        with np.load(folder/hard['name']) as values:w=old.World(values,i/4,gs)
        q=np.load(folder/f'resolved-support-profile-{i}.npz');c=np.load(folder/f'resolved-coefficients-{i}.npz')
        original=w.sec;sec=strong.StrongAxis.__new__(strong.StrongAxis);sec.old=original
        for attr in ('left','right','lo','hi','tau','S','alpha'):setattr(sec,attr,getattr(original,attr))
        sec.t=q['knots'];sec.coeff=q['coeff'];sec.m=q['modes'];sec.floor=float(q['positive_radius_lower']);sec.inherited_floor=sec.floor
        sec.rad=BSpline(sec.t,np.eye(len(sec.coeff)),5,extrapolate=False);sec.squeeze=float(q['squeeze']);sec.axis_x=None
        sec.ax=BSpline(q['axis_knots'],q['axis_coeff'],5) if 'axis_knots' in q else None
        w.sec=sec;w.shape=prev.RadiusControls(w,gs);w.c=c['coefficients'];w.amplitude=float(c['arclength_amplitude'])
        a=parent.arc.Arc.__new__(parent.arc.Arc);a.field=sec;a.lo=sec.lo+.012;a.hi=sec.hi-.022
        a.rho=q['arc_density'];a.rad=BSpline(q['arc_knots'],np.eye(len(a.rho)),3);a.m=q['arc_modes']
        sec.chart=lambda x,u,w=w,a=a:a.chart(x,u,w.amplitude)
        if i==0:
            base=[geometry(w,*g) for g in checks];cost=max(quality(g,0) for g in base)
            best=(cost,None,0.,None)
            row=dict(candidate='restored',gates=base,cost=cost);book['axes'].append(row);emit('axis',row)
            for budget in opt['curve_budgets']:
                try:ax,info=strong.make_long_axis(original,budget)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                    row=dict(budget=budget,rejected=str(err));book['axes'].append(row);emit('axis',row);continue
                for frac in opt['curve_fractions']:
                    try:
                        sec.set_axis(ax,frac)
                        g=[geometry(w,*grid) for grid in checks];val=max(quality(v,0) for v in g)
                        row=dict(budget=budget,fraction=frac,curve=info,cost=val,gates=g,scale=sec.axis_scale_bound)
                        if min(v['support'] for v in g)>.36 and max(v['width'] for v in g)<.56 and val<best[0]:best=val,ax,frac,budget
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:row=dict(budget=budget,fraction=frac,rejected=str(err))
                    book['axes'].append(row);emit('axis',row)
            if best[1] is None:sec.axis_x=None;sec.floor=sec.inherited_floor
            else:
                sec.set_axis(best[1],best[2]);a=parent.arc.Arc(sec)
                sec.chart=lambda x,u,w=w,a=a:a.chart(x,u,w.amplitude)
            rec=dict(selection=[best[0],best[2],best[3]],positive_radius_lower=sec.floor,
                     source=hard['name'],definition=file('initial-long-axis-and-rebuilt-arclength.npz',axis_knots=[] if best[1] is None else best[1].t,
                     axis_controls=[] if best[1] is None else best[1].c,fraction=best[2],arc_knots=a.rad.t,arc_density=a.rho,arc_modes=a.m))
            book['initial_definition']=rec;emit('chosen',rec);save()
        worlds.append(w);atlases.append(a)
    def record(stage):
        for j,conf in enumerate(opt['held']):
            x,u=old.layout(*conf);G=worlds[0].read(x,u)['g']
            for i,w in enumerate(worlds):
                f=apply(w,fields[i],x,u);geo=geometry(w,x,u)
                row=dict(stage=stage,layout=j,time=w.tau,metric=flow.measure(G,f['g']),geometry=geo,min_material_jac=f['jac'].min(),
                         held=file(f'complete-{stage}-{j}-{i}.npz',x=x,u=u,X=f['X'],N=f['N'],I=f['g'],I0=G,B=f['B'],principal=f['K']))
                book['held'].append(row);emit('held',row)
            save()
    def state(i,sweep):
        w=worlds[i];mods=fields[i]
        return file(f'actual-coefficients-and-registrations-{sweep}-{i}.npz',coefficients=w.c,arclength=w.amplitude,
                    dimensions=np.array([[a.nr,a.na] for a in mods],int).reshape(-1,2),**{f'field_{k}':a.c for k,a in enumerate(mods)})
    record('restored')
    for sweep in range(opt['sweeps']):
        for i in range(5):
            w=worlds[i];oldc=w.c.copy();base=[geometry(w,*q) for q in checks]
            A,R=shape_rows(w,xx,uu);lim=.80*w.sec.floor/len(w.shape.k);n=w.ns
            if i==0:
                bound=[(max(-.006,-lim-c),min(.006,lim-c)) for c in w.c[:n]]
                lp=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[A,-np.ones(len(R))],b_ub=-R,bounds=bound+[(0,None)],method='highs')
                if not lp.success:
                    row=dict(sweep=sweep,i=i,rejected=lp.message,state=state(i,sweep));book['updates'].append(row);emit('step',row);save();continue
                f=None;dc=lp.x[:n];diag=dict(lp_slack=lp.x[-1]);bm=[]
            else:
                G=worlds[0].read(xx,uu)['g'];F=apply(w,fields[i],xx,uu,True)
                bm=[flow.measure(worlds[0].read(*q)['g'],apply(w,fields[i],*q)['g']) for q in checks]
                active=R>-.10;weight=opt['geometry_weight']
                f,dc,diag=flow.direction(lambda x,u:w.read(x,u)['g'],fields[i],G,xx,uu,opt['nr'],opt['na'],opt,F['spatial'],
                                         (weight*A[active],weight*np.maximum(R[active]+.003,0.)))
                # Retain the actual coupled direction. Scale its two parts together until every coefficient fits.
                room=np.where(dc>=0,lim-w.c[:n],lim+w.c[:n])
                # A coefficient already touching its bound can only move inward. Keep other components available.
                fixed=(room<=2e-12)&(abs(dc)>1e-12);dc[fixed]=0.
                rate=min(1.,np.min(np.maximum(room,0.)[abs(dc)>1e-12]/abs(dc[abs(dc)>1e-12]),initial=1.))
                f.c*=rate;dc*=rate
                diag.update(bound_rate=rate,active_fringe=int(fixed.sum()),accepted_increment_bound=f.norm_bound())
                if sweep==0:
                    ids=np.arange(5,len(xx),max(1,len(xx)//21));x,u=xx[ids],uu[ids];eps=1e-5;control=f.c.copy()
                    I0=apply(w,fields[i],x,u)['g'];_,V,Z=flow.spectral(worlds[0].read(x,u)['g'],I0)
                    F1=apply(w,fields[i],x,u,True);_,_,dJ=f.read(x,u);dJ-=np.eye(2);x1,u1,_=f.read(x,u)
                    I=lambda X,U:apply(w,fields[i],X,U)['g']
                    ir=(I(x+eps*(x1-x),u+eps*(u1-u))-I(x-eps*(x1-x),u-eps*(u1-u)))/(2*eps)
                    pred=ir+dJ@I0+I0@dJ.transpose(0,2,1)+F1['spatial']@dc
                    f.c=eps*control;w.c[:n]=oldc[:n]+eps*dc;fp=apply(w,fields[i]+[f],x,u)['g']
                    f.c=-eps*control;w.c[:n]=oldc[:n]-eps*dc;fm=apply(w,fields[i]+[f],x,u)['g']
                    f.c=control;w.c=oldc.copy();diag['relative_actual_derivative_error']=np.max(abs((fp-fm)/(2*eps)-pred))/max(1.,abs(pred).max())
                    if diag['relative_actual_derivative_error']>.005:raise ArithmeticError(str(diag))
            tests=[];accepted=None;fc=None if f is None else f.c.copy()
            for amp in opt['amplitudes']:
                w.c=oldc.copy();w.c[:n]+=amp*dc
                if f is not None:f.c=amp*fc
                try:
                    g=[geometry(w,*q) for q in checks]
                    if i:
                        m=[flow.measure(worlds[0].read(*q)['g'],apply(w,fields[i]+[f],*q)['g']) for q in checks]
                        score=lambda a:a['sup_log']+.35*a['rms_log']+.55*a['q995_log']
                        ok=all(score(mi)<score(m0)-1e-6 and env(gi,b0,i) for mi,m0,gi,b0 in zip(m,bm,g,base))
                    else:
                        m=[];ok=all(quality(gi,0)<quality(b0,0)-1e-5 and gi['width']<.56 and gi['support']>.36 for gi,b0 in zip(g,base))
                    tests.append(dict(amp=amp,geometry=g,metric=m,eligible=bool(ok)))
                    if ok:
                        accepted=amp
                        if f is not None:fields[i].append(f)
                        break
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:tests.append(dict(amp=amp,error=str(err)))
            if accepted is None:w.c=oldc
            row=dict(sweep=sweep,i=i,initial=base,metric_initial=bm,direction=diag,accepted=accepted,trials=tests,state=state(i,sweep))
            book['updates'].append(row);emit('step',row);save()
    record('final');book.update(status='completed',inner_ns=time.perf_counter_ns()-t0);save();emit('complete',dict(inner_ns=book['inner_ns']))

if __name__=='__main__':main()
