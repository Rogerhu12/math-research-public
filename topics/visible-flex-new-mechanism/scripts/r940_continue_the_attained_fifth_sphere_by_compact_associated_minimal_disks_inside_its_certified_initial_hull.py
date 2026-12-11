"""Real two-jet cap corrections with the same quadratic first form at every time."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog


def orthogonal_frame(a):
    a=a/np.linalg.norm(a)
    ref=np.eye(3)[np.argmin(abs(a))]
    b=ref-(a@ref)*a
    b/=np.linalg.norm(b)
    return np.column_stack((a,b,np.cross(a,b)))


def disk_jets(F,center,axes,frame,radius,sig):
    """The complex analytic primitive and both actual material derivatives."""
    V=F.copy();V[:,0]-=center
    w=V[:,0]/radius
    h=(w*w).sum(1);active=h<1
    data=np.zeros((len(F),6,3,3),complex)
    if not np.any(active):return data
    V=V[active]/radius;w=V[:,0];p=1-h[active]
    chi=p**4
    h1=2*np.einsum('ni,nai->na',w,V[:,1:3])
    zeta=V@(axes[:,0]+1j*axes[:,1])
    z=np.empty((len(V),6),complex)
    z[:,0]=chi*(1+sig*zeta[:,0])
    dc=-4*p[:,None]**3*h1
    z[:,1:3]=dc*(1+sig*zeta[:,:1])+chi[:,None]*sig*zeta[:,1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        h2=2*((V[:,i]*V[:,j]).sum(1)+(w*V[:,k]).sum(1))
        cc=12*p**2*h1[:,i-1]*h1[:,j-1]-4*p**3*h2
        z[:,k]=cc*(1+sig*zeta[:,0])+sig*(dc[:,i-1]*zeta[:,j]+dc[:,j-1]*zeta[:,i]+chi*zeta[:,k])
    data[active]=primitive(z,frame,sig)
    return data


def primitive(z,frame,sig):
    x=z[:,0];g=sig*x
    data=np.empty((len(z),6,3,3),complex)
    null=np.stack((1-g*g,1j*(1+g*g),2*g),axis=1)
    null1=sig*np.stack((-2*g,2j*g,2*np.ones_like(g)),axis=1)
    for k,eta in enumerate((0.,sig,1j*sig)):
        a=1+eta*x
        prim=np.stack((x-sig**2*x**3/3+eta*(x*x/2-sig**2*x**4/4),
                      1j*(x+sig**2*x**3/3+eta*(x*x/2+sig**2*x**4/4)),
                      sig*x*x+2*sig*eta*x**3/3),axis=1)
        D=a[:,None]*null;D2=eta*null+a[:,None]*null1
        if np.max(abs((D*D).sum(1)))>2e-12:raise ArithmeticError('lost the complex null identity')
        row=np.empty((len(x),6,3),complex)
        row[:,0]=prim;row[:,1:3]=z[:,1:3,None]*D[:,None,:]
        for m,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            row[:,m]=D*z[:,m,None]+D2*(z[:,i]*z[:,j])[:,None]
        data[:,:,:,k]=row@frame.T
    return data


def product(a,b):
    z=np.empty_like(a*b);z[:,0]=a[:,0]*b[:,0]
    z[:,1:3]=a[:,:1]*b[:,1:3]+b[:,:1]*a[:,1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        z[:,k]=a[:,0]*b[:,k]+b[:,0]*a[:,k]+a[:,i]*b[:,j]+a[:,j]*b[:,i]
    return z


def step(a):
    t=np.clip(a[:,0],0,1);first=30*t**2*(1-t)**2;second=60*t*(1-t)*(1-2*t)
    z=a*first[:,None];z[:,0]=t**3*(10-15*t+6*t*t)
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        z[:,k]+=second*a[:,i]*a[:,j]
    return z


def broad_strip(F,angle,rho,height):
    # The full initial protected cylinder contains disk(rho) times [-height,height].
    uv=np.array([np.cos(angle),np.sin(angle),0.]);vertical=np.array([0.,0.,1.]);perp=np.cross(vertical,uv)
    frame=np.column_stack((vertical,uv,perp));S=2.065
    lateral=F@perp;ts=-product(lateral,lateral)/(.55*rho*rho)
    ts[:,0]+=.81/.55
    high=(F@vertical).copy();high[:,0]-=height+.001;high/=max(.05,2*height)
    ch=product(step(ts),step(high))
    z=product(ch,(-F@vertical+1j*(F@uv))/S)
    if np.any(np.abs(z[:,0])>1+1e-10):raise ArithmeticError('the protected old diameter bound was exceeded')
    sig=min(1/32,height/(12*S),rho/(120*S))
    return primitive(z,S*frame,sig)


def run(world,grid,cylinder,contact,r,out,score,times,O,C,win,cyl_report,wide=None,mirror=None,ruled=None,conical=False):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);rad=np.linalg.eigvalsh(C)[0]
    if not rad>0:raise ArithmeticError('the initial certified ellipsoid must have positive axes')
    basetimes=np.asarray(win['times']);peaks=np.asarray(win['rows']);food=np.asarray(win['feet'])
    hot=[];priority=[]
    for row in np.argsort(-np.max(peaks[:,1:3]-1.,axis=1)):
        hot.extend(food[row]);priority.extend(food[row,:4])
    for row in np.argsort(-peaks[:,0]):priority.append(food[row,0])
    for row in cyl_report['rows']:
        hot.extend([row['fine']['upper']['foot'],row['local4096']['witness']['foot']])
    priority=np.unique(np.round(priority,13),axis=0,return_index=True)
    candidates=priority[0][np.argsort(priority[1])]
    fc=world(0.,candidates);hh=float(world(0.,np.array([[0.,0.]]))[0,0,2])
    R=.47*rad;centers=[];frames=[];axes=[];sigs=[];marked=[]
    for i,z in enumerate(fc):
        c=z[0];d=np.linalg.norm(O-c)
        if c[2]<hh+1.05*R or d<1e-8 or any(np.linalg.norm(c-u)<2.01*R for u in centers):continue
        b=z[1]/np.linalg.norm(z[1]);e=z[2]-(z[2]@b)*b
        if np.linalg.norm(e)<1e-8:continue
        e/=np.linalg.norm(e)
        centers.append(c.copy());frames.append(d*orthogonal_frame(O-c));axes.append(np.column_stack((b,e)))
        sigs.append(min(1/32,(rad-R)/(24*d)));marked.append(candidates[i])
        if len(centers)>=12:break
    centers=np.asarray(centers);axes=np.asarray(axes);frames=np.asarray(frames);sigs=np.asarray(sigs)
    if wide is not None or ruled is not None:
        rim=world(0.,np.c_[np.zeros(128),np.arange(128)/128])[:,0]
        pp=rim[:,:2];edge=np.roll(pp,-1,axis=0)-pp
        sides=(pp[:,0]*edge[:,1]-pp[:,1]*edge[:,0])/np.linalg.norm(edge,axis=1)
        if not (min(sides)>0 and np.max(abs(rim[:,2]-hh))<1e-9 and hh>.001):
            raise ArithmeticError('the signed protected waist polygon or its true slab thickness was lost')
        rho=float(np.min(sides))*.96
        if np.min(edge[:,0]*np.roll(edge[:,1],-1)-edge[:,1]*np.roll(edge[:,0],-1))<=0:
            raise ArithmeticError('strict convexity of the inscribed waist polygon')
        centers=np.zeros((1,3));axes=np.zeros((1,3,2));frames=np.zeros((1,3,3));sigs=np.array([min(1/32,hh/(12*2.065),rho/(120*2.065))])
    if mirror is not None:
        if wide is not None:raise ValueError('select a single field family')
        import r940_move_the_entire_fifth_cap_along_shared_material_height_bands_using_its_actual_initial_mirror_chords as mirror_fields
        mirror,fiber_report=mirror_fields.fiber_windows(world,grid,times,hot,hh,mirror)
        edges=mirror_fields.choose_edges(world,hh,mirror,grid(24,53,.419,hot))
        count=len(edges)-1
        centers=np.zeros((count,3));axes=np.zeros((count,3,2));frames=np.zeros((count,3,3));sigs=np.zeros(count)
    if ruled is not None:
        if wide is not None or mirror is not None:raise ValueError('choose one auxiliary surface')
        from r940_bend_two_complete_material_coordinates_of_the_actual_cap_in_a_protected_cylindrical_strip import PhysicalStrip
        from weakref import ref
        if conical:
            from r940_turn_nonparallel_material_rulings_of_the_actual_fifth_cap_through_a_regular_developed_cone import ConicalStrip
            ruled_field=ConicalStrip(world,grid,times,hot,ruled,rho,hh)
        else:ruled_field=PhysicalStrip(world,grid,times,hot,ruled,rho,hh)
        ruled_cache={}
    n=len(centers);nv=3*n
    if n==0:raise ArithmeticError('no exposed foot lies inside the protected part of the soft cap')
    def complex_basis(z):
        if ruled is not None:return ruled_field.reference(z)
        if mirror is not None:return mirror_fields.reference_basis(z,hh,mirror,edges)
        if wide is not None:return broad_strip(z,wide,rho,hh)
        return np.concatenate([disk_jets(z,c,a,b,R,s) for c,a,b,s in zip(centers,axes,frames,sigs)],axis=-1)
    def training_angles():
        ntheta=17;ph=np.linspace(-np.pi,np.pi,ntheta,endpoint=False);ph=np.r_[0.,ph]
        dd=np.angle(np.exp(1j*(ph[:,None]-ph[None,:])))**2
        around=[]
        for m in marked:
            around.extend([tuple(m),(min(.997,m[0]+.00065),m[1]),(m[0],(m[1]+.00045)%1)])
        q=grid(14,29,.716,list(hot)+around)
        z0=world(0.,q);j=complex_basis(z0);P=np.zeros((len(times),n,len(ph)))
        for i,t in enumerate(times):
            z=world(t,q);g=z[:,1:3]@z[:,1:3].swapaxes(1,2)
            g0=z0[:,1:3]@z0[:,1:3].swapaxes(1,2);b=np.linalg.inv(np.linalg.cholesky(g0))
            aa=b@z[:,1:3];a0=b@z0[:,1:3]
            diff=b@(g-g0)@b.swapaxes(1,2)
            for k in range(n):
                v=np.einsum('nij,njv->niv',b,j[:,1:3,:,3*k])
                hit=np.linalg.norm(v.real,axis=(1,2))+np.linalg.norm(v.imag,axis=(1,2))>1e-10
                if not np.any(hit):continue
                cross=np.einsum('nij,nkj->nik',aa[hit],v[hit]);base=np.einsum('nij,nkj->nik',a0[hit],v[hit].real)
                for ip,theta in enumerate(ph):
                    lin=(np.exp(1j*theta)*cross).real-base
                    # Give each real material support the same scale in the knot-to-knot angle fit.
                    delta=.00075*(lin+lin.swapaxes(1,2))
                    P[i,k,ip]=np.mean(np.sum((diff[hit]+delta)**2-diff[hit]**2,axis=(1,2)))
        target=np.zeros((len(times),n))
        for k in range(n):
            scale=max(np.max(np.ptp(P[:,k],axis=1)),1e-9);prior=np.full(len(ph),np.inf);prior[0]=0;routes=[]
            for i in range(1,len(times)):
                cost=prior[:,None]+.018*scale*dd;inds=np.argmin(cost,axis=0);routes.append(inds);prior=cost[inds,np.arange(len(ph))]+P[i,k]
            ip=int(np.argmin(prior))
            for i in range(len(times)-1,0,-1):
                target[i,k]=ph[ip];ip=routes[i-1][ip]
        return np.unwrap(target,axis=0)
    if ruled is not None:angles=ruled_field.knots
    elif mirror is not None:angles=mirror_fields.train(world,grid,times,hot,hh,mirror,edges)
    else:angles=training_angles()
    def fields(z0,t,base):
        if ruled is not None:
            key=id(base)
            if key not in ruled_cache or ruled_cache[key][0]() is not base:
                for stale in [i for i,(w,_) in ruled_cache.items() if w() is None]:del ruled_cache[stale]
                ruled_cache[key]=(ref(base),{})
            cache=ruled_cache[key][1]
            if t not in cache:cache[t]=base if t==0. else ruled_field.field(z0,t)
            return cache[t]
        if mirror is not None:return mirror_fields.fields(t,base,times,angles)
        tt=np.array([np.interp(t,times,v) for v in angles.T])
        return (base*np.exp(1j*np.repeat(tt,3))).real
    def evaluation(q,tt):
        z0=world(0.,q);B=complex_basis(z0)
        return q,tt,z0,B,[world(t,q) if t else z0 for t in tt],[cylinder(float(t),q) for t in tt]
    def test(bank,c):
        q,tt,z0,B,Z,CY=bank;d0=B.real@c;F0=z0+d0;records=[];feet=[]
        for i,(t,z,cy) in enumerate(zip(tt,Z,CY)):
            D=fields(z0,t,B);v=D@c
            grad=v[:,1:3]@v[:,1:3].swapaxes(1,2)
            if np.max(abs(grad-d0[:,1:3]@d0[:,1:3].swapaxes(1,2)))>3e-10*max(1.,np.max(abs(grad))):raise ArithmeticError('common nonlinear Gram failed')
            try:w,rr=contact(z+v,F0,r,cy)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError):return np.full(4,np.inf),[]
            if not np.all(np.isfinite(w)):return np.full(4,np.inf),[]
            records.append(w)
            ii=np.argmax(rr['dscore']);jj=int(rr['endpoint'][ii])%len(q)
            feet.append([q[np.argmax(rr['gram_error'])].tolist(),q[np.argmax(rr['focal'])].tolist(),q[ii].tolist(),q[jj].tolist(),np.asarray(rr['where']['material']).tolist()])
        return np.max(records,axis=0),feet
    selected=np.unique(np.r_[times,basetimes[np.argmax(peaks,axis=0)],(times[1:]+times[:-1])/2])
    def points(ny,nu,frac,extra):
        pads=[]
        for p in marked:
            for a,b in ((-.002,0),(.002,0),(0,-.001),(0,.001)):
                pads.append([np.clip(p[0]+a,.0002,.997),(p[1]+b)%1])
        return grid(ny,nu,frac,list(hot)+pads+list(extra))
    work=evaluation(points(17,37,.306,[]),selected)
    other=np.unique(np.r_[times,basetimes[np.argmax(peaks,axis=0)],.25*times[1:]+.75*times[:-1],.75*times[1:]+.25*times[:-1]])
    audit=evaluation(points(21,45,.803,[]),other)
    zero=np.zeros(nv);c=zero.copy();record=[];tested=[];independent=[];probes=[]
    def save():
        path=out/'actual-associated-minimal-disks-in-the-fifth-sphere-initial-hull.npz';temp=path.with_suffix('.partial.npz')
        np.savez_compressed(temp,conical=np.array(conical),ruled_azimuth=np.array([] if ruled is None else [ruled]),mirror_azimuth=np.array([] if mirror is None else [mirror]),mirror_edges=np.array([]) if mirror is None else edges,wide_azimuth=np.array([wide] if wide is not None else []),waist_inradius=rho if wide is not None or ruled is not None else -1.,waist_top=hh,controls=c,centers=centers,axes=axes,frames=frames,sigma=sigs,radius=R,
            material_sites=np.asarray(marked),initial_hull_origin=O,initial_hull_matrix=C,knots=times,phases=angles,
            tests=np.asarray(tested).reshape(-1,nv),probes=np.asarray(probes).reshape(-1,nv))
        temp.replace(path)
        path=out/'the-common-quadratic-fields-and-their-actual-three-Grams-on-the-fifth-sphere.json';temp=path.with_suffix('.partial')
        temp.write_text(json.dumps(dict(conical=conical,ruled_azimuth=ruled,mirror_azimuth=mirror,immutable_levels=fiber_report if mirror is not None else None,wide_azimuth=wide,sites=len(centers),radius=R,steps=record,independent=independent),separators=(',',':')));temp.replace(path)
    mw,fw=test(work,c);ma,fa=test(audit,c)
    if not fw or not fa:raise ArithmeticError('singular restored world on disk controls')
    peak=np.maximum(mw,ma);save()
    def fit(bank,c,peak):
        q,tt,z0,B,Z,CY=bank;d0=B.real@c;A0=z0+d0
        nsl=4;rows=[];rhs=[];I=np.eye(nv+nsl);target=max(.01,.97*peak[0])
        def cut(v,slack,value):
            row=I[nv+slack].copy();row[:nv]=-v;rows.append(-row);rhs.append(float(value))
        for t,z,cy in zip(tt,Z,CY):
            D=fields(z0,t,B);d=D@c;w=z+d;_,rr=contact(w,A0,r,cy)
            for i in np.argsort(-rr['gram_error'])[:12]:
                a=w[i,1:3];a0=A0[i,1:3];ta=z[i,1:3];t0=z0[i,1:3];_,vv=eigh(a@a.T,a0@a0.T)
                for v in vv.T:
                    v=v/np.linalg.norm(v@t0)
                    wt=np.einsum('i,ibk->bk',v,D[i,1:3]);w0=np.einsum('i,ibk->bk',v,B[i,1:3].real)
                    for sign in (-1,1):
                        ell=sign+target
                        # Drop only the nonnegative remainder target*|w0@(c_new-c)|^2.
                        g=2*(sign*(v@ta)@wt-ell*(v@t0)@w0-target*(w0@c)@w0)
                        val=ell*np.dot(v@t0,v@t0)-sign*np.dot(v@ta,v@ta)-target*np.dot(w0@c,w0@c)
                        cut(g,0,val)
            for i in np.argsort(-rr['focal'])[:8]:
                a=w[i,1:3];n0=rr['N'][i];bb=(w[i,3:]@n0)[[0,1,1,2]].reshape(2,2)
                vals,dirs=eigh(bb,a@a.T);dn=-a.T@np.linalg.solve(a@a.T,np.einsum('ibk,b->ik',D[i,1:3],n0))
                for ev,v in zip(vals,dirs.T):
                    sign=np.sign(ev);v=v/np.linalg.norm(v@a);coeff=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    dd=coeff@w[i,3:];dv=np.einsum('i,ibk->bk',v,D[i,1:3]);db=np.einsum('i,ibk->bk',coeff,D[i,3:])
                    g=sign*r*(n0@db+dd@dn-2*ev*(v@a)@dv)
                    cut(g,1,1.-abs(r*ev)+g@c)
            for i in np.argsort(-rr['dscore'])[:10]:
                j=int(rr['endpoint'][i]);reflection=np.array([1.,1.,-1. if j>=len(q) else 1.]);j%=len(q)
                dx=w[j,0]*reflection-w[i,0];d2=dx@dx
                if d2<1e-18:continue
                a=w[i,1:3];n0=rr['N'][i];dn=-a.T@np.linalg.solve(a@a.T,np.einsum('ibk,b->ik',D[i,1:3],n0))
                der=reflection[:,None]*D[j,0]-D[i,0];val=2*r*(n0@dx)/d2
                g=np.sign(val)*(2*r*(n0@der+dx@dn)-2*val*(dx@der))/d2;cut(g,2,1.-abs(val)+g@c)
            nearest=np.asarray(rr['where']['material']);i=np.argmin(np.sum((q-nearest)**2,1))
            cyone=cylinder(float(t),q[i:i+1]);one=w[i:i+1];reflection=np.array([1.,1.,-1.])
            def price_cyl(x):return cyone(np.concatenate((x,x*reflection)))[0]
            J=np.zeros((3,3))
            for k in range(3):
                for l in range(3):
                    dx=np.zeros_like(one);dx[0,k,l]=1e-6*(1+np.linalg.norm(one[0,k]))
                    J[k,l]=(price_cyl(one+dx)-price_cyl(one-dx))/(2*dx[0,k,l])
            g=np.einsum('ab,abc->c',J,D[i,:3]);cut(g,3,-price_cyl(one)+g@c)
        budget=.8 if mirror is not None or ruled is not None else .02
        for k in range(n):
            vv=np.zeros(nv+nsl);vv[k*3:k*3+3]=1;rows.append(vv);rhs.append(budget)
        ans=linprog(np.r_[np.full(nv,2e-5),1.,1.6,1.4,3.],A_ub=np.asarray(rows),b_ub=rhs,
                    bounds=[(0.,budget)]*nv+[(0.,None)]*4,method='highs')
        if not ans.success:raise ArithmeticError(ans.message)
        return np.clip(ans.x[:nv],0,budget)
    full_band=mirror is not None or ruled is not None
    if full_band:
        smalltimes=np.unique(np.r_[times[0],times[len(times)//2],times[-1],basetimes[np.argmax(peaks[:,0])],basetimes[np.argmax(peaks[:,1:3].max(1))]])
        small=evaluation(grid(9,19,.573,hot[:45]),smalltimes)
    for it in range(3):
        prop=fit(work,c,peak);p2=fit(audit,c,peak)
        directions=[prop,p2,(prop+p2)/2]
        if full_band:
            # A zero linear proposal does not test the physical family. Screen actual nonzero
            # coefficients on exposed phases, then put the two lowest through both complete banks.
            choices=[]
            for j in range(3):
                pattern=np.zeros((n,3));pattern[:,j]=1.
                for amp in (.0015,.012,.075,.25):
                    u=.5*c+amp*pattern.ravel()
                    pk,feet=test(small,u)
                    if feet:choices.append((score(pk),j,amp,u))
            for _,j,amp,u in sorted(choices,key=lambda item:item[0])[:2]:
                directions.append(u)
                if len(probes)<4:probes.append(u.copy())
            save()
        trials=[]
        for label,u in enumerate(directions):
            for gain in (1.,.25,.0625,.015625):
                v=c+gain*(u-c)
                if not np.all(v>=0) or np.any(v.reshape(-1,3).sum(1)>1):raise ArithmeticError('hull weights')
                p,feet=test(work,v)
                if feet:trials.append((score(p),label,gain,v))
        if not trials:break
        survivors=[];distinct=[]
        for cand in sorted(trials,key=lambda w:w[0]):
            if all(np.linalg.norm(cand[3]-w[3])>1e-12 for w in distinct):distinct.append(cand)
            if len(distinct)==4:break
        for _,label,gain,v in distinct:
            a,ff=test(audit,v);b,gg=test(work,v);pk=np.maximum(a,b)
            if ff and gg:survivors.append((score(pk),label,gain,v,pk,ff+gg))
        if not survivors:break
        sc,label,gain,v,pk,where=min(survivors,key=lambda p:p[0]);ok=bool(sc<score(peak)-1e-8)
        tested.append(v.copy());record.append(dict(step=it,accepted=ok,model=label,gain=gain,peak=pk.tolist(),norm=float(np.linalg.norm(v))))
        if ok:c=v.copy();peak=pk
        save()
        if not ok:break
        more=[p for ff in where for p in ff]
        work=evaluation(points(17,37,.306,more),selected)
    fine=evaluation(points(27,55,.590,[]),np.unique(np.r_[selected,other]))
    for label,co in [('parent',zero),('accepted',c)]+[(f'tested-{i}',u) for i,u in enumerate(tested)]+[(f'probe-{i}',u) for i,u in enumerate(probes)]:
        pk,where=test(fine,co)
        if where:independent.append(dict(model=label,norm=float(np.linalg.norm(co)),peak=pk.tolist(),feet=where))
        save()
    print('ACTUAL ASSOCIATED MINIMAL DISKS ON THE FIFTH SPHERE',record,[(v['model'],v['norm'],v['peak']) for v in independent],flush=True)

    return dict(accepted=any(v['accepted'] for v in record),independent=independent)


def reconstruct_saved_local(world,archive):
    data=np.load(archive)
    report=json.loads((archive.parent/'the-common-quadratic-fields-and-their-actual-three-Grams-on-the-fifth-sphere.json').read_text())
    independent=[row for row in report['independent'] if row['model'].startswith('tested-') or row['model']=='accepted']
    if len(report['steps'])!=3 or not all(row['accepted'] for row in report['steps']) or len(data['wide_azimuth']):
        raise ValueError('the three actual local-disk steps are required')
    winner=min(independent,key=lambda row:(max(row['peak'][1:3]),row['peak'][0]))
    name=winner['model']
    controls=data['controls'] if name=='accepted' else data['tests'][int(name.split('-')[1])]
    if np.linalg.norm(controls)<=0 or abs(np.linalg.norm(controls)-winner['norm'])>2e-14:
        raise ValueError('the independent disk winner and its persisted coefficients differ')
    centers,axes,frames,sigs,rad=(data[key] for key in ('centers','axes','frames','sigma','radius'))
    knots,phases=data['knots'],data['phases']
    print('RESTORED NONZERO DISK FIELD',name,winner['norm'],winner['peak'],flush=True)
    def combined(t,q):
        base=world(0.,q)
        B=np.concatenate([disk_jets(base,c,a,b,rad,s) for c,a,b,s in zip(centers,axes,frames,sigs)],axis=-1)
        angle=np.array([np.interp(t,knots,v) for v in phases.T])
        return (base if t==0 else world(t,q))+(B*np.exp(1j*np.repeat(angle,3))).real@controls
    return combined,name


def restore_complete_strip(world, files, score):
    trials=[]
    for path in files:
        with np.load(path) as data:
            if not len(data['wide_azimuth']):continue
            if 'mirror_azimuth' in data and len(data['mirror_azimuth']):continue
            report=json.loads((path.parent/'the-common-quadratic-fields-and-their-actual-three-Grams-on-the-fifth-sphere.json').read_text())
            for row in report['independent']:
                name=row['model']
                if name=='accepted':c=data['controls']
                elif name.startswith('tested-'):c=data['tests'][int(name.split('-')[1])]
                elif name=='parent':c=np.zeros_like(data['controls'])
                else:raise ValueError(name)
                if abs(np.linalg.norm(c)-row['norm'])>2e-14:raise ArithmeticError('strip coefficients differ')
                trials.append((score(np.asarray(row['peak'])),row['norm'],str(path),name,row['peak'],c.copy()))
    if len(set(v[2] for v in trials))!=2:raise ValueError('both independently evaluated wide strips are required')
    _,norm,source,label,peak,coef=min(trials,key=lambda v:(v[0],v[1]))
    path=Path(source)
    entry=dict(family=path.parent.name,model=label,norm=norm,peak=peak)
    print('PHYSICAL PARENT FROM BOTH COMPLETED STRIPS',entry,flush=True)
    if norm==0:return world,entry
    with np.load(path) as data:
        az=float(data['wide_azimuth'][0]);rho=float(data['waist_inradius']);hh=float(data['waist_top'])
        knots=data['knots'].copy();phases=data['phases'][:,0].copy()
    def combined(t,q):
        first=world(0.,q)
        field=broad_strip(first,az,rho,hh)
        phase=np.interp(t,knots,phases)
        return (first if t==0. else world(t,q))+(field*np.exp(1j*phase)).real@coef
    return combined,entry


def restore_mirror_bands(world,folder,score):
    import r940_move_the_entire_fifth_cap_along_shared_material_height_bands_using_its_actual_initial_mirror_chords as bands
    path=Path(folder)
    with np.load(path/'actual-associated-minimal-disks-in-the-fifth-sphere-initial-hull.npz') as data:
        az=float(data['mirror_azimuth'][0]);hh=float(data['waist_top']);edge=data['mirror_edges'].copy()
        knots=data['knots'].copy();phase=data['phases'].copy()
        report=json.loads((path/'the-common-quadratic-fields-and-their-actual-three-Grams-on-the-fifth-sphere.json').read_text())
        row=min(report['independent'],key=lambda v:(score(np.array(v['peak'])),v['norm']))
        name=row['model']
        if name=='parent':coeff=np.zeros_like(data['controls'])
        elif name=='accepted':coeff=data['controls'].copy()
        elif name.startswith('tested-'):coeff=data['tests'][int(name.split('-')[1])].copy()
        elif name.startswith('probe-'):coeff=data['probes'][int(name.split('-')[1])].copy()
        else:raise ValueError(name)
    if abs(np.linalg.norm(coeff)-row['norm'])>2e-14:raise ArithmeticError('mirror-band coefficients differ')
    print('PHYSICAL PARENT AFTER THE FULL MIRROR BANDS',name,row['peak'],row['norm'],flush=True)
    if row['norm']==0:return world
    def combined(t,q):
        first=world(0.,q);D=bands.reference_basis(first,hh,az,edge)
        return (first if t==0. else world(t,q))+bands.fields(t,D,knots,phase)@coeff
    return combined
