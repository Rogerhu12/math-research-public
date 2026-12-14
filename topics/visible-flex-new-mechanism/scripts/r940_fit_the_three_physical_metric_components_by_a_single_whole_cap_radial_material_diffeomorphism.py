"""Fit a radial material diffeomorphism to all three Gram components of the physical caps."""
from r940_evaluate_true_radial_material_maps_and_world_derivatives_on_both_whole_physical_caps import *
import math
from scipy.interpolate import BSpline
from scipy import sparse
from scipy.sparse.linalg import splu


def reflected(tensor):
    other=tensor[...,::-1,:].copy()
    other[...,2]*=-1.
    return other


def central_tensor(data):
    # Normalize both material directions in the actual middle metric.
    central=np.mean(data,axis=0)
    central=(central+reflected(central))/2
    for _ in range(5):
        diff=data-central
        sizes=abs(diff[...,0])+np.hypot(diff[...,1],diff[...,2])
        weights=np.clip(sizes/55.,.08,4.)**4
        total=weights.sum(axis=0)
        accum=np.einsum('trac,tra->rac',data,weights)
        new=(accum+reflected(accum))/(total+total[:,::-1])[...,None]
        central=.7*central+.3*new
    return central


def normalized(E,F,G,e,b,d):
    E=E/e**2
    F0=F/e
    G=(G-2*b*F0+b*b*E)/d**2
    F=(F0-b*E)/d
    return np.stack(((E+G)/2,(E-G)/2,F),axis=-1)


def make_bank(D,base,co,vr,ix,ia):
    parts=[];rawmid=None
    for j in range(len(base)):
        P,U,V=[np.moveaxis(base[j,k],0,-1)[ix][:,ia] for k in range(3)]
        if np.any(co[2*j]):
            C=co[2*j].reshape(3,4)
            U=U+MU*apply_derivative(P,U,C);V=V+MU*apply_derivative(P,V,C)
        inner=lambda X,Y:np.sum(X*Y,axis=-1)
        three=(inner(U,U),inner(U,V),inner(V,V))
        parts.append(three)
        if j==142:rawmid=three
    E,F,G=rawmid;e=np.sqrt(E);b=F/e;d=np.sqrt(G-b*b)
    bank=[]
    for ex,fx,gx in parts:
        z=normalized(ex,fx,gx,e,b,d);z[...,0]-=1.;bank.append(z/MU)
    # Differential with respect to u,u_v,u_theta. The normalization
    # (1-v) is tied to the fixed material coordinate, not the shifted one.
    gain=1./(1-vr[:,None])
    dr=lambda A:np.gradient(A,vr,axis=0,edge_order=2)
    factors=[normalized(dr(E),dr(F)-F*gain,dr(G)-2*G*gain,e,b,d),
             normalized(2*E,F,0*G,e,b,d),
             normalized(0*E,E*gain*(D.N.L/D.N.C),2*F*gain*(D.N.L/D.N.C),e,b,d)]
    return np.array(bank),factors


def radial_fit(D,base,co):
    knots=np.r_[D.N.v[::6],1.]
    ix=np.flatnonzero((np.arange(len(D.N.v))%3==0)&(D.N.v<.93))
    ia=np.arange(0,len(D.N.phi),2);v=D.N.v[ix];phi=D.N.phi[ia]
    bank,factors=make_bank(D,base,co,v,ix,ia)
    target=central_tensor(bank)
    residual=bank-target
    traces=abs(residual[...,0])+np.hypot(residual[...,1],residual[...,2])
    # A common space weight permits one factorization for the entire clock.
    weight=np.clip(np.maximum(traces.max(axis=0),traces.max(axis=0)[:,::-1])/60.,.12,2.5)
    pick=knots[(knots>0.)&(knots<.93)][::3]
    boundaries=np.r_[[0.]*4,pick,[1.]*4]
    full=BSpline(boundaries,np.eye(len(boundaries)-4),3,extrapolate=False)
    useful=np.flatnonzero((boundaries[:len(boundaries)-4]<.92)&(np.arange(len(boundaries)-4)>=3))
    modes=2*np.arange(25);angles=modes[:,None]*phi
    cs=sparse.csr_matrix(np.cos(angles).T);ds=sparse.csr_matrix((-modes[:,None]*np.sin(angles)).T)
    c,d=cutoff(v);rv=full(v)[:,useful];rd=full(v,nu=1)[:,useful]
    # Starting at the fourth clamped cubic forces zero value and two jets at the waist.
    U=sparse.kron(sparse.csr_matrix(c[:,None]*rv),cs,format='csr')
    Uv=sparse.kron(sparse.csr_matrix(c[:,None]*rd+d[:,None]*rv),cs,format='csr')
    Ua=sparse.kron(sparse.csr_matrix(c[:,None]*rv),ds,format='csr')
    ops=[]
    for j in range(3):
        ops.append(sum(op.multiply(a[...,j].reshape(-1,1)) for op,a in zip((U,Uv,Ua),factors)).tocsr())
    A=sparse.vstack(ops,format='csr')
    coeff=np.zeros((A.shape[1],len(base)))
    for iteration,power in enumerate((1.,2.,4.)):
        weights=np.tile(weight.ravel()**power,3)
        W=A.multiply(weights[:,None]).tocsr()
        Q=(W.T@W).tocsc()
        ridge=.00001*(1.+np.sqrt(np.maximum(Q.diagonal(),0.)))
        solve=splu(Q+sparse.diags(ridge,format='csc'))
        residual=(bank-target).transpose(3,1,2,0).reshape(-1,len(base))
        new=solve.solve(-(W.T@(residual*weights[:,None])))
        new-=new[:,[-1]].copy()
        coeff=new if not iteration else .25*coeff+.75*new
        updated=bank+(A@coeff).reshape(3,len(v),len(phi),len(base)).transpose(3,1,2,0)
        target=central_tensor(updated)
        diff=updated-target
        peaks=(abs(diff[...,0])+np.hypot(diff[...,1],diff[...,2])).max(axis=0)
        print('FITTED_MATERIAL_ITERATION',iteration,float(peaks.max()),float(np.max(abs(coeff))),flush=True)
        weight=np.clip(np.maximum(peaks,peaks[:,::-1])/60.,.12,2.5)
    coeff=coeff.reshape(len(useful),len(modes),len(base))*MU
    # Re-express each cubic exactly on the physical radial knot partition.
    # The B-spline breaks are a subset of the latter. No angular resampling is used.
    pol=np.zeros((len(base),4,len(knots)-1,len(modes)))
    for k in range(4):
        # At the final clamped endpoint use the left limit; it is never a left cell end.
        values=full(knots[:-1],nu=k)[:,useful]/math.factorial(k)
        pol[:,3-k]=np.einsum('ri,imt->trm',values,coeff)
    h=np.diff(knots)[:,None];limits=[]
    for j,(a,b,c,d) in enumerate(pol):
        Dv=np.array((c,c+b*h,c+2*b*h+3*a*h*h))
        Uv=np.array((d,d+c*h/3,d+2*c*h/3+b*h*h/3,d+h*(c+h*(b+a*h))))
        bound=np.max(np.sum(abs(Dv),axis=-1))+11.*np.max(np.sum(abs(Uv),axis=-1))+1.e-9
        factor=1/max(1.,20.*bound);pol[j]*=factor;limits.append((bound,factor))
    return knots,pol,np.array(limits)


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40);m=int(sys.argv[6])
    co=np.zeros((285,12))
    if Path('world-cubic-start.npz').is_file():
        co=np.load('world-cubic-start.npz',allow_pickle=False)['b']
    assert co.shape==(285,12) and np.max(coefficient_budget()@abs(co).ravel())<70.00001
    a,base=recover_positions(setup,old,plan,x,120,6,'material-source.npy')
    knots,splines,limits=radial_fit(a,base,co)
    sig=hashlib.sha256(splines.astype('<f8').tobytes()).hexdigest()
    print('FITTED_RADIAL_MAPS',sig,float(limits[:,0].max()),float(limits[:,1].min()),flush=True)
    scales=[0.,.12,.3,.6,1.]
    data={'train':scan(a,base,knots,splines,co,scales,'train')}
    order=sorted(scales,key=lambda t:data['train'][str(t)]['minimax_ppm'][1])
    selected=next(t for t in order if t>0)
    del a,base;Path('material-source.npy').unlink()
    a,base=recover_positions(setup,old,plan,x,158,6,'material-unseen.npy')
    data['held']=scan(a,base,knots,splines,co,sorted(set((0.,selected,.12,1.))),'held')
    data.update(selected=selected,spline_sha=sig,derivative_bound=limits[:,0].max())
    np.savez_compressed('material-map.npz',knots=knots,splines=splines)
    Path('physical-material-result.json').write_text(json.dumps(data,default=float))
if __name__=='__main__':main()
