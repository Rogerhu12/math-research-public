"""A constrained displacement in the entire Cartesian periodic spline space.

The comparison tensor and its area unit are fixed. Material charts stay
unchanged during this physical step. All cut derivatives act on the same
periodic control net. Final prices recompute the actual normalized images.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize,brentq
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from one_embedded_registered_section_as_reference import reference,ordered_shear,Q
from time_dependent_material_clocks_of_frozen_section import signed,range0
from complete_geometric_coverage_of_the_frozen_metric_world import actual
from physical_period_character_and_frozen_target_step import invariants
from joint_clipped_rows_and_one_smooth_torus_metric import clip_rows
from world_covector_harmonic_torus import rowjet,spatial_reps
from eight_actual_world_and_one_full_tensor import Stage,TARGET
from joint_true_area_material_torus import area_and_gradient
from release_initial_efficiency import extreme_pairs
from joint_after_post_parallel import compiled
from certify_complete_areas_and_material_motion import moments,gauss10,positive_area_every_time
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from forward_bounds import I
from constant_area_parallel_repair import report

N=SH[0]*SH[1]
k=2*np.pi*np.fft.fftfreq(SH[0])*SH[0]
l=2*np.pi*np.fft.fftfreq(SH[1])*SH[1]
w2=k[:,None]**2+l[None,:]**2
invweight=N/(1+w2+.0012*w2**2)
invweight[0,0]=0
def inverse(rows):
    field=rows.reshape(-1,*SH,3)
    sp=np.fft.fft2(field,axes=(1,2))*invweight[None,:,:,None]
    return np.fft.ifft2(sp,axes=(1,2)).real.reshape(len(field),-1)
class Projection:
    def __init__(self,eq):
        self.eq=np.asarray(eq).reshape(len(eq),-1)
        self.z=inverse(self.eq)
        self.inv=np.linalg.pinv(self.eq@self.z.T,rcond=1.e-11,hermitian=True)
    def apply(self,rows):
        v=inverse(rows)
        return v-(v@self.eq.T@self.inv)@self.z
class Cuts:
    def __init__(self,project,raw):
        self.project=project;self.raw=raw
        self.rows=np.empty((0,len(raw)));self.z=self.rows.copy();self.b=np.zeros(0)
    def extend(self,rows,rhs):
        if not rows:return
        A=np.stack([np.asarray(row).ravel() for row in rows]);b=np.asarray(rhs)
        z=self.project.apply(A);sd=np.sqrt(np.maximum(np.einsum('ni,ni->n',A,z),0.))
        ok=sd>1.e-8
        self.rows=np.vstack((self.rows,A[ok]/sd[ok,None]))
        self.z=np.vstack((self.z,z[ok]/sd[ok,None]))
        self.b=np.r_[self.b,b[ok]/sd[ok]]
    def solve(self):
        if not len(self.b):return self.raw
        C=self.rows@self.z.T;C=.5*(C+C.T)+.000002*np.eye(len(C))
        y=self.rows@self.raw-self.b
        def loss(x):
            cx=C@x
            return .5*x@cx-x@y,cx-y
        fit=minimize(loss,np.zeros(len(y)),jac=True,bounds=[(0.,None)]*len(y),
                     method='L-BFGS-B',options=dict(maxiter=320,ftol=1.e-14,gtol=1.e-8))
        return self.raw-fit.x@self.z
def mapped(q,t,f,c,ix,chart):
    z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
    for net in chart['layers']:
        ordered_shear(z,J,U,mix(chart['nodes'],t,net)/int(chart['denominator']))
    ordered_shear(z,J,U,mix(c['time'],t,c['chart'][ix])/int(c['chart_denominator']))
    return (z+mix(f['shift_time'],t,f['registered_shift']))%1.,J
def fit_coframe(grad,B,J,s,weights,project):
    def multiply(v):
        net=v.reshape(*SH,3)
        tang=np.stack([B.b[1]@net.reshape(-1,3),B.b[2]@net.reshape(-1,3)],axis=1)
        out=s*s*(J.swapaxes(1,2)@(J@tang))*weights[:,None,None]
        true=B.b[1].T@out[:,0]+B.b[2].T@out[:,1]
        spec=np.fft.fft2(net,axes=(0,1))
        penalty=np.divide(1.,invweight,out=np.zeros_like(invweight),where=invweight>0)
        prior=np.fft.ifft2(spec*penalty[:,:,None],axes=(0,1)).real
        return true.ravel()+.14*prior.ravel()
    rhs=grad.ravel();x=np.zeros_like(rhs);r=rhs.copy();z=project.apply(r[None])[0];p=z.copy();mu=float(r@z)
    first=mu
    for _ in range(22):
        if mu<=max(1.e-18,first*1.e-7):break
        ap=multiply(p);den=p@ap
        if den<=0:raise ArithmeticError('nonpositive coframe normal operator')
        alpha=mu/den;x+=alpha*p;r-=alpha*ap
        z=project.apply(r[None])[0];nextmu=float(r@z)
        p=z+(nextmu/mu)*p;mu=nextmu
    return x
def atrow(B,i,loads):
    a=np.zeros((N,3));rowjet(B,int(i),loads,a);return a
def indices(w,count):
    return np.argsort(w)[:count]
def focal_cuts(st,B,dx,s):
    T=st.T;E0=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    E=E0@T;G=T@T.swapaxes(1,2)
    W2=st.W[:,3:];curv=np.einsum('nki,ni->nk',W2,st.N)
    def square(z):
        return np.stack([z[:,0],z[:,1],z[:,1],z[:,2]],axis=1).reshape(len(z),2,2)
    II=E0@square(curv)@E0.swapaxes(1,2)
    change=s*B.jets(dx.reshape(*SH,3));dT=change[:,1:3];D=E0@dT
    gamma=np.linalg.solve(G,T@W2.swapaxes(1,2)).swapaxes(1,2)
    cov=change[:,3:]-gamma@dT
    gap=np.eye(2)+E@D.swapaxes(1,2)+D@E.swapaxes(1,2)
    points0=[];a=.055;beta=a/(1-a);eta=.9965;rr=1.001*st.r
    for sign in (-1.,1.):
        for sx,sy in ((-1.,-1.),(-1.,1.),(1.,-1.),(1.,1.)):
            ns=sign*st.N+beta*(sx*E[:,0]+sy*E[:,1])
            diff=E0@square(np.einsum('nki,ni->nk',cov,ns))@E0.swapaxes(1,2)
            val,vec=np.linalg.eigh(eta*gap-rr*(sign*II+diff))
            for i in indices(val[:,0],3):
                if val[i,0]>=-1.e-7:continue
                v=vec[i,:,0];p=v@E0[i];w=v@E[i]
                h=np.array([p[0]**2,2*p[0]*p[1],p[1]**2])
                g=h@gamma[i];nc=ns[i]
                load=[np.zeros(3),-rr*g[0]*nc-2*eta*p[0]*w,
                      -rr*g[1]*nc-2*eta*p[1]*w,*[rr*m*nc for m in h]]
                aa=s*atrow(B,i,load);bb=eta-rr*sign*(h@curv[i])
                if abs(bb-aa.ravel()@dx-val[i,0])>3.e-8:
                    raise ArithmeticError('Cartesian cut does not reproduce its signed curvature matrix')
                points0.append((val[i,0],aa,bb))
    left,mag,right=np.linalg.svd(D,full_matrices=False)
    for i in indices(-mag[:,0],4):
        if mag[i,0]<=a:continue
        p=left[i,:,0]@E0[i];v=right[i,0]
        points0.append((a-mag[i,0],s*atrow(B,i,[np.zeros(3),p[0]*v,p[1]*v]),a))
    points0.sort(key=lambda row:row[0])
    return points0[:9]
def design(P,t,f,c,ix,chart,q,H,Astar,BA,r,grid,HB,goal,qg,fun,locked):
    y,J=mapped(q,t,f,c,ix,chart);B=Basis(y,*SH,1)
    area,da=area_and_gradient(P,BA,True);s=np.sqrt(Astar/area)
    T=s*(J@B.jets(P)[:,1:3]);wanted=clip_rows(T,H,.16)
    ratio=np.linalg.eigvalsh(np.linalg.solve(np.linalg.cholesky(H),T)@
                             np.linalg.solve(np.linalg.cholesky(H),T).swapaxes(1,2))
    e=np.max(abs(ratio-1.),axis=1)
    weights=.1+np.minimum(5.,(e/max(e.max(),.05))**7*5)
    R=J.swapaxes(1,2)@(wanted-T)
    weights=weights/(len(q)*np.mean(weights));R*=s*weights[:,None,None]
    grad=(B.b[1].T@R[:,0]+B.b[2].T@R[:,1]).reshape(1,-1)
    eq=[da.ravel()];zero=np.zeros(3)
    if len(locked):
        z,_=mapped(locked,t,f,c,ix,chart);base=Basis(z,*SH,0)
        for i in range(len(z)):
            for v in np.eye(3):eq.append(atrow(base,i,[v]).ravel())
    proj=Projection(eq);v0=fit_coframe(grad,B,J,s,weights,proj);amp=np.linalg.norm(v0.reshape(-1,3),axis=-1).max()
    v0*=min(1.,.085/max(amp,1.e-12))
    cuts=Cuts(proj,v0)
    BV=Basis(qg,*SH,2);W=s*BV.jets(P);G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    st=Stage(W,None,qg,qg,G,np.zeros((*TARGET,3)),r,fun)
    init=[];rhs=[]
    for side,sg in ((0,-1.),(1,1.)):
        ratios=sg*r*st.edge[:,side]
        for i in spatial_reps(ratios,qg,16):
            j=int(st.ids[i,side]);d=st.X[j]-st.X[i];dd=d@d
            if dd<1.e-12:continue
            curvature=st.edge[i,side];normal=st.N[i]
            a=2*(normal-curvature*d)/dd
            b=2*np.linalg.solve(G[i],st.T[i]@d)/dd
            row=atrow(BV,i,[-a,-b[0]*normal,-b[1]*normal])+atrow(BV,j,[a])
            init.append(sg*s*r*row);rhs.append(.994-ratios[i])
    feat,shape=invariants(P,grid,HB,True);debt=feat-goal
    for rr,err in zip(shape,debt):
        tol=max(.0003,abs(err)*.995)
        for sig in (-1.,1.):
            init.append(sig*rr);rhs.append(tol-sig*err)
    if t==0:
        X=P.reshape(-1,3);a,b,cap=extreme_pairs(X,28)
        for i,j in zip(a,b):
            d=X[i]-X[j];n=np.linalg.norm(d);v=d/n;rr=np.zeros_like(X);rr[i]=v;rr[j]=-v
            init.append(rr);rhs.append(cap-n+.00004)
    cuts.extend(init,rhs);dx=cuts.solve()
    for _ in range(8):
        add=focal_cuts(st,BV,dx,s)
        if not add:break
        cuts.extend([a[1] for a in add],[a[2] for a in add]);dx=cuts.solve()
    eqerr=np.max(np.abs(proj.eq@dx));violation=max(0.,np.max(cuts.rows@dx-cuts.b,initial=0))
    if not np.all(np.isfinite(dx)) or eqerr>1.e-6:raise ArithmeticError('invalid projected world row '+str(eqerr))
    return dx.reshape(*SH,3),[len(cuts.b),eqerr,violation,e.max(),*st.price,*debt]
def work_coordinates(rows,ts):
    extra=[];times=[]
    for row in rows:
        loc=row['coordinates'];j=int(loc[0]);blend=float(loc[1])
        if not (0<=blend<=1):raise ArithmeticError('invalid phase blend')
        v=0. if blend==0. else (1. if blend==1. else brentq(lambda x:x*x*(3-2*x)-blend,0.,1.))
        times.append(ts[j]+v*(ts[j+1]-ts[j]))
        if float(arb(row['ratio']).mid())>.997:
            times.extend((ts[j],ts[j+1]))
        z=np.asarray(loc[2:4] if row['kind']==0 else loc[2:6],float).reshape(-1,2)
        extra.extend(z%1.)
    # Merging only exact repeats avoids a zero chord being offered to Stage.
    return np.unique(np.r_[times,ts[:5]]),np.unique(np.asarray(extra).reshape(-1,2),axis=0)
def main():
    ctx.prec=178;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda name:np.load(p/name)
    f,K0,K,j=actual(read)
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    u=read('new_time_dependent_positive_material_clocks_of_the_frozen_embedded_metric_world.npz')
    old=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    geo=json.loads((p/'the_actual_all_time_geometric_status_of_the_period_corrected_frozen_reference_world.json').read_text())
    marks=json.loads((p/'the_same_frozen_embedded_torus_metric_and_its_actual_full_world_after_global_positive_clock_steps.json').read_text())['accepted'][-1]['support']
    anchors=points((25,29))[np.unique(np.concatenate(marks))]
    ts=f['time'];ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator'])
    BA=Basis(points((79,87),.452),*SH,1);Astar=area_and_gradient(K0[0]/DEN,BA)
    tau=float(g['section']);root=g['layers']/int(g['denominator']);Pstar=mix(ts,tau,K0)/DEN
    dn,dd=direct_diameter(K[0]);r=dn/(10*dd)*np.sqrt(Astar/area_and_gradient(K[0]/DEN,BA))
    hit,x=work_coordinates(geo['contacts'],ts)
    vals=u['prices'][-1];hot=np.unique(np.r_[np.argsort(vals[:,0])[:7],np.argsort(-vals[:,1])[:7]])
    times=np.unique(np.r_[np.linspace(0,1,36),hit,u['checks'][hot],tau])
    q=points((39,45),.19);H=reference(K0,f,tau,kt,mc,q,root,Astar,BA)[0]
    qg=np.unique(np.vstack((points((37,43),.335),x)),axis=0)
    grid=(33,39);HB=Basis(points(grid),*SH,1);goal=invariants(Pstar,grid,HB)
    dirs=[];diagnostics=[];fun=compiled()
    for i,t in enumerate(times):
        dx,diag=design(mix(ts,t,K)/DEN,t,f,c,ix,u,q,H,Astar,BA,r,grid,HB,goal,qg,fun,
                       anchors if t==0 or t==1 else [])
        dirs.append(dx);diagnostics.append(diag)
        if i%12==0:print('full Cartesian net constraint exchange',i,len(times),diag[:8],flush=True)
    dirs=np.array(dirs)
    increment=np.asarray([np.rint(DEN*mix(times,t,dirs)).astype(np.int64) for t in ts])
    # Endpoint locks constrain the differential. All final signed witnesses use actual positions.
    qh=points((49,55),.619);HH=reference(K0,f,tau,kt,mc,qh,root,Astar,BA)[0]
    raw=np.unique(np.vstack((points((49,55),.771),x)),axis=0);BB=Basis(raw,*SH,2)
    test=np.unique(np.r_[times,ts[::5],(np.arange(68)+.43)/68,1.]);part=np.unique(np.r_[hit[::3],np.linspace(0,1,27),tau])
    hg=(43,47);bh=Basis(points(hg),*SH,1);target=invariants(Pstar,hg,bh);gs=gauss10();frozen=moments(I(K0[0]/DEN),gs,2)
    rec=[];allp=[]
    for hstep in (0,8,24,56,112,176,256):
        cand=K+(hstep*increment+128)//256;dn,dd=direct_diameter(cand[0]);D=arb(int(dn))/int(dd)
        rr=dn/(10*dd)*np.sqrt(Astar/area_and_gradient(cand[0]/DEN,BA));vv=[]
        for t in test:
            P=mix(ts,t,cand)/DEN;s=np.sqrt(Astar/area_and_gradient(P,BA));y,J=mapped(qh,t,f,c,ix,u)
            T=s*(J@Basis(y,*SH,1).jets(P)[:,1:3])
            W=s*BB.jets(P);G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
            st=Stage(W,None,raw,raw,G,np.zeros((*TARGET,3)),rr,fun)
            vv.append([*range0(T@T.swapaxes(1,2),HH),*st.price[2:]])
        vv=np.asarray(vv);allp.append(vv);lo,hi=vv[:,0].min(),vv[:,1].max();e=max(1.-lo,hi-1.)
        hf=np.array([invariants(mix(ts,t,cand)/DEN,hg,bh) for t in part])
        debt=np.max(abs(hf-target),axis=0)
        a=moments(I(cand[0]/DEN),gs,2);b=moments(I(cand[-1]/DEN),gs,2)
        sl=(a[0]/b[1]).sqrt().lower();su=(a[1]/b[0]).sqrt().upper()
        sg,labels=signed(cand,f,c,ix,list(u['layers']),sl,su,D,old['motion_weights'])
        ab=(arb(motion_interval(cand,old['motion_weights'],f['registered_shift'][-1],sl,su,D)[2])*(frozen[0]/a[1]).sqrt()).lower()
        geom=vv[:,2:].max(0);Dphys=D*(frozen[1]/a[0]).sqrt()
        item=dict(step=hstep,spectrum=[float(lo),float(hi)],metric=float(e),geometry=geom.tolist(),intrinsic=debt.tolist(),
                  raw_D=[int(dn),int(dd)],physical_D_bound=str(Dphys.upper()),signed=sg,labels=labels,image_motion_lower=str(ab))
        rec.append(item);print('complete world space true nonlinear fixed target trial',item,flush=True)
    base=rec[0]
    def merit(z):
        return z['metric']+35*max(0.,max(z['geometry'])-.997)+1.3*max(np.array(z['intrinsic'])*[1,1,2,2,2])
    ok=[i for i,z in enumerate(rec) if min(z['signed'])>.301 and arb(z['image_motion_lower'])>0 and
        max(z['geometry'])<=max(.9985,max(base['geometry'])-2.e-5) and
        z['intrinsic'][2]<=base['intrinsic'][2]+.00005 and
        z['metric']<=base['metric']+.00001]
    sel=min([0,*ok],key=lambda i:merit(rec[i]));kind='simultaneous' if sel else 'parent'
    if not sel and (geo.get('strict_obstruction') or max(base['geometry'])>=1.):
        repair=[i for i,z in enumerate(rec[1:],1) if min(z['signed'])>.301 and arb(z['image_motion_lower'])>0
                and max(z['geometry'])<max(base['geometry'])-.00003 and z['metric']<base['metric']+.012
                and z['intrinsic'][2]<base['intrinsic'][2]+.001]
        if repair:
            sel=min(repair,key=lambda i:max(rec[i]['geometry']));kind='geometry-first'
    step=rec[sel]['step'];inc=(step*increment+128)//256
    pos=positive_area_every_time(dict(controls=K+inc,denominator=DEN))
    np.savez_compressed(o/'all_cartesian_control_shape_update_of_the_actual_five_clock_fixed_reference_movie.npz',
                        increment=inc,unit_control_update=increment,work=times,held=test,tested_steps=[z['step'] for z in rec],prices=allp,
                        diagnoses=diagnostics,selected=sel)
    report(o,'whole_spline_space_sobolev_world_correction_with_current_intrinsic_geometry_and_signed_motion_constraints.json',
           dict(world_variables=3*N,material_torus_shape=SH,time_controls=len(times),target_time=tau,
                parent_strict_obstruction=geo.get('strict_obstruction'),selection=kind,positive_area=str(pos),trials=rec,selected=sel))
if __name__=='__main__':main()
