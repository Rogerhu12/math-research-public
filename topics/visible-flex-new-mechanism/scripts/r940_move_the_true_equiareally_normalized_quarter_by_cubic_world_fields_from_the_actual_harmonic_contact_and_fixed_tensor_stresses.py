"""Release nine-cubed world controls on the actual exactly equiareal quarter torus."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
import recenter_and_normalize_the_complete_actual_bounded_quarter_world as model
import projected_harmonic_and_spectral_cubic_quarter_rows as rows
import directed_two_endpoints_of_the_spatial_cubic_before_area_normalization as bounds
import cardinal_cubic_quarter_traces as volume
from bound_equiareally_normalized_quarter_state import ID,ZIP,ANCESTOR,ANCESTOR_ZIP

OUT='true_equiareally_normalized_spatial_cubic_quarter_from_all_harmonic_spectral_and_contact_stresses.json'
PAR='actual_spatial_cubic_quarter_fields_and_the_preceding_recentered_physical_world.npz'
DEN=volume.DEN
grid=rows.WorldGrid((-2.,-2.,-2.),(.5,.5,.5))

class Movie:
    def __init__(self,p):
        bind=json.loads((p/'bound_complete_physical_parent.json').read_text())
        if (bind['run'],bind['sha256'])!=(ID,ZIP):raise ValueError('wrong equiareal source')
        old=model.ID,model.ZIP
        try:
            model.ID,model.ZIP=ID,ZIP
            self.d=model.Body(p)
        finally:model.ID,model.ZIP=old
        self.W=self.d.W
        rec=json.loads((p/model.OUT).read_text())
        if not rec['finished'] or rec['parent']!=ANCESTOR or rec['old_world']!=self.W.hash:raise ValueError('different unnormalized physical base')
        self.index=rec['selected'];self.reason='periods, affinity and full tensor'
        if self.index is None:
            self.index=rec.get('best_complete_metric')
            self.reason='full tensor and geometry' if self.index is not None else 'original normalized world'
        self.material_bases={}
        self.bank=model.local.Fields(rec['axes'],rec['offsets_eighths'])
        self.C=np.zeros_like(self.d.coeff)
        if rec['selected'] is not None:
            with np.load(p/model.PAR,allow_pickle=False) as z:
                if int(z['parent'])!=ANCESTOR or not np.array_equal(z['old_fields'],self.d.coeff) or not np.array_equal(self.W.nodes,z['knots']):raise ValueError('unmatched selected normalized field')
                self.C=z['fields'].copy()
        elif self.index is not None:
            trial=rec['trials'][self.index]
            if not (trial.get('all_metric') and trial.get('all_geometry') and trial['marks']['valid']):
                raise ValueError('the recorded best complete metric did not pass its actual physical gates')
            with np.load(p/'actual_unnormalized_increment_bank_before_exact_equiareal_rescaling.npz',allow_pickle=False) as z:
                hit=np.flatnonzero(z['number']==trial['program'])
                if len(hit)!=1 or int(z['denominator'])!=model.DEN or not np.array_equal(z['knots'],self.W.nodes) or not np.array_equal(z['axes'],self.bank.axes) or not np.array_equal(z['offsets_eighths'],self.bank.centers):
                    raise ValueError('wrong attained spatial coefficients')
                self.C=np.rint(z['fields'][hit[0]]/trial['divisor']).astype(np.int64)
        self.parent_witness=self.d.witness(self.bank,self.C)
        if not self.parent_witness['valid']:raise ValueError('returned physical endpoints failed their own enclosure')

    def state(self,t):
        return self.d.frame(t),model.op.interpolate(t,self.W.nodes,self.C)/model.DEN

    def deform(self,F,c):return F+self.bank.features(F)@c
    def base(self,state,shape,order=1):
        st,c=state
        if order==1:
            physical=self.d.standard(st,shape)
        else:
            if shape not in self.material_bases:
                self.material_bases[shape]=model.reg.Basis(model.fit.points(shape),*model.reg.SH,2)
            physical=self.d.raw(st,self.material_bases[shape])
        if order==1:physical=physical[:,:3]
        if physical.shape[1]!=(3 if order==1 else 6):
            raise ArithmeticError(('wrong number of original material jets',order,physical.shape))
        return self.deform(physical,c)
    def registered(self,t,state,ids):
        st,c=state;F,J=self.d.registered(t,st,self.W.q[ids],self.W.W[ids]);return self.deform(F,c),J

def raw_columns(grid,domain,x,T,fg,Jg,scale):
    val,st=domain.rows((1.,0.))
    harmonics=[grid.transpose(x,T,s) for s in st[1:]]
    sa=grid.transpose(x,T,st[0])/domain.area
    Z=scale*(Jg@fg[:,1:3]);G=Z@Z.swapaxes(1,2);lam,u=np.linalg.eigh(G)
    spectral=[]
    for side,col in ((-1,0),(1,1)):
        v=u[:,:,col];score=side*(lam[:,col]-1)
        for tau in (.006,.035):
            w=np.exp((score-score.max())/tau);w/=w.mean()
            S=side*w[:,None,None]*v[:,:,None]*v[:,None,:]
            grad=grid.transpose(fg[:,0],Z,S)-np.einsum('pij,pij->p',S,G).mean()*sa
            spectral.append(grad)
    return np.asarray([*harmonics,*spectral]),val,sa

def extreme_foot(X,T,side,r):
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=-1)[:,None]
    d=X[None,:,:]-X[:,None,:];dist=np.einsum('pqi,pqi->pq',d,d)
    np.fill_diagonal(dist,np.inf)
    s=side*2*r*np.einsum('pi,pqi->pq',n,d)/dist
    return np.unravel_index(s.argmax(),s.shape)

def contact_sources(six,scale,r,sa):
    P=six.reshape(-1,6,3);X=P[:,0];T=P[:,1:3]
    H=np.stack((P[:,[3,4]],P[:,[4,5]]),axis=1)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=-1)[:,None]
    li=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    eig=np.linalg.eigvalsh(li@(H@n[:,None,:,None])[...,0]@li.swapaxes(1,2))
    output=[]
    for side,k in ((-1,0),(1,1)):
        i=int(np.argmax(side*eig[:,k]));rr=r/scale
        u,v,_=rows.contact_coefficients(X[i],T[i],H[i],rr,side)
        z=side*rr*eig[i,k]
        cf=rows.local_transpose(grid,X[i],T[i],H[i],np.zeros(3),u,v)+.5*z*sa
        i,j=extreme_foot(X,T,side,rr)
        y,dp,dq,dt=rows.ordered_foot_coefficients(X[i],X[j],T[i],rr,side)
        cc=rows.local_transpose(grid,X[i],T[i],H[i],dp,dt,np.zeros_like(H[i]))
        cc+=rows.local_transpose(grid,X[j],T[j],H[j],dq,np.zeros_like(T[j]),np.zeros_like(H[j]))
        output.extend(((float(z),cf),(float(y),cc+.5*y*sa)))
    return output

def make_modes(movie,t,r,goal,sh,ids):
    state=movie.state(t);P=movie.base(state,sh,2).reshape(*sh,6,3)
    X=P[...,0,:];T=P[...,1:3,:];field=rows.PeriodicForms(T)
    scale=movie.d.scale(P.reshape(-1,6,3)[:,1:3])
    F,J=movie.registered(t,state,ids)
    a,v,sa=raw_columns(grid,field,X,T,F,J,scale)
    contact=contact_sources(P,scale,r,sa)
    D=rows.linearly_independent_directions([*a,*[z for _,z in contact]],max_count=12)
    rd=np.array([[(c*e).sum() for e in D] for c in a])
    rc=np.array([[(c*e).sum() for e in D] for _,c in contact])
    Z=scale*(J@F[:,1:3]);G=Z@Z.swapaxes(1,2);lam,u=np.linalg.eigh(G)
    # Pick individual extreme sites in addition to the soft loads.
    rt=[];ct=[];zz=volume.Trace(F);AZ=np.array([np.einsum('ka,ka->',sa,h) for h in D])
    B=[];uw=[];du=[];base_raw=P.reshape(-1,6,3)[:,:3];bb=volume.Trace(base_raw)
    for k,h in enumerate(D):
        dF=zz.add(F,h)-F;dt=scale*(J@dF[:,1:3]);delta=Z@dt.swapaxes(1,2)
        B.append(delta+delta.swapaxes(1,2)-G*AZ[k])
        uw.append(dt/scale)
        du.append((bb.add(base_raw,h)-base_raw)[:,1:3])
    area=rows.area_moments(np.moveaxis(base_raw,1,0),du)
    if abs(area[0]-field.area)>3e-11*field.area:raise ArithmeticError('physical area grid mismatch')
    B=np.asarray(B)
    for side,k in ((-1,0),(1,1)):
        e=side*(lam[:,k]-1);sites=e.argsort()[-35:];vv=u[sites,:,k]
        rt.extend(side*np.einsum('si,ksij,sj->sk',vv,B[:,sites],vv));ct.extend(e[sites])
    rt=np.asarray(rt);ct=np.asarray(ct)
    intrinsic=v[1:]-goal
    meta=dict(time=float(t),intrinsic=intrinsic.tolist(),contact=[x for x,_ in contact],
              max_site=float(ct.max()),strength=np.linalg.norm(rd,axis=1).tolist())
    sites=np.unique(np.r_[np.argsort(lam[:,1])[-12:],np.argsort(lam[:,0])[:12]])
    moment_data=(area,movie.d.A,(J@F[:,1:3])[sites],np.asarray(uw)[:,sites])
    return D,rt,ct,rd[:4],intrinsic,rc,np.array([x for x,_ in contact]),meta,moment_data

def local_program(info,trust,weight,conic):
    D,rt,ct,rd,intr,rc,geom,meta,moment_data=info;k=len(D)
    # Variables are k world coefficients and two epigraphs. A tube or metric
    # violation in a sampled parent receives its measured initial allowance.
    ar=[];br=[]
    def add(A,b,ec=0,eh=0):
        for p,v in zip(np.atleast_2d(A),np.atleast_1d(b)):
            ar.append(np.r_[p,ec,eh]);br.append(v)
    add(rt,-ct,-1.,0.)
    add(rc,np.maximum(.9995,geom)-geom)
    for s in (-1,1):add(s*rd,-s*intr,0.,-1.)
    windows=[]
    if conic:
        full=rows.direction_bound_from_controls(grid,D,np.ones(k))
        trust=min(trust,.35/max(1e-12,full))
        q=trust*full;area,Astar,T,U=moment_data
        target=max(1e-4,min(.98,float(ct.max())-.00015))
        for j in range(len(T)):
            windows.extend(rows.normalized_matrix_windows(target,Astar,np.eye(2),T[j],U[:,j],area,q))
    for iteration in range(22):
        res=linprog(np.r_[np.zeros(k),1.,weight],A_ub=np.asarray(ar),b_ub=np.asarray(br),
                    bounds=[(-trust,trust)]*k+[(0,None),(0,None)],method='highs')
        if not res.success:break
        c=res.x[:k];bad=0
        for win in windows:
            M=rows.price_matrix_window(win,c);ev,V=np.linalg.eigh(M)
            if ev[0]>=-2e-9:continue
            base,grad,R=win;v=V[:,0];K=R@v
            slope=np.einsum('i,kij,j->k',v,grad,v)-2*(K@c)@K
            add(-slope,float(ev[0]-slope@c));bad+=1
        if not bad:break
    okay=bool(res.success)
    margin=None
    if okay and windows:
        margin=float(min(np.linalg.eigvalsh(rows.price_matrix_window(w,res.x[:k]))[0] for w in windows))
        okay=margin>=-2e-9
    meta.setdefault('proposal_checks',[]).append(dict(conic=conic,complete_spectral_directions=len(windows),
        effective_trust=float(trust),linear_iterations=iteration+1,minimum_inner_margin=margin,usable=okay))
    return (np.tensordot(res.x[:k],D,axes=1) if okay else np.zeros_like(D[0])),okay

def run():
    ctx.prec=150;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    m=Movie(p);W=m.W;ts=W.M.ts
    probe=np.zeros((2,9,9,9,3),dtype=np.int64)
    probe[1,4,4,4,0]=1
    if not bounds.enclose(m.d,m.bank,m.C,probe).get('valid'):
        raise ArithmeticError('one-unit endpoint probe on the authentic signed landmark enclosure')
    nodes=np.unique(np.r_[np.linspace(0.,1.,23),ts[315],ts[[1,-2]]])
    sh=(25,29);ids=np.arange(len(W.q))[::3];r=float((arb(m.parent_witness['D'])/10).upper())
    P=m.base(m.state(0.),sh,2).reshape(*sh,6,3);goal=rows.PeriodicForms(P[...,1:3,:]).rows((1.,0.))[0][1:]
    settings=[(.0025,.15,False,True),(.006,.45,False,False),(.012,.08,False,False),(.008,.22,True,True),(.008,.22,True,False)]
    fields=[[] for _ in settings];metadata=[];FD=[]
    for j,t in enumerate(nodes):
        info=make_modes(m,t,r,goal,sh,ids);metadata.append(info[7])
        proposals={}
        for k,(tr,w,conic,freeze_initial) in enumerate(settings):
            key=(tr,w,conic)
            if key not in proposals:proposals[key]=local_program(info,tr,w,conic)
            c,ok=proposals[key];fields[k].append(np.zeros_like(c,dtype=np.int64) if t==0 and freeze_initial else np.rint(c*DEN).astype(np.int64))
        if j in (0,len(nodes)//2,len(nodes)-1):
            st=m.state(t);Y=m.base(st,sh,2).reshape(*sh,6,3);F=Y[...,1:3,:];X=Y[...,0,:]
            V=info[0][0].reshape(-1,3);delta=volume.Trace(Y.reshape(-1,6,3)).add(Y.reshape(-1,6,3),V)-Y.reshape(-1,6,3)
            dT=delta.reshape(*sh,6,3)[...,1:3,:];test=rows.check_true_direction(F,dT,(1.,0.))
            pr=info[3][:,0];er=float(np.max(abs(pr-np.array(test['derivative'])[1:])))
            if er>2e-8 or test['fd'][-1]['max_error']>2e-4:raise ArithmeticError(('cubic physical adjoint',float(t),er,test))
            FD.append(dict(time=float(t),transpose_error=er,derivatives=test))
    fields=np.asarray(fields).reshape(len(fields),len(nodes),9,9,9,3)
    trials=[(None,0,np.zeros_like(fields[0]))]
    for j,f in enumerate(fields):
        for num in (16,8,4,2,1):
            c=np.rint(num*f/16).astype(np.int64)
            if not any(np.array_equal(c,z[2]) for z in trials):trials.append((j,num,c))
    np.savez_compressed(o/PAR,controls=fields,knots=nodes,denominator=DEN,prior=m.C,source=ID,settings=settings,
                        trial_keys=np.array([[-1 if j is None else j,v] for j,v,c in trials],int))
    tests=[bounds.enclose(m.d,m.bank,m.C,c) for j,a,c in trials]
    if not tests[0].get('valid'):raise ArithmeticError(('unproved original signed endpoints',tests[0]))
    good=[i for i,d in enumerate(tests) if d.get('valid')]
    S=dict(finished=False,source=ID,source_zip=ZIP,inherited_selection=m.index,inherited_criterion=m.reason,settings=settings,
           marks=tests,valid=good,gradient_audit=FD,selection=None,fields=metadata,keys=[(i,j) for i,j,c in trials])
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    fine=np.unique(np.r_[nodes,ts,(ts[:-1]+ts[1:])/2,W.view['price_times'],(np.arange(145)+.397)/145])
    ash=(53,59);allids=np.arange(len(W.q))
    peaks=np.zeros((len(trials),2));geo=np.zeros((len(trials),3));limits=[float((arb(d['D'])/10).upper()) if d.get('valid') else 0. for d in tests]
    def interpolate(i,t):
        return model.op.interpolate(t,nodes,trials[i][2])/DEN
    # Obtain the incoming full peak, then use necessary subsets before the
    # independent full nonlinear price. Identical accepted arrays are saved above.
    for t in fine:
        st=m.state(t);A=m.base(st,ash);F,J=m.registered(t,st,allids);sc=m.d.scale(A[:,1:3])
        peaks[0]=np.maximum(peaks[0],model.core.spectrum(sc*(J@F[:,1:3])))
    cut=max(peaks[0]);pool=set(good)-{0};S.update(base=peaks[0].tolist(),grids=[len(fine),len(allids),*ash]);save()
    for sched,ids in [(fine[::7],allids[::5]),(fine,allids)]:
        for j,t in enumerate(sched):
            if not pool:break
            st=m.state(t);A=m.base(st,ash)[:,:3];F,J=m.registered(t,st,ids)
            X=F[:,:3];ta=volume.Trace(A);tx=volume.Trace(X)
            for i in list(pool):
                c=interpolate(i,t);sc=m.d.scale(ta.add(A,c)[:,1:3])
                v=model.core.spectrum(sc*(J@tx.add(X,c)[:,1:3]))
                peaks[i]=np.maximum(peaks[i],v)
                if max(peaks[i])>=cut-1e-10:pool.discard(i)
        S['full_or_running']=sorted(pool);S['peaks']=peaks.tolist();save()
    full=set(pool);pool.add(0)
    gts=np.unique(np.r_[ts,nodes,W.view['geometry_times'],(np.arange(157)+.591)/157])
    for t in gts:
        st=m.state(t);A=m.base(st,ash)[:,:3];G=m.deform(m.d.raw(st[0],W.gf),st[1]);ga=volume.Trace(A);gg=volume.Trace(G)
        for i in list(pool):
            c=interpolate(i,t);sc=m.d.scale(ga.add(A,c)[:,1:3])
            geo[i]=np.maximum(geo[i],model.prev.aff.contact_price(sc*gg.add(G,c),limits[i]))
            if i and geo[i].max()>=1:pool.remove(i)
    law={i:[] for i in pool};lsh=(41,47)
    lt=np.unique(np.r_[nodes,ts[::4],ts[-1],ts[315],(np.arange(47)+.581)/47])
    for t in lt:
        st=m.state(t);A=m.base(st,ash)[:,:3];G=m.base(st,lsh);ta=volume.Trace(A);tg=volume.Trace(G)
        for i in pool:
            c=interpolate(i,t);sc=m.d.scale(ta.add(A,c)[:,1:3]);y=model.core.laws(tg.add(G,c),sc,lsh)
            law[i].append(y[:3])
    def summary(z):
        z=np.array(z);return dict(ranges=np.ptp(z,axis=0).tolist(),end=(z[-1]-z[0]).tolist(),section315=(z[np.searchsorted(lt,ts[315])]-z[0]).tolist())
    law={i:summary(z) for i,z in law.items()}
    valid=sorted(pool-{0},key=lambda i:max(peaks[i]))
    choice=next((i for i in valid if abs(law[i]['end'][2])<abs(law[0]['end'][2]) and
                 np.linalg.norm(law[i]['section315'][:2],np.inf)<np.linalg.norm(law[0]['section315'][:2],np.inf)),None)
    joint=choice
    if choice is None and valid:choice=valid[0]
    S.update(finished=True,selection=choice,metric_periods_and_affinity=joint,best_full_metric=valid[0] if valid else None,all_tensor=sorted(full),
             physical_full=sorted(pool),geometry=geo.tolist(),intrinsic=law,geometry_times=len(gts),intrinsic_times=len(lt));save()
    print('nonlinear normalized cubic world and harmonic loads',S['grids'],peaks[0].tolist(),geo[0].tolist(),
          law[0],choice,None if choice is None else (peaks[choice],geo[choice],tests[choice],law[choice]),'all physical',valid,flush=True)

if __name__=='__main__':run()
