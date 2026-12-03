"""Release six native intervals of the actual wide shoulder and solve in Cartesian acceleration.
The old 228-control and 60-control fits are restored, never rerun.
Every angular derivative of a boundary extension comes from the position traces X,Xt,Xtt.
"""
import argparse
import json
import math
import time
import traceback
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.special import jacobi
from scipy.optimize import linprog

import r938_clamp_the_certified_wide_shoulder_to_a_free_Cartesian_cap_with_a_common_clock as cart
import r938_separate_the_two_real_axis_peaks_and_take_one_clamped_physical_Hermite_step as old

A=.30131541102249393
C=old.C
B=C+.42
JET=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
I=np.array(old.G0)

def restore(args,cfg):
    par=cfg['parent'];mom=cfg['moment_parent'];mat=cfg['material_parent']
    h=json.loads(old.checked(args.parent,par['summary']).read_bytes())
    if h['frozen']!=par['frozen']:raise ValueError('Unexpected whole cap controls')
    pre=old.original(old.checked(args.parent,h['prefix_native_fields']))
    if pre['t'][68]!=A or pre['t'][-1]!=C or len(pre['t'])!=75:raise ValueError('Wrong native cuts')
    mh=json.loads((args.moment/'summary.json').read_bytes())
    if old.metadata(args.moment/'summary.json')['sha256']!=mom['summary_sha256']:raise ValueError('Different moment read')
    rec=mh['levels'][1]['candidates']['physical_shape_moment']
    d=old.checked(args.moment,rec['definition'])
    if old.metadata(d)['sha256']!=mom['definition_sha256']:raise ValueError('Different continuous certified position')
    rims={}
    for index,t in ((68,A),(74,C)):
        ref=next(v['field'] for v in rec['readings'][-1]['saved_physical_circles'] if v['index']==index)
        with np.load(old.checked(args.moment,ref),allow_pickle=False) as f:
            j=f['jets'].copy()
            if float(f['t'])!=t or len(f['u'])!=3840:raise ValueError('Full angular trace unavailable')
            if not np.array_equal(j[:,::3840//len(pre['u'])],pre['j'][:,index]):raise ValueError('Different native points')
            rims[index]=j
    name,nb,sha=mat['nested'][1];file=old.checked(args.material,dict(name=name,bytes=nb,sha256=sha))
    seed=cart.old.Seed(file,1)
    with np.load(old.checked(args.parent,par['frozen']),allow_pickle=False) as f:
        coeff=f['base188'].copy();caps=f['new'].copy()
        if float(f['prefix_end'])!=C or str(f['prefix_definition'])!=mom['definition_sha256']:raise ValueError('Wrong old cap')
    # A *single* new full angular evaluation of this right rim avoids ever
    # substituting different nominal Cauchy functions on different held grids.
    out=cart.Exterior(seed,coeff,rims[74],C,np.array([B]),3840,3840)
    right=out.position(caps)[:,0]
    layouts=[old.original(old.checked(args.parent,meta)) for meta in par['maps']]
    for d in layouts:
        b=np.flatnonzero(d['t']==B)
        if len(b)!=1 or np.max(abs(right[:,::3840//len(d['u'])]-d['j'][:,b[0]]))>5e-7:
            raise ValueError('The single right rim disagrees with an actual old map')
    return h,pre,layouts,rims[68],rims[74],right,seed,coeff,caps

def phi(x):
    return np.clip(x,0,1)**3*(10-15*np.clip(x,0,1)+6*np.clip(x,0,1)**2)

def hermite(t,u,start,end,left,right):
    """Minimum integrated squared third time derivative, at each physical longitude."""
    L=end-start;v=(t-start)/L
    H=(Polynomial([1,0,0,-10,15,-6]),Polynomial([0,1,0,-6,8,-3]),Polynomial([0,0,.5,-1.5,1.5,-.5]))
    out=np.zeros((6,len(t),len(u),3))
    for i,(aa,bb) in enumerate(JET):
        for edge,direction,data in ((v,1,left),(1-v,-1,right)):
            for k,idx in enumerate((0,1,3)):
                vfun=data[idx];n=len(vfun);m=np.arange(n//2+1)
                spec=np.fft.rfft(vfun,axis=0)*(1j*m[:,None])**bb
                if bb%2:spec[-1]=0.
                f=np.fft.irfft(spec,n=n,axis=0)
                if n%len(u):raise ValueError('Angular layout does not divide true trace')
                if np.max(abs(u-2*np.pi*np.arange(len(u))/len(u)))>3e-15:raise ValueError('Angular labels changed')
                vals=f[::n//len(u)]
                out[i]+=((direction**(k+aa))*L**(k-aa)*H[k].deriv(aa)(edge))[:,None,None]*vals[None]
    return out

def acceleration_modes(j):
    # The two vanishing Jacobi moments keep the position and velocity free of
    # drift at the fixed outer rim. Scale by a Bernstein upper bound of acceleration.
    P=Polynomial(jacobi(j,1.,1.).c[::-1])(Polynomial([-1.,2.]))*Polynomial([0.,1.,-1.])
    I1=P.integ();I2=I1.integ()
    if max(abs(I1(1)),abs(I2(1)))>5e-8:raise ArithmeticError('Unresolved zero acceleration moments')
    # Project the last few floating ulps out of the *defined* basis: t^3(1−t)^3
    # times the interior quotient has identically zero two-jets on both ends.
    h=Polynomial([0,0,0,1])*Polynomial([1,-1])**3
    Q,rem=divmod(I2,h)
    if np.max(abs(rem.coef))>1e-7:raise ArithmeticError('Lost the common clamping polynomial')
    H=h*Q;D=H.deriv(2);n=D.degree()
    be=[]
    for i0 in range(16):
        local=D(Polynomial([i0/16,1/16]))
        be.extend(sum(local.coef[k]*math.comb(i,k)/math.comb(n,k) for k in range(i+1)) for i in range(n+1))
    scale=1/max(abs(np.array(be)))
    return H*scale

def build(d,pre,left,term,right,mer,held_index):
    n=len(d['u']);u=d['u']
    extra=np.linspace(A,C,(12,24,40)[held_index]+1,endpoint=True)[:-1]
    t=np.r_[extra,d['t']];length=len(extra)
    j0=np.concatenate((hermite(extra,u,A,C,left,term),d['j']),axis=1)
    win=t<=B
    H=np.zeros_like(j0);H[:,win]=hermite(t[win],u,A,B,left,right)
    direction=H-j0;direction[:,~win]=0.
    # Both analytic choices have identical position two-jets at the right
    # boundary. Record the actual finite discrepancy separately; outside this
    # window the frozen polar implementation is used verbatim.
    p=np.r_[[mer.at(float(v))[0] for v in extra],d['p']]
    mix=old.smooth((t-A)/.14)*old.smooth((old.TOTAL-t)/.18)
    ids=np.arange(0,n,n//48)
    la=1+mix*(old.DOT(j0[1],j0[1])[:,ids].mean(axis=1)-1)
    rad=1+mix*(old.DOT(j0[2]/p[:,None,None],j0[2]/p[:,None,None])[:,ids].mean(axis=1)-1)
    data=dict(j=j0,t=t,u=u,p=p,clock=la,radius=p**2*rad,pole=d['pole'],mix_new=mix)
    bank=[direction];names=[['minimum_jerk_blend']]
    s=(t-A)/(B-A);active=(t>A)&(t<B)
    for j in range(2,7):
        h=acceleration_modes(j)
        deriv=[np.where(active,(B-A)**(2-a)*h.deriv(a)(np.clip(s,0.,1.)),0) for a in range(3)]
        for axis in range(3):
            for k in (range(1,17,2) if axis<2 else range(0,17,2)):
                jj=np.zeros_like(j0);phase=0. if axis!=1 else -np.pi/2
                for ii,(a,b) in enumerate(JET):
                    jj[ii,:,:,axis]=deriv[a][:,None]*(float(k)**b)*np.cos(k*u[None,:]+phase+b*np.pi/2)
                bank.append(jj);names.append([j,axis,k])
    return data,np.array(bank),names

def physical(data,j):
    r=old.physical(data,j)
    r['mix']=m=data['mix_new']
    g=r['g'];ids=r['ids']
    la=1+m*(g[:,:,0][:,ids].mean(axis=1)-1)
    rad=1+m*(g[:,:,2][:,ids].mean(axis=1)-1)
    if min(rad.min(),la.min())<1e-6:raise ArithmeticError('Common metric lost rank')
    M=g/np.stack((la,np.sqrt(la*rad),rad),axis=-1)[:,None,:]-I
    r.update(la=la,rad=rad,M=M,op=(abs(M[...,0]+M[...,2])+np.hypot(M[...,0]-M[...,2],2*M[...,1]))/2)
    return r

def sample_model(data,bank,c):
    # Bank is linear in the position, normal curvature and both metrics are recomputed.
    return physical(data,data['j']+np.tensordot(c,bank,axes=(0,0)))

def summary(data,pre,P,pole_k):
    q=old.reading(data,pre,P,True);q['pole_k']=pole_k
    q['actual_k']=max(pole_k,q['actual_k']);q['curvature_product']=q['actual_k']*q['D_sample']/10
    q['true_geometric_budget']=max(q['curvature_product'],.1/q['radius_ratio'])
    # Also give the sampled constant-design ratio actually used in the tangent problem.
    q['fixed_radius_budget']=max(old.R*q['actual_k'],old.R/q['radius'])
    q['exterior_metric_peak_after_window']=float(P['op'][data['t']>B].max())
    return q
def take(z,count):
    flat=np.asarray(z).ravel();k=min(count,len(flat));ids=np.argpartition(flat,-k)[-k:]
    return ids[np.argsort(flat[ids])[::-1]]

def eigmax(A):return (A[...,0]+A[...,2]+np.hypot(A[...,0]-A[...,2],2*A[...,1]))/2

def eigcov(A):
    q=np.arctan2(2*A[...,1],A[...,0]-A[...,2])/2
    return np.stack((np.cos(q)**2,np.sin(2*q),np.sin(q)**2),axis=-1)

def weight_form(x):return np.stack((x[...,0]**2,2*x[...,0]*x[...,1],x[...,1]**2),axis=-1)

def normscore(r,den):
    return max(r['metric']/den[0],r['all_ordered_phase']/den[1],(r['fixed_radius_budget']-1)/den[2],
               1+20*max(0.,r['D_sample']-3.) if r['D_sample']>3 else 0.)
def geoscore(r,ref):
    return max(r['metric']/ref['metric'],r['all_ordered_phase']/ref['all_ordered_phase'],
               max(0.,r['true_geometric_budget']-1)/max(1e-6,ref['true_geometric_budget']-1))

def rows(d,pre,P,bank,coeff,den,trust):
    g,h,M=P['g'],P['h'],P['M'];nm=len(bank);keys=[];vec=[];value=[];scale=[]
    # Records are cell rows with covectors for dM, dh and/or dg. Generalized
    # eigenvalue derivatives use the eigenvector normalized in the actual g.
    single=[]
    for sig in (1.,-1.):
        A=sig*M;lam=eigmax(A);ws=eigcov(A)
        for i0 in take(lam,100):
            i,j=np.unravel_index(i0,lam.shape);single.append((0,i,j,sig*ws[i,j],0.))
            value.append(lam[i,j]);scale.append(den[0]);keys.append(['Gram',int(i),int(j),sig])
    G=old.matrix_entries(g);H=old.matrix_entries(h);Z=np.linalg.inv(np.linalg.cholesky(G))
    kap,EV=np.linalg.eigh(Z@H@np.swapaxes(Z,-1,-2));EV=np.swapaxes(Z,-1,-2)@EV
    for j0 in (0,1):
        val=old.R*abs(kap[...,j0])-1
        for ix in take(val,120):
            i,j=np.unravel_index(ix,val.shape);k=kap[i,j,j0]
            w=old.R*np.sign(k)*weight_form(EV[i,j,:,j0])
            single.append((1,i,j,w,k));value.append(val[i,j]);scale.append(den[2]);keys.append(['curvature',int(i),int(j),j0])
    # Compare every ordered i,j at every radius for its *actual* worst real
    # eigenvector, then use that covector in the active linearization.
    ph=[]
    for t in range(len(g)):
        A=Z[t,:,None]@G[t,None]@np.swapaxes(Z[t],-1,-2)[:,None]
        a,b,c=A[...,0,0],A[...,0,1],A[...,1,1]
        ev=(a+c+np.hypot(a-c,2*b))/2
        for q in take(ev,8):
            i,j=np.unravel_index(q,ev.shape)
            th=.5*np.arctan2(2*b[i,j],a[i,j]-c[i,j])
            v=Z[t,i].T@np.array([np.cos(th),np.sin(th)])
            ph.append((float(ev[i,j]),t,int(i),int(j),weight_form(v)))
    ph=sorted(ph,key=lambda a:a[0],reverse=True)[:180]
    for lam,t,i,j,w in ph:
        value.append(lam-1);scale.append(den[1]);keys.append(['phase',t,i,j])
    pts,N,to=old.cloud(pre,d,P,48,32)
    ab,_,_,dup=old.pairs(pts,N,240)
    if dup:raise ValueError('Coincident material points in active spatial cloud')
    i,j=ab.T;delta=pts[j]-pts[i];sq=old.DOT(delta,delta);sg=old.DOT(delta,N[i])
    val=2*old.R*abs(sg)/sq-1
    value.extend(val);scale.extend([den[2]]*len(val));keys.extend([['normal',int(k),int(l)] for k,l in ab])
    # A fixed-origin ball of radius 1.50 is a sufficient sampled diameter
    # design budget. Its rows never stand in for a rigorous whole-body D bound.
    base=D=old.NORM(pts);ri=take(base,90)
    for k in ri:value.append(base[k]-1.5);scale.append(0.);keys.append(['ball',int(k)])
    dr=[]
    for W in bank:
        dx,dn,dm,dh,dg=old.physical_deriv(d,P,W)
        z=[w@(dm[ii,jj] if kind==0 else dh[ii,jj]-lam*dg[ii,jj]) for kind,ii,jj,w,lam in single]
        z.extend(w@(dg[t,jj]-lam*dg[t,ii]) for lam,t,ii,jj,w in ph)
        dv,dn0=to(dx,dn);dd=dv[j]-dv[i];dq=old.DOT(dd,N[i])+old.DOT(delta,dn0[i])
        z.extend(2*old.R*(np.sign(sg)*dq/sq-2*abs(sg)*old.DOT(delta,dd)/sq**2))
        z.extend(old.DOT(pts[ri],dv[ri])/np.maximum(base[ri],1e-12));dr.append(z)
    J=np.array(dr).T;val=np.asarray(value);sc=np.asarray(scale)
    # Cap the summed acceleration coefficients of a step. Their physical
    # effects are validated nonlinearly including when the active pair moves.
    Id=np.eye(nm);zeros=np.zeros(nm)
    AA=np.r_[np.c_[J,np.zeros_like(J),-sc],
             np.c_[Id,-Id,zeros],np.c_[-Id,-Id,zeros],
             np.r_[zeros,np.ones(nm),0.][None,:]]
    bb=np.r_[-val,np.zeros(2*nm),8*trust]
    bounds=[(max(-trust,-coeff[0]),min(trust,1-coeff[0]))]+[(max(-trust,-3-x),min(trust,3-x)) for x in coeff[1:]]
    res=linprog(np.r_[zeros,1e-8*np.ones(nm),1.],A_ub=AA,b_ub=bb,bounds=bounds+[(0,trust)]*nm+[(0,None)],method='highs')
    if not res.success:raise ArithmeticError('New acceleration LP: '+res.message)
    return res.x[:nm],dict(epigraph=float(res.x[-1]),rows=len(val),active={k:sum(1 for a,v in zip(keys,res.slack) if a[0]==k and v<1e-7)
        for k in ('Gram','curvature','phase','normal','ball')},trust=trust),dict(J=J,base=val,scales=sc,
        rows_json=np.array(json.dumps(keys)),delta=res.x[:nm],initial=coeff)

def read_file(q,path,data,P):
    j=P['j'];return old.save_npz(path,t=data['t'],u=data['u'],p=data['p'][None],pole=data['pole'],X=j[0],Xt=j[1],
                 Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],clock_squared=P['la'],radius_squared=P['rad']*data['p']**2)

def independent_position(seed,coeff,caps,left,term,right,c,t,n):
    u=2*np.pi*np.arange(n)/n
    pre=t<C
    orig=np.zeros((6,len(t),n,3))
    if np.any(pre):orig[:,pre]=hermite(t[pre],u,A,C,left,term)
    if np.any(~pre):
        view=cart.Exterior(seed,coeff,term,C,t[~pre],n,n)
        orig[:,~pre]=view.position(caps)
    win=t<=B
    if np.any(win):
        allspan=hermite(t[win],u,A,B,left,right)
        orig[:,win]+=(allspan-orig[:,win])*c[0]
    span=B-A;s=np.clip((t-A)/span,0,1);live=(t>A)&(t<B)
    col=1
    for j in range(2,7):
        h=acceleration_modes(j)
        for ax in range(3):
            shift=0 if ax!=1 else -np.pi/2
            for k in (range(1,17,2) if ax<2 else range(0,17,2)):
                for ii,(aa,bb) in enumerate(JET):
                    f=span**(2-aa)*h.deriv(aa)(s)*live
                    orig[ii,:,:,ax]+=c[col]*f[:,None]*(float(k)**bb)*np.cos(k*u[None,:]+shift+bb*np.pi/2)
                col+=1
    return orig

def audit(seed,coeff,caps,left,term,right,c,n):
    sites=np.array([A+.008,C-.004,C+.018,C+.145,C+.230,B-.010,B+.003])
    dt=2e-5
    ts=np.concatenate([sites+di*dt for di in (-2,-1,0,1,2)])
    j=independent_position(seed,coeff,caps,left,term,right,c,ts,n).reshape(6,5,len(sites),n,3)
    xx=j[0];T=(xx[0]-8*xx[1]+8*xx[3]-xx[4])/(12*dt)
    TT=(-xx[0]+16*xx[1]-30*xx[2]+16*xx[3]-xx[4])/(12*dt*dt)
    u1=cart.old.periodic(xx[2],1);u2=cart.old.periodic(xx[2],2);tu=cart.old.periodic(T,1)
    return dict(n=n,dt=dt,sites=sites.tolist(),site_worst={key:old.NORM(a-j[k,2]).max(axis=1).tolist()
             for key,k,a in [('Xt',1,T),('Xu',2,u1),('Xtt',3,TT),('Xtu',4,tu),('Xuu',5,u2)]})

def main():
    ap=argparse.ArgumentParser()
    for key in ('config','material','moment','parent','out'):ap.add_argument('--'+key,required=True,type=Path)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.monotonic_ns();doc=dict(status='entered',old_PDE=0,old_228_fits=0,old_60_LP=0,old_complete_maps=0,
          new_right_high_resolution_rims=0,stages=[],held=[],protected_through=A,protected_common_Gram_upper=2.667713731486599e-7)
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic;old.save_json(out/'summary.json',doc)
    save()
    try:
        h,p,layouts,left,term,right,seed,coeff,caps=restore(a,cfg);mer=seed.old;doc['new_right_high_resolution_rims']=1
        doc['true_right_rim']=old.save_npz(out/'original-right-rim-3840.npz',t=B,u=2*np.pi*np.arange(3840)/3840,jets=right)
        clean={k:(v.copy() if hasattr(v,'copy') else v) for k,v in p.items()}
        for key in ('t','clock','radius','p'):clean[key]=clean[key][:69]
        clean['j']=clean['j'][:,:69];pf=old.physical(clean,clean['j'],protected=True)
        clean['sampled_k']=float(pf['k'].max())
        doc['protected_reading']=dict(through=A,true_k=clean['sampled_k'],metric=float(pf['op'].max()),r30=old.spatial_gates(pf,.30))
        cap_poles=[max(abs(float(x)) for x in hh['whole']['pole_shape']) for hh in h['held']]
        # Compare the new freed short carrier itself to the five existing
        # nonterminal native circles. These six fields are not used as a fit.
        f=hermite(p['t'][68:],p['u'],A,C,left,term)
        doc['freed_strip_against_all_seven_original_rings']=np.linalg.norm(f-p['j'][:,68:],axis=-1).max(axis=(1,2)).tolist()
        d,W,names=build(layouts[1],p,left,term,right,mer,1);n=len(names);c=np.zeros(n)
        P=sample_model(d,W,c);ref=summary(d,clean,P,cap_poles[1])
        den=(ref['metric'],ref['all_ordered_phase'],max(1e-6,ref['fixed_radius_budget']-1))
        doc['middle_seed']=ref;doc['basis_count']=n;doc['new_whole_meridian_window']=[A,B];save()
        def persist(c):
            return old.save_npz(out/'new-early-cut-acceleration-state.npz',coefficients=c,range=np.array([A,B]),
                names=np.array(json.dumps(names)),prefix_sha256=np.array(cfg['moment_parent']['definition_sha256']),
                frozen_far_cap_sha256=np.array(cfg['parent']['frozen']['sha256']),right_rim_sha256=np.array(doc['true_right_rim']['sha256']))
        doc['frozen']=persist(c);save()
        # A genuine change of interpolation across the entire two-jet interval
        # precedes the free acceleration modes; it is not a rerun of a prior fit.
        seeds=[]
        for k in (.125,.375,.625,1.):
            y=c.copy();y[0]=k
            try:
                rr=summary(d,clean,sample_model(d,W,y),cap_poles[1])
                seeds.append((normscore(rr,den),k,rr))
            except ValueError as e:
                doc.setdefault('singular_seed_blends',[]).append(dict(weight=k,error=str(e)))
        doc['minimum_jerk_blends']=[dict(weight=k,score=s,metric=v['metric'],phase=v['all_ordered_phase'],
             geometric=v['true_geometric_budget'],radius=v['radius'],D=v['D_sample']) for s,k,v in seeds]
        base_score=normscore(ref,den)
        if seeds and min(seeds,key=lambda z:z[0])[0]<base_score:
            base_score,c[0],ref=min(seeds,key=lambda z:z[0])
        doc['frozen']=persist(c);save()
        for step,trust in enumerate((.38,.34,.29,.22)):
            P=sample_model(d,W,c)
            delta,lp,tangent=rows(d,clean,P,W,c,den,trust)
            tr=dict(index=step,LP=lp,base_score=base_score,line=[]);doc['stages'].append(tr)
            tr['plan']=old.save_npz(out/f'new-early-local-plan-{step}.npz',**tangent);save()
            lines=[]
            for f in (1.,.5,.25,.125,.0625):
                try:
                    v=summary(d,clean,sample_model(d,W,c+f*delta),cap_poles[1]);q=normscore(v,den)
                    rec=dict(fraction=f,score=q,metric=v['metric'],phase=v['all_ordered_phase'],true_geometric=v['true_geometric_budget'],
                          fixed_radius=v['fixed_radius_budget'],D=v['D_sample'],curvature_product=v['curvature_product'],radius_ratio=v['radius_ratio'])
                    if not v['duplicate'] and v['D_sample']<=3. and q<base_score-1e-8:lines.append((q,f))
                except ValueError as e:rec=dict(fraction=f,failed=str(e))
                tr['line'].append(rec);save()
            if lines:
                base_score,f=min(lines);c+=f*delta;tr['accepted']=f
            else:tr['accepted']=0.
            doc['frozen']=persist(c);save()
        del W,d
        for lev,dl in enumerate(layouts):
            d,W,checknames=build(dl,p,left,term,right,mer,lev)
            if checknames!=names:raise ValueError('Different actual shape basis')
            P=sample_model(d,W,c);v=summary(d,clean,P,cap_poles[lev])
            ix=int(np.argmin(abs(d['t']-A)));ib=int(np.argmin(abs(d['t']-B)));nu=len(d['u'])
            v['early_six_jet_to_independent_native']=[float(np.linalg.norm(k,axis=-1).max()) for k in P['j'][:,ix]-left[:,::3840//nu]]
            v['right_six_jet_to_archived_far_cap']=[float(np.linalg.norm(k,axis=-1).max()) for k in P['j'][:,ib]-right[:,::3840//nu]]
            v['data']=read_file(v,out/f'held-one-early-whole-cap-{lev}.npz',d,P);doc['held'].append(v);save()
            del W,d,P
        doc['independent_radial_and_angular_position_checks']=[]
        for nn in (480,960):
            doc['independent_radial_and_angular_position_checks'].append(audit(seed,coeff,caps,left,term,right,c,nn));save()
        doc.update(status='completed the single early-cut acceleration design and three fixed held positions',
             exact_finite_early_seam_to_continuous_trace=False,continuous_complete_cap_metric_or_reach=False)
        save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
