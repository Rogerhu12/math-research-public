"""Select physical area roots, restore both material clocks and compare all actual tensors and signed balls."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r939_choose_two_physical_area_directions_inside_both_support_curvature_pencils_and_integrate_the_actual_annular_area_until_the_mirror_preserving_root_closes as area
import r939_match_the_true_annular_areas_of_five_spatial_bridges_in_two_positive_cumulative_coordinates_and_differentiate_the_remaining_angular_shear_twice as coords

prior=area.model;old=prior.old;mix=prior.mix;PER=2*np.pi

class Registered:
    def __init__(self,s,f):
        self.s=s;self.f=f
    def eval(self,x,u,second=False):
        if second:q,a,J,H=mix.previous_jet(self.f,x,u)
        else:q,a,J=self.f.read(x,u)
        F=self.s.eval(q,a,second);T=F['frame']
        if second:F['acc']=np.einsum('nri,nsj,nijk->nrsk',J,J,F['acc'])+np.einsum('nrsj,njk->nrsk',H,T)
        F['frame']=J@T;return F

def fields(surface,reg,x,u,second=False):
    y,b,J,H=reg.read(x,u);F=surface.eval(y,b,second);V=F['frame'];T=J@V;I=T@T.transpose(0,2,1)
    if second:F['material_acc']=np.einsum('nri,nsj,nijk->nrsk',J,J,F['acc'])+np.einsum('nrsj,njk->nrsk',H,V)
    F.update(T=T,g=I,material_J=J,parent_x=y,parent_u=b);return F

def phase_fit(surface,reg,G,x,u,op):
    history=[]
    for it in range(op['phase_steps']):
        F=fields(surface,reg,x,u,True);y=F['parent_x'];b=F['parent_u'];J=F['material_J'];T=F['T']
        P=reg.source.radial(x);r=P[0]/reg.source.total;R,Rp,_=reg.shear.base(r)
        Hp=reg.target.phase(y,b);db=R/Hp[2,:,None]
        dbx=(Rp*(P[1]/reg.source.total)[:,None]-(Hp[4]*J[:,0,0]+Hp[5]*J[:,0,1])[:,None]*db)/Hp[2,:,None]
        dbu=-((Hp[5]*J[:,1,1])/Hp[2])[:,None]*db
        dT=(J@F['acc'][:,:,1])[:,:,:,None]*db[:,None,None,:]+F['frame'][:,None,1,:,None]*np.stack((dbx,dbu),axis=1)[:,:,None,:]
        lam,Q,logs=old.flow.spectral(G,F['g']);blocks=[];rhs=[]
        w=.35+np.max(abs(logs),axis=1)**1.5
        for j,k in ((0,0),(1,1),(0,1)):
            a=Q[:,:,j];bvec=Q[:,:,k]
            physical_a=np.einsum('ni,nij->nj',a,T);physical_b=np.einsum('ni,nij->nj',bvec,T)
            dG=np.einsum('nl,nk,nlkm->nm',a,physical_b,dT)+np.einsum('nl,nk,nlkm->nm',bvec,physical_a,dT)
            fac=1/lam[:,j] if j==k else np.sqrt(2)*np.divide(logs[:,1]-logs[:,0],lam[:,1]-lam[:,0],
                 out=2/lam.sum(axis=1),where=lam[:,1]-lam[:,0]>1e-8*lam[:,1])
            blocks.append((fac*w)[:,None]*dG);rhs.append(w*logs[:,j] if j==k else 0*w)
        A=np.concatenate(blocks);v=np.concatenate(rhs);norm=np.maximum(.03,np.linalg.norm(A,axis=0))
        H=A/norm;step=np.linalg.solve(H.T@H+.002*np.eye(len(norm)),-H.T@v)/norm
        orig=reg.shear.c.copy();bound=min(1.,.18/max(1e-13,max(abs(step))))
        def cost(g):
            m=prior.measure(G,g);return m['sup_log']+1.3*m['rms_log'],m
        value,met=cost(F['g']);best=(value,0.);trials=[]
        for rho in (1.,.5,.2,.07,.02):
            reg.shear.c=orig+rho*bound*step;real=fields(surface,reg,x,u)['g'];score,m=cost(real)
            trials.append(dict(rate=rho,metric=m));best=min(best,(score,rho))
        reg.shear.c=orig+best[1]*bound*step;history.append(dict(value=value,selected=best,all=trials))
        if best[1]==0:break
    return history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=dict(cfg['outer'],**cfg['transport']);opt=cfg['area_shape'];started=time.perf_counter();book={'rows':[]}
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));raw=json.dumps(book,default=old.compare.old.convert,allow_nan=False)
        (out/'summary.tmp').write_text(raw);(out/'summary.tmp').replace(out/'summary.json')
        print('ACTUAL_AREA_ROOT',k,json.dumps(row,default=old.compare.old.convert,allow_nan=False),flush=True)
    oarea=dict(opt,radius=lambda t:opt['radius0']*(1-t)+opt['radius1']*t);ws=[];surfaces=[];hard=[];controls=[];rules=[];initial_density=None
    for i in range(5):
        w,body,prev,cl=prior.restore(folder,i,cfg,op)
        with np.load(folder/f'meridian-map-{i}.npz') as m:
            basis=prior.clock.Basis(np.unique(m['knots'])[1:-1],m['cut']);density=prior.clock.Density(basis,m['coeff'])
            if i==0:initial_density=density
            tr=prior.clock.Transport(initial_density,density,float(m['amplitude']))
        with np.load(folder/f'new-outer-and-material-{i}.npz') as m:
            if not np.array_equal(w.inner.weights,m['parent_weights']):raise ArithmeticError('Changed parent convex weights')
            w.delta=m['shape'];f=prior.blank(cfg);f.c[:]=m['labels']
        S=mix.Surface(body,prev,tr);S.p=w.p;surf=Registered(S,f);ws.append(w);surfaces.append(surf);hard.append(cl);controls.append(w.co.copy())
        with np.load(folder/f'cumulative-held-1-{i}.npz') as m:
            ix=np.arange(0,len(m['x']),11);F=surf.eval(m['x'][ix],m['u'][ix],True)
            err=[np.max(abs(F[key]-m[name][ix])) for key,name in [('X','X'),('frame','T'),('acc','material_second')]]
            if max(err)>2e-7:raise ArithmeticError(f'Physical area parent replay differs {err}')
        rule=area.Quadrature(w,*opt['rule']);rules.append(rule)
        emit('parent',dict(time=i/4,replay=err,area=rule.start,hard_area=rule.hard,points=len(rule.z),
             integrated_derivative_difference=np.linalg.norm(rule.grad-rule.grad_by_parts)/max(1e-14,np.linalg.norm(rule.grad))))
    budgets=[];rows=[];controls=np.array(controls)
    glayout=opt['working_geometry']
    for budget in opt['budgets']:
        allc=[];ranges=[];records=[]
        for i,(w,q) in enumerate(zip(ws,rules)):
            w.delta=controls[i];basegeom=area.geometry(w,op,glayout)
            solver=area.Direction(w,q,dict(oarea,maximum_bend=budget));cc=[];ends=[];rr=[]
            for sign in (-1.,1.):
                d,fit=solver.solve(sign);curve=q.response(d);accepted=0.;scans=[]
                for t in opt['physical_amplitudes']:
                    w.delta=controls[i]+t*d.reshape(w.co.shape)
                    try:
                        g=area.geometry(w,op,glayout)
                        ok=(g['rho']>=opt['minimum_rho']*.91 and g['peak']<=max(budget,basegeom['peak'])+opt['finite_bend_room'] and
                              g['radius']<=max(oarea['radius'](i/4),basegeom['radius'])+opt['finite_size_room'])
                        A,At,Att=curve.state(t);scans.append(dict(amplitude=t,geometry=g,area=A,accepted=ok))
                        if ok and sign*(A-q.start)>sign*(curve.state(accepted)[0]-q.start):accepted=t
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:scans.append(dict(amplitude=t,rejected=str(e)))
                w.delta=controls[i];cc.append((d,curve,accepted));ends.append(curve.state(accepted)[0])
                rr.append(dict(sign=sign,linear=fit,accepted=accepted,area=ends[-1],monotonicity=curve.derivative_sign(accepted),trials=scans))
            allc.append(cc);ranges.append(ends);records.append(rr)
            emit('physical_interval',dict(time=i/4,budget=budget,start=q.start,range=ends,online=rr))
        top=max(t[0] for t in ranges);bottom=min(t[1] for t in ranges)
        budgets.append((top,bottom,allc,ranges,budget));emit('common_interval',dict(budget=budget,lower=top,upper=bottom,overlap=bottom-top))
        if top<=bottom:break
    top,bottom,candidates,ranges,budget=min(budgets,key=lambda q:(max(0.,q[0]-q[1]),q[-1]))
    target=float(np.clip(rules[0].start,top,bottom)) if top<=bottom else np.sqrt(top*bottom)
    for i,(w,q) in enumerate(zip(ws,rules)):
        wanted=np.clip(target,*ranges[i]);pick=0 if wanted<q.start else 1;d,curve,stop=candidates[i][pick]
        t=curve.root(wanted,stop);before=area.geometry(w,op,glayout);w.delta=controls[i]+t*d.reshape(w.co.shape)
        geom=area.geometry(w,op,glayout);held=old.compare.footprint(w,*opt['held_area'])
        m=dict(time=i/4,budget=budget,common_target=target,physical_target=wanted,amplitude=t,
               integrated=curve.state(t),independent_area=held,geometry=geom,observed_before=before)
        np.savez_compressed(out/f'area-equation-{i}.npz',parent=controls[i],direction=d,shape=w.co,amplitude=t,target=target,
                reachable=np.array(ranges[i]),area_weights=q.weight,h_z=q.raw[1],radius_of_curvature=q.raw[5],derivative_p=curve.dp,derivative_rho=curve.dr,
                z=q.z,u=q.u,hard=q.hard)
        emit('selected_area',m)
    work=old.compare.old.layout(*opt['material_work']);G=None;D0=None;rules=[];mappers=[]
    for i,(w,s) in enumerate(zip(ws,surfaces)):
        den=lambda x,u:np.linalg.norm(np.cross(*s.eval(x,u)['frame'].transpose(1,0,2)),axis=1)
        internal=np.unique(np.r_[np.linspace(0,1,opt['material_cells']+1)[1:-1],cfg['outer']['material_knots']])
        spline=prior.clock.Basis(internal,op['window']);D,stats=prior.clock.Density.restore(spline,den,opt['material_angles'],.07)
        if D0 is None:D0=D
        coord=coords.AreaCoordinates(D0,D);source=coords.AreaCoordinates(D0,D0)
        cut=source.radial(np.asarray([spline.cuts[0],spline.cuts[-1]]))[0]/source.total
        shear=coords.Shear(np.linspace(0,1,opt['shear_breaks'])).ready(*cut)
        reg=coords.Registration(source,coord,shear);mappers.append(reg)
        F=fields(s,reg,*work);g=F['g'];G=g if G is None else G
        orig=prior.measure(G,g);hist=phase_fit(s,reg,G,*work,opt) if i else []
        np.savez_compressed(out/f'two-area-labels-{i}.npz',coeff=D.c,knots=spline.knots,window=spline.cuts,multiplier=coord.multiplier,
                   phase=shear.c,phase_cuts=shear.cuts,phase_breaks=np.linspace(0,1,opt['shear_breaks']))
        emit('labels',dict(time=i/4,area_density_fit=stats,clamped_multiplier=coord.multiplier,unshifted=orig,history=hist))
    for l,layout in enumerate(op['held']):
        x,u=old.compare.old.layout(*layout);G=None
        for i,(w,s,reg) in enumerate(zip(ws,surfaces,mappers)):
            F=fields(s,reg,x,u,True);I=F['g'];G=I if G is None else G;y,b=F['parent_x'],F['parent_u'];J=F['material_J']
            actual=np.sqrt(np.linalg.det(I)/np.linalg.det(G));modeldet=np.linalg.det(J)*reg.target.density(y,b)/reg.source.density(x,u)
            z,phi=old.compare.angular_grid(w,*op['held_geometry'][l]);Y=old.direct.actual(w.support(z,phi),z,phi,0.)
            bend=prior.geometry_rows(w,dict(op,bend_grid=op['held_geometry'][l]),False)
            rr=dict(time=i/4,layout=l,metric=prior.measure(G,I),actual_area_ratio=[actual.min(),actual.max()],cdf_identity=max(abs(modeldet-1)),
                  cloud=old.compare.old.geometry_cloud(hard[i],Y),geometry=bend,mirror=old.compare.mirrors(w,13+4*l))
            np.savez_compressed(out/f'area-held-{l}-{i}.npz',x=x,u=u,y=y,b=b,J=J,X=F['X'],T=F['T'],I=I,acc=F['material_acc'],
                         N=F['N'],K=F['K'],z=F['Z'],normal_angle=F['phi'])
            emit('held',rr)
    emit('complete',dict(seconds=time.perf_counter()-started,files=[dict(name=q.name,bytes=q.stat().st_size,sha256=hashlib.sha256(q.read_bytes()).hexdigest()) for q in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
