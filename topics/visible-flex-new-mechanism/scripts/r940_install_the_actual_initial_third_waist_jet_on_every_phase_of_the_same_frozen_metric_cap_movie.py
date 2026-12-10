"""Install the transported third waist derivative of the true initial world on a complete closed cap movie."""
from pathlib import Path
import json
import sys
import numpy as np
from r940_optimize_the_whole_extended_cap_movie_against_one_global_metric_error_and_save_every_selected_spatial_field import CompleteMovie, FinalPair, Chart, TAU, checkpoints, metrics
from r940_join_the_two_attained_worlds_along_the_true_waist_homotopy_and_correct_the_interior_phases_in_one_fixed_material_metric import price
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import normalized
from r940_move_both_entire_caps_on_the_macro_preserving_convex_space_waist_using_actual_principal_curvature_rows import HALF

def vector(z):
    return np.column_stack((z.real,z.imag,np.zeros(len(z))))

def geometry(world,u):
    v,a,j,k=(world.curve(u,i) for i in range(1,5))
    l=abs(v)
    den=l*l
    p=(v.conj()*a).real/den
    pd=((a.conj()*a).real+(v.conj()*j).real)/den-2*p*p
    beta=(v.conj()*a).imag/den
    g=(v.conj()*j).imag/den
    bd=g-2*p*beta
    bdd=((a.conj()*j).imag+(v.conj()*k).imag)/den-2*p*g-2*pd*beta-2*p*bd
    ld=l*p
    ldd=l*(pd+p*p)
    rho=l/beta
    rho1=ld/beta**2-l*bd/beta**3
    rho2=ldd/beta**3-3*ld*bd/beta**4-l*bdd/beta**4+3*l*bd**2/beta**5
    if min(beta)<=0:raise ArithmeticError('nonpositive normal angle derivative')
    return -1j*v/l,l,ld,beta,bd,np.stack((rho,rho1,rho2))

def ellipse(c,s,amplitude,delta):
    d=c*c+delta**2*s*s
    u=amplitude*delta**2/d**1.5
    q=2*(delta**2-1)*s*c/d
    dd=2*(delta**2-1)*(c*c-s*s)/d
    return u,-1.5*u*q,u*(3.75*q*q-1.5*dd)

def normal_jet(n,b,bd):
    return [vector(z) for z in (n,1j*n*b,n*(-b*b+1j*bd))]

def outer_derivatives(a,b):
    outer=lambda x,y:np.einsum('ni,nj->nij',x,y)
    return (outer(a[0],b[0]),outer(a[1],b[0])+outer(a[0],b[1]),outer(a[2],b[0])+2*outer(a[1],b[1])+outer(a[0],b[2]))

def rim(p,u,t):
    w=p.w
    waist=p.waist
    g0=np.stack([vector(w.curve(u,i))*p.scale for i in range(3)],axis=1)
    g0[:,0,2]=HALF
    change=waist.jets(u,t)
    gt=g0+np.stack(change[:3],axis=1)*p.scale
    n,l,ld,b0,b0d,f=geometry(w,u)
    nt=change[4]
    ang=np.angle(nt)%TAU
    param=ang+waist.inv(ang)
    for _ in range(3):
        na,_,_,beta,_,_=geometry(w,param)
        param-=np.angle(na/nt)/beta
    na,_,_,_,_,q=geometry(w,param)
    if abs(na-nt).max()>2e-13:raise ArithmeticError('initial normal-angle inverse')
    e=ellipse(nt.real,nt.imag,waist.a,waist.d)
    d=ellipse(nt.imag,nt.real,waist.b,waist.d)
    target=np.stack((waist.R+e[0]+d[0],e[1]-d[1],e[2]+d[2]))
    rt,rt1,rt2=(1-t)*q+t*target
    bt=l/rt
    btd=ld/rt-l*l*rt1/rt**3
    r0=f[0]
    r0u=f[1]*b0
    r0uu=f[2]*b0*b0+f[1]*b0d
    gain=rt/r0
    dg=(rt1*bt-gain*r0u)/r0
    ddg=(rt2*bt**2+rt1*btd-gain*r0uu-2*dg*r0u)/r0
    nn=outer_derivatives(normal_jet(nt,bt,btd),normal_jet(n,b0,b0d))
    tt=outer_derivatives(normal_jet(1j*nt,bt,btd),normal_jet(1j*n,b0,b0d))
    A=tt[0]+gain[:,None,None]*nn[0]
    A[:,2,2]=1
    A1=tt[1]+dg[:,None,None]*nn[0]+gain[:,None,None]*nn[1]
    A2=tt[2]+ddg[:,None,None]*nn[0]+2*dg[:,None,None]*nn[1]+gain[:,None,None]*nn[2]
    return g0,gt,A,A1,A2

def raw(weights,X):
    a,r,ry,ap=[v[:,None] for v in weights]
    P=X[:,1]
    Q=X[:,2]
    return np.stack((X[:,0],a*P,r*Q,a*a*X[:,3]+ap*P,a*r*X[:,4]+ry*Q,r*r*X[:,5]-(r*ry/a)*P),axis=1)

def transported(M,source,t,ids):
    us,ind=np.unique(M.u[ids],return_inverse=True)
    g0,gt,A,A1,A2=[v[ind] for v in rim(M.previous.p,us,t*M.end)]
    w=[v[ids] for v in M.w]
    z=raw(w,source[ids])
    d=z[:,0]-g0[:,0]
    du=z[:,2]-g0[:,1]
    mul=lambda a,v:np.einsum('nij,nj->ni',a,v)
    return np.stack((gt[:,0]+mul(A,d),mul(A,z[:,1]),gt[:,1]+mul(A1,d)+mul(A,du),mul(A,z[:,3]),mul(A1,z[:,1])+mul(A,z[:,4]),gt[:,2]+mul(A2,d)+2*mul(A1,du)+mul(A,z[:,5]-g0[:,2])),axis=1)

def collar_gram_check(M,X,target,ids,t):
    us,inv=np.unique(M.u[ids],return_inverse=True)
    _,gt,A,_,_=rim(M.previous.p,us,t*M.end)
    g0,_,_,_,_=rim(M.previous.p,us,0.)
    n0=vector(geometry(M.previous.p.w,us)[0])[inv]
    nt=vector(M.previous.p.waist.jets(us,t*M.end)[4])[inv]
    w=[q[ids] for q in M.w]
    left=raw(w,X[ids])
    # Agreement of the other two coframe components gives a difference of squares.
    eta0=np.einsum('nij,nj->ni',left[:,1:3],n0)
    etat=np.einsum('nij,nj->ni',target[:,1:3],nt)
    L=left[:,1:3]
    T=target[:,1:3]
    gram=T@T.swapaxes(1,2)-L@L.swapaxes(1,2)
    error=gram-(etat[:,:,None]*etat[:,None,:]-eta0[:,:,None]*eta0[:,None,:])
    return float(abs(error).max()),float(abs(gram).max()),float(abs(target[:,0,2]-left[:,0,2]).max())

def blend(M,X,target,ids,lo,hi,t):
    if t==0:return X
    y=M.y[ids]
    z=np.clip((y-lo)/(hi-lo),0.,1.)
    q=1-z**3*(10+z*(-15+6*z))
    dq=-30*z**2*(1-z)**2/(hi-lo)
    ddq=-60*z*(1-z)*(1-2*z)/(hi-lo)**2
    w=[v[ids] for v in M.w]
    old=raw(w,X[ids])
    d=target-old
    shift=q[:,None,None]*d
    shift[:,1]+=dq[:,None]*d[:,0]
    shift[:,3]+=2*dq[:,None]*d[:,1]+ddq[:,None]*d[:,0]
    shift[:,4]+=dq[:,None]*d[:,2]
    out=X.copy()
    out[ids]+=normalized(w,shift)
    return out

def restore(root,M):
    report,=root.rglob('actual-complete-selected-global-cap-movie.json')
    meta=json.loads(report.read_text())
    C=np.zeros((2,len(M.P.centers),3))
    if meta['best'] is not None:
        path,=root.rglob('selected-whole-time-joint-cap-position.npz')
        z=np.load(path)
        if not np.array_equal(z['centers'],M.P.centers) or float(z['tstop'])!=M.end:raise ValueError('changed movie')
        C=z['coeff']
    return meta,C

def trace(M,positions,h):
    n=M.shape[1]
    radial=np.reshape(M.y,M.shape)[:,0]
    idx=[int(np.argmin(abs(radial-i*h))) for i in (0,1,2)]
    if max(abs(radial[idx]-[0,h,2*h]))>2e-15:raise ValueError('radial difference samples')
    traces=[]
    for i in idx:
        s=slice(i*n,(i+1)*n)
        traces.append(raw([v[s] for v in M.w],positions[s])[:,3])
    return (-3*traces[0]+4*traces[1]-traces[2])/(2*h)

def main(root,out):
    out.mkdir(exist_ok=True)
    field,=root.rglob('actual-distributed-global-two-cap-fields.npz')
    world=FinalPair(root,field)
    chart,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz')
    registered=np.load(chart)['chart']
    end,join,phases,sites=checkpoints(root)
    report,=root.rglob('actual-complete-selected-global-cap-movie.json')
    hist=json.loads(report.read_text())
    phases=np.unique(np.r_[np.linspace(0,1,17),phases,join,[r['s'] for r in hist['final']]])
    windows=[(2.**-14,2.**-11),(2.**-13,2.**-10),(2.**-12,2.**-9),(2.**-11,2.**-8),(2.**-10,2.**-7),(.001,2.**-6)]
    yy=np.unique(np.r_[0.,2.**-np.arange(11,20),np.arange(77)/77,
        (np.arange(81)+.371)/81,1-3.5e-7,sites[:,0],
        np.concatenate([np.linspace(0,b,45) for a,b in windows]),[q[0] for q in windows]])
    yy=yy[np.r_[True,np.diff(yy)>2e-11]]
    us=np.unique(np.r_[TAU*(np.arange(109)+.283)/109,sites[:,1],0.,np.pi/2])
    us=us[np.r_[True,np.diff(us)>2e-11]]
    # Time slabs are evaluated sequentially. The large six-trace array is withheld from the constructor.
    M=CompleteMovie(root,world,Chart(),registered,yy,us,[0.,1.],5)
    meta,C=restore(root,M)
    changes=M.increments(C)
    ids=np.flatnonzero(M.y<=max(b for a,b in windows))
    rows=[[] for q in range(1+len(windows))]
    us=us.astype(float)
    X0=M.left
    trace0=[trace(M,X0,2.**-i) for i in (15,16,17,18,19)]
    rimtest={}
    # All finite differences for the narrowest literal plateau must lie in its constant part.
    independent=[]
    waist_two=0.
    for p,s in enumerate(phases):
        X=M.at(s)+M.varying(changes,s)
        target=transported(M,X0,float(s),ids) if s else None
        if s:
            independent.append(collar_gram_check(M,X0,target,ids,s))
            waist_ids=np.flatnonzero(M.y==0)
            diff=target[:len(waist_ids)]-raw([w[waist_ids] for w in M.w],X[waist_ids])
            waist_two=max(waist_two,float(abs(diff).max()))
        pole=M.poleL@M.pole(C,s)
        pk=float(abs(np.linalg.eigvalsh(pole@pole.T)-1).max())
        for k,window in enumerate([None]+windows):
            W=X if window is None or not s else blend(M,X,target,ids,*window,s)
            summary,errors,_=price(np.stack((X0,W)),M.r,True)
            i=int(errors.argmax())
            summary.update(s=float(s),where=[float(M.y[i]),float(M.u[i])],pole_peak=pk)
            if pk>summary['peak']:summary.update(peak=pk,where=[1.,0.])
            rows[k].append(summary)
            if p==len(phases)-1 and k==1:
                g0,gt,A,_,_=rim(M.previous.p,us,M.end)
                expected=[np.einsum('nij,nj->ni',A,q) for q in trace0]
                diff=[float(abs(trace(M,W,2.**-i)-val).max()) for i,val in zip((15,16,17,18,19),expected)]
                rimtest=dict(initial_abs_each_world_component=np.abs(trace0[-1]).max(axis=0).tolist(),initial_reference_consecutive_changes=[float(abs(a-b).max()) for a,b in zip(trace0,trace0[1:])],installed_third_jet_residuals=diff)
    ranked=[]
    for k,r in enumerate(rows):
        peak,tip,guards=metrics(r)
        ranking=(max(0.,guards[0]-1.,guards[2]-1.00001,.99999-guards[3],-guards[1]),peak)
        if k:ranked.append((ranking,k))
        print('ACTUAL THIRD WAIST COLLAR',k,metrics(r),flush=True)
    eligible=[k for (violation,peak),k in ranked if violation<1e-9]
    best=min(eligible,key=lambda k:(metrics(rows[k])[0],-windows[k-1][0])) if eligible else min(ranked)[1]
    result=dict(parent=meta['best'],held_geometry_pass=bool(eligible),end=M.end,genuine_initial_D_bound=world.D,
        radius=M.r,windows=windows,chosen=windows[best-1],geometry_and_metric=[metrics(r) for r in rows],
        phases=phases.tolist(),spatial_shape=M.shape,waist=rimtest,maximum_existing_two_jet_change=waist_two,
        collar_metric_identity=np.max(independent,axis=0).tolist(),
        worst=max(rows[best],key=lambda q:q['peak']),terminal=rows[best][-1])
    (out/'actual-third-waist-jet-collar-on-the-same-initial-metric.json').write_text(json.dumps(result))
    np.savez_compressed(out/('selected-literal-third-waist-jet-movie.npz' if eligible else 'narrow-candidate-requiring-geometric-repair.npz'),window=windows[best-1],parent=C,centers=M.P.centers,tstop=M.end,D0=world.D)
    print('SELECTED LITERAL COLLAR',json.dumps(result),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
