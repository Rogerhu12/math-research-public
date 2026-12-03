"""Continue one frozen sphere with a ball-preserving Cartesian retraction.

Each accepted increment is one globally smooth physical position map on the
same material. The next linearization is taken at zero increment on that
updated map, where the complete six-jet differential is exactly the identity.
"""
import argparse
import json
import math
import time
import traceback
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import sparse as sp
from scipy.interpolate import PchipInterpolator
from scipy.sparse.linalg import lsmr

import r938_enforce_a_whole_sphere_diameter_by_a_physical_radial_map_and_fit_its_shape as hard
from r938_enforce_a_whole_sphere_diameter_by_a_physical_radial_map_and_fit_its_shape import cap,gn,old,prev,A,NORM,DOT
from r938_read_the_actual_hard_diameter_sphere_on_ordered_heights_and_registered_spatial_shells import flow_rows

mul=hard.product
def const(v):
    p=np.zeros_like(v);p[0]=1.;return p

def function(v,F,D,H):
    t,u=v[1:3]
    return np.stack([F,D*t,D*u,D*v[3]+H*t*t,D*v[4]+H*t*u,D*v[5]+H*u*u])
def inv(v):
    if np.any(v[0]<=0):raise ArithmeticError('lost positive ball denominator')
    z=1./v[0];return function(v,z,-z*z,2*z**3)
def invsqrt(v):
    if np.any(v[0]<=0):raise ArithmeticError('nonpositive square-root')
    z=1/np.sqrt(v[0]);return function(v,z,-.5*z**3,.75*z**5)
def inner(a,b):
    return mul(a,b).sum(axis=-1)
def scale(q,v):
    return mul(q[...,None],v)
def one_block(j,d,L):
    x=j/L;v=d/L;s=inner(x,x);one=const(s)
    w=scale(inv(one+s),v+scale(mul(2*inner(x,v),inv(one-s)),x))
    a=scale(invsqrt(one+inner(w,w)),w)
    aa=inner(a,a);ax=2*inner(a,x)
    den=one+ax+mul(aa,s)
    y=L*scale(inv(den),scale(one+ax+s,a)+scale(one-aa,x))
    if not np.isfinite(y).all():raise ArithmeticError('nonfinite trial derivatives')
    return y
def apply(j,inc,L):
    if not np.any(inc):return j.copy()
    y=np.empty_like(j)
    for k in range(0,j.shape[1],16):
        y[:,k:k+16]=one_block(j[:,k:k+16],inc[:,k:k+16],L)
    return y

def pole_chart(d):
    z=d['pole'];h=np.asarray(d['pk']);p=np.asarray(d['stretch'])
    return np.array([z,[p[0],0,0],[0,p[1],0],[0,0,h[0]*p[0]**2],[0,0,0],[0,0,h[1]*p[1]**2]],float).reshape(6,1,1,3)
def read_pole(j):
    q=j[:,0,0];v=q[1,0];w=q[2,1]
    if min(v,w)<=.1:raise ArithmeticError('nonpositive signed polar Cartesian stretches')
    return dict(pole=q[0].copy(),stretch=np.array([v,w]),pk=np.array([q[3,2]/v**2,q[5,2]/w**2]))
def pole_increment(b,c,pt):
    z=read_pole(pt);p,k,s=b.pole_with_base(c,SimpleNamespace(slope=z['stretch'],pk=z['pk'],pole=z['pole']))
    return pole_chart(dict(pole=p,pk=k,stretch=s))-pt

class Axial:
    """Monotone C1 odd flow selected from the already returned height table."""
    def __init__(self,h,v):
        if h[0]!=0 or min(np.diff(h))<=0 or abs(v[0])>5e-11 or np.min(np.diff(v))< -5e-10:
            raise ValueError('wrong monotone nodal flow')
        z=np.linspace(0.,h[-1],97);f=np.maximum.accumulate(np.interp(z,h,v));f[0]=0.
        self.z=z;self.f=f;self.p=PchipInterpolator(z,f,extrapolate=False);self.dp=self.p.derivative()
        self.slope=max(0.,float(self.dp(z[-1])))
    def __call__(self,z,der=0):
        x=abs(z);a=np.minimum(x,self.z[-1])
        if der:return np.where(x>self.z[-1],self.slope,self.dp(a))
        return np.sign(z)*(self.p(a)+np.maximum(0.,x-self.z[-1])*self.slope)

def pick_flow(summary,folder,pre,d,r):
    # The completed 309889-point reading gives a wide positive interval.
    # Use its simplest interior field for BOTH the fit and every held reading.
    del folder
    row=summary['flow'][-1]['lambda_interval'];rate=.23
    if not row['open_lower']<rate<row['open_upper']:
        raise ValueError('returned all-site constant flow interval has changed')
    H,K,y,_=flow_rows(pre,d,r)
    field=Axial(np.array([0.,2.]),np.array([0.,2*rate]))
    margin=float((H+K*field(y)).min())
    if margin<.13 or margin>.14:raise ValueError('does not reproduce the actual 14cc positive flow gate')
    return field,dict(source='returned constant-flow interior',rate=rate,returned_lower=row['open_lower'],
                     returned_upper=row['open_upper'],sampled_initial_margin=margin,
                     material_sites=len(H),regularized_knots=field.z.tolist(),regularized_values=field.f.tolist())

def test_flow(x,n,r,field):
    h=DOT(x[...,:2],n[...,:2])-r*DOT(n[...,:2],n[...,:2])
    z=x[...,2]-r*n[...,2]
    return h+n[...,2]*field(z)

def evaluate(d,pre,j,pt,r,field,deep=False):
    z=read_pole(pt);d1={**d,**z}
    P=prev.jmetric(d1,j);score,P=hard.geom(d1,j,pre,z['pole'],z['pk'],z['stretch'],r,deep)
    flow=test_flow(P['X'],P['N'],r,field)
    pole=float(field(np.array(z['pole'][2]-r)))
    i,k=np.unravel_index(flow.argmin(),flow.shape)
    score.update(flow=float(min(pre['fmin'],flow.min(),pole)),free_flow=float(flow.min()),fixed_flow=pre['fmin'],
        flow_tag=[float(d['t'][i]),float(d['u'][k])],pole_flow=pole)
    return score,P
def objective(v,normalizer,r):
    e=np.array([v['common'],v['phase'],max(0.,v['focal']-1),max(0.,v['chord']-1),
                max(0.,-v['free_flow'])/r])
    # The fifth is a sufficient certificate deficiency. Subtracting the
    # immovable protected deficit avoids demanding an impossible fixed trace.
    e[-1]=max(0.,(-v['free_flow']+min(v['fixed_flow'],0.))/r)
    w=np.array([1.,1.,1.1,.85,.32])
    return float(np.max(w*e/normalizer)+.39*np.mean(w*e/normalizer))
def baseline(v,r):
    return np.maximum([v['common'],v['phase'],v['focal']-1,v['chord']-1,
             (-v['free_flow']+min(v['fixed_flow'],0.))/r],[.025,.045,.055,.045,.09])

def build(d,j,b,pt,pre,r,field,floor,reg,trust):
    M=b.M;P=prev.jmetric(d,j); nr,nu=len(d['t']),len(d['u']);nn=nr*nu
    p=d['p'][:,None,None];N,T,e=P['N'],P['T'],P['e'];area=P['area']
    diag,take,vec,combine,form=gn.diag,gn.take,gn.vecop,gn.combine,gn.form
    def dn(w):
        w=(w-N*DOT(w,N)[...,None])/area[...,None]
        return vec(M[2],np.cross(T,w)/p)+vec(M[1],np.cross(w,e))
    dG=(2*vec(M[1],T),vec(M[1],e)+vec(M[2],T/p),2*vec(M[2],e/p))
    dB=(dn(j[3])+vec(M[3],N),dn(j[4]/p)+vec(M[4],N/p),dn(j[5]/p**2)+vec(M[5],N/p**2))
    sites=np.arange(nn).reshape(nr,nu)[:,P['ids']]
    rep=sp.csr_matrix((np.ones(nn),(np.arange(nn),np.repeat(np.arange(nr),nu))),shape=(nn,nr))
    count=len(P['ids'])
    avg=sp.csr_matrix((np.repeat(P['mix']/count,count),(np.repeat(np.arange(nr),count),sites.ravel())),shape=(nr,nn))
    dlt=rep@diag(1/P['la'])@avg@dG[0];dlu=rep@diag(1/P['rad'])@avg@dG[2]
    rows=[];rhs=[];stats={}
    def put(name,J,y,w=1.):
        y=np.asarray(y,float).ravel()
        if not len(y):return
        w=np.broadcast_to(w,y.shape)
        rows.append(J.multiply(w[:,None]).tocsr());rhs.append(-w*y)
        stats[name]=stats.get(name,0)+len(y)
    # First integral covers all working material points. Upweight actual maxima;
    # changing the common clocks is accounted for with all 96 donor angles.
    wt=np.sqrt(np.clip(np.gradient(d['t'])/np.mean(np.gradient(d['t'])),.22,3))[:,None]
    wm=wt*(1+3.4*(P['op']/max(.01,P['op'].max()))**2)
    for i,inv,log in [(0,1/P['la'],dlt),(1,1/np.sqrt(P['la']*P['rad']),.5*(dlt+dlu)),(2,1/P['rad'],dlu)]:
        base=P['M'][...,i]
        jac=diag(np.repeat(inv,nu))@dG[i]-diag(base+int(i!=1))@log
        put('three_common_metric_components',jac,base,(wm*(np.sqrt(2.) if i==1 else 1.)).ravel())
    G=old.matrix_entries(P['g']);L=np.linalg.inv(np.linalg.cholesky(G));pairs=[]
    for i in range(nr):
        K=L[i,:,None]@G[i,None]@np.swapaxes(L[i],-1,-2)[:,None]
        ev,evect=np.linalg.eigh(K);peak=ev[...,-1]
        # Retain all scales, not only the worst latitude; keep one extreme
        # from each octant of the first angular tag.
        for jj in np.array_split(np.arange(nu),8):
            z=peak[jj];l,k=np.unravel_index(z.argmax(),z.shape);h=jj[l]
            w=L[i,h].T@evect[h,k,:,-1];pairs.append((z[l,k],i*nu+h,i*nu+k,form(w)))
    ev=np.array([v[0] for v in pairs]);i=np.array([v[1] for v in pairs]);k=np.array([v[2] for v in pairs])
    sep=np.array([v[3] for v in pairs]);J=combine(dG,sep,k)-diag(ev)@combine(dG,sep,i)
    put('true_ordered_phase',J,ev-1,2.5+2.3*(ev-1)/max(.02,ev.max()-1))
    for side in (0,1):
        v=P['eig'][...,side].ravel();ids=np.flatnonzero(abs(v)*r>.94)
        if len(ids):
            w=form(P['vec'][...,side]).reshape(nn,3)[ids];sg=np.sign(v[ids])
            jcur=combine(dB,w,ids)-diag(v[ids])@combine(dG,w,ids)
            dx=r*abs(v[ids])-.94
            put('physical_two_curvature_faces',diag(r*sg)@jcur,dx,2.0+12.*dx)
    # f is the same C1 function at every point, including the polar and fixed
    # pieces. The z derivative includes the change of true normal.
    X=P['X'];z=X[...,2]-r*N[...,2];f=field(z);fp=field(z,1)
    support=test_flow(X,N,r,field)
    active=np.flatnonzero(support.ravel()<floor+.008)
    if len(active):
        ux=N.copy();ux[...,2]=N[...,2]*fp
        un=X.copy()-2*r*N;un[...,2]=f-r*N[...,2]*fp
        J=vec(M[0],ux)+dn(un)
        put('common_axial_support',-take(J,active),floor+.008-support.ravel()[active],2.1)
    # Pole is a regular Cartesian material point; lower mirror changes sign of z.
    z0=read_pole(pt);d1={**d,**z0};pc,no,_=old.cloud(pre,d1,P,48,32)
    ties=old.pairs(pc,no,150)[0]
    sa=np.unique(np.rint(np.linspace(0,len(pre['t'])-1,17)).astype(int))[:-1]
    sb=np.unique(np.rint(np.linspace(0,nr-1,32)).astype(int))
    sj=np.rint(nu*np.arange(48)/48).astype(int)%nu
    pr=len(sa)*48;ff=(sb[:,None]*nu+sj).ravel();half=pr+len(ff)
    sid=np.r_[np.full(pr,-1),ff,np.full(pr,-1),ff,np.full(50,-1)].astype(int)
    if len(sid)!=len(pc):raise ValueError('changed directed contact cloud')
    flip=np.ones((len(pc),3));flip[half:2*half,2]=-1;live=sid>=0;si=np.maximum(sid,0)
    def contact_x(ix,w):
        ww=w*flip[ix]*live[ix,None]
        J=sum(take(M[0][ax],si[ix]).multiply(ww[:,ax,None]) for ax in range(3))
        iz=b.edges[2]+len(b.use)*len(b.modes[2])+gn.polar_modes(2).index((0,0))
        h=np.where(ix==len(pc)-2,w[:,2],np.where(ix==len(pc)-1,-w[:,2],0.))
        return J+sp.csr_matrix((h,(np.arange(len(ix)),np.full(len(ix),iz))),shape=(len(ix),b.n))
    def contact_n(ix,w):
        ii=si[ix];ww=w*flip[ix]*live[ix,None];normal=N.reshape(-1,3)[ii]
        ww=(ww-normal*DOT(ww,normal)[:,None])/area.ravel()[ii,None]
        aa=np.cross(T.reshape(-1,3)[ii],ww)/np.repeat(d['p'],nu)[ii,None]
        bb=np.cross(ww,e.reshape(-1,3)[ii])
        return sum(take(M[2][k],ii).multiply(aa[:,k,None])+take(M[1][k],ii).multiply(bb[:,k,None]) for k in range(3))
    ia,ib=ties.T;dx=pc[ib]-pc[ia];sq=DOT(dx,dx);h=DOT(dx,no[ia]);value=2*r*abs(h)/sq
    keep=value>.94;ia,ib,dx,sq,h,value=[q[keep] for q in (ia,ib,dx,sq,h,value)]
    if len(ia):
        xx=2*r*(np.sign(h)[:,None]*no[ia]/sq[:,None]-2*abs(h)[:,None]*dx/sq[:,None]**2)
        nw=2*r*dx*np.sign(h)[:,None]/sq[:,None]
        put('two_real_normal_chords',contact_x(ib,xx)-contact_x(ia,xx)+contact_n(ia,nw),value-.94,3.0)
    cols=[b.edges[ax]+len(b.use)*len(b.modes[ax])+gn.polar_modes(ax).index(k)
          for ax in range(3) for k in (((1,0),) if ax<2 else ((0,0),(0,1),(2,0)))]
    def polar_read(q):
        v=read_pole(q);s=v['stretch'];den=s@s/2
        return np.r_[(s[0]**2-s[1]**2)/den,np.maximum(r*abs(v['pk'])-.94,0.)]
    J=np.zeros((3,b.n))
    for ax in cols:
        xx=np.zeros(b.n);xx[ax]=1.e-6
        q=pole_increment(b,xx,pt)
        J[:,ax]=(polar_read(pt+q)-polar_read(pt-q))/2e-6
    put('polar_cartesian',sp.csr_matrix(J),polar_read(pt),6.)
    for ax in range(3):
        for k,weight in enumerate((.35,.18,.15,.055,.039,.034)):
            ww=wt*np.ones((1,nu))
            if k in (2,4,5):ww=ww/np.maximum(d['p'][:,None],.15)**(2 if k==5 else 1)
            put('C2_step_trust',M[k][ax],np.zeros(nn),(weight*reg*ww).ravel())
    J=sp.vstack(rows,format='csr');rhs=np.concatenate(rhs)
    precondition=1/np.maximum(np.asarray(J.power(2).sum(axis=0)).ravel()**.5,1e-3)
    ans=lsmr(J@sp.diags(precondition),rhs,damp=.006*reg,atol=2e-6,btol=2e-6,maxiter=245)
    raw=precondition*ans[0];delta=b.calc(raw)
    den=[1.,1.,p[...,0],1.,p[...,0],p[...,0]**2]
    sizes=[float((NORM(delta[k])/np.maximum(q,.014)).max()) for k,q in enumerate(den)]
    limits=np.array([trust,.36,.36,2.4,1.7,2.1]);fac=float(min(1.,np.min(limits/np.maximum(sizes,1e-16))))
    return raw*fac,dict(variables=b.n,rows=len(rhs),blocks=stats,nonzeros=J.nnz,lsmr_flag=ans[1],
        lsmr_iterations=ans[2],damping=reg,initial_rhs=float(NORM(rhs)),
        linear_residual=float(NORM(J@(raw*fac)-rhs)),requested_six_norms=sizes,
        limits=limits.tolist(),actual_linear_trust=fac)

def raw_replay(base,old_c,C,r,steps,ts,n):
    out=[]
    for tt in ts:
        d=base.free_data(np.array([tt]),n);b=cap.Basis(d['t'],d['u'],31,False)
        d['j']+=b.calc(old_c)
        j=hard.radial(hard.Correction(d).value(C),r)
        for sig in steps:j=apply(j,b.calc(sig),5*r)
        out.append(j)
    return np.concatenate(out,axis=1)

def difference(base,old_c,C,r,steps,n,h):
    t=np.array([A+.004,.386,.513488,.540198,.685,.882089,1.18,1.4732,1.67,gn.TMAX-.05])
    center=raw_replay(base,old_c,C,r,steps,t,n)
    positions=[raw_replay(base,old_c,C,r,steps,t+a*h,n)[0] for a in (-2,-1,1,2)]
    def first(v,h):return (v[0]-8*v[1]+8*v[2]-v[3])/(12*h)
    def second(v,mid,h):return (-v[0]+16*v[1]-30*mid+16*v[2]-v[3])/(12*h*h)
    def angular(x):return [np.roll(x,-k,axis=1) for k in (-2,-1,1,2)]
    mid=center[0];u=2*np.pi/n;vt=first(positions,h)
    values=[vt,first(angular(mid),u),second(positions,mid,h),first(angular(vt),u),second(angular(mid),mid,u)]
    return dict(angular=n,radial_increment=h,stations=t.tolist(),
                five_direct_errors=[float(NORM(w-v).max()) for w,v in zip(values,center[1:],strict=True)])

def main():
    p=argparse.ArgumentParser()
    for name in ('config','parent','normal','cuts','hard','flow','out'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',steps=[],held=[],old_fits=0,old_PDE=0,
        exact_diameter_cap=True,continuous_metric_and_reach_verified=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic;old.save_json(out/'summary.json',doc)
    save()
    try:
        pre,src,earlier=prev.read_inputs(a,cfg)
        q=cfg['hard'];hard_summary=json.loads(old.checked(a.hard,q['summary']).read_bytes())
        if hard_summary['state']!=q['state'] or [k['map'] for k in hard_summary['held']]!=q['maps']:
            raise ValueError('unidentified hard-diameter mother')
        mo=[hard.read_map(a.hard,f) for f in q['maps']]
        with np.load(old.checked(a.hard,q['state']),allow_pickle=False) as ff:
            C=ff['coefficients'].copy();r=float(ff['radius'])
            if str(ff['parent'])!=cfg['cuts']['state']['sha256']:raise ValueError('wrong pre-warp state')
        fp=cfg['flow'];report=json.loads(old.checked(a.flow,fp['summary']).read_bytes())
        if report['status']!='complete' or report['state']!=q['state'] or report['selected_r']!=r:
            raise ValueError('unknown support reading')
        curve,flow_info=pick_flow(report,a.flow,pre,mo[-1],r)
        outfield=old.save_npz(out/'frozen-selected-smooth-axial-field.npz',z=curve.z,f=curve.f,
                               parent=np.array(fp['summary']['sha256']))
        preP=old.physical(pre,pre['j'],protected=True)
        pre['fmin']=float(test_flow(preP['X'],preP['N'],r,curve).min())
        pre['sigma_min']=float(DOT(preP['X'],preP['N']).min())
        with np.load(old.checked(a.cuts,cfg['cuts']['state']),allow_pickle=False) as cc:old_c=cc['coefficients'].copy()
        base=cap.Canonical(src[-1],pre,earlier['held'][-1]['pole_cartesian_stretches'],earlier['held'][-1]['pole_shape'])
        doc.update(source=q['state'],flow_evidence=fp['summary'],sufficient_flow=flow_info,
                   field=outfield,r=r,D_upper=float(np.nextafter(10*r,np.inf)),prefix_minimum=pre['fmin'])
        save()
        train=hard.clipped(mo[0],hard.prime_indices(mo[0]))
        check=hard.clipped(mo[1],hard.prime_indices(mo[1]))
        b=cap.Basis(train['t'],train['u'],31,True);bc=cap.Basis(check['t'],check['u'],31,False)
        j0=train['j'].copy();j1=check['j'].copy();pt=pole_chart(train);pt1=pole_chart(check)
        z0,_=evaluate(train,pre,j0,pt,r,curve);z1,_=evaluate(check,pre,j1,pt1,r,curve)
        normalizers=[baseline(z0,r),baseline(z1,r)]
        doc['initial']=[z0,z1];doc['working_sites']=[[len(x['t']),len(x['u'])] for x in (train,check)]
        doc['basis_variables']=b.n;bank=[];settings=cfg['settings']
        def pair_score(v,w):
            a,b=[objective(z,s,r) for z,s in zip((v,w),normalizers,strict=True)]
            return max(a,b)+.12*(a+b)/2
        def commit_state():
            arr=np.stack(bank) if bank else np.zeros((0,b.n))
            doc['state']=old.save_npz(out/'whole-ball-retracted-Cartesian-shape-steps.npz',increments=arr,
                    radius=r,source=np.array(q['state']['sha256']),field=np.array(outfield['sha256']),
                    radial_knots=b.knots,spatial_degree=np.array(31))
            save()
        commit_state()
        for it,(reg,trust) in enumerate(zip(settings['damping'],settings['trust_xyz'],strict=True)):
            old_score=pair_score(z0,z1)
            step,info=build(train,j0,b,pt,pre,r,curve,min(0.,pre['fmin']),reg,trust)
            d0=b.calc(step);d1=bc.calc(step);dp0=pole_increment(b,step,pt);dp1=pole_increment(bc,step,pt1)
            row=dict(index=it,linearization=info,source=doc['state'],trials=[],score_before=old_score)
            row['proposal']=old.save_npz(out/f'whole-admissible-Cartesian-proposal-{it}.npz',coefficients=step,
                                        source=np.array(doc['state']['sha256']))
            doc['steps'].append(row);save()
            h=2e-5
            if it==0:
                dif=(apply(j0,h*d0,5*r)-apply(j0,-h*d0,5*r))/(2*h)-d0
                row['zero_retraction_jet_central_max']=[float(NORM(z).max()) for z in dif];save()
            best=None
            for f in settings['fractions']:
                try:
                    nt=apply(j0,f*d0,5*r);po=apply(pt,f*dp0,5*r);z,_=evaluate(train,pre,nt,po,r,curve)
                    ov=apply(j1,f*d1,5*r);pov=apply(pt1,f*dp1,5*r);v,_=evaluate(check,pre,ov,pov,r,curve)
                    sc=pair_score(z,v)
                    item=dict(f=f,score=sc,working=z,independent_working=v,
                              physical_max_second_jet=float(max(NORM(a-bb).max() for a,bb in zip(nt[3:],j0[3:],strict=True))),
                              physical_max_position=float(NORM(nt[0]-j0[0]).max()))
                    if (not z['duplicate'] and not v['duplicate'] and sc<old_score-1.e-6
                        and (best is None or sc<best[0])):best=(sc,f,nt,po,ov,pov,z,v)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:item=dict(f=f,error=repr(e))
                row['trials'].append(item);save()
            if best is None:
                row['accepted']=0.;save()
                if it and doc['steps'][it-1]['accepted']==0:break
            else:
                sc,f,j0,pt,j1,pt1,z0,z1=best
                row.update(accepted=f,score_after=sc);bank.append(f*step);commit_state()
        doc['accepted']=len(bank)
        for no,d in enumerate(mo):
            hh=cap.Basis(d['t'],d['u'],31,False);j=d['j'];ptt=pole_chart(d)
            for sig in bank:
                j=apply(j,hh.calc(sig),5*r);ptt=apply(ptt,pole_increment(hh,sig,ptt),5*r)
            v,P=evaluate(d,pre,j,ptt,r,curve,True);pp=read_pole(ptt)
            v['source']=q['maps'][no];v['change_from_14cc']=gn.motion(d,j)
            v['file']=old.save_npz(out/f'new-full-cap-in-one-hard-ball-{no}.npz',t=d['t'],u=d['u'],
                   p=d['p'][None],pole=pp['pole'],pole_shape=pp['pk'],pole_cartesian_stretches=pp['stretch'],
                   clock_squared=P['la'],radius_squared=P['rad']*d['p']**2,
                   X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5])
            doc['held'].append(v);save()
        doc['independent_position_derivatives']=[]
        for n,h in ((1536,2e-4),(3072,1e-4)):
            doc['independent_position_derivatives'].append(difference(base,old_c,C,r,bank,n,h));save()
        doc['status']='complete';save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
