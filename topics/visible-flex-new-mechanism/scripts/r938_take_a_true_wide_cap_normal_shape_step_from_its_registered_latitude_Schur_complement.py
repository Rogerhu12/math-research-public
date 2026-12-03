"""Change the frozen c5b2 physical cap in a smooth ambient normal-derived space.

Only read saved Cartesian positions and their six jets. Take one new tangent
program on the middle layout, then evaluate exactly the same new ambient map
and material longitude rule on all three native position layouts.
"""
import argparse
import json
import time
import traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_separate_the_two_real_axis_peaks_and_take_one_clamped_physical_Hermite_step as old

A=.30131541102249393
B=.326517005228893+.42
TOTAL=old.TOTAL
END=TOTAL-.13
PAIR=np.array([[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]])
DOT=old.DOT
NORM=old.NORM
def transition(x):
    a=np.clip(x,0,1)
    return old.smooth(x),np.where((x>0)&(x<1),30*a*a*(1-a)**2,0.)
def blend(t):
    x,dx=transition((t-A)/.14);y,dy=transition((TOTAL-t)/.18)
    return x*y,dx*y/.14-x*dy/.18

def finite_info(a,t,u,maximum=True):
    i,j=np.unravel_index((np.argmax if maximum else np.argmin)(a),a.shape)
    return dict(value=float(a[i,j]),t=float(t[i]),u=float(u[j]),index=[int(i),int(j)])

def schur(P,d,full=False):
    X,T,U,TT,TU,UU=P['j'];G=DOT(U,U);F=DOT(U,T);h=np.sqrt(G)
    q=F/G;V=T-q[...,None]*U;S=DOT(V,V)
    n=P['N'];bv=DOT(n,TT-2*q[...,None]*TU+(q*q)[...,None]*UU)
    curve=(UU-U*(DOT(U,UU)/G)[...,None])/G[...,None]
    transport=DOT(V,curve)
    if not full:return S,bv,transport
    t=d['t'];u=d['u'];hmax=S.max(axis=1);hmin=S.min(axis=1)
    ii=int(np.argmax((hmax-hmin)/(hmax+hmin)));jj=int(S[ii].argmax());kk=int(S[ii].argmin())
    out=dict(necessary_common_eps=float(((hmax-hmin)/(hmax+hmin))[ii]),
             necessary_ordered_phase=float((hmax/hmin-1).max()),
             material=[float(t[ii]),float(u[jj]),float(u[kk])],S_pair=[float(hmax[ii]),float(hmin[ii])],
             normal_second_form_pair=[float(bv[ii,jj]),float(bv[ii,kk])],
             arclength_shear_source_oscillation=float(np.ptp(transport,axis=1).max()))
    worst=(-1,None);acc=(-1,None);singular=0
    eps=1e-6
    for i in range(len(t)):
        num=np.maximum(0,(1-eps)*S[i,:,None]-(1+eps)*S[i,None,:])
        den=2*((1-eps)*abs(bv[i,:,None])+(1+eps)*abs(bv[i,None,:]))
        singular+=int(np.sum((den==0)&(num>0)))
        m=np.divide(num,den,out=np.zeros_like(num),where=den>0);j,k=np.unravel_index(m.argmax(),m.shape)
        if m[j,k]>worst[0]:worst=(float(m[j,k]),[float(t[i]),float(u[j]),float(u[k]),float(bv[i,j]),float(bv[i,k])])
        if t[i]>A+1e-9:
            y=2*m[j,k]/(t[i]-A)**2
            if y>acc[0]:acc=(float(y),[float(t[i]),float(u[j]),float(u[k])])
    out.update(linear_scalar_normal_size=worst,linear_scalar_clamped_acceleration=acc,uncontrollable_zero_denominator_pairs=singular)
    return out

def registration(P,d,eta):
    # One and the same rule at all t and all layouts: use 48 fixed labels,
    # an even positive squared Fejer kernel of degree 22 and real speed.
    t,u,p=d['t'],d['u'],d['p'];nu=len(u)
    if nu%48 or np.max(abs(u-2*np.pi*np.arange(nu)/nu))>1e-13:raise ValueError('Expected all 48 fixed material labels')
    ids=np.arange(0,nu,nu//48);T,U,TU=P['j'][1],P['j'][2],P['j'][4]
    h=NORM(U[:,ids]);ht=DOT(U[:,ids],TU[:,ids])/h
    P0=h.mean(axis=1);P1=ht.mean(axis=1)
    k=np.arange(2,23,2);v=1-abs(np.arange(-11,12))/12
    weight=np.convolve(v,v);weight=weight[22+k]/weight[22]
    f=np.fft.rfft(h,axis=1).real[:,k]*(2/48)*weight
    ft=np.fft.rfft(ht,axis=1).real[:,k]*(2/48)*weight
    cc=f/P0[:,None];ct=ft/P0[:,None]-cc*(P1/P0)[:,None]
    ang=k[:,None]*u;X=cc@(np.sin(ang)/k[:,None])
    g,_=blend(t)
    left,dl=transition((t-A)/.14);right,dr=transition((TOTAL-.07-t)/.17)
    gate=left*right;gt=dl*right/.14-left*dr/.17
    xu=1+eta*gate[:,None]*(cc@np.cos(ang))
    xt=eta*(gt[:,None]*X+gate[:,None]*(ct@(np.sin(ang)/k[:,None])))
    xi=u[None]+eta*gate[:,None]*X
    # Positivity also holds between nodes: reflection and half-turn averaging
    # of the squared Fejer convolution retains a convex mean of positive speeds.
    lower=(1-eta*gate)+eta*gate*h.min(axis=1)/P0
    if np.any(xu<lower[:,None]-2e-12) or np.min(lower)<=0:raise ValueError('Lost the common longitude diffeomorphism')
    Tn=T-(xt/xu)[...,None]*U;Un=U/xu[...,None]/p[:,None,None]
    E,F,G=DOT(Tn,Tn),DOT(Tn,Un),DOT(Un,Un)
    w=xu[:,ids]/xu[:,ids].sum(axis=1)[:,None]
    la=1+g*(np.sum(w*E[:,ids],axis=1)-1);ra=1+g*(np.sum(w*G[:,ids],axis=1)-1)
    M=np.stack((E/la[:,None]-1,F/np.sqrt(la*ra)[:,None],G/ra[:,None]-1),axis=-1)
    gram=np.stack((E,F,G),axis=-1);op=(abs(M[...,0]+M[...,2])+np.hypot(M[...,0]-M[...,2],2*M[...,1]))/2
    return dict(gram=gram,M=M,op=op,common=float(op.max()),xi=xi,xi_t=xt,xi_u=xu,
                positive_all_angle_floor=float(lower.min()),la=la,ra=ra,traces=np.stack((Tn,Un)))

def support(P,r):
    X=P['X'][...,:2];Nh=P['N'][...,:2];rho2=DOT(Nh,Nh)
    return DOT(X,Nh)-r*rho2,rho2

def projection_space(d,P,eta):
    # Four actual families of normal target, each separated into three smooth
    # radial zones. Their ambient C2 approximations, not f times an interpolated
    # normal, are the functions actually added. Both protected ends keep all jets.
    t,u=d['t'],d['u'];S,bv,_=schur(P,d)
    ridge=.35;weights=1/(4*bv*bv+ridge**2);smean=np.sum(weights*S,axis=1)/weights.sum(axis=1)
    f1=np.clip(2*bv*(S-smean[:,None])*weights,-.04,.04)
    reg=registration(P,d,eta);M=reg['M']
    T,U=P['j'][1],P['j'][2];n=P['N'];tt,tu,uu=P['j'][3:]
    tr=reg['xi_t']/reg['xi_u'];f=reg['xi_u']*d['p'][:,None]
    h=np.stack((DOT(n,tt-2*tr[...,None]*tu+(tr**2)[...,None]*uu)/reg['la'][:,None],
                DOT(n,tu-tr[...,None]*uu)/f/np.sqrt(reg['la']*reg['ra'])[:,None],
                DOT(n,uu)/f**2/reg['ra'][:,None]),axis=-1)
    mm=np.array([1.,2.,1.])
    # This second predictor holds the chosen coordinates/common radii fixed;
    # the actual subsequent map/gauge/metric is evaluated anew in every trial.
    f2=np.clip(2*np.sum(mm*h*M,axis=-1)/(4*np.sum(mm*h*h,axis=-1)+ridge**2),-.04,.04)
    f3=.008*np.clip((P['k']-2.85)/.7,0,1)*(P['kp']+P['km'])/4
    H,n2=support(P,.30)
    f4=np.clip((.012-H)/np.maximum(n2,.08),0,.018)*old.smooth(n2/.15)
    g1=old.smooth((t-.46)/.22);g2=old.smooth((t-.78)/.35)
    zones=[1-g1,g1-g2,g2];targets=[];names=[]
    for lab,field in zip(('Schur','full metric','mean curvature','horizontal support'),(f1,f2,f3,f4),strict=True):
        for i,z in enumerate(zones):
            targets.append(field[...,None]*n*z[:,None,None]);names.append(lab+' '+str(i))
    # Four repeated endpoint knots plus zero first/last three spline controls
    # impose exact position/tangent/acceleration clamps at A and END.
    knots=np.r_[[A]*4,np.linspace(A,END,32)[1:-1],[END]*4]
    nb=len(knots)-4;model=BSpline(knots,np.eye(nb),3,extrapolate=False)
    z=np.clip(t,A,END);active=((t>=A)&(t<=END));use=np.arange(3,nb-3)
    B0=model(z)[:,use]*active[:,None];B1=model(z,1)[:,use]*active[:,None];B2=model(z,2)[:,use]*active[:,None]
    wt=np.gradient(t);wt*=active;W=np.sqrt(wt)[:,None]
    modes=np.arange(0,26);out=np.zeros((len(targets),3,len(modes),nb))
    native=np.fft.rfft(np.asarray(targets),axis=2)/len(u)
    for axis in range(3):
        for k in modes:
            if (axis<2 and k%2==0) or (axis==2 and k%2!=0):continue
            val=native[:,:,k,axis]
            val=(-val.imag if axis==1 else val.real)*(2 if k else 1)
            Z=np.vstack((W*B0,.032**2*W*B2,.028*W*B1,.04**2*k*k*W*B0,1e-8*np.eye(len(use))))
            rhs=np.vstack((W*val.T,np.zeros((3*len(t)+len(use),len(targets)))))
            fit=np.linalg.lstsq(Z,rhs,rcond=1e-11)[0].T
            for j in range(len(targets)):out[j,axis,k,use]=fit[j]
    return knots,out,names

def displacements(d,knots,coeff):
    t,u=d['t'],d['u'];nb=coeff.shape[-1];m=np.arange(coeff.shape[2])
    model=BSpline(knots,np.eye(nb),3,extrapolate=False);x=np.clip(t,A,END)
    active=((t>A)&(t<END))[:,None];buf=np.empty((len(coeff),6,len(t),len(u),3))
    for jet,(a,b) in enumerate(PAIR):
        T=model(x,int(a))*active
        for ax in range(3):
            L=np.cos(m[:,None]*u+(0 if ax!=1 else -np.pi/2)+b*np.pi/2)*(m**int(b))[:,None]
            buf[:,jet,:,:,ax]=np.einsum('jrk,tk,ru->jtu',coeff[:,ax],T,L,optimize=True)
    return buf
def correction_audit(knots,coef,control):
    # Differentiate the *position correction* alone by independent centered
    # differences at generic interior sites, before adding the archived map.
    c=np.einsum('i,ijkl->jkl',control,coef,optimize=True)[None]
    t=np.r_[A+.018,A+.109,.59,.734,.90,1.22,END-.041];u=np.r_[.041,.197,.652,1.31]
    def jets(s,x):return displacements(dict(t=s,u=x),knots,c)[0]
    base=jets(t,u);out=[]
    for h in (2e-4,1e-4):
        rt=[jets(t+step*h,u)[0] for step in (-2,-1,1,2)]
        ru=[jets(t,u+step*h)[0] for step in (-2,-1,1,2)]
        def d1(q):return (q[0]-8*q[1]+8*q[2]-q[3])/(12*h)
        def d2(q):return (-q[0]+16*q[1]-30*base[0]+16*q[2]-q[3])/(12*h*h)
        mixed=(jets(t+h,u+h)[0]-jets(t+h,u-h)[0]-jets(t-h,u+h)[0]+jets(t-h,u-h)[0])/(4*h*h)
        out.append(dict(step=h,five_max=[float(NORM(v-w).max()) for v,w in zip((d1(rt),d1(ru),d2(rt),mixed,d2(ru)),base[1:],strict=True)]))
    return out

def geometry(d,pre,P,pole_k,with_chords=True):
    i,j=np.unravel_index(P['k'].argmax(),P['k'].shape)
    k=max(float(P['k'][i,j]),pre['sampled_k'],pole_k)
    D=2*max(float(NORM(d['pole'])),float(NORM(pre['j'][0]).max()),float(NORM(P['X']).max()))
    r=D/10;H,n2=support(P,r)
    out=dict(D_sample=D,true_curvature=k,curvature_product=r*k,pole_k=pole_k,
             curvature_witness=finite_info(P['k'],d['t'],d['u']),support_witness=finite_info(H,d['t'],d['u'],False),
             min_horizontal_normal_squared=float(n2.min()),nonpositive_support=int(np.sum(H<=0)),
             pole_height_interval=float(2*d['pole'][2]),protected_curvature=pre['sampled_k'],
             protected_support=float((pre['support0']-r*pre['nh2']).min()))
    if with_chords:
        X,N,_=old.cloud(pre,d,P,48,32);_,R,pair,dup=old.pairs(X,N,1)
        out.update(finite_tangent_ball=R,radius_ratio=R/D,chord_indices=pair,duplicate=dup,
                   geometric_budget=max(r*k,r/R),waist_displacement_lower_over_sampled_D=pre['motion']/D,
                   continuous_complete_reach=False)
    return out

def read(d,pre,P,eta,pole_k):
    R=registration(P,d,eta);ph,loc,lb=old.true_pair(R['gram'])
    ix,iu,iv=loc
    out=geometry(d,pre,P,pole_k)
    out.update(eta=eta,common=R['common'],common_witness=finite_info(R['op'],d['t'],d['u']),
               actual_ordered_phase=ph,phase_witness=[float(d['t'][ix]),float(R['xi'][ix,iu]),float(R['xi'][ix,iv])],
               fixed_grid_common_necessity=lb,longitude_floor=R['positive_all_angle_floor'],
               Schur=schur(P,d,True),continuous_complete_Gram=False)
    return out,R

def top(a,n):
    f=np.ravel(a);ix=np.argpartition(f,-min(n,len(f)))[-min(n,len(f)):]
    return np.unravel_index(ix,a.shape)
def vecw(v):return np.stack((v[...,0]**2,2*v[...,0]*v[...,1],v[...,1]**2),axis=-1)
def rows(d,pre,P,eta,pole_k):
    R=registration(P,d,eta);G=old.matrix_entries(R['gram'])
    Z=np.linalg.inv(np.linalg.cholesky(G));active=[]
    for t in range(len(G)):
        e,V=np.linalg.eigh(Z[t,:,None]@G[t,None]@np.swapaxes(Z[t],-1,-2)[:,None])
        val=e[...,-1];i,j=top(val,5)
        v=np.einsum('nji,nj->ni',Z[t,i],V[i,j,:,-1])
        active.extend((float(val[a,b]),t,int(a),int(b),vecw(q)) for a,b,q in zip(i,j,v,strict=True))
    active.sort(key=lambda z:-z[0]);active=active[:150]
    pa=np.array([v[:4] for v in active]);lam=pa[:,0];tx,ix,jx=pa[:,1:].astype(int).T;pw=np.stack([z[4] for z in active])
    gm=old.matrix_entries(R['M']);eig,ev=np.linalg.eigh(gm)
    mi,mj,mk=top(abs(eig),210);ms=np.sign(eig[mi,mj,mk]);mw=vecw(ev[mi,mj,:,mk])
    hp=old.matrix_entries(P['h']);gc=old.matrix_entries(P['g']);zc=np.linalg.inv(np.linalg.cholesky(gc))
    kap,kv=np.linalg.eigh(zc@hp@np.swapaxes(zc,-1,-2));ki,kj,kk=top(abs(kap),240)
    kv=np.einsum('nji,nj->ni',zc[ki,kj],kv[ki,kj,:,kk]);kw=vecw(kv);ks=np.sign(kap[ki,kj,kk])
    H,n2=support(P,.30);bi,bj=top(-H,180)
    X,N,_=old.cloud(pre,d,P,48,32);pair,_,_,_=old.pairs(X,N,150);pi,pj=pair.T
    def rowval(Q):
        RG=registration(Q,d,eta);geo=geometry(d,pre,Q,pole_k,with_chords=False);rr=geo['D_sample']/10
        H,_=support(Q,rr)
        q=RG['gram'];vv=DOT(pw,q[tx,jx])/DOT(pw,q[tx,ix])-1
        vg=ms*DOT(mw,RG['M'][mi,mj]);vk=rr*ks*DOT(kw,Q['h'][ki,kj])/DOT(kw,Q['g'][ki,kj])-1
        pts,normal,_=old.cloud(pre,d,Q,48,32);dd=pts[pj]-pts[pi]
        chord=2*rr*abs(DOT(dd,normal[pi]))/DOT(dd,dd)-1
        return np.r_[vv,vg,vk,chord,-H[bi,bj],geo['D_sample']-3.1]
    vals=rowval(P)
    groups=['phase']*len(lam)+['common']*len(mw)+['focal']*len(kw)+['chord']*len(pi)+['support']*len(bi)+['diameter']
    keys=np.array(groups);geometry_scale=max(.02,float(np.max(vals[np.isin(keys,['focal','chord'])])))
    den={'phase':max(.01,float(max(vals[keys=='phase']))),'common':max(.005,float(max(vals[keys=='common']))),
         'focal':geometry_scale,'chord':geometry_scale,'support':max(.015,float(max(vals[keys=='support']))),'diameter':.12}
    return rowval,vals,np.array([den[k] for k in keys]),keys

def proposal(d,pre,P,bank,eta,pk):
    fn,base,scales,keys=rows(d,pre,P,eta,pk)
    mid=1e-4;der=[];err=[]
    for v in bank:
        a=fn(old.physical(d,P['j']+mid*v));b=fn(old.physical(d,P['j']-mid*v))
        der.append((a-b)/(2*mid));err.append(float(np.max(abs(a+b-2*base))))
    J=np.stack(der,axis=1);n=len(bank);I=np.eye(n);zero=np.zeros(n)
    A0=np.c_[J,np.zeros_like(J),-scales]
    A1=np.r_[np.c_[I,-I,zero],np.c_[-I,-I,zero],np.r_[zero,np.ones(n),0.][None]]
    rhs=np.r_[-base,np.zeros(2*n),4.0]
    sol=linprog(np.r_[zero,1e-6*np.ones(n),1.],A_ub=np.r_[A0,A1],b_ub=rhs,
         bounds=[(-1.5,1.5)]*n+[(0,1.5)]*n+[(0,None)],method='highs')
    if not sol.success:raise ValueError('Directional physical program '+sol.message)
    return sol.x[:n],dict(J=J,base=base,scales=scales,groups=keys,response_step=mid,
                        symmetric_second_differences=np.array(err),predicted_epigraph=sol.x[-1])
def score(q,ref):
    # The actual maximum of the focal and all sampled normal-chord violations
    # is one geometry constraint. A secondary geometry reading may increase.
    den=np.maximum([ref['common'],ref['actual_ordered_phase'],ref['geometric_budget']-1],[1e-4,1e-4,.01])
    v=np.maximum([q['common'],q['actual_ordered_phase'],q['geometric_budget']-1],0)/den
    return float(.60*v.mean()+.40*v.max()+8*max(0.,q['D_sample']-3.1))
def brief(q):
    return {k:q[k] for k in ('eta','common','actual_ordered_phase','D_sample','true_curvature','geometric_budget','radius_ratio','support_witness')}
def prepare(a,cfg):
    p=cfg['parent'];c=cfg['early_parent']
    h=json.loads(old.checked(a.parent,p['summary']).read_bytes());s=json.loads(old.checked(a.early,c['summary']).read_bytes())
    if s['frozen']!=c['frozen'] or [z['data'] for z in s['held']]!=c['maps']:raise ValueError('Wrong complete early-cap result')
    with np.load(old.checked(a.early,c['frozen']),allow_pickle=False) as z:
        if str(z['prefix_sha256'])!=p['moment_sha256'] or str(z['frozen_far_cap_sha256'])!=p['frozen']['sha256']:raise ValueError('Wrong original surface')
    pre=old.original(old.checked(a.parent,h['prefix_native_fields']))
    if len(pre['t'])!=75 or pre['t'][68]!=A:raise ValueError('Different protected meridian')
    for k in ('t','clock','radius','p'):pre[k]=pre[k][:69]
    pre['j']=pre['j'][:,:69];q=old.physical(pre,pre['j'],protected=True);pre['sampled_k']=float(q['k'].max())
    pre['nh2']=DOT(q['N'][...,:2],q['N'][...,:2]);pre['support0']=DOT(q['X'][...,:2],q['N'][...,:2])
    n=len(pre['u']);x=pre['j'][0,0]
    if n%4:raise ValueError('Missing quarter waist labels')
    pre['motion']=abs(NORM(x[0]-x[n//2])-NORM(x[n//4]-x[3*n//4]))/2
    data=[old.original(old.checked(a.early,f)) for f in c['maps']];pk=[float(z['pole_k']) for z in s['held']]
    if any(z['t'][0]!=A or len(z['u'])%48 for z in data):raise ValueError('Different native exterior layout')
    return data,pre,pk

def main():
    ap=argparse.ArgumentParser()
    for name in ('config','early','parent','out'):ap.add_argument('--'+name,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True);tic=time.monotonic_ns()
    doc=dict(status='entered',old_fits=0,old_PDE=0,old_acceleration_programs=0,protected_until=A,
             original_common_prefix_bound=2.667713731486599e-7,held=[],line=[],scoped_to_finite_shapes_and_gauges=True)
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic;old.save_json(out/'summary.json',doc)
    save()
    try:
        data,pre,pk=prepare(a,cfg);d=data[1];P=old.physical(d,d['j'])
        init=[read(d,pre,P,e,pk[1])[0] for e in (0.,.5,1.)]
        # Eta starts with a real tested material registration, independent of the later physical step.
        ref=init[0];j=min(range(len(init)),key=lambda j:score(init[j],ref));eta=init[j]['eta']
        doc['unmodified_middle']=init;doc['initial_normal_witness']=schur(P,d,True);save()
        knots,coef,names=projection_space(d,P,eta);bank=displacements(d,knots,coef);n=len(coef)
        doc['new_spaces']=old.save_npz(out/'one-physical-normal-space.npz',knots=knots,coefficients=coef,names=np.array(names))
        save()
        delta,plan=proposal(d,pre,P,bank,eta,pk[1]);doc['new_plan']=old.save_npz(out/'one-physical-normal-plan.npz',delta=delta,**plan);save()
        selected=(score(init[j],ref),np.zeros(n),eta);alternative=None
        # Test the unprojected Schur prediction only through its actual ambient projection.
        # Use the three disjoint-direction tapers jointly. Test the full constrained direction too.
        seed=np.zeros(n);seed[:3]=1
        for name,way in [('Schur projection',seed),('coupled finite direction',delta)]:
            for f in (.125,.25,.5,1.):
                v=f*way
                try:
                    Q=old.physical(d,d['j']+np.einsum('i,i...->...',v,bank,optimize=True))
                    for e in (0.,.5,1.):
                        diag,_=read(d,pre,Q,e,pk[1]);val=score(diag,ref)
                        doc['line'].append(dict(direction=name,fraction=f,score=val,**brief(diag)))
                        if not diag['duplicate'] and np.any(v):
                            if alternative is None or val<alternative[0]:alternative=(val,v.copy(),e)
                            if val<selected[0]-1e-9:selected=(val,v.copy(),e)
                except (ArithmeticError,ValueError) as exc:doc['line'].append(dict(direction=name,fraction=f,failure=str(exc)))
                save()
        val,control,eta=selected;doc['accepted']=dict(score=val,eta=eta,coefficients=control.tolist(),nonzero=bool(np.any(control)))
        doc['state']=old.save_npz(out/'selected-physical-normal-step.npz',knots=knots,cartesian_angular_Bsplines=coef,
            coefficients=control,eta=eta,names=np.array(names),parent=np.array(cfg['early_parent']['frozen']['sha256']))
        doc['correction_position_derivative_audit']=correction_audit(knots,coef,control)
        if alternative is not None:
            alt_score,alt_mode,alt_eta=alternative
            doc['best_nonzero']=dict(score=alt_score,eta=alt_eta,coefficients=alt_mode.tolist())
        save();del bank
        for lev,d in enumerate(data):
            bank=displacements(d,knots,coef);plus=np.einsum('i,i...->...',control,bank,optimize=True)
            Q=old.physical(d,d['j']+plus);diag,R=read(d,pre,Q,eta,pk[lev]);raw=schur(old.physical(d,d['j']),d,True)
            diag.update(unchanged_material_shape_Schur=raw,max_true_movement=float(NORM(plus[0]).max()),
                 protected_rim_six_delta=[float(NORM(z).max()) for z in plus[:,0]])
            # X through Xuu use original labels; the archived xi,xi_t,xi_u give the
            # same physical map's relabelled first form. No invented relabelled second jets.
            diag['data']=old.save_npz(out/f'new-whole-Schur-position-{lev}.npz',t=d['t'],u=d['u'],p=d['p'][None],
               pole=d['pole'],X=Q['j'][0],Xt=Q['j'][1],Xu=Q['j'][2],Xtt=Q['j'][3],Xtu=Q['j'][4],Xuu=Q['j'][5],
               xi=R['xi'],xi_t=R['xi_t'],xi_u=R['xi_u'],g_in_registered_labels=R['gram'],
               clock_squared=R['la'],radius_squared=R['ra']*d['p']**2)
            if not np.any(control) and alternative is not None:
                other=old.physical(d,d['j']+np.einsum('i,i...->...',alternative[1],bank,optimize=True))
                v,r=read(d,pre,other,alternative[2],pk[lev])
                v['field']=old.save_npz(out/f'nonzero-Schur-whole-map-{lev}.npz',t=d['t'],u=d['u'],jets=other['j'],
                    xi=r['xi'],xi_t=r['xi_t'],xi_u=r['xi_u'],clock_squared=r['la'],radius_squared=r['ra']*d['p']**2)
                diag['best_nonzero_alternative']=v
            doc['held'].append(diag);save();del bank
        doc['status']='completed the physical normal-derived step and three material registrations';save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
