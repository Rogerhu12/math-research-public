"""Reconstruct the physical ray chart and move the restored world by ambient bumps.

The saved area-law shoulder and every accepted earlier world displacement are
retained. The spherical reference frame is geodesic at each evaluation point.
The old material clock and its first derivative are carried separately.
"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial import cKDTree

from joined_material import member
from normal_world import field, maps, evaluate, aligned_vectors, select
from plane_world import Seat, transport_maps, current
from outer_angular_physics import PositionShoulder

R = .955
SHELL = 3.0
PAIRS = ((0, 0), (0, 1), (1, 1))


def dot(x, y):
    return np.sum(x*y, axis=-1)


def restore(inp, cfg):
    d, slices, _, _, _ = field(inp, cfg)
    A = np.array(cfg['actual_support_diagonal'])
    with np.load(member(inp/str(cfg['normal_archive']),
                        'actual-normal-sphere-field-and-complete-parent-provenance.npz')) as f:
        b = evaluate(d, maps(d, list(zip(f['centers'], f['angular_width']))),
                     f['coeff'], slices, A)
        if max(abs(b['vals'] - f['geom'])) > 3e-10:
            raise ArithmeticError('predecessor normal solution')
    d.update(X=b['X'], E=b['E'], B=b['B'])
    del b
    with np.load(member(inp/str(cfg['parent_archive']), cfg['parent_member'])) as f:
        seat = Seat(inp, float(f['arc_constants'][1])*2*np.pi)
    with np.load(member(inp/str(cfg['plane_archive']),
                   'actual-tangent-plane-support-field-on-the-thirty-eighth-world.npz')) as f:
        modes = [(u,w,int(k),h,H) for u,(w,k,h,H) in zip(f['centers'],f['parameters'])]
        S = transport_maps(d,seat.evaluate(d),modes)
        b = current(d,S,f['coefficients'],slices,A)
        if max(abs(b['vals']-f['values'])) > 3e-10:
            raise ArithmeticError('predecessor plane solution')
    d.update(X=b['X'], E=b['E'], B=b['B'])
    d['frame'] = np.stack((d['T'], d['Z']), axis=1)
    old = d['E'].swapaxes(1,2) @ d['E']
    means = np.empty_like(old)
    for sl in slices:
        means[sl] = old[sl].mean(axis=0)
    inv = np.linalg.inv(d['E'])
    d['target'] = inv.swapaxes(1,2) @ means @ inv
    return d, slices, seat, A


def true_ray_six(X,N,frame,B,A):
    # q = exp(-l A)X/SHELL has norm one. This solves the unique real scalar root
    # even where an old material coordinate is badly scaled.
    lo=np.full(len(X),-32.); hi=np.full(len(X),32.)
    for _ in range(61):
        mid=(lo+hi)/2
        high=np.sum((X*np.exp(-mid[:,None]*A))**2,axis=1)>SHELL**2
        lo=np.where(high,mid,lo);hi=np.where(high,hi,mid)
    l=(lo+hi)/2; W=SHELL*np.exp(l[:,None]*A); q=X/W
    if abs(np.linalg.norm(q,axis=1)-1.).max()>2e-14:
        raise ArithmeticError('failed to bracket an SPD ray')
    axis=np.eye(3)[np.argmin(abs(q),axis=1)]
    u=np.cross(q,axis); u/=np.linalg.norm(u,axis=1)[:,None]
    v=np.cross(q,u); sph=np.stack((u,v),axis=1)
    AX=X*A; den=dot(N,AX)
    if den.min() <= .01:
        raise ArithmeticError(('ray transversality',den.min()))
    e=W[:,None,:]*sph; li=-np.einsum('ni,nji->nj',N,e)/den[:,None]
    first=e+li[:,:,None]*AX[:,None,:]
    comp=frame@first.swapaxes(1,2)
    ii=-(comp.swapaxes(1,2)@B@comp)
    seconds=[]
    for i,j in PAIRS:
        base=li[:,i,None]*A*e[:,j]+li[:,j,None]*A*e[:,i]+(li[:,i]*li[:,j])[:,None]*A*AX
        if i==j:base-=X
        lij=(ii[:,i,j]-dot(base,N))/den
        seconds.append(base+lij[:,None]*AX)
    six=np.concatenate((X[:,None,:],first,np.stack(seconds,axis=1)),axis=1)
    # Invert Dpi from an independent differentiation of |exp(-lA)X|^2=1.
    weighted=frame/W[:,None,:]
    dl=np.einsum('ni,nji->nj',q,weighted)/dot(q,q*A)[:,None]
    dq=weighted-dl[:,:,None]*(q*A)[:,None,:]
    J=sph@dq.swapaxes(1,2)
    recovered=first.swapaxes(1,2)@J
    d1=float(np.max(abs(recovered-frame.swapaxes(1,2))))
    ii2=np.stack([dot(N,six[:,k]) for k in (3,4,4,5)],axis=1).reshape(-1,2,2)
    d2=float(np.max(abs(J.swapaxes(1,2)@ii2@J+B)))
    if d1>5e-10 or d2>5e-9:raise ArithmeticError(('sphere chain',d1,d2))
    return q,sph,six,J,(d1,d2,float(den.min()),float(np.linalg.det(comp).min()))


def modes_for(d,seat,inp,cfg):
    X=d['X'];f=R*abs(np.linalg.eigvalsh(d['B'])).max(axis=1)
    hard=d['depth']<=.43
    s=np.arange(8192)*seat.period/8192
    G,_,_=seat.gamma(s);plan=cKDTree(G[:,[0,2]])
    dh=plan.query(X[:,[0,2]])[0]
    # Conservative horizontal enclosure, separately enlarged by the observed
    # hard samples of the realized Hermite position. Centers preserve an open
    # neighborhood of the protected band. Full interval enclosure of the
    # realized interpolation is separate from this discrete audit.
    # Fourier triangle bounds the angular maximum of each Bernstein control;
    # nonnegative Bernstein weights then bound all intermediate depths.
    qm=PositionShoulder(inp/str(cfg['quartic_archive']),
                        SimpleNamespace(gfun=seat.gamma,R=seat.period/(2*np.pi),h=1.08))
    inhard=qm.P.x[:-1]<.43
    ctrl=qm.P.c[:,inhard]; nf=ctrl.shape[2]
    cf=np.fft.rfft(ctrl,axis=2)/nf
    mult=np.full(cf.shape[2],2.);mult[0]=1.
    if nf%2==0:mult[-1]=1.
    hull=lambda axes: np.max(np.sum(np.linalg.norm(cf[:,:,:,axes],axis=-1)*mult[None,None,:],axis=2))
    horiz=hull([0,2]);vert=hull([1])
    top=1.08+np.max(qm.lfun.c[:,inhard])+vert
    print('COHERENT_SHOULDER_POSITION_BERNSTEIN_FOURIER_HULL',nf,float(horiz),float(top),flush=True)
    pad=max(.019,float(horiz)+.003,float(dh[hard].max())+.005)
    highest=max(1.512,float(top)+.003,float(X[hard,1].max())+.005)
    base=np.hypot(np.maximum(0.,dh-pad-seat.period/16384),
                  np.maximum(0.,X[:,1]-highest))
    centers=[]; widths=[]; center_ids=[]
    for maxw,space,limit,cut in ((.23,.57,360,.982),(.51,.51,505,.963),(.92,.48,585,.94)):
        for i in np.argsort(f)[::-1][::2]:
            if f[i]<cut or len(centers)>=limit:break
            w=min(.83*base[i],maxw)
            if w<.012:continue
            if centers:
                gap=np.linalg.norm(np.asarray(centers)-X[i],axis=1)
                if np.any(gap<space*np.minimum(widths,w)):continue
            centers.append(X[i].copy());widths.append(w);center_ids.append(i)
    if not centers:raise ArithmeticError('empty physical basis')
    centers=np.asarray(centers);widths=np.asarray(widths);ids=np.asarray(center_ids[:180])
    curv,eig=np.linalg.eigh(d['B'][ids]);dom=np.argmax(abs(curv),axis=1)
    vec=eig[np.arange(len(ids)),:,dom]
    axes=np.einsum('ni,nij->nj',vec,d['frame'][ids])
    out_axes=np.vstack((np.zeros_like(centers),axes))
    return np.vstack((centers,centers[:len(ids)])),np.r_[widths,widths[:len(ids)]],out_axes,(pad,highest)


def scalar_jets(d,centers,widths,axes):
    X,N,F=d['X'],d['N'],d['frame'];B=d['B']
    tree=cKDTree(X);rr=[];cc=[];vv=[[] for _ in range(6)]
    for k,(c,w,axis) in enumerate(zip(centers,widths,axes)):
        ix=np.asarray(tree.query_ball_point(c,w),dtype=int)
        D=X[ix]-c; val=np.maximum(1-dot(D,D)/w**2,0.)
        E=np.einsum('ni,nji->nj',D,F[ix])
        n=dot(D,N[ix])
        jets=[w**2*val**5/10,-val**4*E[:,0],-val**4*E[:,1]]
        for i,j in PAIRS:
            jets.append(8*val**3*E[:,i]*E[:,j]/w**2-val**4*(float(i==j)-n*B[ix,i,j]))
        if np.linalg.norm(axis)>.5:
            # At its center this mode has only the selected normal-curvature
            # Hessian. Use the exact product rule at every other station.
            U=[10*v/w**2 for v in jets];a=D@axis;ai=F[ix]@axis;an=N[ix]@axis
            v0=.5*a*a; first=a[:,None]*ai
            jets=[v0*U[0],first[:,0]*U[0]+v0*U[1],first[:,1]*U[0]+v0*U[2]]
            for m,(i,j) in enumerate(PAIRS):
                vij=ai[:,i]*ai[:,j]-a*an*B[ix,i,j]
                jets.append(vij*U[0]+first[:,i]*U[1+j]+first[:,j]*U[1+i]+v0*U[3+m])
        rr.append(ix);cc.append(np.full(len(ix),k))
        for z,b in zip(vv,jets):z.append(b)
    index=(np.concatenate(rr),np.concatenate(cc))
    return [sparse.csr_matrix((np.concatenate(z),index),shape=(len(X),len(centers))) for z in vv]


def world(d,A,M,c):
    phi=np.array([m@c for m in M]).T
    X,N,F,B=d['X'],d['N'],d['frame'],d['B'];Y=X*A; D=np.exp(phi[:,0,None]*A)
    P=X*D
    first=D[:,None,:]*(F+phi[:,1:3,None]*Y[:,None,:])
    n=np.cross(first[:,0],first[:,1]);det=np.linalg.norm(n,axis=1)
    if det.min()<1e-9:return None
    n/=det[:,None]; orient=dot(N,n)
    sec=np.stack([D*(-B[:,i,j,None]*N+phi[:,1+i,None]*A*F[:,j]+phi[:,1+j,None]*A*F[:,i]+
                  phi[:,k+3,None]*Y+(phi[:,1+i]*phi[:,1+j])[:,None]*A*Y)
                  for k,(i,j) in enumerate(PAIRS)],axis=1)
    shape=-np.einsum('ni,nji->nj',n,sec)
    shape=shape[:,[0,1,1,2]].reshape(-1,2,2)
    G=first@first.swapaxes(1,2)
    k,kv=aligned_vectors(shape,G);eig,gv=aligned_vectors(G,d['target'])
    f=R*abs(k);logs=abs(np.log(eig));diam=2*np.linalg.norm(P,axis=1)
    support=dot(n,(P-R*n)*A)
    vals=np.array([logs.max(),f.max(),diam.max(),support.min(),det.min(),orient.min()])
    return dict(P=P,F=first,sec=sec,N=n,shape=shape,G=G,k=k,kv=kv,eig=eig,gv=gv,phi=phi,
                f=f,logs=logs,diam=diam,support=support,vals=vals)


def direction(d,A,M,b,prior):
    count=M[0].shape[1];rows=[];rhs=[]
    def add(i,jet,val,epi=0):
        v=sum(a*m.getrow(i).toarray().ravel() for a,m in zip(jet,M))
        rows.append(np.r_[v,-v,epi]);rhs.append(val)
    P=b['P'];Y=P*A
    focus=b['f'].max(1);metric=b['logs'].max(1)
    target=min(.31,max(.22,metric.max()+.002))
    geo=prior['focus']|set(select(focus,d,focus.max(),.12,210))
    for i in geo:
        for col in (0,1):
            t=b['kv'][i,:,col];x,y=t
            T=t@b['F'][i]; k=b['k'][i,col]; n=b['N'][i]
            S2=x*x*b['sec'][i,0]+2*x*y*b['sec'][i,1]+y*y*b['sec'][i,2]
            gamma=np.linalg.solve(b['G'][i],b['F'][i]@S2)
            # minus N.(dXtt-Gamma*dX) - k dG along a G-unit vector
            nu=n@Y[i]; nA=n@(A*T)
            j=np.array([k*(n@(A*n))-2*k*(T@(A*T)),
                 nu*gamma[0]-2*x*nA-2*k*x*(T@Y[i]),
                 nu*gamma[1]-2*y*nA-2*k*y*(T@Y[i]),
                 -nu*x*x,-2*nu*x*y,-nu*y*y])
            add(i,R*np.sign(k)*j,1-R*abs(k),-1.)
    for i in prior['metric']|set(select(metric,d,metric.max(),.045,90)):
        col=np.argmax(b['logs'][i]); t=b['gv'][i,:,col];T=t@b['F'][i]
        lam=b['eig'][i,col]
        j=np.r_[2*T@(A*T),2*t*(T@Y[i]),0.,0.,0.]
        add(i,np.sign(np.log(lam))*j/lam,target-metric[i])
    for i in prior['diam']|set(select(b['diam'],d,b['diam'].max(),.14,50)):
        add(i,[2*dot(b['P'][i],Y[i])/np.linalg.norm(b['P'][i]),0,0,0,0,0],9.5485-b['diam'][i])
    opt=linprog(np.r_[np.full(2*count,.00008),1.],A_ub=np.asarray(rows),b_ub=np.asarray(rhs),
                bounds=[(0,.12)]*(2*count)+[(0,None)],method='highs')
    return (opt.x[:count]-opt.x[count:2*count],opt.fun) if opt.success else (None,opt.message)


def chart_and_metrics(d,b,A,slices,out,label):
    N=b['N']; T=b['F'][:,0];T=T/np.linalg.norm(T,axis=1)[:,None]
    Z=np.cross(N,T); frame=np.stack((T,Z),axis=1)
    chart=frame@b['F'].swapaxes(1,2)
    inv=np.linalg.inv(chart)
    B=inv.swapaxes(1,2)@b['shape']@inv
    q,sph,six,J,errs=true_ray_six(b['P'],N,frame,B,A)
    v=np.einsum('ni,nij->nj',b['phi'][:,1:3],d['frame'])
    ax=d['X']*A; a=dot(d['N'],ax)
    m=np.exp(-b['phi'][:,0,None]*A)*((1+dot(ax,v))[:,None]*d['N']-a[:,None]*v)
    ml=np.linalg.norm(m,axis=1); equiv=(a*ml-R*dot(m,A*m))/ml**2
    nd=float(np.max(abs(m/ml[:,None]-N))); sd=float(np.max(abs(equiv-b['support'])))
    print('ANALYTIC_EXPONENTIAL_NORMAL_AND_INWARD_SUPPORT_CHECK',label,nd,sd,flush=True)
    if max(nd,sd)>2e-10:raise ArithmeticError('exponential normal identity')
    actual=chart@d['E']
    q_mat=J@actual
    oldG=actual.swapaxes(1,2)@actual
    ring=np.empty_like(oldG)
    for sl in slices:ring[sl]=oldG[sl].mean(axis=0)
    relative,_=aligned_vectors(oldG,ring)
    gc=six[:,1:3]@six[:,1:3].swapaxes(1,2)
    Hraw=d['E'].swapaxes(1,2)@d['target']@d['E']
    iq=np.linalg.inv(q_mat)
    Hq=iq.swapaxes(1,2)@Hraw@iq
    eset,_=aligned_vectors(gc,Hq)
    spectrum_error=float(np.max(abs(np.log(eset)-np.log(b['eig']))))
    if spectrum_error>3e-8:raise ArithmeticError(('fixed tensor under ray registration',spectrum_error))
    target_world=sph.swapaxes(1,2)@Hq@sph
    old_from_q=q_mat.swapaxes(1,2)@gc@q_mat
    norm=np.linalg.norm(oldG,axis=(1,2))
    check=np.max(np.linalg.norm(old_from_q-oldG,axis=(1,2))/norm)
    print('TRUE_POSITIVE_FLOW_SPHERE_CHART_AND_OLD_MATERIAL_TRANSPORT',label,
           json.dumps(dict(physical_ray_checks=errs,gram_pullback_relative=float(check),comparison_spectrum_error=spectrum_error,
             best_circular_log=float(abs(np.log(relative)).max()),
             fixed_parent_ring_log=float(b['logs'].max()),
             fixed_sphere_metric_eigenvalue=[float(np.linalg.eigvalsh(gc).min()),
                                             float(np.linalg.eigvalsh(gc).max())])),flush=True)
    if check>2e-10:raise ArithmeticError(('transported complete Gram',check))
    if out is not None:
        np.savez_compressed(out/'actual-single-sphere-flow-section-and-physical-second-jets.npz',
             sphere_coordinates=q,sphere_tangents=sph,world_six=six,outward=N,old_to_sphere=q_mat,
             material_depth=d['depth'],material_angle=d['theta'],
             original_ring_ends=np.array([v.stop for v in slices]),parent_target_in_material=Hraw,
             parent_target_in_sphere_frame=Hq,
             actual_support_diagonal=A,reference_sphere_radius=SHELL)
    return q,target_world



def waist_and_reflection(seat,A,d,now,out):
    s=np.arange(256)*seat.period/256
    ny=65; y=np.repeat(np.linspace(-1.08,1.08,ny),len(s))
    G,T,A2=seat.gamma(np.tile(s,ny));G[:,1]=y
    N=np.stack((T[:,2],np.zeros(len(T)),-T[:,0]),axis=1);N/=np.linalg.norm(N,axis=1)[:,None]
    F=np.stack((T,np.cross(N,T)),axis=1);B=np.zeros((len(T),2,2));B[:,0,0]=-dot(N,A2)
    q,sph,six,J,err=true_ray_six(G,N,F,B,A)
    mat=np.zeros((len(T),2,2));mat[:,0,0]=seat.period/(2*np.pi);mat[:,1,1]=F[:,1,1]
    reg=J@mat; C=six[:,1:3]@six[:,1:3].swapaxes(1,2)
    actual=reg.swapaxes(1,2)@C@reg;expected=mat.swapaxes(1,2)@mat
    if abs(actual-expected).max()>3e-9:raise ArithmeticError('literal waist material clock')
    mirror=np.array([1.,-1.,1.]);ids=np.linspace(0,len(now['P'])-1,97,dtype=int)
    n=now['N'][ids];t=now['F'][ids,0];t=t/np.linalg.norm(t,axis=1)[:,None]
    fr=np.stack((t,np.cross(n,t)),axis=1);C=fr@now['F'][ids].swapaxes(1,2)
    iv=np.linalg.inv(C);b=iv.swapaxes(1,2)@now['shape'][ids]@iv
    a,*_=true_ray_six(now['P'][ids],n,fr,b,A)
    sm=np.array([1.,-1.]);fr=fr*mirror*sm[None,:,None];b=b*sm[None,:,None]*sm
    aa,*_=true_ray_six(now['P'][ids]*mirror,n*mirror,fr,b,A)
    if np.max(abs(aa-a*mirror))>4e-14:raise ArithmeticError('lower reflection')
    print('LITERAL_COMPLETE_WAIST_CLOCK_AND_REFLECTED_LOWER_RAY_CHART',
           len(T),len(ids),abs(actual-expected).max(),err,flush=True)
    np.savez_compressed(out/'literal-cylindrical-clock-on-the-spherical-orbit-section.npz',
                        sphere=q,sphere_tangents=sph,world_six=six,clock_to_sphere=reg,
                        arc=np.tile(s,ny),height=y,lower_reflection=mirror,ray_diagonal=A,reference_sphere_radius=SHELL)


def run():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    if cfg['spherical_reference_radius']!=SHELL:raise ValueError('physical normalization radius')
    d,slices,seat,A=restore(inp,cfg)
    c,h,axes,guard=modes_for(d,seat,inp,cfg); M=scalar_jets(d,c,h,axes); coeff=np.zeros(len(c))
    now=world(d,A,M,coeff)
    if now is None:raise ArithmeticError('retained oriented parent rank')
    if max(abs(now['vals'][:4]-[.29888194869865764,1.0839473579485412,9.540191965397831,
                                .13697618658063065]))>3e-9:raise ArithmeticError(('restoration',now['vals']))
    hard=d['depth']<=.43
    active=np.asarray(sum(abs(m).sum(axis=1) for m in M)).ravel()>1e-25
    if np.any(active&hard):raise ArithmeticError('protected world support')
    foc=now['f'].max(1)
    worst=int(np.argmax(np.where(~active,foc,-np.inf)))
    print('RESTORED_FORTY_THIRD_PHYSICAL_WORLD_AND_SPATIAL_SUPPORTS',len(c),guard,now['vals'],
        json.dumps(dict(violating=int((foc>1).sum()),covered=int(((foc>1)&active).sum()),
              uncovered_max=float(foc[worst]),uncovered_xyz=d['X'][worst].tolist(),
              uncovered_material=[float(d['depth'][worst]),float(d['theta'][worst])])),flush=True)
    parent_q,parent_target=chart_and_metrics(d,now,A,slices,None,'parent')
    rng=np.random.default_rng(326); vec=rng.normal(size=len(c));vec/=np.linalg.norm(vec)
    hfd=1.e-5
    hh=world(d,A,M,coeff+vec*hfd);ll=world(d,A,M,coeff-vec*hfd)
    i=int(np.argmax(abs(hh['f'].max(1)-ll['f'].max(1))));j=int(np.argmax(now['f'][i]))
    t=now['kv'][i,:,j];k=now['k'][i,j];phi=np.array([(m.getrow(i)@vec)[0] for m in M]);a,b=t
    W=t@d['frame'][i];Y=d['X'][i]*A;N=d['N'][i]
    phit=phi[1:3]@t; phitt=phi[3:]@[a*a,2*a*b,b*b]
    Gdot=2*(phi[0]*(W@(A*W))+phit*(W@Y))
    deriv=-N@(phitt*Y+2*phit*A*W-phi[0]*(t@d['B'][i]@t)*A*N)-k*Gdot
    fd=(hh['k'][i,j]-ll['k'][i,j])/(2*hfd)
    print('INDEPENDENT_SIGNED_FOCAL_WORLD_DIFFERENCE',i,j,deriv,fd,abs(deriv-fd),flush=True)
    if abs(deriv-fd)>4e-7:raise ArithmeticError('world curvature derivative')
    del hh,ll
    prior={k:set() for k in ('focus','metric','diam')};hist=[]
    for it in range(22):
        if len(hist)>=cfg['iterations'] or now['vals'][1]<.9998:break
        prev=now['vals'];step,obj=direction(d,A,M,now,prior)
        if step is None:print('SPATIAL_FOCAL_CONE_EXIT',it,obj,flush=True);break
        candidate=None
        for scale in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            tr=world(d,A,M,coeff+scale*step)
            if tr is None:continue
            v=tr['vals']
            if v[1]<prev[1]-1.5e-6 and v[0]<=min(.312,prev[0]+.0022) and v[2]<9.55 and v[3]>.025:
                coeff+=scale*step;now=tr
                h0=dict(number=len(hist)+1,scale=scale,objective=obj,values=v.tolist())
                hist.append(h0)
                print('ACCEPTED_TRUE_RAY_WORLD_WITH_SPATIAL_BALL_FIELDS',json.dumps(h0),flush=True)
                np.savez_compressed(out/'actual-spatial-ball-corrections-to-the-forty-third-world.npz',
                    centers=c,widths=h,axes=axes,coefficients=coeff,values=v,guards=guard)
                break
            if candidate is None:candidate=tr
        else:
            if candidate is None:break
            before=sum(map(len,prior.values()))
            for k,scores in (('focus',candidate['f'].max(1)),('metric',candidate['logs'].max(1)),
                             ('diam',candidate['diam'])):
                ids=select(scores,d,scores.max(),.08,70)
                prior[k].update(ids)
                prior[k].update(np.argsort(scores)[-15:].tolist())
            delta=sum(map(len,prior.values()))-before
            print('EXCHANGED_ACTUAL_RAY_WORLD_CONTACTS',it,delta,flush=True)
            if delta==0:break
    final_q,final_target=chart_and_metrics(d,now,A,slices,out,'actual final')
    waist_and_reflection(seat,A,d,now,out)
    same=np.max(abs(final_q-parent_q));print('EXACT_EXPONENTIAL_UPDATE_ORBIT_REGISTRATION_DRIFT',same,flush=True)
    Hsame=np.max(np.linalg.norm(final_target-parent_target,axis=(1,2))/np.linalg.norm(parent_target,axis=(1,2)))
    print('FIXED_COMPLETE_TARGET_IN_WORLD_SPHERE_TANGENT_PLANES',Hsame,flush=True)
    if same>2e-13 or Hsame>3e-8:raise ArithmeticError('positive orbit or fixed target changed')
    (out/'physical-sphere-chart-and-spatial-world-history.json').write_text(
        json.dumps(dict(history=hist,guard=guard,active_world_fields=len(c)))+'\n')


if __name__=='__main__':
    run()
