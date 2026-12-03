"""Apply a radius-limited ambient map to one saved wide sphere.

All six derivatives come from one position. The saturated map is strictly
increasing in radius, fixes the certified protected shoulder, and places the
complete mathematical image in the open ball of radius 5r. Its metric, shape
and sample contacts are calculated afresh. Those three diagnostics are finite.
"""
import argparse
import json
import time
import traceback
from pathlib import Path
import numpy as np
from scipy.optimize import lsq_linear
import r938_balance_the_six_actual_Cartesian_ball_proposals_with_real_phase_and_curvature_cuts as cut
from r938_balance_the_six_actual_Cartesian_ball_proposals_with_real_phase_and_curvature_cuts import prev,cap,gn,old,DOT,NORM,A

R0=1.43
LIMITS=(.3005,.3065)
M=4
JETS=gn.JETS
def radial(j,r,m=M):
    """Hermite derivative order X,Xt,Xu,Xtt,Xtu,Xuu."""
    if not (LIMITS[0]-1e-12<=r<=LIMITS[1]+1e-12 and m>=3):raise ValueError('radius/regularity')
    x=j[0];s=NORM(x);safe=np.where(s>R0,s,1.);w=x/safe[...,None]
    d=5*r-R0;q=np.maximum(s-R0,0.)/d
    a=(1+q**m)**(-1/m);b=a**(m+1)
    rho=R0+d*q*a
    c=np.where(s>R0,rho/safe,1.)
    b2=-(m+1)*q**(m-1)*a**(2*m+1)/d
    c1=np.where(s>R0,(b-c)/safe,0.)
    c2=np.where(s>R0,b2/safe-2*c1/safe,0.)
    def mult(f,v):return f[...,None]*v
    dev=[DOT(w,j[k]) for k in (1,2)]
    ret=[mult(c,x)]+[mult(c,j[i+1])+mult(c1*dev[i],x) for i in (0,1)]
    for k,a0,b0 in ((3,0,0),(4,0,1),(5,1,1)):
        i=a0+1;l=b0+1
        sk=DOT(w,j[k])+(DOT(j[i],j[l])-dev[a0]*dev[b0])/safe
        ret.append(mult(c,j[k])+mult(c1*dev[a0],j[l])+mult(c1*dev[b0],j[i])+mult(c1*sk+c2*dev[a0]*dev[b0],x))
    return np.stack(ret)

def product(a,b):
    a0,at,au,att,atu,auu=a;b0,bt,bu,btt,btu,buu=b
    return np.stack([a0*b0,at*b0+a0*bt,au*b0+a0*bu,
                     att*b0+2*at*bt+a0*btt,atu*b0+at*bu+au*bt+a0*btu,auu*b0+2*au*bu+a0*buu])
def ramp(t,a,b):
    z=np.clip((t-a)/(b-a),0.,1.);h=b-a
    return z**3*(10+z*(-15+6*z)),30*z*z*(1-z)**2/h,60*z*(1-z)*(1-2*z)/h**2
def bump(t,cen,w,starts_at_A=False):
    z=(t-A)/w-1. if starts_at_A else (t-cen)/w;f=np.maximum(1-z*z,0.)
    return f**3,-6*z*f*f/w,(-6*f*f+24*z*z*f)/w**2
def scalar_constant(shape):
    a=np.zeros((6,)+tuple(shape));a[0]=1
    return a

class Correction:
    """Low-frequency displacement, with a separate regular Cartesian pole block."""
    def __init__(self,d):
        t=d['t'];u=d['u'];sh=(len(t),len(u));self.initial=d['j']
        one=scalar_constant(sh);self.groups=[];self.tags=[]
        for (cen,w) in ((A+.035,.035),(.386,.075),(.51,.17),(.735,.25),(1.04,.29),(1.36,.28),(1.58,.17),(None,None)):
            pole=cen is None
            if pole:r=ramp(t,1.26,1.52)
            else:r=tuple(np.where(t>A,y,0.) for y in bump(t,cen,w,cen==A+.035))
            rr=np.zeros_like(one);rr[0]=r[0][:,None];rr[1]=r[1][:,None];rr[3]=r[2][:,None]
            if pole:
                # These scalar fields are smooth in the actual Cartesian polar
                # chart. No longitude-dependent value is assigned at the pole.
                xs=self.initial[...,0];ys=self.initial[...,1]
                sqx=product(xs,xs);sqy=product(ys,ys);ang=[one,sqx,sqy];labels=['1','Xx2','Xy2']
            else:
                ang=[];labels=[]
                for n in (0,2,4,8):
                    f=np.zeros_like(one);f[0]=np.cos(n*u);f[2]=-n*np.sin(n*u);f[5]=-n*n*np.cos(n*u)
                    ang.append(f);labels.append(str(n))
            for k,y in zip(labels,ang):
                weight=product(rr,y)
                for ax in range(3):
                    base=self.initial[...,ax] if ax<2 else one
                    v=product(weight,base)
                    self.groups.append((ax,v));self.tags.append([cen,w,k,ax])
        self.n=len(self.groups)
    def value(self,coeff):
        if len(coeff)!=self.n:raise ValueError('wrong ambient correction')
        j=self.initial.copy()
        for a,(ax,z) in zip(coeff,self.groups,strict=True):
            if a:j[...,ax]+=a*z
        return j
    def derivative_maxes(self):
        return [float(max(np.max(np.abs(m[0])),.16*np.max(np.abs(m[1])),.16*np.max(np.abs(m[2])),
                         .025*np.max(np.abs(m[3])),.025*np.max(np.abs(m[4])),.025*np.max(np.abs(m[5])),.002)) for _,m in self.groups]
    def pole(self,d,coef,r):
        x=d['pole'];sl=np.asarray(d['stretch']);pk=np.asarray(d['pk'])
        # Cartesian axes at the actual pole, unlike the degenerate angular coordinates.
        j=np.array([x,[sl[0],0,0],[0,sl[1],0],[0,0,sl[0]**2*pk[0]],[0,0,0],[0,0,sl[1]**2*pk[1]]],
                   dtype=float).reshape(6,1,1,3)
        one=scalar_constant((1,1))
        raw=j.copy()
        for a,(cen,_,tag,ax) in zip(coef,self.tags,strict=True):
            if cen is not None or not a:continue
            f={'1':one,'Xx2':product(j[...,0],j[...,0]),'Xy2':product(j[...,1],j[...,1])}[tag]
            raw[...,ax]+=a*product(f,j[...,ax] if ax<2 else one)
        y=radial(raw,r)[:,0,0];normal=np.array([0.,0.,1.]);stretch=NORM(y[1:3])
        if min(stretch)<.2:raise ValueError('polar rank')
        return y[0],np.array([normal@y[i] for i in (3,5)])/stretch**2,stretch

def read_map(folder,meta):
    path=old.checked(folder,meta);d=old.original(path)
    with np.load(path,allow_pickle=False) as f:
        d['stretch']=f['pole_cartesian_stretches'].copy();d['pk']=f['pole_shape'].copy()
    return d
def geom(d,j,pre,pole,pk,sl,r,deep=False):
    P=prev.jmetric(d,j);D=2*max(pre['normmax'],NORM(j[0]).max(),NORM(pole))
    h=DOT(P['X'][...,:2],P['N'][...,:2])-r*DOT(P['N'][...,:2],P['N'][...,:2])
    sr=DOT(P['X'],P['N'])-r
    sigmin=min(float(sr.min()),float(pre['sigma_min'])-r,float(pole[2])-r)
    isg,jsg=np.unravel_index(sr.argmin(),sr.shape)
    ph=pre['support0']-r*pre['nh2'];common=max(P['op'].max(),pre['measured_metric'],max(abs(sl**2/(sl@sl/2)-1)))
    phase,ij,sharp=old.true_pair(P['g'])
    k=max(P['k'].max(),pre['sampled_k'],abs(pk).max());d2={**d,'pole':pole};x,n,_=old.cloud(pre,d2,P,48,32)
    _,nr,ab,duplicate=old.pairs(x,n,1);i,u=np.unravel_index(h.argmin(),h.shape)
    def loc(a):
        i,k=np.unravel_index(a.argmax(),a.shape);return [float(d['t'][i]),float(d['u'][k])]
    out=dict(common=float(common),phase=float(max(phase,(sl.max()/sl.min())**2-1)),D_lower=float(D),D_mathematical_upper=float(np.nextafter(10*r,np.inf)),
             k=float(k),focal=float(r*k),focal_at_lower_D=float(k*D/10),chord=float(r/nr),sample_ball=float(nr),sample_contact=ab,
             radial_support_min=float(sigmin+r),radial_support_margin=sigmin,free_radial_support_margin=float(sr.min()),
             protected_radial_support_margin=float(pre['sigma_min']-r),pole_radial_support_margin=float(pole[2]-r),
             free_radial_support_at=[float(d['t'][isg]),float(d['u'][jsg])],
             support=float(min(ph.min(),h.min())),free_support=float(h.min()),protected_support=float(ph.min()),
             worst_support=[float(d['t'][i]),float(d['u'][u])],worst_k=loc(P['k']),worst_common=loc(P['op']),pair=ij,
             pole=pole.tolist(),pk=pk.tolist(),stretch=sl.tolist(),min_area=float(P['area'].min()),duplicate=bool(duplicate),
             material_half_chord_ratio_lower=float(np.nextafter(np.nextafter(.9323,-np.inf)/np.nextafter(10*r,np.inf),-np.inf)),r=float(r))
    if deep:
        z=cap.optimum(P['g']);out['smallest_possible_common_on_all_observed_labels']=float(z['error'].max())
        out['all_four_normal_gates']=old.spatial_gates(P,r)
    return out,P

def first_audit(cfg,opt,pre,src,act,last,prior):
    """Independent central differences at fixed rays for the original paid LP."""
    d=last[0];d0=src[-1];held=act['held'][-1]
    base=cap.Canonical(d0,pre,held['pole_cartesian_stretches'],held['pole_shape']);b=cap.Basis(d['t'],d['u'],31,False)
    ident=prior['stages'][0]['cuts'][1]['plan']
    with np.load(old.checked(opt.cuts,ident),allow_pickle=False) as f:
        c=f['start'].copy();v=f['step'].copy();r=float(f['radius']);dr=float(f['dr'])
    oldd=base.free_data(d['t'],len(d['u']))
    if np.max(abs(oldd['j']+b.calc(c)-d['j']))>2e-9:raise ValueError('wrong linearization base')
    P=prev.jmetric(oldd,d['j']);pole,pk,sl=b.pole_with_base(c,base)
    J=cut.Jacobian(oldd,b,P,v[:,None],pole,pk,sl,base)
    fixed=cut.fixed_rows(P,oldd,r);bank={}
    for tag in fixed:
        name,z,dz,rd=J.pair(tag)
        if name=='support':val=z+r*rd;der=(dz[0]+r*dz[1])[0]+dr*rd
        elif name=='curvature':val=r*z-1;der=r*dz[0]+dr*rd
        else:val=z;der=dz[0]
        if name not in bank or val>bank[name][0]:bank[name]=(float(val),float(der),tag)
    ball=cap.Ball(base,b);bu,br=ball.read(c,384,gradient=True);_,ab=max(br,key=lambda z:z[0])
    values={key:dict(tag=list(tag),base=val,analytic=der,central=[]) for key,(val,der,tag) in bank.items()}
    values['free_radius_bound']=dict(base=bu['free_radius_upper_formula'],analytic=float(ab@v),central=[])
    def signed(tag,Q,rr):
        key,i,j,*end=tag
        if key=='h':return rr*DOT(Q['N'][i,j,:2],Q['N'][i,j,:2])-DOT(Q['N'][i,j,:2],Q['X'][i,j,:2])
        if key=='p':
            k,x,y=end;g=np.array([x*x,2*x*y,y*y]);return (g@Q['g'][i,k])/(g@Q['g'][i,j])-1
        x,y,sign=end;g=np.array([x*x,2*x*y,y*y])
        if key=='g':return sign*((g@Q['g'][i,j])/(x*x*Q['la'][i]+y*y*Q['rad'][i])-1)
        return rr*sign*(g@Q['h'][i,j])/(g@Q['g'][i,j])-1
    for h in (1e-5,5e-6):
        sides=[]
        for sg in (-1,1):
            cc=c+sg*h*v;rr=r+sg*h*dr;Q=prev.jmetric(oldd,oldd['j']+b.calc(cc))
            sides.append({name:signed(tag,Q,rr) for name,(_,_,tag) in bank.items()})
            sides[-1]['free_radius_bound']=ball.read(cc,384)['free_radius_upper_formula']
        for name in values:
            val=float((sides[1][name]-sides[0][name])/(2*h));values[name]['central'].append(dict(h=h,value=val,
                absolute_error=abs(val-values[name]['analytic'])))
    return dict(plan=ident,source_radius=r,source_dr=dr,checks=values,old_lp_solves=0)

def light(d,j):
    p=d['p'][:,None,None];T=j[1];e=j[2]/p;cr=np.cross(e,T);area=NORM(cr)
    if np.min(area)<.07:raise ValueError('small regular cap area')
    N=cr/area[...,None];g=np.stack((DOT(T,T),DOT(T,e),DOT(e,e)),axis=-1)
    h=np.stack((DOT(N,j[3]),DOT(N,j[4])/p[...,0],DOT(N,j[5])/p[...,0]**2),axis=-1)
    ids=np.arange(0,len(d['u']),len(d['u'])//96);blend=old.smooth((d['t']-A)/.027)
    la=1+blend*(g[:,ids,0].mean(axis=1)-1);rad=1+blend*(g[:,ids,2].mean(axis=1)-1)
    return dict(j=j,X=j[0],T=T,e=e,N=N,g=g,h=h,la=la,rad=rad)
def tags_for(d,P,pre,pole,r):
    bank=cut.fixed_rows(P,d,r)
    def grab(kind):
        keep=list(dict.fromkeys(t for t in bank if t[0]==kind));return np.array([t[1:] for t in keep]).T
    x,n,_=old.cloud(pre,{**d,'pole':pole},P,48,32);inds=old.pairs(x,n,58)[0]
    sig=DOT(P['X'],P['N'])-r
    sites=np.unique(np.r_[np.argpartition(sig.ravel(),32)[:32],
                          np.arange(len(sig))*sig.shape[1]+sig.argmin(axis=1)])
    ht=np.array(np.unravel_index(sites,sig.shape))
    return grab('k'),grab('g'),grab('p'),ht,inds
def residual(j,d,pre,pole,pk,sl,r,bank):
    P=light(d,j);G=P['g'];B=P['h'];N=P['N'];S=P['X']
    q=[]
    def add(x,mul):q.append(mul*np.ravel(x)/np.sqrt(max(1,np.size(x))))
    kt,gt,pt,ht,inds=bank
    def decode(a,end):
        idx=[z.astype(int) for z in a[:end]];x,y=a[end:end+2];return idx,np.stack((x*x,2*x*y,y*y),axis=-1)
    (i,jj),rv=decode(kt,2);g=DOT(G[i,jj],rv);shape=kt[-1]*DOT(B[i,jj],rv)/g*r
    add(np.maximum(shape-.995,0),5.)
    (i,jj),rv=decode(gt,2);den=P['la'][i]*rv[:,0]+P['rad'][i]*rv[:,2]
    add(DOT(G[i,jj],rv)/den-1,3.1)
    (i,jj,k),rv=decode(pt,3);add(DOT(G[i,k],rv)/DOT(G[i,jj],rv)-1,2.5)
    i,jj=ht.astype(int);sup=DOT(N[i,jj],S[i,jj])-r;add(np.minimum(sup,0.),11.)
    x,n,_=old.cloud(pre,{**d,'pole':pole},P,48,32);i,jj=inds.T;y=x[jj]-x[i]
    add(np.maximum(2*r*abs(DOT(n[i],y))/np.maximum(DOT(y,y),1e-24)-.995,0.),3.)
    # Preserve all three physical metric entries also well away from the most
    # active angular pair. This provides a genuine global fitting signal.
    take=np.ix_(np.arange(0,len(d['t']),5),np.arange(0,len(d['u']),3))
    gn=G[take];aa=P['la'][::5,None];bb=P['rad'][::5,None]
    add(gn[...,0]/aa-1,1.2);add(gn[...,1]/np.sqrt(aa*bb),2.2);add(gn[...,2]/bb-1,1.2)
    add(r*np.maximum(abs(pk)-.995/r,0),2.);add(sl**2/(sl@sl/2)-1,1.6)
    add(max(0,r*pre['sampled_k']-.999),1.);return np.concatenate(q)
def score(v):
    e=np.array([v['common']/.09,v['phase']/.14,max(0.,v['focal']-1)/.15,
                max(0.,v['chord']-1)/.07,max(0.,-v['radial_support_margin'])/.033])
    return float(e@np.array([.25,.22,.25,.07,.1])+.30*e.max())
def clipped(data,index):
    d=dict(data)
    for k in ('t','clock','radius','p'):d[k]=d[k][index]
    d['j']=d['j'][:,index]
    return d
def prime_indices(d):
    # Wide fixed coverage and native worst stations before any new fitting.
    j=d['j'];P=prev.jmetric(d,j);w=np.arange(len(d['t']))
    return np.unique(np.r_[0,w[-1],w[::5],w[np.argsort(P['op'].max(axis=1))[-22:]],
                    w[np.argsort(P['k'].max(axis=1))[-22:]],w[np.argsort(DOT(j[0],j[0]).max(axis=1))[-14:]]]).astype(int)
def record_state(file,C,r,tag,q):
    return old.save_npz(file,coefficients=C,radius=r,m=M,inner_radius=R0,spatial_tags=np.array([str(v) for v in tag]),parent=np.array(q))

def original_geometry(pre,d,rr):
    k=d['pk'];sl=d['stretch']
    return geom(d,d['j'],pre,d['pole'],k,sl,rr)[0]
def independent(base,c,C,r,n,h):
    t=np.array([A+.002,.3397,.3756476,.50,.8023,1.13,1.524,1.64,gn.TMAX-.028])
    def ev(ts):
        d=base.free_data(ts,n);j=d['j']+cap.Basis(ts,d['u'],31,False).calc(c);d['j']=j
        return radial(Correction(d).value(C),r)
    js=ev(t);z=js[0];sides=[ev(t+v*h)[0] for v in (-2,-1,1,2)]
    def first(w,f):return (w[0]-8*w[1]+8*w[2]-w[3])/(12*f)
    def second(w,f):return (-w[0]+16*w[1]-30*z+16*w[2]-w[3])/(12*f*f)
    def shifts(x):return [np.roll(x,-k,axis=1) for k in (-2,-1,1,2)]
    du=2*np.pi/n;xt=first(sides,h);raw=[xt,first(shifts(z),du),second(sides,h),first(shifts(xt),du),second(shifts(z),du)]
    return dict(n=n,radial_step=h,max_error=[float(NORM(v-w).max()) for v,w in zip(raw,js[1:],strict=True)])
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','normal','cuts','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.monotonic_ns();res=dict(status='entered',held=[],stages=[],new_formulation='radius-bounded actual XYZ with a second regular Cartesian displacement',
                                     old_PDE=0,old_GN=0,old_LP=0,old_cuts_repeated=0)
    def save():
        res['contained_ns']=time.monotonic_ns()-tic;old.save_json(out/'summary.json',res)
    save()
    try:
        pre,src,act=prev.read_inputs(a,cfg)
        front=old.physical(pre,pre['j'],protected=True)
        pre['sigma_min']=float(DOT(front['X'],front['N']).min())
        del front
        pc=cfg['cuts'];prior=json.loads(old.checked(a.cuts,pc['summary']).read_bytes())
        if prior['state']!=pc['state'] or [q['file'] for q in prior['held']]!=pc['maps']:raise ValueError('changed frozen parent')
        ds=[read_map(a.cuts,x) for x in pc['maps']]
        with np.load(old.checked(a.cuts,pc['state']),allow_pickle=False) as f:
            original_c=f['coefficients'].copy();rr=float(f['radius'])
        res['parent']=pc['state'];res['independent_prior_Jacobian']=first_audit(cfg,a,pre,src,act,ds,prior);save()
        bast=cap.Canonical(src[-1],pre,act['held'][-1]['pole_cartesian_stretches'],act['held'][-1]['pole_shape'])
        res['protected_origin_certificate']=cfg['prefix_radius_certificate']
        # Fixed independent geometric criterion on this mathematically radius-limited map.
        dfull=ds[0];d=clipped(dfull,prime_indices(dfull));model=Correction(d);C=np.zeros(model.n);r=rr
        raw0=original_geometry(pre,d,r);res['original_working_geometry']=raw0
        dmax=np.array(model.derivative_maxes());scale=np.r_[.044/dmax,.003]
        def evaluate(z,r,d0,phys,deep=False):
            p,pk,sl=phys.pole(d0,z,r);fj=radial(phys.value(z),r);v,P=geom(d0,fj,pre,p,pk,sl,r,deep)
            v['score']=score(v);return v,P
        orig,P=evaluate(C,r,d,model)
        res['compressed_first']=orig;res['controls']=model.n;res['training_labels']=[len(d['t']),len(d['u'])]
        res['state']=record_state(out/'hard-closed-diameter-whole-candidate.npz',C,r,model.tags,pc['state']['sha256']);save()
        for it in range(cfg['settings']['stages']):
            v,P=evaluate(C,r,d,model);s0=score(v)
            bank=tags_for(d,P,pre,np.array(v['pole']),r);base_j=model.value(C)
            def residual_at(z,w,raw):
                p,pk,sl=model.pole(d,z,w);return residual(radial(raw,w),d,pre,p,pk,sl,w,bank)
            f0=residual_at(C,r,base_j);jac=np.empty((len(f0),model.n+1))
            for k,(ax,m) in enumerate(model.groups):
                h=2e-5*scale[k];jc=base_j.copy();zc=C.copy();jc[...,ax]+=h*m;zc[k]+=h
                plus=residual_at(zc,r,jc);jc[...,ax]-=2*h*m;zc[k]-=2*h
                minus=residual_at(zc,r,jc);jac[:,k]=(plus-minus)*(scale[k]/(2*h))
            h=1e-6;l=max(LIMITS[0],r-h);u=min(LIMITS[1],r+h)
            jac[:,-1]=(residual_at(C,u,base_j)-residual_at(C,l,base_j))*scale[-1]/(u-l)
            lb=np.full(model.n+1,-1.);ub=np.ones(model.n+1)
            lb[-1]=max(-1.,(LIMITS[0]-r)/scale[-1]);ub[-1]=min(1.,(LIMITS[1]-r)/scale[-1])
            damp=cfg['settings']['damping'][it]
            Q=np.vstack([jac,damp*np.eye(len(scale))]);rhs=np.r_[-f0,np.zeros(len(scale))]
            sol=lsq_linear(Q,rhs,bounds=(lb,ub),method='trf',tol=2e-6,max_iter=80)
            step=sol.x*scale;linear=jac@sol.x
            rec=dict(index=it,status=int(sol.status),columns=len(scale),rows=len(f0),initial_working_score=s0,
                     residual_norm=float(NORM(f0)),linear_residual_norm=float(NORM(f0+linear)),trials=[])
            rec['plan']=old.save_npz(out/f'physical-radial-contraction-plan-{it}.npz',source=C,radius=r,step=step,
                                     source_hash=np.array(pc['state']['sha256']))
            res['stages'].append(rec);save();best=None
            for f in cfg['settings']['fractions']:
                z=C+f*step[:-1];w=float(np.clip(r+f*step[-1],*LIMITS))
                try:
                    v1,_=evaluate(z,w,d,model);sc=v1['score'];item=dict(f=f,**v1)
                    if not v1['duplicate'] and sc<s0-2e-6 and (best is None or sc<best[0]):best=(sc,z,w,f)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:item=dict(f=f,error=repr(exc))
                rec['trials'].append(item);save()
            if best is None:
                rec['accepted']=0.;save()
                # Use the next true regularization at the same state once. At
                # most two equal-state linearizations are needed to see scale.
                if it and res['stages'][it-1]['accepted']==0.:break
            else:
                _,C,r,f=best;rec['accepted']=f;res['state']=record_state(out/'hard-closed-diameter-whole-candidate.npz',C,r,model.tags,pc['state']['sha256']);save()
        res['accepted_count']=sum(int(bool(k['accepted'])) for k in res['stages'])
        del model
        for i,d in enumerate(ds):
            model=Correction(d);v,P=evaluate(C,r,d,model,True)
            v['source']=pc['maps'][i];j=P['j'];v['movement_from_parent']=gn.motion(d,j)
            res['held'].append(v);save()
            v['map']=old.save_npz(out/f'physical-entire-radius-bounded-cap-{i}.npz',t=d['t'],u=d['u'],p=d['p'][None],
                           pole=np.array(v['pole']),pole_shape=np.array(v['pk']),pole_cartesian_stretches=np.array(v['stretch']),
                           clock_squared=P['la'],radius_squared=P['rad']*d['p']**2,
                           X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5]);save();del model
        res['finite_differences_from_one_X']=[independent(bast,original_c,C,r,1536,2e-4),independent(bast,original_c,C,r,3072,1e-4)]
        res['exact_upper_on_mathematical_clamped_sphere']=float(np.nextafter(10*r,np.inf))
        res['exact_reach_or_common_metric']=False;res['status']='complete';save()
    except Exception as e:
        res.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
