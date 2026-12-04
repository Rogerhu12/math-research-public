"""Select one actual pole height and meridian length from the entire frozen shoulder and its two planar mirrors."""
import json,sys,time,traceback
from fractions import Fraction
from math import comb
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r938_register_the_actual_single_shoulder_input_and_compute_the_complete_free_polar_disk as paid

d=paid.d
TAU=2*np.pi
def length(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(length(a)[:,None],1e-14)
def dot(a,b):return np.sum(a*b,axis=-1)
def du(a):
    n=len(a);k=np.arange(n//2+1,dtype=float);k[-1]=0.
    return np.fft.irfft(np.fft.rfft(a,axis=0)*(1j*k).reshape((-1,)+(1,)*(a.ndim-1)),n=n,axis=0)
def native_tangents(F,X,N,u):
    D=F.ruling;beta=D.Q[:,1]/(D.p0*D.Q[:,0]);db=du(beta);px,T,e=[D.Q[:,i:i+3] for i in (2,5,8)]
    p=D.p0+D.v*F.d;a=D.p0/p;delta=(1-a)*(1+a);z=np.sqrt(1+delta*beta**2);s=p*delta/(D.v*(z+a))
    ds=-s*delta*beta*db/(z*(z+a))
    V=T-beta[:,None]*e;Vt=du(T)-db[:,None]*e-beta[:,None]*du(e)
    xt=du(px)+ds[:,None]*V+s[:,None]*Vt
    tan=-unit(np.cross(N,unit(xt)))
    ix=np.linspace(23,len(u)-7,35,dtype=int);tr=F.true(0.,u[ix])
    diff=float(max(length(tan[ix]+unit(tr[1,0]))))
    if diff>3e-6 or max(length(px+s[:,None]*V-X))>2e-10:raise ValueError('Original native rim or orientation has changed')
    return tan,diff
def caploss(angle,budget,B):
    used=np.minimum(budget,angle/B)
    return used-(np.sin(angle)-np.sin(angle-used*B))/B
def circle_test(X,T,u,H,B,phase):
    ray=np.column_stack((np.cos(u+phase),np.sin(u+phase),0*u));delta=X-np.array([0.,0.,H])
    chord=length(delta);w0=unit(delta);ez=np.zeros_like(X);ez[:,2]=1
    vectors=[w0,ray,T,-ez,unit(ray+T)]
    for v in (ray,T,ray+T,ez):
        tang=v-dot(v,w0)[:,None]*w0
        for factor in (-.8,-.36,.36,.8):vectors.append(unit(w0+factor*tang))
    W=np.stack(vectors);W=np.where((np.linalg.norm(W,axis=2)<.99)[:,:,None],w0[None,:,:],W);a=np.arccos(np.clip(np.einsum('kij,ij->ki',W,ray),-1,1))
    b=np.arccos(np.clip(np.einsum('kij,ij->ki',W,T),-1,1))
    proj=np.einsum('kij,ij->ki',W,delta)
    L=chord.copy()
    for _ in range(4):
        t=np.clip((L[None,:]+(a-b)/B)/2,0,L[None,:]);required=proj+caploss(a,t,B)+caploss(b,L[None,:]-t,B)
        L=np.maximum(L,np.max(required,axis=0))
    im=int(np.argmax(L));j=int(np.argmax(required[:,im]));ic=int(np.argmax(chord))
    return dict(minimum_length=float(L[im]),chord_max=float(chord[ic]),chord_index=ic,turn_index=im,
        u=float(u[im]),axis=W[j,im].tolist(),endpoint_angles=[float(a[j,im]),float(b[j,im])],
        endpoint_tangents=[ray[im].tolist(),T[im].tolist()])
def mirror_read(F):
    u=np.array([0.,np.pi/2]);W=F.true(0.,u);out=-unit(W[1,0]);r=np.column_stack((np.cos(u),np.sin(u),0*u));side=np.cross(r,[0.,0.,1.])
    return dict(radial=dot(W[0,0],r),height=W[0,0,:,2],radial_tangent=dot(out,r),down_tangent=-out[:,2],
        maximum_out_of_plane=float(max(max(abs(dot(W[0,0],side))),max(abs(dot(out,side))))))
def mirror_margin(m,H,L,B,phase):
    sign=1 if phase==0 else -1;values=[];branches=[]
    for j in range(2):
        theta=float(np.arctan2(m['down_tangent'][j],sign*m['radial_tangent'][j])%TAU)
        disp=np.array([sign*m['radial'][j],H-m['height'][j]])
        best=-1e6;which=None
        for n in range(int(B*L/TAU)+1):
            turn=theta+TAU*n;left=L-turn/B
            q=np.array([np.sin(turn),1-np.cos(turn)])/B;remaining=disp-q
            margin=min(left,left-length(remaining))
            if turn<TAU:
                middle=np.array([np.cos(turn/2),np.sin(turn/2)])
                margin=min(margin,float(middle@remaining-left*np.cos(turn/2)))
            if margin>best:best=margin;which=turn
        values.append(float(best));branches.append(float(which))
    return values,branches
def reshape(F,c,H,L,B):
    # The two exact radius moments are linear in the Bernstein coefficients at any proposed length.
    R=L-F.collar;q=F.degree;ks=F.coeff(c);w=np.array([sum(F.Bern[j,i]/(2*j+3) for j in range(q+1)) for i in range(q+1)])
    eye=np.eye(q+1);A=np.vstack((np.column_stack((eye,-np.ones(q+1))),np.column_stack((-eye,-np.ones(q+1)))))
    E=np.column_stack((np.vstack((np.ones(q+1),w)),[0.,0.]))
    limits=[(F.opt['minimum_k0'],B*B*R*F.pj)]+[(0,B*B*R*F.pj)]*(q-1)+[(0,0),(0,None)]
    res=linprog(np.r_[np.zeros(q+1),1.],A_ub=A,b_ub=np.r_[ks,-ks],A_eq=E,
        b_eq=[2*(q+1)*(1+F.v),F.v+F.pj/R],bounds=limits,method='highs')
    if not res.success:return None
    z=c.copy();z[F.na:-2]=res.x[1:q]-F.kbase[1:q]
    # Choose the stored dyadic control on the nonnegative side of an exact zero.
    actual=F.coeff(z)
    for j in range(1,q):
        if actual[j]<0:z[F.na+j-1]=np.nextafter(z[F.na+j-1],np.inf)
    z[-1]=H-F.opt['initial_pole_height']
    cert=paid.exact_clock(F,z)
    if abs(F.clock(z,[0])[0]-R)>2e-9 or cert['K_upper_out']>B*B+1e-7:raise ValueError('Corrected endpoint moment or curvature budget failed')
    return z,cert
def mirror_profile(F,c,mir,H,B,phase,turns,n=160):
    R,P,V,A,K=F.clock(c,np.linspace(0,1,n+1))
    dx=float(R)/n;h=F.collar
    # This lower Darboux bound on each integral of K/B uses Bernstein convexity only.
    k=F.coeff(c);domain=np.linspace(0,1,n+1)**2;vals=[]
    from scipy.interpolate import BPoly
    curve=BPoly(k[:,None],[0.,1.])
    # Pointwise k(z) >= max of each endpoint value minus its global derivative bound times cell width.
    lip=F.degree*np.max(abs(np.diff(k)));kl=np.maximum(0,np.maximum(curve(domain[:-1]),curve(domain[1:]))-lip*np.diff(domain))
    integral=dx*kl/(R**2*B)
    # P/(Rx) <= 1. The following numbers are finite arithmetic proposals, not directed integral bounds.
    lens=np.r_[np.full(n,dx),h];lim=np.r_[integral,0.];s=np.r_[0.,np.cumsum(lens)];I=np.r_[0.,np.cumsum(lim)]
    sign=1 if phase==0 else -1;alpha=TAU*np.arange(96)/96;dirs=np.stack((np.cos(alpha),np.sin(alpha)),axis=1);worst=[]
    for j,turn in enumerate(turns):
        lower=np.maximum(I[:-1],turn-B*(s[-1]-s[:-1]));upper=np.minimum(B*s[1:],turn-(I[-1]-I[1:]))
        if np.any(lower>upper+2e-9):return dict(excess=1+float(np.max(lower-upper)),turn_budget_failed=True)
        upper=np.maximum(lower,upper)
        in_arc=np.ceil((lower[None,:]-alpha[:,None])/TAU)<=np.floor((upper[None,:]-alpha[:,None])/TAU)
        cap=np.where(in_arc,1.,np.maximum(np.cos(lower[None,:]-alpha[:,None]),np.cos(upper[None,:]-alpha[:,None])))
        Delta=np.array([sign*mir['radial'][j],H-mir['height'][j]])
        row=dirs@Delta-cap@lens;ix=int(np.argmax(row));worst.append(dict(excess=float(row[ix]),angle=float(alpha[ix])))
    return dict(excess=max(v['excess'] for v in worst),mirrors=worst)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);opt=cfg['gate']
    start=time.perf_counter_ns();doc=dict(status='entered',new_length_shape_programs=0,old_shape_fits=0,old_worlds=0,old_taper=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(d.old.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(name,v):print(name,json.dumps(d.old.spatial.plain(v),allow_nan=False),flush=True)
    try:
        save();paths={k:tmp/v['name'] for k,v in cfg['input_objects'].items()}
        for key,p in paths.items():
            if paid.info(p)!=cfg['input_objects'][key]:raise ValueError('Changed input '+key)
        with np.load(paths['native']) as z:X,N,u=z['X'],z['N'],z['u']
        with np.load(paths['state']) as z:ruling=paid.NativeRuling.restore(z)
        with np.load(paths['selected']) as z:F=d.Disk(ruling,cfg['disk'],z);c=z['parameters'].copy()
        T,terr=native_tangents(F,X,N,u);mir=mirror_read(F);doc['mirrors']=mir
        if mir['maximum_out_of_plane']>2e-7:raise ValueError('The saved hard mirrors are not planar enough for this candidate selection')
        clock=paid.exact_clock(F,c);Q=Fraction.from_float;oldL=Fraction(clock['R_fraction'])+Q(F.collar)
        H0=Q(float(F.opt['initial_pole_height']+c[-1]));ch=length(X-[0,0,float(H0)]);i=int(np.argmax(ch))
        xyz=[Q(float(v)) for v in X[i]];sq=xyz[0]**2+xyz[1]**2+(xyz[2]-H0)**2
        eps=(sq-oldL**2)/oldL**2
        radius=np.hypot(X[:,0],X[:,1]);root=np.sqrt(np.maximum(0,float(oldL)**2-radius**2))
        top=X[:,2]+root;bottom=X[:,2]-root;it=int(np.argmin(top));ib=int(np.argmax(bottom))
        doc['chord']=dict(pole=float(H0),meridian_length=float(oldL),angles=len(X),native_tangent_comparison=terr,
            height_interval_at_saved_length=[float(bottom[ib]),float(top[it])] if np.max(radius)<=float(oldL) else None,
            upper_station=[it,float(u[it])],maximum_horizontal_radius=float(np.max(radius)),
            witness=dict(index=i,u=float(u[i]),X=X[i],chord=float(ch[i]),length_gap=float(ch[i]-float(oldL)),
            squared_stretch_lower_fraction=str(eps),squared_stretch_lower=float(eps),exceeds_one_ppm=eps>Fraction(1,10**6)))
        emit('FREE_POLE_CHORD',doc['chord']);save()
        lengths=sorted(set([float(oldL)]+list(np.linspace(*opt['length_grid']))))
        heights=sorted(set([float(H0)]+list(np.linspace(*opt['height_grid']))))
        tests=[];candidates=[];oldreads=[];bestwide=None
        mirrorX=X*np.array([1,1,-1]);opp=np.roll(X,len(X)//2,axis=0)
        fixedD=float(max(max(length(opp-X)),max(length(opp-mirrorX))))
        def ceiling(H):return 10/max(fixedD,2*H,float(max(length(mirrorX-[0,0,H]))))
        doc['fixed_rims_diameter_lower']=fixedD
        for H in heights:
            B=ceiling(H)
            for phase in (0.,np.pi):
                read=circle_test(X,T,u,H,B,phase);rows=[]
                for L in lengths:
                    mm,turns=mirror_margin(mir,H,L,B,phase)
                    margin=min(L-read['minimum_length'],min(mm))
                    if bestwide is None or margin>bestwide[0]:bestwide=(margin,H,L,phase,turns)
                    if margin>=opt['minimum_margin']:candidates.append((H,L,phase,turns,margin))
                    if L==float(oldL):oldreads.append([H,phase,margin])
                    rows.append([L,margin])
                tests.append(dict(H=H,phase=phase,necessary_B=B,turn=read,windows=rows))
                if H==float(H0) and phase==0:
                    doc['old_registered']=dict(B=B,turn=read,mirror=mirror_margin(mir,H,float(oldL),B,phase))
        doc.update(sampled_height_lengths=len(heights)*len(lengths)*2,registered_grid_candidates=len(candidates),best_raw=bestwide,
            old_length_best=max(oldreads,key=lambda v:v[2]),sampled=tests)
        emit('FREE_POLE_WINDOWS',{k:doc[k] for k in ('mirrors','fixed_rims_diameter_lower','old_registered','sampled_height_lengths','registered_grid_candidates','best_raw','old_length_best')});save()
        ranked=sorted(candidates,key=lambda v:(0 if abs(v[1]-float(oldL))<1e-12 else 1,
            0 if v[2]==0 else 1,abs(v[0]-opt['target_height'])+abs(v[1]-float(oldL))-.8*v[-1]))
        recs=[]
        # Test the original length first, then distribute the remaining candidates over actual new lengths.
        same=[v for v in ranked if abs(v[1]-float(oldL))<1e-12]
        changed=[v for v in ranked if abs(v[1]-float(oldL))>=1e-12]
        plan=same[:24]+changed[:opt['maximum_clock_trials']]
        for H,L,phase,turns,margin in plan:
            if abs(L-float(oldL))<1e-12:
                z=c.copy();z[-1]=H-F.opt['initial_pole_height'];cert=clock
            else:
                result=reshape(F,c,H,L,ceiling(H));doc['new_length_shape_programs']+=1
                if result is None:continue
                z,cert=result
            prof=mirror_profile(F,z,mir,H,ceiling(H),phase,turns)
            rec=dict(H=H,L=L,phase=phase,necessary_B=ceiling(H),margin=margin,curvature_profile=prof,whole_K_upper=cert['K_upper_out']);recs.append(rec)
            if prof['excess']<-opt['profile_margin']:
                path=out/'selected-meridian-length-and-pole-height-with-registered-terminal-room.npz';F.save(path,z)
                doc['selected']=dict(**rec,clock=cert,state=paid.info(path));break
        doc['profile_tests']=recs;doc['status']='complete'
        doc['scope']='The one-point squared chord comparison is exact for the saved dyadic rim point, pole height and rational metric. The curvature-charge and planar mirror windows use approximate terminal tangents and sampled heights; passing is an admission criterion, not a surface. Their turning assumptions require exact geodesic meridians; only the elementary chord comparison immediately transfers to a single C0 Gram tolerance. Nonplanar or freely rephased pole frames outside the two registered mirror patterns are not excluded.';save()
        emit('FREE_POLE_SELECTED',{k:doc[k] for k in ('new_length_shape_programs','old_length_best','registered_grid_candidates','selected') if k in doc})
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise
    finally:emit('FREE_POLE_END',{k:doc[k] for k in ('status','inner_ns','error') if k in doc})
if __name__=='__main__':main()
