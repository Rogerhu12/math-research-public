"""Continue the four saved physical displacements in coordinates regular at the ball wall.

The two material metrics, both curvature signs and one common transverse flow
use the six derivatives of one new map. Finite normal chords are read separately.
"""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr

import r938_continue_the_actual_hard_ball_wide_sphere_in_the_entire_Cartesian_position_space as mother
from r938_continue_the_actual_hard_ball_wide_sphere_in_the_entire_Cartesian_position_space import (
    hard, cap, gn, old, prev, A, NORM, DOT, mul, const, inner, scale, inv, invsqrt,
    pole_chart, read_pole, test_flow, evaluate)

# Each entry (i,j,w) multiplies the i-th derivative of a matrix entry and
# j-th derivative of its argument. Jet order is value,t,u,tt,tu,uu.
PRODUCT=(((0,0,1),),((0,1,1),(1,0,1)),((0,2,1),(2,0,1)),
         ((0,3,1),(1,1,2),(3,0,1)),((0,4,1),(1,2,1),(2,1,1),(4,0,1)),
         ((0,5,1),(2,2,2),(5,0,1)))

def tangent(j,c,L):
    x=j/L
    s=inner(x,x)
    return scale(const(s)+s,c)-2*scale(inner(x,c),x)

def block(j,c,L,eta):
    x=j/L
    z=c/L
    q=inner(z,z)
    one=const(q)
    # First bound the native vector by eta, then map it to the unit ball.
    z=scale(invsqrt(one+q/(eta*eta)),z)
    a=scale(invsqrt(one+inner(z,z)),z)
    aa=inner(a,a)
    ax=2*inner(a,x)
    s=inner(x,x)
    return L*scale(inv(one+ax+mul(aa,s)),scale(one+ax+s,a)+scale(one-aa,x))

def advance(j,c,L,eta):
    if not np.isfinite(eta) or eta<=0:raise ValueError('nonpositive native step budget')
    if not np.any(c):return j.copy()
    out=np.empty_like(j)
    for k in range(0,j.shape[1],16):
        out[:,k:k+16]=block(j[:,k:k+16],c[:,k:k+16],L,eta)
    if not np.isfinite(out).all():raise ArithmeticError('nonfinite native ball step')
    return out

def cap_room(old_r,r,etas):
    # Exact dyadics of the accepted numbers. sqrt(1+y²)<=1+y²/2.
    L=Fraction.from_float(float(np.nextafter(5*r,0.)))
    L0=Fraction.from_float(float(np.nextafter(10*old_r,np.inf)))/2
    h=1-(L0/L)**2
    for eta in etas:
        y=Fraction.from_float(float(eta))
        h/=(1+y+y*y/2)**2
    if not 0<h<1:raise ArithmeticError('lost global room')
    d2=4*L*L*(1-h)
    den=2**55
    top=math.isqrt((d2.numerator*den*den)//d2.denominator)+1
    D=Fraction(top,den)
    return dict(h_lower=float(np.nextafter(float(h),-np.inf)),D_upper=float(np.nextafter(float(D),np.inf)),
                D_upper_exact=str(D),macro_lower=float(np.nextafter(float((Fraction(9323,10000)/D)),-np.inf)))

def polar_native(b,c):
    # Additive coefficients in the two actual Cartesian coordinates at the pole.
    out=np.zeros((6,1,1,3))
    for ax in range(3):
        off=b.edges[ax]+len(b.use)*len(b.modes[ax])
        v=dict(zip(gn.polar_modes(ax),c[off:b.edges[ax+1]],strict=True))
        if ax<2:out[1+ax,0,0,ax]=v[1,0]/cap.R
        else:
            out[0,0,0,2]=v[0,0]
            out[3,0,0,2]=2*(v[0,1]+v[2,0])/cap.R**2
            out[5,0,0,2]=2*(v[0,1]-v[2,0])/cap.R**2
    return out

def tangent_matrices(j,b,L):
    x=j/L;s=inner(x,x);nr=b.M[0][0].shape[0]
    out=[[sp.csr_matrix((nr,b.n)) for _ in range(3)] for _ in range(6)]
    for i in range(3):
        for k in range(3):
            q=-2*mul(x[...,i],x[...,k])
            if i==k:q=q+const(s)+s
            for a,terms in enumerate(PRODUCT):
                for v,w,coef in terms:
                    weights=coef*q[v].reshape(-1)
                    out[a][i]+=b.M[w][k].multiply(weights[:,None]).tocsr()
    return out

def normalized(v):
    return np.maximum([v['common'],v['phase'],max(0.,v['focal']-1)], [.018,.032,.035])

def score(v,weights):
    y=np.array([v['common'],v['phase'],max(0.,v['focal']-1)])/weights
    return float(np.max(y)+.41*np.mean(y))

def build(d,j,b,pt,pre,r,field,floor,reg,trust,L):
    M=tangent_matrices(j,b,L);P=prev.jmetric(d,j); nr,nu=len(d['t']),len(d['u']);nn=nr*nu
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
    G=old.matrix_entries(P['g']);chol=np.linalg.inv(np.linalg.cholesky(G));pairs=[]
    for i in range(nr):
        K=chol[i,:,None]@G[i,None]@np.swapaxes(chol[i],-1,-2)[:,None]
        ev,evect=np.linalg.eigh(K);peak=ev[...,-1]
        # Retain all scales, not only the worst latitude; keep one extreme
        # from each octant of the first angular tag.
        for jj in np.array_split(np.arange(nu),8):
            z=peak[jj];l,k=np.unravel_index(z.argmax(),z.shape);h=jj[l]
            w=chol[i,h].T@evect[h,k,:,-1];pairs.append((z[l,k],i*nu+h,i*nu+k,form(w)))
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
    cols=[b.edges[ax]+len(b.use)*len(b.modes[ax])+gn.polar_modes(ax).index(k)
          for ax in range(3) for k in (((1,0),) if ax<2 else ((0,0),(0,1),(2,0)))]
    def polar_read(q):
        v=read_pole(q);s=v['stretch'];den=s@s/2
        return np.r_[(s[0]**2-s[1]**2)/den,np.maximum(r*abs(v['pk'])-.94,0.)]
    J=np.zeros((3,b.n))
    for ax in cols:
        xx=np.zeros(b.n);xx[ax]=1.e-6
        q=tangent(pt,polar_native(b,xx),L)
        J[:,ax]=(polar_read(pt+q)-polar_read(pt-q))/2e-6
    put('polar_cartesian',sp.csr_matrix(J),polar_read(pt),6.)
    # Retain radial reserve at sites closest to the globally imposed hard wall.
    rr=NORM(X);ids=np.flatnonzero(rr.ravel()>L-.014)
    if len(ids):
        radial=vec(M[0],X/rr[...,None])
        put('inner_radius_preference',take(radial,ids),rr.ravel()[ids]-(L-.014),4.3)
    for ax in range(3):
        for k,weight in enumerate((.35,.18,.15,.055,.039,.034)):
            ww=wt*np.ones((1,nu))
            if k in (2,4,5):ww=ww/np.maximum(d['p'][:,None],.15)**(2 if k==5 else 1)
            put('C2_step_trust',M[k][ax],np.zeros(nn),(weight*reg*ww).ravel())
    J=sp.vstack(rows,format='csr');rhs=np.concatenate(rhs)
    precondition=1/np.maximum(np.asarray(J.power(2).sum(axis=0)).ravel()**.5,1e-3)
    ans=lsmr(J@sp.diags(precondition),rhs,damp=.006*reg,atol=2e-6,btol=2e-6,maxiter=245)
    raw=precondition*ans[0];delta=tangent(j,b.calc(raw),L)
    den=[1.,1.,p[...,0],1.,p[...,0],p[...,0]**2]
    sizes=[float((NORM(delta[k])/np.maximum(q,.014)).max()) for k,q in enumerate(den)]
    limits=np.array([trust,.36,.36,2.4,1.7,2.1]);fac=float(min(1.,np.min(limits/np.maximum(sizes,1e-16))))
    return raw*fac,dict(variables=b.n,rows=len(rhs),blocks=stats,nonzeros=J.nnz,lsmr_flag=ans[1],
        lsmr_iterations=ans[2],damping=reg,initial_rhs=float(NORM(rhs)),
        linear_residual=float(NORM(J@(raw*fac)-rhs)),requested_six_norms=sizes,
        limits=limits.tolist(),actual_linear_trust=fac)

def replay(base,old_controls,radial,old_r,old_steps,steps,etas,t,n,L):
    # The certified mother uses its original 5*old_r evaluation throughout.
    j=mother.raw_replay(base,old_controls,radial,old_r,old_steps,t,n)
    b=cap.Basis(t,2*np.pi*np.arange(n)/n,31,False)
    for c,eta in zip(steps,etas,strict=True):
        j=advance(j,b.calc(c),L,eta)
    return j

def derivatives(base,old_controls,radial,old_r,old_steps,steps,etas,n,h,L):
    t=np.array([A+.004,.386,.509508,.540198,.57825,.685,.882089,.9622193312,1.18,1.4732,1.67,gn.TMAX-.05])
    def read(tt):
        return replay(base,old_controls,radial,old_r,old_steps,steps,etas,tt,n,L)
    j=read(t);x=j[0];u=2*np.pi/n
    row=[read(t+a*h)[0] for a in (-2,-1,1,2)]
    def first(v,h):return (v[0]-8*v[1]+8*v[2]-v[3])/(12*h)
    def second(v,c,h):return (-v[0]+16*v[1]-30*c+16*v[2]-v[3])/(12*h*h)
    def ang(v):return [np.roll(v,-i,axis=1) for i in (-2,-1,1,2)]
    xt=first(row,h)
    ds=[xt,first(ang(x),u),second(row,x,h),first(ang(xt),u),second(ang(x),x,u)]
    return dict(angular=n,radial_increment=h,stations=t.tolist(),
        five_direct_errors=[float(NORM(q-w).max()) for q,w in zip(ds,j[1:],strict=True)])

def main():
    parser=argparse.ArgumentParser()
    for key in ('config','parent','normal','cuts','hard','flow','ball','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes())
    out=a.out;out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',steps=[],held=[],old_fits=0,old_PDE=0,old_LSMR=0,
        continuous_metric_and_reach_verified=False,axial_lambda=.23,normal_chords='independent reading')
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic
        old.save_json(out/'summary.json',doc)
    save()
    try:
        pre,src,earlier=prev.read_inputs(a,cfg)
        flow=cfg['flow'];fr=json.loads(old.checked(a.flow,flow['summary']).read_bytes())
        if not fr['flow'][-1]['lambda_interval']['open_lower']<.23<fr['flow'][-1]['lambda_interval']['open_upper']:
            raise ValueError('returned common axial field changed')
        q=cfg['ball'];rr=json.loads(old.checked(a.ball,q['summary']).read_bytes())
        if (rr['status']!='complete' or rr['state']!=q['state'] or rr['source']!=cfg['hard']['state']
                or [row['file'] for row in rr['held']]!=q['maps'] or rr['accepted']!=4):
            raise ValueError('unidentified four-step physical sphere')
        with np.load(old.checked(a.ball,q['state']),allow_pickle=False) as f:
            old_steps=f['increments'].copy();old_r=float(f['radius']);original_knots=f['radial_knots'].copy()
            if (str(f['source'])!=cfg['hard']['state']['sha256'] or str(f['field'])!=rr['field']['sha256']
                    or old_steps.shape!=(4,1824) or old_r!=rr['r']):
                raise ValueError('wrong four compositions or old chart')
        mo=[hard.read_map(a.ball,s) for s in q['maps']]
        hk=cfg['hard'];hr=json.loads(old.checked(a.hard,hk['summary']).read_bytes())
        if hr['state']!=hk['state']:raise ValueError('wrong inherited radial state')
        with np.load(old.checked(a.hard,hk['state']),allow_pickle=False) as f:
            radial=f['coefficients'].copy()
            if float(f['radius'])!=old_r:raise ValueError('changed mother radial radius')
        with np.load(old.checked(a.cuts,cfg['cuts']['state']),allow_pickle=False) as f:
            old_controls=f['coefficients'].copy()
        base=cap.Canonical(src[-1],pre,earlier['held'][-1]['pole_cartesian_stretches'],earlier['held'][-1]['pole_shape'])
        r=float(cfg['settings']['r']); L=float(np.nextafter(5*r,0.))
        if not old_r<r<.3065:raise ValueError('changed research radius')
        curve=mother.Axial(np.array([0.,2.]),np.array([0.,.46]))
        P0=old.physical(pre,pre['j'],protected=True)
        pre['fmin']=float(test_flow(P0['X'],P0['N'],r,curve).min())
        pre['sigma_min']=float(DOT(P0['X'],P0['N']).min())
        train=hard.clipped(mo[0],hard.prime_indices(mo[0]))
        check=hard.clipped(mo[1],hard.prime_indices(mo[1]))
        b=cap.Basis(train['t'],train['u'],31,True)
        bc=cap.Basis(check['t'],check['u'],31,False)
        if not np.array_equal(b.knots,original_knots):raise ValueError('changed original radial basis')
        j0=train['j'];j1=check['j'];pt=pole_chart(train);pt1=pole_chart(check)
        z0,_=evaluate(train,pre,j0,pt,r,curve);z1,_=evaluate(check,pre,j1,pt1,r,curve)
        norm0,norm1=normalized(z0),normalized(z1)
        def pair(x,y):
            a0,a1=score(x,norm0),score(y,norm1)
            return max(a0,a1)+.12*(a0+a1)/2
        bank=[];caps=[];settings=cfg['settings']
        doc.update(source=q['state'],incoming_increment_count=len(old_steps),old_r=old_r,r=r,L=L,
            initial_room=cap_room(old_r,r,[]),initial=[z0,z1],protected_axial_margin=pre['fmin'],
            working_sites=[[len(x['t']),len(x['u'])] for x in (train,check)],basis_variables=b.n)
        def commit():
            doc['state']=old.save_npz(out/'native-ball-steps-after-e36c.npz',
                increments=np.stack(bank) if bank else np.zeros((0,b.n)),etas=np.array(caps),
                parent=np.array(q['state']['sha256']),radius=r,L=L,original_radius=old_r,
                old_four=old_steps,radial_knots=b.knots)
            doc['accepted']=len(bank);doc['certified_global_room']=cap_room(old_r,r,caps)
            doc['D_upper']=doc['certified_global_room']['D_upper'];save()
        commit()
        for it,(reg,xyz,eta0) in enumerate(zip(settings['damping'],settings['trust_xyz'],settings['native_eta'],strict=True)):
            before=pair(z0,z1)
            step,info=build(train,j0,b,pt,pre,r,curve,.035,reg,xyz,L)
            v0=b.calc(step);v1=bc.calc(step);pp=polar_native(b,step)
            row=dict(index=it,linearization=info,score_before=before,trials=[],
                     source=doc['state'],eta0=eta0)
            row['proposal']=old.save_npz(out/f'native-ball-proposal-{it}.npz',coefficients=step,
                                         parent=np.array(doc['state']['sha256']))
            doc['steps'].append(row);save()
            if it==0:
                for h in (1e-5,5e-6):
                    dnum=(advance(j0,h*v0,L,eta0)-advance(j0,-h*v0,L,eta0))/(2*h)
                    expected=tangent(j0,v0,L);diff=dnum-expected
                    row.setdefault('central',[]).append(dict(h=h,six=[float(NORM(w).max()) for w in diff]))
                # Same sparse product used in every physical residual; one full-vector check.
                mats=tangent_matrices(j0,b,L);expected=tangent(j0,v0,L)
                row['sparse_six_error']=[max(float(np.max(abs((m@step).reshape(z.shape[:2])-z[...,i])))
                    for i,m in enumerate(mm)) for mm,z in zip(mats,expected,strict=True)]
                del mats;save()
                if max(row['sparse_six_error'])>2e-7:raise ArithmeticError('incorrect native physical tangent')
            best=None
            for f in settings['fractions']:
                try:
                    eta=f*eta0;room=cap_room(old_r,r,caps+[eta])
                    nt=advance(j0,f*v0,L,eta);po=advance(pt,f*pp,L,eta)
                    ov=advance(j1,f*v1,L,eta);pov=advance(pt1,f*pp,L,eta)
                    z,_=evaluate(train,pre,nt,po,r,curve);v,_=evaluate(check,pre,ov,pov,r,curve)
                    sc=pair(z,v);delta=nt-j0
                    item=dict(f=f,eta=eta,score=sc,first=z,second=v,room=room,
                              max_physical_six=[float(NORM(w).max()) for w in delta],
                              minimum_sampled_h=min(float((1-DOT(y[0]/L,y[0]/L)).min()) for y in (nt,ov)))
                    if (sc<before-1e-7 and not z['duplicate'] and not v['duplicate']
                            and min(z['flow'],v['flow'])>.025 and room['h_lower']>.004
                            and (best is None or sc<best[0])):
                        best=(sc,f,eta,nt,po,ov,pov,z,v)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:
                    item=dict(f=f,error=repr(error))
                row['trials'].append(item);save()
            if best is None:
                row['accepted']=0.;save()
                if it and doc['steps'][it-1]['accepted']==0:break
            else:
                sc,f,eta,j0,pt,j1,pt1,z0,z1=best
                row.update(accepted=f,score_after=sc);bank.append(f*step);caps.append(eta);commit()
        for no,d in enumerate(mo):
            bas=cap.Basis(d['t'],d['u'],31,False);j=d['j'];pole=pole_chart(d)
            for c,eta in zip(bank,caps,strict=True):
                j=advance(j,bas.calc(c),L,eta);pole=advance(pole,polar_native(bas,c),L,eta)
            v,P=evaluate(d,pre,j,pole,r,curve,True);pp=read_pole(pole)
            v.update(source=q['maps'][no],change_from_e36c=gn.motion(d,j),
                sampled_min_h=float((1-DOT(j[0]/L,j[0]/L)).min()),
                D_mathematical_upper=doc['D_upper'],certified_global_h=doc['certified_global_room']['h_lower'])
            v['file']=old.save_npz(out/f'new-native-ball-position-{no}.npz',t=d['t'],u=d['u'],
                p=d['p'][None],pole=pp['pole'],pole_shape=pp['pk'],pole_cartesian_stretches=pp['stretch'],
                clock_squared=P['la'],radius_squared=P['rad']*d['p']**2,
                X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5])
            doc['held'].append(v);save()
        doc['independent_position_derivatives']=[]
        for n,h in ((1536,2e-4),(3072,1e-4),(3072,5e-5)):
            doc['independent_position_derivatives'].append(derivatives(base,old_controls,radial,old_r,
                old_steps,bank,caps,n,h,L));save()
        doc['status']='complete';save()
    except Exception as error:
        doc.update(status='partial',error=repr(error),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
