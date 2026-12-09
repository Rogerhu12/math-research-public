"""Continue the actual single moving cap with its own shell, reference metric, and material signs."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog, least_squares
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import cdist
import r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs as full
import r940_install_only_the_latest_moving_harmonic_lid_on_a_family_of_shallower_stationary_closed_shells as shell_model
from r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs import branch,disk,core,free,marks,central_gradients,witness_nodes,scatter_world


class HighExcessDensity:
    """Isothermal coordinates for the pinned, continuously thick upper graph."""
    def __init__(self,profile):
        self.ref=profile
        end=0.;knots=[];values=[];self.ode_error=0.
        for left,right in reversed(list(zip(profile.breakpoints[:-1],profile.breakpoints[1:]))):
            def rhs(x,y):
                nu=profile.at(x)[0]
                arc=1./np.sqrt(1.-nu*nu)
                return [-nu*nu*arc*arc/((arc+1.)*x)] if x>0 else [0.]
            sol=solve_ivp(rhs,(right,left),[end],method='DOP853',rtol=3e-13,atol=3e-15,
                          max_step=(right-left)/14,dense_output=True)
            if not sol.success:raise RuntimeError(sol.message)
            end=sol.y[0,-1]
            xs=np.linspace(left,right,max(101,int(7000*(right-left))+2))[:-1]
            I=sol.sol(xs)[0]
            knots.extend((xs*xs*np.exp(-2*I)).tolist());values.extend((2*I).tolist())
        knots.append(1.);values.append(0.)
        order=np.argsort(knots);xx=np.array(knots)[order];yy=np.array(values)[order]
        if (np.diff(xx)<=0).any():raise ArithmeticError('strict radial isothermal coordinate')
        self.h=PchipInterpolator(xx,yy,extrapolate=False);self.hp=self.h.derivative()
        self.center=float(np.exp(yy[0]))
    def value(self,s):
        xx=np.clip(s,0.,1.)
        return self.h(xx),self.hp(xx)*((s>=0)&(s<=1))


def inverse_marks(inverse,target):
    """Damped Newton from nearby mapped nodes, then per-cell least squares for unresolved targets."""
    nearest=inverse.tree.query(np.c_[target.real,target.imag],k=20)[1]
    sol=np.zeros_like(target)
    valid=np.zeros(len(target),dtype=bool)
    for start in (0,1,3,5,9,14,19):
        todo=np.flatnonzero(~valid)
        if not len(todo):break
        ztar=target[todo];x=inverse.x[nearest[todo,start]].copy()
        for _ in range(48):
            y,dx,dy=inverse.at(x);e=ztar-y;res=abs(e);det=(dx.conj()*dy).imag
            pending=np.flatnonzero((res>2e-10)&(abs(det)>1e-14))
            if not len(pending):break
            step=np.zeros_like(x)
            step[pending]=((e[pending].conj()*dy[pending]).imag+1j*(dx[pending].conj()*e[pending]).imag)/det[pending]
            changed=False
            for level in range(20):
                if not len(pending):break
                tr=x[pending]+2.**(-level)*step[pending]
                ok=(abs(tr)<=1.+1e-11)&(abs(inverse.at(tr)[0]-ztar[pending])<res[pending])
                if np.any(ok):
                    x[pending[ok]]=tr[ok];changed=True
                pending=pending[~ok]
            if not changed:break
        y,dx,dy=inverse.at(x);ok=(abs(y-ztar)<8e-9)&((dx.conj()*dy).imag>1e-12)
        sol[todo[ok]]=x[ok];valid[todo[ok]]=True
    for i in np.flatnonzero(~valid):
        z=target[i]
        def fun(v):
            x=np.array([complex(*v)]);y=inverse.at(x)[0][0]-z
            return np.array([y.real,y.imag])
        def jac(v):
            _,a,b=inverse.at(np.array([complex(*v)]))
            return np.array([[a[0].real,b[0].real],[a[0].imag,b[0].imag]])
        for j in nearest[i]:
            x=inverse.x[j]
            q=least_squares(fun,[x.real,x.imag],jac=jac,xtol=3e-15,ftol=3e-15,gtol=3e-15,max_nfev=100)
            if abs(complex(*q.x))<1.0000000001 and np.linalg.norm(q.fun)<8e-9 and np.linalg.det(jac(q.x))>1e-12:
                sol[i]=complex(*q.x);valid[i]=True;break
    if not valid.all():
        raise ArithmeticError('unresolved harmonic marks '+str(target[~valid][:8]))
    return sol,float(np.max(abs(inverse.at(sol)[0]-target)))


def full_marks(mesh,N,m,v,ref,p,co,base,cfg,need_grad,frozen):
    inverse=marks.Inverse(mesh,N,m,v)
    counts=64
    rings=np.r_[np.geomspace(.0004,.13,15),np.linspace(.15,.985,28)]
    ang=2*np.pi*np.arange(counts)/counts
    z=(rings[:,None]*np.exp(1j*ang)).ravel()
    x,error=inverse_marks(inverse,z)
    w=branch.state(ref,cfg,base,np.maximum(abs(x),1.e-13),np.angle(x))
    jets=w.evaluate(p,co)
    pos=jets[:,0]
    first=counts//2
    roll=np.arange(len(x)).reshape(-1,counts)
    i1=np.roll(roll,-first,axis=1).ravel()
    phase1=np.pi
    radii,_,anchors,_=shell_model.shell(cfg['stationary_rounding'],32)
    ids=np.unique(np.r_[0,np.arange(3,len(radii)-1,5),len(radii)-1])
    anchors=anchors.reshape(-1,32,3)[ids].reshape(-1,3)
    X=np.vstack((pos,anchors));Y=np.vstack((marks.compensate(pos[i1],phase1),anchors))
    seeds=np.r_[np.arange(0,len(x),43),len(x)+np.arange(0,len(anchors),17)]
    choices=[];responses=[]
    for k,sign in enumerate((1,-1)):
        if frozen is None:
            _,ids,weight=marks.lower(X,Y,sign,seeds)
        else:
            ids,weight=frozen[k]
        tau=cfg.get('signed_quaternion_smoothing',0.)
        if tau:
            from r940_smooth_both_signed_rigid_motion_lower_bounds_by_quaternion_log_trace_exp import signed_lower
            d,gx,gy,_=signed_lower(X,Y,ids,weight,sign,tau,need_grad)
        else:
            val,R,b=marks.align(X,Y,ids,weight,sign);d=np.sqrt(val)
            if need_grad:
                err=X[ids]@R+b-Y[ids]
                f=weight[:,None]*err/d
                gx=np.zeros_like(X);gy=np.zeros_like(Y)
                gx[ids]=f@R.T;gy[ids]=-f
        choices.append((ids,weight))
        if not need_grad:
            responses.append((float(d),None,None));continue
        n=len(x);load=gx[:n].copy()
        np.add.at(load,i1,marks.compensate(gy[:n],-phase1))
        direct=scatter_world(w,p,load[:,None,:],slice(0,1))
        # Moving source coordinates at fixed harmonic targets.
        _,ux,uy=inverse.at(x)
        cs=np.cos(np.angle(x));sn=np.sin(np.angle(x))
        ur=cs*ux+sn*uy;ut=abs(x)*(-sn*ux+cs*uy)
        det=(ur.conj()*ut).imag
        if np.any(det<=1.e-12):raise ArithmeticError('nonpositive harmonic inverse at loaded marks')
        fr=(jets[:,1]*load).sum(axis=1);ft=(jets[:,2]*load).sum(axis=1)
        forc=(-ut.imag*fr+ur.imag*ft+1j*(ut.real*fr-ur.real*ft))/det
        responses.append((float(d),direct,witness_nodes(inverse,x,forc)))
    return responses,choices,float(error)


def width_rows(points,R,Y):
    ids=ConvexHull(points).vertices;h=points[ids]
    # Each row is an actual sampled chord or an angle-maximized chord against a stationary circle.
    L=[];I=[];J=[];A=[];B=[]
    for start in range(0,len(h),240):
        ii=ids[start:start+240];dist=cdist(points[ii],h)
        jj=dist.argmax(axis=1);v=points[ii]-h[jj];d=dist[np.arange(len(ii)),jj]
        L.extend(d);I.extend(ii);J.extend(ids[jj]);A.extend(v/d[:,None]);B.extend(-v/d[:,None])
    hr=np.hypot(h[:,0],h[:,2]);score=np.hypot(hr[:,None]+R,h[:,1,None]-Y)
    j=score.argmax(axis=1);d=score[np.arange(len(h)),j]
    radial=(hr+R[j])/np.maximum(hr,1.e-14)
    v=h.copy();v[:,0]*=radial;v[:,2]*=radial;v[:,1]-=Y[j];v/=d[:,None]
    L.extend(d);I.extend(ids);J.extend(np.full(len(ids),-1));A.extend(v);B.extend(np.zeros_like(v))
    side=float(np.hypot(R[:,None]+R,Y[:,None]-Y).max())
    L.append(side);I.append(-1);J.append(-1);A.append(np.zeros(3));B.append(np.zeros(3))
    L=np.asarray(L);ii=np.argsort(L)[-90:]
    return L[ii],np.asarray(I)[ii],np.asarray(J)[ii],np.asarray(A)[ii],np.asarray(B)[ii]


def azimuth_contacts(P,met,R,Y,SN,rho):
    nr=SN[:,0];ny=SN[:,1];rxy=np.hypot(P[:,0],P[:,2])
    result=[];worst=0.
    for sig in (-1.,1.):
        for moving_center in (True,False):
            if moving_center:
                center=P+sig*rho*met['N'];rc=np.hypot(center[:,0],center[:,2])
                coord=np.stack((rc,center[:,1]),axis=1);rings=np.stack((R,Y),axis=1)
            else:
                rc=rxy;center=P;coord=np.stack((rc,P[:,1]),axis=1)
                rings=np.stack((abs(R+sig*rho*nr),Y+sig*rho*ny),axis=1)
            dist,index=cKDTree(rings).query(coord);penetr=rho-dist
            worst=max(worst,float(penetr.max()))
            ids=np.flatnonzero(penetr>1.e-8)
            if len(ids)>150:ids=ids[np.argpartition(penetr[ids],-150)[-150:]]
            if not len(ids):continue
            j=index[ids];dg=(coord[ids]-rings[j])/np.maximum(dist[ids,None],1.e-14)
            rv=center[ids].copy();rv[:,1]=0;rv/=np.maximum(rc[ids,None],1.e-14)
            ey=np.array([0.,1.,0.]);g=dg[:,0,None]*rv+dg[:,1,None]*ey
            K=np.zeros((len(ids),6,3));K[:,0]=-g/rho
            if moving_center:
                dot=np.einsum('nki,ni->nk',met['T'][ids],g)
                v=np.linalg.solve(met['g'][ids],dot[:,:,None])[:,:,0]/met['scale'][ids]
                K[:,1:3]=sig*v[:,:,None]*met['N'][ids,None,:]
                dr=dist[ids]/rho**2-sig*np.einsum('ni,ni->n',g,met['N'][ids])/rho
            else:
                outward=nr[j,None]*np.sign(R[j]+sig*rho*nr[j])[:,None]*rv+ny[j,None]*ey
                dr=dist[ids]/rho**2+sig*np.einsum('ni,ni->n',g,outward)/rho
            result.append((ids,K,dr,penetr[ids]/rho))
    return worst,result

def price_cached_field(ref,cfg,raw,field,density):
    n,m=int(field['grid_n']),int(field['grid_m']);v=field['harmonic_correction']
    mesh,N=disk.polar_mesh(ref,n,m);r,t,quad,ids,B,DB=mesh
    if len(v)!=N or str(field['predecessor'])!=cfg['world_sha']:raise ValueError('saved registration')
    samples=[]
    for i in range(0,len(r),1500):
        sl=slice(i,i+1500);w=branch.state(ref,cfg,raw['base_coefficients'],r[sl],t[sl])
        samples.append(w.evaluate(raw['pose'],raw['coefficients'])[:,1:3])
    F=np.concatenate(samples);G=F@F.transpose(0,2,1);area=np.sqrt(np.linalg.det(G))
    z=r*np.exp(1j*t);U=z+(B*v[ids]).sum(axis=1)
    DU=np.stack((np.exp(1j*t),1j*z),axis=1)+np.einsum('nka,nk->na',DB,v[ids])
    _,_,z0,wt=disk.inner_disk(m);C0,Cr,Ct=central_gradients(m);e=z0/abs(z0)
    U=np.r_[U,z0+C0@v[:m]];DU=np.vstack((DU,np.stack((e+Cr@v[:m],1j*e+Ct@v[:m]),axis=1)))
    G=np.concatenate((G,np.broadcast_to(np.eye(2),(len(wt),2,2))))
    A=np.r_[quad*area,wt];D=np.exp(density.value(abs(U)**2)[0])
    C=(DU[:,:,None]*DU[:,None,:].conj()).real*D[:,None,None]
    V=np.linalg.solve(C,G);t0=V.trace(axis1=1,axis2=2);d=np.linalg.det(V)
    hi=(t0+np.sqrt(np.maximum(0.,t0*t0-4*d)))/2;lo=d/hi
    if min(lo)<=0:raise ArithmeticError('PDE rank')
    detached=np.r_[r,abs(z0)]
    return dict(whole_thick_reference_center_density=density.center,area=float(A.sum()),
        world_over_target=[float(lo.min()),float(hi.max())],relative_peak=float(max(hi.max()-1,1-lo.min())),
        scale_invariant_shear_radius=float(.5*np.max(np.log(hi/lo))),
        upper_foot=[float(detached[np.argmax(hi)]),float(abs(U[np.argmax(hi)]))],
        lower_foot=[float(detached[np.argmin(lo)]),float(abs(U[np.argmin(lo)]))],
        physical_log_rms=float(np.sqrt((A@(np.log(hi)**2+np.log(lo)**2))/A.sum())),
        reused_harmonic_grid=[n,m],area_quadrature=len(A))


def geometry(w,j,cfg,sh):
    R,Y,S,SN,N0=sh;met=core.evaluate(j,w.r,w.ref.dh(w.r));P=j[:,0]
    chords=width_rows(P,R,Y);D=float(chords[0].max());rho=cfg['ratio']*D
    hit,contacts=azimuth_contacts(P,met,R,Y,N0,rho)
    ordinary=float(core.ball_defect(P,met['N'],S,SN,rho))
    fc=float(rho*max(abs(met['curv']).max(),1/cfg['stationary_rounding']))
    rep=dict(diameter=D,radius=rho,focal=fc,cap_focal=float(rho*abs(met['curv']).max()),
        fixed_shell_focal=rho/cfg['stationary_rounding'],ball=ordinary,vertical_ring_contact=hit,
        rank=float(met['area'].min()),minimum_y=float(P[:,1].min()))
    ip,jp=np.unravel_index(abs(met['curv']).argmax(),met['curv'].shape)
    rep['focal_material']=[float(w.r[ip]),float(w.t[ip]),int(jp)]
    rep['defect']=max(0.,fc-cfg['safe_focal'])+max(0.,4*max(ordinary,hit)/rho-1.e-6)
    return met,rep,chords,contacts


def propose(w,j,p,co,met,g,chords,contacts,sh,cfg,keep,trust,h,grad,signed):
    k=len(p)+len(co);cols=list(w.columns(p));rows=[];bounds=[]
    def add(A,sd,slack,upper):
        A=np.atleast_2d(A);block=np.zeros((len(A),k+4));block[:,:k]=A;block[:,k]=sd
        if slack:block[:,k+slack]=-1.
        rows.append(block);bounds.append(np.broadcast_to(upper,len(A)).copy())
    D=g['diameter'];rho=g['radius'];ratio=cfg['ratio']
    vals=core.calc_values(met,rho);active=core.selected(vals,w.r,w.t,keep,96)
    for z in (2,3):
        ids=active[z];K=core.row_kernels(met,ids,z,rho)
        add(free.scatter(w,cols,ids,K),vals[ids,z]/D,1,cfg['safe_focal']-vals[ids,z])
    add(np.zeros(k),ratio/cfg['stationary_rounding'],1,cfg['safe_focal']-g['fixed_shell_focal'])
    R,Y,S,SN,N0=sh;A,dr,b=free.pair_grad(w,cols,j,met,S,SN,rho)
    if len(b):add(A,ratio*dr,2,1.e-6-b)
    for ids,K,dr,b in contacts:add(4*free.scatter(w,cols,ids,K),4*ratio*dr,2,1.e-6-4*b)
    for val,der in signed:add(-der/D,val/D**2,3,val/D-cfg['harmonic_macro_target'])
    length,ii,jj,d1,d2=chords;A=np.zeros((len(length),k))
    for ids,vec in ((ii,d1),(jj,d2)):
        moving=ids>=0
        if moving.any():
            kern=np.zeros((moving.sum(),6,3));kern[:,0]=vec[moving]
            A[moving]+=free.scatter(w,cols,ids[moving],kern)
    add(A,-1.,0,D-length)
    objective=np.r_[grad/(2*np.sqrt(max(1.e-10,h['merit']))),.02,
                    cfg['geometry_weight'],cfg['geometry_weight'],cfg['harmonic_macro_weight']]
    add(grad,0.,0,max(.0004,.012*h['merit']))
    lim=[(-trust,trust)]*k+[(-.10,.10),(0.,None),(0.,None),(0.,None)]
    fit=linprog(objective,A_ub=np.vstack(rows),b_ub=np.concatenate(bounds),bounds=lim,
                method='highs',options={'time_limit':110})
    return (fit.x[:k] if fit.success else None),fit.message


def main():
    cp,rp,wp,uf,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    cfg=json.loads(cp.read_text());sha=hashlib.sha256(wp.read_bytes()).hexdigest()
    raw=np.load(wp);p=raw['pose'].copy();co=raw['coefficients'].copy();base=raw['base_coefficients']
    ref=disk.FastProfile(rp,cfg['reference_parameters']);fixed=HighExcessDensity(ref.true)
    if 'new_single_parent' in cfg:
        expected=cfg['new_single_parent']
        if (str(raw['predecessor'])!=expected['previous_world'] or not bool(raw['independent'])
               or len(json.loads(str(raw['history'])))!=expected['physical_steps']
               or float(raw['stationary_shell_radius'])!=cfg['stationary_rounding']):
            raise ValueError('returned actual single-lid parent')
        cache=json.loads(str(raw['harmonic']))
        print('EXACT_NEW_SINGLE_CAP_INPUT',sha,expected['artifact'],cache['rms'],flush=True)
    else:
        if sha!=cfg['world_sha']:raise ValueError('wrong world')
        fields=np.load(uf)
        if str(fields['predecessor'])!=sha:raise ValueError('cached harmonic source mismatched')
        cache=cfg['completed_cached_gram_price']
        if abs(fixed.center-cache['whole_thick_reference_center_density'])>1e-7:raise ValueError('reference recovery')
        print('RESTORED_PREVIOUSLY_RETURNED_COMPLETE_GRAM',sha,cfg['cached_price_run'],flush=True)
    if cfg.get('commuting_material_registration'):
        from r940_fit_a_globally_increasing_commuting_radial_registration_to_the_saved_harmonic_single_lid import CommutingMap
        cfg['_fixed_commuting_registration']=CommutingMap(uf,str(raw['physical_coefficients_sha256']))
    if cfg.get('release_curved_birth'):
        spec=cfg['release_curved_birth']
        if not cfg.get('incoming_birth_fields',False):
            extra=(1+spec['radial_degree'])*(2+3*cfg['angular_modes'])
            co=np.r_[co,np.zeros(extra)]
            print('TRUE_REPLACEMENT_AT_THE_FIRST_NONFLAT_LATITUDE',extra,spec,flush=True)
    survey=None;extra_feet=[];seen=set()
    if cfg.get('focal_survey'):
        from r940_resolve_every_radial_knot_and_the_true_angular_curvature_of_the_single_active_lid import FocalSurvey
        survey=FocalSurvey(ref,cfg,base,*cfg['focal_survey'])
        actual_parent_geometry=json.loads(str(raw['geometry']))
        if 'focal_material' in actual_parent_geometry:
            a,b,_=actual_parent_geometry['focal_material'];extra_feet.append((a,b))

    def retain_feet(positions):
        for r0,t0 in positions:
            key=(round(float(r0),13),round(float(t0%(2*np.pi)),12))
            if key not in seen:
                seen.add(key);extra_feet.append((r0,t0))

    def apply_survey(report,pp,cc,verify=False,scanner=None):
        scanner=survey if scanner is None else scanner
        if scanner is None:return None
        check,contacts=scanner.inspect(pp,cc,verify)
        peak=report['radius']*check['curvature']
        if peak>report['focal']:
            report['defect']+=max(0.,peak-cfg['safe_focal'])-max(0.,report['focal']-cfg['safe_focal'])
            report['focal']=peak
        if peak>report['cap_focal']:
            report['cap_focal']=peak
            rr,tt,_,kk=check['worst'];report['focal_material']=[rr,tt,kk]
        report['radial_survey']=check
        return contacts

    def geomgrid(specs):
        pts=[ref.bank(*spec) for spec in specs]
        if extra_feet:
            pts.append(tuple(np.asarray(extra_feet).T))
        r,t=(np.concatenate(x) for x in zip(*pts));return branch.state(ref,cfg,base,r,t)
    def shell(n):
        R,Y,S,SN=shell_model.shell(cfg['stationary_rounding'],n)
        return R,Y,S,SN,SN.reshape(-1,n,3)[:,0,:]
    def tensor(spec):
        n,m=spec;mesh,N=disk.polar_mesh(ref,n,m)
        return mesh,N,m,disk.inner_disk(m),branch.state(ref,cfg,base,*mesh[:2]),central_gradients(m)
    def ev(grid,pp,cc,gradient=False,choices=None,capture=None):
        return full.evaluate(*grid,pp,cc,cfg,gradient,choices,marker_price=full_marks,fixed_density=fixed,solution_capture=capture)
    def ratio(h,g):return min(h['true_signed_mark_witness'])/g['diameter']
    def value(h,g):
        return cfg['geometry_weight']*g['defect']+np.sqrt(h['merit'])+cfg['harmonic_macro_weight']*max(0.,cfg['harmonic_macro_target']-ratio(h,g))
    if survey is not None:
        seed,feet=survey.inspect(p,co,True);retain_feet(feet)
        print('ACTUAL_KNOT_AND_ANGULAR_FOCAL_PARENT',sha,json.dumps(seed),flush=True)
    sh=shell(96);bank=geomgrid(cfg['geometry_banks']);hf=tensor(cfg['training_mesh'])
    j=bank.evaluate(p,co);met,g,chords,contacts=geometry(bank,j,cfg,sh)
    apply_survey(g,p,co)
    keep=[set() for _ in range(4)];trust=cfg['physical_trust'];start=time.monotonic();history=[]
    def save(h,chosen,independent=False,capture=None):
        np.savez_compressed(out/'actual-single-moving-lid-at-the-fixed-thick-high-excess-metric.npz',
            predecessor=sha,pose=p,coefficients=co,base_coefficients=base,history=json.dumps(history),
            fixed_reference_sha=cfg['reference_parameters_sha'],stationary_shell_radius=cfg['stationary_rounding'],
            harmonic=json.dumps(h),geometry=json.dumps(g),cached_predecessor_price=json.dumps(cache),
            harmonic_correction=np.empty(0) if capture is None else capture['v'],
            grid_n=0 if capture is None else cfg['independent_mesh'][0],grid_m=0 if capture is None else cfg['independent_mesh'][1],
            physical_coefficients_sha256=hashlib.sha256(p.tobytes()+co.tobytes()+base.tobytes()).hexdigest(),
            actual_birth_definition=json.dumps(cfg.get('release_curved_birth')),
            independent=independent,plus_ids=chosen[0][0],plus_weights=chosen[0][1],minus_ids=chosen[1][0],minus_weights=chosen[1][1])
    for step in range(cfg['max_steps']):
        if time.monotonic()-start>cfg['direction_seconds']:break
        h,choice,_,grad,signed=ev(hf,p,co,True)
        current=value(h,g)
        if step==0:
            print('RESTORED_SINGLE_MOVING_CAP_WITH_ITS_OWN_GATES',json.dumps(g),json.dumps(h),ratio(h,g),flush=True)
            d=grad/max(abs(grad).max(),1.e-8);test=[]
            for a in (-2.e-7,2.e-7):
                hh=ev(hf,p+a*d[:5],co+a*d[5:],False,choice)[0]
                test.append(np.r_[hh['merit'],hh['true_signed_mark_witness']])
            print('SINGLE_CAP_THREE_WORLD_PULLS',np.r_[grad@d,[t@d for _,t in signed]],(test[1]-test[0])/4.e-7,flush=True)
            save(h,choice)
        dx,msg=propose(bank,j,p,co,met,g,chords,contacts,sh,cfg,keep,trust,h,grad,signed)
        if dx is None:print('SINGLE_LP_STATUS',msg,flush=True);break
        ok=False
        discoveries=[]
        for it in range(13):
            a=.67**it;pp=p+a*dx[:5];cc=co+a*dx[5:]
            if min(pp[:2])<=.1:continue
            newj=bank.evaluate(pp,cc);mm,gg,ch,ct=geometry(bank,newj,cfg,sh)
            if survey is not None:
                newfeet=apply_survey(gg,pp,cc)
                discoveries.extend(newfeet)
            vv=core.calc_values(mm,gg['radius'])
            for k in (2,3):keep[k].update(map(int,np.argpartition(vv[:,k],-35)[-35:]))
            if gg['rank']<.055 or gg['minimum_y']<=-.30 or cfg['geometry_weight']*gg['defect']>=current:continue
            try:hh,sel,_=ev(hf,pp,cc,False,choice)
            except ArithmeticError:continue
            if ratio(hh,gg)+3e-7<min(.30020,ratio(h,g)):continue
            if hh['actual_world_over_target_sup']>h['actual_world_over_target_sup']*1.025+.002:continue
            if value(hh,gg)>=current-7e-8:continue
            p,co,j,met,g,chords,contacts=pp,cc,newj,mm,gg,ch,ct
            history.append(dict(factor=a,box=trust,geometry=g,known_fixed_g=hh,marked_ratio=ratio(hh,gg)))
            save(hh,sel);print('NEW_SINGLE_LID_TRUE_PHYSICAL_STEP',len(history),json.dumps(history[-1]),flush=True)
            trust=min(cfg['physical_trust'],trust*(1.18 if a>.3 else .8));ok=True;break
        if discoveries:
            held=len(extra_feet);retain_feet(discoveries)
            if len(extra_feet)>held:
                # Base grids and old added addresses retain their indices.
                del bank,j,met
                bank=geomgrid(cfg['geometry_banks']);j=bank.evaluate(p,co)
                met,g,chords,contacts=geometry(bank,j,cfg,sh);apply_survey(g,p,co)
        if not ok:
            trust*=.48
            if trust<.00012:break
    del hf,bank,j,met
    f=geomgrid(cfg['independent_banks']);sj=shell(160);_,g,_,_=geometry(f,f.evaluate(p,co),cfg,sj)
    del f
    if survey is not None:
        audit=FocalSurvey(ref,cfg,base,*cfg['independent_focal_survey'])
        apply_survey(g,p,co,True,scanner=audit)
    capture={}
    h,choice,_=ev(tensor(cfg['independent_mesh']),p,co,capture=capture)
    print('INDEPENDENT_TRUTH_SINGLE_LID_FIXED_THICK_REFERENCE',len(history),json.dumps(g),json.dumps(h),ratio(h,g),flush=True)
    save(h,choice,True,capture)


if __name__=='__main__':main()
