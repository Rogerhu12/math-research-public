"""Select a new complete annulus on earlier actual native shoulder circles and measure it on its own rotational metric."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import ctx
import r938_transport_a_bounded_physical_wide_annulus_to_an_earlier_native_shoulder_section_and_its_original_metric as build
import r938_join_both_actual_wide_donors_by_new_nonconvex_fixed_height_meridians_and_test_the_full_material_and_world_charts as old
import r938_bound_wide_distances_to_an_entire_hard_rim_through_ordered_world_heights_and_actual_short_chord_chains as routes
import r938_differentiate_the_actual_reflected_wide_diameter_inside_the_curvature_and_both_rolling_ball_budgets as diam
from r938_choose_the_inverse_radial_lapse_and_material_radius_under_two_separate_full_bernstein_gauss_cones import form
G=build.G

def stats(site,c,hard,k0,want=False):
    f=site.field(c).reshape(6,-1,3)
    g=site.basis.reshape(len(c),6,-1,3) if want else None
    budget=diam.Budget(f,g,hard,0)
    balls,brows=budget.balls(budget.r,budget.dr,60)
    peak=abs(budget.k).max(axis=1);i=int(peak.argmax());ix,iu=divmod(i,len(site.angles))
    wrapped=site.angles[None,:]
    R=site.field(c)[0];r=R[:,:,0]*np.cos(wrapped)+R[:,:,1]*np.sin(wrapped)
    out=dict(**budget.identity(),peak=float(peak[i]),peak_at=[float(site.ts[ix]),float(site.angles[iu])],fixed_peak=k0,
             k_times_radius=float(max(peak[i],k0)*budget.r),balls=balls,world_radius=float(np.linalg.norm(R,axis=-1).max()),
             minimum_radial=float(r.min()))
    if not want:return out,None
    K,J,_=diam.fit.W.curvature_rows(f,g);rows=[]
    for a in range(2):
        for sign in (-1,1):
            vals=sign*budget.r*K[:,a];ids=np.argsort(-vals)[:92]
            rows.extend((vals[i],sign*(budget.r*J[:,a,i]+K[i,a]*budget.dr)) for i in ids)
    rows.append((k0*budget.r,k0*budget.dr))
    return out,(f,g,rows,brows,budget.r)

def metric(site,c,prof,state,deriv=False):
    a,p=prof.read(site.ts,state);scale=np.stack((np.sqrt(a),1/p))
    F=site.field(c);v=F[1:3]*scale[:,:,None,None];I=np.einsum('atui,btui->tuab',v,v);eig,V=np.linalg.eigh(I)
    where=np.unravel_index(abs(eig-1).argmax(),eig.shape);i,j,_=where
    r=dict(peak=float(abs(eig-1).max()),rms=float(np.sqrt(np.mean((eig-1)**2))),chart_min=site.jacobian(),
           location=[float(site.ts[i]),float(site.angles[j])],shear=float(abs(I[:,:,0,1]).max()))
    if not deriv:return r,None
    moving=site.basis[:,1:3]*scale[None,:,:,None,None]
    ray=np.einsum('tuak,atui->tuki',V,v)
    dv=np.einsum('tuak,jatui->jtuki',V,moving);J=2*np.einsum('tuki,jtuki->tukj',ray,dv)
    return r,(eig-1,J)

def step(c,sp,metric_rows,weights,limit,trust):
    f,g,rows,brows,r=sp;e,j=metric_rows;n=len(c);lhs=[];rhs=[]
    def add(values,grad,i):
        A=np.zeros((len(values),n+3));A[:,:n]=grad;A[:,n+i]=-1
        lhs.append(A);rhs.append(-np.asarray(values))
    v,M=zip(*rows);add(v,np.stack(M),0)
    if brows:
        v,M=zip(*brows);add(1+6*np.asarray(v),6*np.stack(M),1)
    e=e.ravel();j=j.reshape(-1,n)
    for sign in (-1,1):
        ids=np.argsort(-sign*e)[:min(len(e),800)]
        add(sign*e[ids],sign*j[ids],2)
    T=diam.trust_rows(f,g,trust,100)
    T=np.pad(T,((0,0),(0,3)));lhs.extend((T,-T));rhs.extend((np.ones(len(T)),np.ones(len(T))))
    sol=linprog(np.r_[np.zeros(n),weights],A_ub=np.vstack(lhs),b_ub=np.concatenate(rhs),
                bounds=[(-limit,limit)]*n+[(0,None),(1,None),(0,None)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    ds=sol.x[:n];jet,fraction=diam.fit.trust(f,np.tensordot(ds,g,axes=1),trust)
    return ds*fraction,dict(rows=sum(len(z) for z in rhs),epigraph=sol.x[n:].tolist(),scale=float(fraction),physical_change=jet)

def score(w,m,weights):
    if w['minimum_radial']<=0 or m['chart_min']<=0:return 1e7
    return float(np.asarray(weights)@np.array([w['k_times_radius'],1+6*max(z['penetration'] for z in w['balls'])/w['radius'],m['peak']]))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns();ctx.prec=108
    rec=dict(status='loading the native shoulder samples and past complete image',candidates=[],stages=[],independent=[],old_positions_redeveloped=0,old_shape_LPs=0,old_pose_trials=0)
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;old.geom.write_json(out/'summary.json',rec)
    def load(slot,member):
        obj=cfg[slot][member];p=a.input/slot/obj['name'];data=p.read_bytes()
        if len(data)!=obj['bytes'] or hashlib.sha256(data).hexdigest()!=obj['sha256']:raise ValueError('Wrong archived member '+str(p))
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**values):
        path=out/name;np.savez_compressed(path,**values);b=path.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        pre=load('native','samples');defn=load('native','definition');parent=load('codesigned','physical');donor=load('codesigned','controls')
        if not np.array_equal(pre['t'],defn['t']) or not np.array_equal(defn['waist_parameters'],[.31,.21,.15,.01]):
            raise ValueError('Original native sphere geometry changed')
        cap=load('shape','rim');S,H,cut=[float(cap[k]) for k in ('S','H','cut')]
        h=float(donor['h']);L=o['material_length'];lo=o['strip'];hi=1-lo
        phi=parent['phi'][::7];target=parent['six'][0,-1,::7]
        if parent['x'][-1]!=1.:raise ValueError('Parent does not reach the polar seam')
        qs=[G.Port(None,hi,(S,H,cut,h,i,L)) for i in (0,1)];errors=[]
        for q in qs:
            z,r,*_=q.read(phi);xyz=np.column_stack((r[0]*np.cos(phi),r[0]*np.sin(phi),z[0]))
            errors.append(float(abs(xyz-target).max()))
        axis=int(np.argmin(errors));Q=qs[axis]
        rec['polar_orientation']=dict(axis=axis,position_errors=errors,h=h,height=H,scale=S,cut=cut);save()
        if errors[axis]>2e-8:raise ValueError('Neither true disk orientation reproduces the saved polar seam')
        tt,uu=np.meshgrid(np.linspace(0,cut+(1-hi)*L/S,31),np.arange(96)*2*np.pi/96,indexing='ij')
        xp,npole=old.actual_disk(S,H,h,axis,tt,uu);states=[]
        def make(j,initial=True):
            s=pre['t'][j];source,err=build.trace_table(pre,L,j,lo)
            P=G.Port(source,lo);world=build.World(P,Q,o);w=world.initialize(parent) if initial else None
            jj=pre['jets'][:j+1,:,::o['hard_stride']]
            f=np.moveaxis(jj,1,0).reshape(6,-1,3);N,_,_,k,_=diam.fit.W.geometry(f)
            z=f[0,:jj.shape[2]].copy();z[:,2]=0
            hard=(np.vstack((f[0],z,xp.reshape(-1,3))),np.vstack((N,N[:len(z)],npole.reshape(-1,3))))
            fixed_peak=max(float(abs(k).max()),1/(S*h*np.cos((cut+L*lo/S)/h)))
            edges=build.Edges(defn['controls'],build.Fraction(float(s))-build.Fraction(float(L))*build.Fraction(float(lo)),L,S,cut)
            profile=build.Profiles(edges,np.r_[lo,o['metric_inside'],hi],o['metric_K'])
            return world,source,err,profile,hard,fixed_peak,w
        def sites(world,spec):
            nx,nu,nt,na,offset=spec
            physx=np.unique(np.r_[np.linspace(0,1,nx),o['shape_breaks'],o['end_tail_width'],1-o['end_tail_width'],
                                  .015,.026,.039,.053,.073,.94,.967,.983])
            a=2*np.pi*(np.arange(nu)+offset)/nu
            geom=build.Read(world,physx,a,world.coef)
            t=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nt)))/2
            u=2*np.pi*(np.arange(na)+offset)/na
            mark=build.Read(world,t,u,world.coef,True)
            return geom,mark
        for j in o['cuts']:
            row=dict(ring=j,native_time=float(pre['t'][j]));rec['candidates'].append(row);save()
            try:
                world,left,err,profile,hard,k0,fit=make(j);c=world.coef
                w,m=sites(world,o['work']);raw=form(m.rows)
                state=profile.starting_field(m.ts,raw)
                proof=profile.certify(state)
                row.update(terminal=profile.terminal.tolist(),reference=proof,metric_LPs=profile.initial_lp,fit=fit,
                           original_six_at_native_labels=err.tolist(),fixed_curvature_sample=k0)
                if not proof['passed']:
                    state=profile.initial();proof=profile.certify(state);row['fallback_reference']=proof
                wc,_=stats(w,c,hard,k0);mm,_=metric(m,c,profile,state)
                quality=score(wc,mm,o['weights'])
                row.update(physical=wc,material=mm,merit=quality,controls=file('new-earlier-wide-rim-%d.npz'%j,
                           coefficients=c,metric=state,metric_knots=profile.x,cut=j,h=h,L=L,prescribed_t=pre['t'][j]),status='measured')
                if proof['passed'] and mm['chart_min']>0 and wc['minimum_radial']>0:states.append((quality,j,c.copy(),state.copy()))
                world.clear();del world,w,m
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as problem:
                row.update(status='unavailable',issue=repr(problem),trace=traceback.format_exc())
            save()
        if not states:
            rec.update(status='no full new chart qualified',scope='Each listed physical cut is distinct. This finite search does not exclude these native shoulders.');save();return
        _,j,c,state=min(states,key=lambda z:z[0]);rec['selected']=j
        world,left,err,profile,hard,k0,_=make(j,False);world.coef=c
        w,m=sites(world,o['exchange']);h1,h2=sites(world,o['check'])
        for i,stage in enumerate(o['steps']):
            w0,sp=stats(w,c,hard,k0,True);m0,mr=metric(m,c,profile,state,True);w1,_=stats(h1,c,hard,k0);m1,_=metric(h2,c,profile,state)
            ds,detail=step(c,sp,mr,stage[:3],stage[3],o['trust'])
            record=dict(index=i,direction=detail,trials=[],accepted=False);rec['stages'].append(record)
            record['raw']=file('earlier-cut-physical-direction-%d.npz'%i,c=c,ds=ds,state=state);save();winner=None
            for amp in o['amplitudes']:
                p=c+amp*ds;wa,_=stats(w,p,hard,k0);ma,_=metric(m,p,profile,state);wb,_=stats(h1,p,hard,k0);mb,_=metric(h2,p,profile,state)
                gains=[score(w0,m0,stage[:3])-score(wa,ma,stage[:3]),score(w1,m1,stage[:3])-score(wb,mb,stage[:3])]
                record['trials'].append(dict(amplitude=amp,gains=gains,work=wa,check=wb,material=ma,held_material=mb))
                if min(gains)>1e-7 and (winner is None or sum(gains)>winner[0]):winner=(sum(gains),amp,p)
            if winner:
                _,amp,c=winner;record.update(accepted=True,amplitude=amp)
            record['file']=file('earlier-cut-actual-step-%d.npz'%i,c=c,state=state,ring=j);save()
        del w,m,h1,h2
        world.clear()
        for i,layout in enumerate(o['held']):
            w,m=sites(world,layout);F=w.field(c);M=m.field(c);wp,_=stats(w,c,hard,k0);mp,_=metric(m,c,profile,state)
            us=m.angles;T=G.const(np.full_like(us,hi));T[1,0]=1;U=G.const(us);U[0,1]=1
            Y=world.Q.raw(T,U);Y=np.stack((Y[0,0],Y[1,0],Y[0,1],2*Y[2,0],Y[1,1],2*Y[0,2]))
            a=left(np.full_like(us,lo),us)
            data=dict(physical=wp,material=mp,first_six=np.max(abs(M[:,0]-a),axis=(1,2)).tolist(),
                      last_six=np.max(abs(M[:,-1]-Y),axis=(1,2)).tolist(),field=file('complete-new-wide-cut-%d.npz'%i,
                      x=w.ts,phi=w.angles,t=m.ts,u=us,physical=F,material=M,c=c,state=state,cut=j))
            rec['independent'].append(data);world.clear();del w,m;save()
        u=2*np.pi*(np.arange(o['path_angles'])+.195)/o['path_angles'];along=np.linspace(0,1,o['path_rows'])
        ll=world.P.material(u)[0][0,0];rr=world.Q.material(u)[0][0,0]
        X=np.stack([world.evaluated(np.full_like(u,x),ll+x*np.angle(np.exp(1j*(rr-ll))),c)[0] for x in along])
        pends=profile.read(np.array([lo,hi]),state)[1];rad=max(z['physical']['radius'] for z in rec['independent'])
        rec['distance']=routes.screen(X,rad,*pends,H,o['path_levels'],1.e-6)
        rec['distance']['field']=file('new-earlier-shoulder-distance-vertices.npz',x=along,u=u,X=X);save()
        rec.update(status='complete',scope='The former ring 68 and its intervening old geometry are released. The new one-position Fourier and quintic lower collar exactly interpolates the six stored native nodal fields. Between sampled stations or angular labels it is an explicit reconstruction. The original true shoulder metric law, lower six-trace reconstruction, nonround analytic upper disk and positive Bernstein reference are distinct claims. Complete continuous agreement at the join to the original nonpolynomial body and a whole closed rolling tube still require proof.');save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
