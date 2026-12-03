"""Continue the actual 0a81 complete sphere with a live whole-origin envelope.

The free cap has a single Hermite/Fourier position, a Cartesian pole and
physical Cauchy data. Every iteration fits the full Gram and both signs of
principal curvature. The continuous radial/angular position envelope is an
active shape constraint. All physical/spectral evaluations keep their own
finite-precision scope. No parent fit or Cauchy development is performed.
"""
import argparse,json,time,traceback
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
import r938_solve_the_sparse_full_Cartesian_metric_and_polar_shape_of_the_actual_wide_sphere as gn
import r938_the_continuous_origin_ball_of_a_registered_Cartesian_Hermite_Fourier_cap as cap
from r938_solve_the_sparse_full_Cartesian_metric_and_polar_shape_of_the_actual_wide_sphere import (
    old,DOT,NORM,vecop,diag,take,form,combine,polar_modes)
RADIUS=.3005
A=gn.A
def jmetric(d,j):
    P=gn.jmetric(d,j);g=P['g'];nu=len(d['u'])
    if nu%96:raise ValueError('all reads use the same 96 fixed donor labels')
    ids=np.arange(0,nu,nu//96);mix=old.smooth((d['t']-A)/.027)
    la=1+mix*(g[:,ids,0].mean(axis=1)-1);ra=1+mix*(g[:,ids,2].mean(axis=1)-1)
    M=g/np.stack((la,np.sqrt(la*ra),ra),axis=-1)[:,None,:]-np.array(old.G0)
    op=(abs(M[...,0]+M[...,2])+np.hypot(M[...,0]-M[...,2],2*M[...,1]))/2
    P.update(M=M,op=op,la=la,rad=ra,mix=mix,ids=ids)
    return P
def linear_step(d,c,basis,pre,canonical,reg,trust,ballrows):
    delta=basis.calc(c);j=d['j']+delta
    pole,pk,sl=basis.pole_with_base(c,canonical);d={**d,'pole':pole}
    P=jmetric(d,j);nr,nu=P['area'].shape;ntot=nr*nu
    M=basis.M
    p=d['p'][:,None,None];T=P['T'];e=P['e'];N=P['N'];g=P['g'];h=P['h']
    r=RADIUS
    def dn(a):
        a=a-N*DOT(N,a)[...,None];den=P['area'][...,None]
        return vecop(M[2],np.cross(T,a)/(p*den))+vecop(M[1],np.cross(a,e)/den)
    dG=(2*vecop(M[1],T),vecop(M[1],e)+vecop(M[2],T/p),2*vecop(M[2],e/p))
    dH=(dn(j[3])+vecop(M[3],N),dn(j[4]/p)+vecop(M[4],N/p),
        dn(j[5]/p**2)+vecop(M[5],N/p**2))
    i48=np.arange(0,nu,nu//96);row=np.repeat(np.arange(nr),96);col=(np.arange(nr)[:,None]*nu+i48).ravel()
    R=sp.csr_matrix((np.repeat(P['mix']/96,96),(row,col)),shape=(nr,ntot))
    repeat=sp.csr_matrix((np.ones(ntot),(np.arange(ntot),np.repeat(np.arange(nr),nu))),shape=(ntot,nr))
    la=P['la'];ra=P['rad'];dlogla=repeat@diag(1/la)@R@dG[0];dlogra=repeat@diag(1/ra)@R@dG[2]
    coords=P['M']+np.array(old.G0)
    inv=[1/la,1/np.sqrt(la*ra),1/ra];dl=[dlogla,(dlogla+dlogra)*.5,dlogra]
    dM=[diag(np.repeat(v,nu))@x-diag(coords[...,i])@dl[i] for i,(v,x) in enumerate(zip(inv,dG,strict=True))]
    rows=[];rhs=[];count={}
    def put(name,J,v,weight=1.):
        z=np.asarray(v,dtype=float).ravel()
        if not len(z):return
        f=np.broadcast_to(weight,z.shape).ravel();rows.append(J.multiply(f[:,None]).tocsr())
        rhs.append((-z*f).ravel());count[name]=count.get(name,0)+len(z)
    wt=np.sqrt(np.clip(np.gradient(d['t'])/np.mean(np.gradient(d['t'])),.18,2.5))[:,None]
    nw=wt*(.72+3.8*(P['op']/max(.005,P['op'].max()))**3)
    for i,v in enumerate(dM):put('whole_common',v,P['M'][...,i],(nw*(np.sqrt(2.) if i==1 else 1.)).ravel())
    # Ordered relative changes include all original angles, hence both reflected signs of the mixed entry.
    G=old.matrix_entries(g);Z=np.linalg.inv(np.linalg.cholesky(G));allrows=[]
    for it in range(nr):
        K=Z[it,:,None]@G[it,None]@np.swapaxes(Z[it],-1,-2)[:,None];eig,EV=np.linalg.eigh(K)
        rad=eig[...,-1];ids=np.argpartition(rad.ravel(),-5)[-5:];ii,jj=np.unravel_index(ids,rad.shape)
        for i,k in zip(ii,jj,strict=True):
            a=Z[it,i].T@EV[i,k,:,-1];allrows.append((float(rad[i,k]),it*nu+i,it*nu+k,form(a)))
    allrows.sort(reverse=True,key=lambda q:q[0]);allrows=allrows[:420]
    L=np.array([q[0] for q in allrows]);i0=np.array([q[1] for q in allrows]);i1=np.array([q[2] for q in allrows]);w=np.stack([q[3] for q in allrows])
    put('actual_phase',combine(dG,w,i1)-diag(L)@combine(dG,w,i0),L-1,3.0)
    for k in (0,1):
        cur=P['eig'][...,k].ravel();z=np.flatnonzero(abs(cur)*r>.966)
        if len(z):
            W=form(P['vec'][...,k]).reshape(ntot,3)[z]
            # P['vec'][...,k] is the k-th eigenvector, normalized in the actual g.
            dd=combine(dH,W,z)-diag(cur[z])@combine(dG,W,z)
            put('focal',diag(r*np.sign(cur[z]))@dd,r*abs(cur[z])-.966,2.5)
    X=P['X'];H=DOT(X[...,:2],N[...,:2])-r*DOT(N[...,:2],N[...,:2])
    active=np.flatnonzero(H.ravel()<0.)
    if len(active):
        ax=X-2*r*N;ax=ax.copy();ax[...,2]=0
        nh=N.copy();nh[...,2]=0
        ds=vecop(M[0],nh)+dn(ax);put('horizontal_support',-take(ds,active),-H.ravel()[active],3.5)
    near=[(val,row) for val,row in ballrows if val>1.494]
    if near:
        z=np.array([v-1.494 for v,_ in near]);jj=sp.csr_matrix(np.stack([a for _,a in near]))
        put('whole_Bernstein_origin_ball',jj,z,22*(.55+z/max(.001,z.max())))
    # The old directed chord sample is read for every nonlinear trial; fit
    # the most threatening directed pairs of this same true physical cloud.
    pc,no,variation=old.cloud(pre,d,P,48,32);ii,_,_,_=old.pairs(pc,no,95)
    # Map cloud indices to free (radial,longitude) rows and reflection signs.
    sa=np.unique(np.rint(np.linspace(0,len(pre['t'])-1,17)).astype(int))[:-1]
    sb=np.unique(np.rint(np.linspace(0,nr-1,32)).astype(int));sj=np.rint(nu*np.arange(48)/48).astype(int)%nu
    npr=len(sa)*48;frow=(sb[:,None]*nu+sj).ravel();part=npr+len(frow)
    site=np.r_[np.full(npr,-1),frow,np.full(npr,-1),frow,np.full(48+2,-1)].astype(int)
    if len(site)!=len(pc):raise ArithmeticError('Directed cloud material mismatch')
    flip=np.ones((len(pc),3));flip[part:2*part,2]=-1
    side=(site>=0);nidx=np.maximum(site,0)
    a,b=ii.T;dd=pc[b]-pc[a];sq=DOT(dd,dd);dot=DOT(dd,no[a]);val=2*r*abs(dot)/sq
    good=val>.966;a,b,dd,sq,dot,val=a[good],b[good],dd[good],sq[good],dot[good],val[good]
    if len(a):
        def directX(ind,vec):
            za=vec*flip[ind]*side[ind,None]
            ans=sum(take(M[0][j],nidx[ind]).multiply(za[:,j,None]) for j in range(3)).tocsr()
            # A0, the polar constant vertical column is the only change of
            # pole position. The south pole moves oppositely.
            k=basis.edges[2]+len(basis.use)*len(basis.modes[2])+polar_modes(2).index((0,0))
            coeff=np.where(ind==len(pc)-2,vec[:,2],np.where(ind==len(pc)-1,-vec[:,2],0.))
            return ans+sp.csr_matrix((coeff,(np.arange(len(ind)),np.full(len(ind),k))),shape=(len(ind),basis.n))
        def directN(ind,vec):
            z=nidx[ind];v=vec*flip[ind]*side[ind,None];nn=N.reshape(-1,3)[z]
            v=(v-nn*DOT(nn,v)[:,None])/P['area'].ravel()[z,None]
            a=np.cross(T.reshape(-1,3)[z],v)/np.repeat(d['p'],nu)[z,None]
            b=np.cross(v,e.reshape(-1,3)[z])
            return sum(take(M[2][k],z).multiply(a[:,k,None])+take(M[1][k],z).multiply(b[:,k,None]) for k in range(3))
        cw=2*r*(np.sign(dot)[:,None]*no[a]/sq[:,None]-2*abs(dot)[:,None]*dd/sq[:,None]**2)
        cn=2*r*dd*np.sign(dot)[:,None]/sq[:,None]
        jac=directX(b,cw)-directX(a,cw)+directN(a,cn)
        put('active_true_chord',jac,val-.966,2.4)
    # Independent polar signed L and N: common stretch is free; their
    # relative anisotropy, both true curvatures, and height are measured.
    cc=basis.n;ii=np.eye(cc)
    def po(y):
        pos,kp,ss=basis.pole_with_base(y,canonical)
        return np.r_[(ss[0]**2-ss[1]**2)/(ss@ss/2),np.maximum(0.,r*abs(kp)-.966),max(0.,pos[2]-1.494)]
    # Only seven columns can influence the second Cartesian jet at the pole.
    cols=[]
    for ax in range(3):
        first=basis.edges[ax]+len(basis.use)*len(basis.modes[ax])
        for k,j in ((1,0),) if ax<2 else ((0,0),(0,1),(2,0)):
            cols.append(first+polar_modes(ax).index((k,j)))
    Jp=np.zeros((4,cc))
    for col in cols:Jp[:,col]=(po(c+1e-6*ii[col])-po(c-1e-6*ii[col]))/(2e-6)
    put('true_pole',sp.csr_matrix(Jp),po(c),8.)
    # Keep both metric residuals strong near their maximum, while treating
    # the bending term as trust on the update, not a penalty on the base.
    for ax in range(3):
        for slot,factor in ((0,.40),(1,.20),(2,.12),(3,.045),(4,.034),(5,.028)):
            w0=wt*(np.ones((1,nu)))
            pp=d['p'][:,None]
            if slot in (2,4):w0=w0/np.maximum(.13,pp)
            if slot==5:w0=w0/np.maximum(.13,pp)**2
            put('update_damping',M[slot][ax],np.zeros(ntot),(reg*factor*w0).ravel())
    jac=sp.vstack(rows,format='csr');b=np.concatenate(rhs)
    norms=np.maximum(np.sqrt(np.asarray(jac.power(2).sum(axis=0)).ravel()),1e-3)
    precon=1/norms;K=jac@sp.diags(precon)
    ans=lsmr(K,b,damp=.005*reg,atol=2e-6,btol=2e-6,maxiter=260)
    raw=precon*ans[0];corr=basis.calc(raw)
    # Component-independent physical trust. The unscaled tangent and all
    # line-search fractions are retained even on a zero accepted step.
    maxmove=float(NORM(corr[0]).max());maxvel=max(float(NORM(corr[1]).max()),float(NORM(corr[2]/p).max()))
    fac=min(1.,trust/max(1e-15,maxmove),.55/max(1e-15,maxvel));out=fac*raw
    return out,dict(lsmr_stop=int(ans[1]),lsmr_iterations=int(ans[2]),residual_norm=float(ans[3]),normal_residual_norm=float(ans[4]),
        model_initial=float(NORM(b)),linear_trial_norm=float(NORM(jac@out-b)),variables=basis.n,rows=len(b),nonzeros=jac.nnz,
        blocks=count,raw_max_position=maxmove,raw_max_velocity=maxvel,trust_scale=fac,regularization=reg)

def read_inputs(args,cfg):
    parent=cfg['parent'];w=cfg['previous']
    oldsum=json.loads(old.checked(args.parent,parent['summary']).read_bytes())
    p=old.original(old.checked(args.parent,oldsum['prefix_native_fields']))
    act=json.loads(old.checked(args.normal,w['summary']).read_bytes())
    if act['state']!=w['state'] or [k['data'] for k in act['held']]!=w['maps']:raise ValueError('different actual 840-variable state')
    with np.load(old.checked(args.normal,w['state']),allow_pickle=False) as state:
        if state['coefficients'].size!=840 or np.linalg.norm(state['coefficients'])<1e-8:raise ValueError('missing selected nonzero parent')
    src=[old.original(old.checked(args.normal,x)) for x in w['maps']]
    if p['t'][68]!=A or any(z['t'][0]!=A for z in src):raise ValueError('different hard cut')
    p['j']=p['j'][:,:69]
    for key in ('t','p','clock','radius'):p[key]=p[key][:69]
    pp=old.physical(p,p['j'],protected=True);p['sampled_k']=float(pp['k'].max());p['normmax']=NORM(p['j'][0]).max()
    p['measured_metric']=float(pp['op'].max());p['nh2']=DOT(pp['N'][...,:2],pp['N'][...,:2])
    p['support0']=DOT(pp['N'][...,:2],pp['X'][...,:2])
    return p,src,act

def evaluate(d,b,c,pre,base,deep):
    pole,pk,sl=b.pole_with_base(c,base);j=d['j']+b.calc(c);d={**d,'pole':pole};P=jmetric(d,j)
    x=P['X'];N=P['N'];rho=DOT(N[...,:2],N[...,:2]);H=DOT(N[...,:2],x[...,:2])-RADIUS*rho
    k=max(float(P['k'].max()),pre['sampled_k'],float(abs(pk).max()))
    rdata=old.reading(d,pre,P,False);D=rdata['D_sample'];phase=rdata['all_ordered_phase']
    pole_error=float(max(abs(sl**2/(sl@sl/2)-1)));pole_phase=float((sl.max()/sl.min())**2-1)
    q=P['g'][...,0]-P['g'][...,1]**2/P['g'][...,2];sch=(q.max(axis=1)-q.min(axis=1))/(q.max(axis=1)+q.min(axis=1))
    i,u=np.unravel_index(H.argmin(),H.shape);im,um=np.unravel_index(P['op'].argmax(),P['op'].shape)
    ik,uk=np.unravel_index(P['k'].argmax(),P['k'].shape)
    if deep:
        pc,normal,_=old.cloud(pre,d,P,48,32);_,rr,ij,dup=old.pairs(pc,normal,1)
        opt=cap.optimum(P['g']);ii=int(np.argmax(opt['error']))
        sharp=dict(error=float(opt['error'][ii]),t=float(d['t'][ii]),aspect=float(opt['aspect'][ii]),
                   optimal_a=float(opt['a'][ii]),optimal_b=float(opt['b'][ii]),
                   angular_pair=[float(d['u'][opt[s][ii]]) for s in ('max_direction_index','min_direction_index')])
    else:rr=rdata['radius'];ij=rdata['pair'];dup=rdata['duplicate'];sharp=None
    return dict(common=max(pole_error,float(P['op'].max()),pre['measured_metric']),phase=max(pole_phase,phase),D_sample=D,
        k=k,focal_at_D=k*D/10,focal_at_fixed_r=k*RADIUS,normal_ball_radius=rr,chord_at_fixed_r=RADIUS/rr,
        chord_at_D=D/(10*rr),signed_support_min=float(H.min()),support_at=[float(d['t'][i]),float(d['u'][u])],
        metric_at=[float(d['t'][im]),float(d['u'][um])],curvature_at=[float(d['t'][ik]),float(d['u'][uk])],
        peak_regular_curvature=float(P['k'][ik,uk]),duplicate=bool(dup),angular_pair=ij,pole=pole.tolist(),pole_shape=pk.tolist(),
        pole_stretch=sl.tolist(),pole_anisotropy=pole_error,Schur=float(sch.max()),Schur_t=float(d['t'][sch.argmax()]),
        sharp_common_all_observed_angles=sharp,protected_support_at_fixed_r=float((pre['support0']-RADIUS*pre['nh2']).min())),P
def compact(v):
    return {k:v[k] for k in ('common','phase','D_sample','k','focal_at_D','focal_at_fixed_r','chord_at_fixed_r',
      'signed_support_min','support_at','metric_at','curvature_at','Schur','Schur_t','pole','pole_shape','sharp_common_all_observed_angles')}
def score(v,radius,ref):
    vv=lambda a,rad:np.array([a['common'],a['phase'],max(0.,a['focal_at_fixed_r']-1),max(0.,a['chord_at_fixed_r']-1),
                    max(0.,-a['signed_support_min']),max(0.,rad-5*RADIUS)])
    den=np.maximum(vv(*ref),[.022,.04,.035,.018,.008,.008])
    z=vv(v,radius)/den
    return float(.78*(np.array([.24,.15,.20,.06,.10,.25])@z)+.22*z.max())

def position_audit(base,c,mmax,n,step):
    # The finite differences act on X alone at genuinely new material points.
    t=np.array([A+.002,.3177,.3691,.4532,.716,1.252,1.51,1.64,gn.TMAX-.031])
    def ev(t):
        d=base.free_data(t,n);b=cap.Basis(t,d['u'],mmax,False)
        return d['j']+b.calc(c)
    j=ev(t);x=j[0]
    q=[ev(t+k*step)[0] for k in (-2,-1,1,2)]
    def first(y,h):return (y[0]-8*y[1]+8*y[2]-y[3])/(12*h)
    def second(y,h):return (-y[0]+16*y[1]-30*x+16*y[2]-y[3])/(12*h*h)
    du=2*np.pi/n
    def shift(a):return [np.roll(a,-k,axis=1) for k in (-2,-1,1,2)]
    xt=first(q,step);xu=first(shift(x),du)
    est=(xt,xu,second(q,step),first(shift(xt),du),second(shift(x),du))
    return dict(n=n,radial_step=step,maximum_error=[float(NORM(a-y).max()) for a,y in zip(est,j[1:],strict=True)])
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','normal','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.monotonic_ns();doc=dict(status='entered',old_PDE=0,old_840_steps=0,old_12=0,old_126=0,
       fixed_radius=RADIUS,chosen_diameter_ceiling=10*RADIUS,mathematical_waist_focal_D_ceiling=3.10,
       full_continuous_material_error_or_reach=False,stages=[],held=[])
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic;old.save_json(out/'summary.json',doc)
    save()
    try:
        pre,src,act=read_inputs(a,cfg);d0=src[-1];hold=act['held'][-1]
        base=cap.Canonical(d0,pre,hold['pole_cartesian_stretches'],hold['pole_shape'])
        # All radial and angular refinements evaluate one fixed outer position.
        # The canonical regular disk includes the pole itself separately.
        t=base.t;mid=(t[:-1]+t[1:])/2
        grids=[np.unique(np.r_[t[:-1],mid[::3]]),np.unique(np.r_[t[:-1],mid[::2]]),np.unique(np.r_[t[:-1],mid,(2*t[-2]+t[-1])/3])]
        widths=cfg['settings']['angles'];maxmode=cfg['settings']['maximum_mode']
        ds=[base.free_data(ts,n) for ts,n in zip(grids,widths,strict=True)]
        bases=[cap.Basis(d['t'],d['u'],maxmode,False) for d in ds]
        d=ds[0];b=bases[0];c=np.zeros(b.n);ball=cap.Ball(base,b)
        def persist():
            return old.save_npz(out/'whole-origin-free-pole-state.npz',coefficients=c,bulk_knots=b.knots,bulk_use=b.use,
                  base_source=np.array(cfg['previous']['maps'][-1]['sha256']),source_hard_ring=A,
                  max_mode=maxmode,polar_scale=cap.R,protected_radius=RADIUS,
                  canonical_radial_nodes=base.t,original_polar_tangents=base.slope,original_polar_shape=base.pk)
        doc['state']=persist()
        shift=base.free_data(d0['t'],len(d0['u']))
        doc['canonical_replacement']=dict(parent=cfg['previous']['state'],source_fine=cfg['previous']['maps'][-1],
            actual_six_changes_at_parent_rings=[float(NORM(z).max()) for z in shift['j']-d0['j']],
            independent_true_hard_rim_seam_from_native_table=[float(NORM(y-w).max()) for y,w in zip(ds[0]['j'][:,0],
                    pre['j'][:,68,::len(pre['u'])//len(d['u'])],strict=True)],
            position_growth_above_last_ring_vs_cartesian_first_jet=base.pole_diagnostic,
            continuous_unmeasured_part='The original continuous Cauchy traces minus the native Fourier interpolants at ring 68. Its Hermite correction is confined to [A,A+.042].')
        apr=float(np.max(np.diff(pre['t']))/2+1.064*np.pi/len(pre['u']))
        doc['protected_origin_margin']=dict(native_radius_max=float(pre['normmax']),Gram_cover_interpolation=apr,
             largest_permitted_uniform_native_position_error=5*RADIUS-float(pre['normmax'])-apr,
             native_position_directed_error_in_this_run=None)
        v,P=evaluate(d,b,c,pre,base,True);bo=ball.read(c,384)
        doc.update(variables=b.n,initial=dict(geometry=compact(v),whole_free_ball=bo),initialization_finished=True);save()
        ref=(v,bo['free_radius_upper_formula']);best_external=None
        for stage,(reg,trust) in enumerate(zip(cfg['settings']['dampings'],cfg['settings']['trust'],strict=True)):
            v,P=evaluate(d,b,c,pre,base,True);bo,rows=ball.read(c,384,gradient=True);last=bo['free_radius_upper_formula']
            ii=gn.choose_rows(d,P,cfg['settings']['radial_training'])
            # Resolve the actual diameter support, clamp, and evolving angular shape.
            rad=NORM(P['X']).max(axis=1);ii=np.unique(np.r_[ii,np.argsort(rad)[-8:]])
            tr=gn.subset(d,ii);bb=cap.Basis(tr['t'],tr['u'],maxmode,True)
            step,op=linear_step(tr,c,bb,pre,base,reg,trust,rows);del bb
            rec=dict(index=stage,base=compact(v),ball_before=last,operator=op,actual_trials=[])
            rec['plan']=old.save_npz(out/f'whole-origin-cutting-plan-{stage}.npz',source=c,step=step,training=ii)
            doc['stages'].append(rec);save();best=(score(v,last,ref),0.)
            for f in cfg['settings']['fractions']:
                try:
                    trial=c+f*step;vv,_=evaluate(d,b,trial,pre,base,True);bu=ball.read(trial,384);ub=bu['free_radius_upper_formula']
                    sc=score(vv,ub,ref);item=dict(f=f,score=sc,free_ball=ub,**compact(vv))
                    allowed=(not vv['duplicate'] and vv['pole'][2]>RADIUS and
                             ub<max(last,5*RADIUS)+min(.00035,.002*max(0.,last-5*RADIUS)))
                    if allowed and sc<best[0]-1e-6:best=(sc,f)
                    if best_external is None or sc<best_external[0]:best_external=(sc,trial.copy())
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:item=dict(f=f,error=repr(exc))
                rec['actual_trials'].append(item);save()
            rec['accepted']=float(best[1]);c+=best[1]*step;doc['state']=persist();save()
        doc['accepted_count']=sum(int(x['accepted']!=0.) for x in doc['stages'])
        doc['final_free_ball']=ball.read(c,768,all_rows=True)
        for i,(d,b) in enumerate(zip(ds,bases,strict=True)):
            v,P=evaluate(d,b,c,pre,base,True);j=P['j'];v['actual_added_movement']=gn.motion(d,j)
            v['file']=old.save_npz(out/f'whole-origin-Cartesian-free-polar-map-{i}.npz',t=d['t'],u=d['u'],p=d['p'][None],
                  pole=np.array(v['pole']),pole_shape=np.array(v['pole_shape']),pole_cartesian_stretches=np.array(v['pole_stretch']),
                  clock_squared=P['la'],radius_squared=P['rad']*d['p']**2,
                  X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5])
            doc['held'].append(v);save()
        if not doc['accepted_count'] and best_external is not None:
            doc['lowest_scoring_nonzero']=old.save_npz(out/'declined-nonzero-origin-trial.npz',coefficients=best_external[1])
        if doc['final_free_ball']['free_radius_upper_formula']+2e-10<max(
            max(float(row['D_sample'])/2 for row in doc['held'])-1e-10,0.
        ) and pre['normmax']<max(float(row['D_sample'])/2 for row in doc['held'])-1e-8:
            raise ArithmeticError('Whole free-cap envelope is below a physical candidate point')
        doc['independent_full_position_six_jet']=[position_audit(base,c,maxmode,1536,2e-4),position_audit(base,c,maxmode,3072,1e-4)]
        doc['status']='complete continuation of the actual 0a81 shape with a live continuous free-cap ball envelope';save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
