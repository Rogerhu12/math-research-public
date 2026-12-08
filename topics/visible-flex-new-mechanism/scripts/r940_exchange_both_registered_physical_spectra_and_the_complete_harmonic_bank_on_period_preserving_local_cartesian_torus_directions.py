"""Local nonlinear immersion directions in a reduced physical subspace. All tests are priced in the original world."""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix, hstack, vstack, block_diag, eye, load_npz
from scipy.optimize import linprog
from local_world_exchange import fixed_constraints, missed
from sparse_cartesian_world import SiteRows
from coupled_physical_world import CoupledPhysicalWorld


def reduced_columns(st,a,geo,A,Q,shape,keep,endpoint=None,waves=None):
    nm=3*np.prod(shape)
    eq=a['eq']
    lift=np.vstack([np.eye(nm),-np.linalg.solve(eq[:,-3:],eq[:,:nm])])
    # Primitive columns are physical XYZ. Whitening is performed on site tangents.
    ev,V=np.linalg.eigh(A)
    active=[]
    for sign,ind in ((-1,0),(1,1)):
        distance=sign*(ev[:,ind]-1.)
        ids=np.argsort(distance)[-420:]
        v=np.einsum('...ji,...j->...i',Q[ids],V[ids,:,ind])
        v=np.einsum('...ij,...j->...i',a['J'][ids],v)
        rows=st.metric(ids,v)@lift
        active.append(rows)
    fixed=geo@lift
    val=a['geometry']
    if len(fixed):
        # Diameter ratios are active near one, as are both signed physical two-point
        # curvatures and focal ratios.
        active.append(fixed[np.argsort(val)[-min(290,len(val)):]])
    if endpoint is not None:
        active.append(endpoint@lift)
    if waves is not None:
        active.append(waves@lift)
    groups=[]
    for D in active:
        scale=np.linalg.norm(D,axis=1)
        valid=scale>1.e-12
        if np.any(valid):
            # Equal total weight per scientific group instead of one vote per row.
            groups.append(D[valid]/scale[valid,None]/np.sqrt(np.sum(valid)))
    stack=np.vstack(groups)
    eig,vec=np.linalg.eigh(stack.T@stack)
    Z=vec[:,-keep:]
    # One smooth inverse-Laplacian-preconditioned copy retains long physical waves.
    ix,iy=np.indices(shape);w=1/(1+4*np.sin(np.pi*ix/shape[0])**2+4*np.sin(np.pi*iy/shape[1])**2)
    grid=Z.reshape(3,*shape,-1)
    smooth=np.fft.ifft2(np.fft.fft2(grid,axes=(1,2))*w[None,:,:,None],axes=(1,2)).real.reshape(nm,-1)
    z=np.column_stack((Z,smooth))
    U,sv,_=np.linalg.svd(z,full_matrices=False)
    z=U[:,sv>1.e-7]
    return lift@z,dict(dim=int(z.shape[1]),peak_residual=float(np.max(abs(eq@lift@z))),
                       spectral_weight=float(np.sum(eig[-keep:])/max(np.sum(eig),1e-30)))


def tensor_deltas(phases,coefs,Q):
    out=[]
    for (st,a,geo),x in zip(phases,coefs):
        dW=st.eval_coeff(x)
        TJ=Q@a['J'].swapaxes(1,2)
        T,dT=TJ@a['Y'][:,1:3],TJ@dW[:,1:3]
        B=dT@T.swapaxes(1,2)
        out.append(B+B.swapaxes(1,2))
    return np.asarray(out)


def main():
    import json
    from scipy.sparse import block_diag
    from all_time_positive_shape_gate import full_time_density
    from entire_target_chart import TargetChart, field, trig_modes, rigorous_lipschitz
    from fractions import Fraction
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    data=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    C=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    target=TargetChart(C['density_frequencies'],C['density_coefficients'],np.linalg.inv(C['H']),float(C['area']),float(C['normalizer']))
    z,tt,shape=data['sites'],data['times'],tuple(data['shape'])
    q=z.copy();D=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
    for cc in C['chart_layers']:
        u,d=field(q,C['chart_frequencies'],cc);q=q+u;D=(np.eye(2)+d)@D
    H=target.metric(q,D);Q=np.linalg.inv(np.linalg.cholesky(H));A=Q@data['gram']@Q.swapaxes(1,2)
    e0=float(abs(np.linalg.eigvalsh(A)-1).max())
    world=CoupledPhysicalWorld(p,'verified_endpoint_compensation');cap=float(data['cap'])
    ep=np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz')
    harmonic=np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
    wave=harmonic['derivative']
    n=len(tt);nw=3*np.prod(shape)+3;off=n*nw;ph=[];P=[];reports=[]
    for j,(t,mat) in enumerate(zip(tt,A)):
        base=p/f'sparse-actual-phase-{j:02d}'
        a=dict(np.load(str(base)+'-metric-frame-and-global-multipliers.npz'))
        geo=load_npz(str(base)+'-focal-chord-diameter.npz')
        st=SiteRows.restore(a['q'],a['Y'],shape,a['affine'])
        end=None
        if j in (0,n-1):
            v=ep['derivative'][0 if j==0 else 1]
            end=np.vstack([v.real,v.imag,ep['mark_jacobian'][0 if j==0 else 1].reshape(-1,nw)])
        take=np.flatnonzero((harmonic['knots_index']==j)|(harmonic['knots_index']+1==j))
        ww=wave[take].reshape(-1,nw-3)
        ww=ww[np.all(np.isfinite(ww),axis=1)&(np.max(abs(ww),axis=1)>0)]
        # The saved moment Jacobians already include the original affine return.
        # A zero affine block makes these covectors act on Cartesian coefficients directly.
        wx=np.pad(np.vstack([ww.real,ww.imag]),((0,0),(0,3))) if len(ww) else None
        proj,rec=reduced_columns(st,a,geo,mat,Q,shape,keep=14,endpoint=end,waves=wx)
        P.append(proj);ph.append((st,a,geo));reports.append(rec)
    total=[m.shape[1] for m in P];off2=sum(total)
    k=np.array([(i,j) for i in range(4) for j in range(-3,4) if i>0 or j>0])
    nr=1+2*len(k);nx=2*nr;ng=off2+nx+4
    S=block_diag([csr_matrix(m) for m in P],format='csr')
    def pad4(mat):
        return hstack([mat[:,:off]@S,csr_matrix((mat.shape[0],nx)),mat[:,off:]],format='csr')
    M,b,eq,signed,wave0=fixed_constraints(ep,ph,cap,world,nw,0)
    den,dr=full_time_density(p,tt,nw,off+4)
    M=vstack([pad4(M),pad4(den)],format='csr');b=np.r_[b,dr]
    trust=np.tile(np.r_[np.full(nw-3,.0035),np.full(3,.014)],n)
    smooth_matrix=[]
    ids=np.arange(np.prod(shape)).reshape(shape)
    for axis in (0,1):
        I=np.column_stack([np.roll(ids,1,axis).ravel(),ids.ravel(),np.roll(ids,-1,axis).ravel()])
        smooth_matrix.append(csr_matrix((np.tile([1.,-2.,1.],len(I)),(np.repeat(np.arange(len(I)),3),I.ravel())),shape=(len(I),len(I))))
    smooth=vstack(smooth_matrix,format='csr')
    smooth=hstack([block_diag([smooth]*3),csr_matrix((3*smooth.shape[0],3))])
    sm=block_diag([smooth@p0 for p0 in P],format='csr')
    TT=hstack([S,csr_matrix((off,nx+4))],format='csr')
    SM=hstack([sm,csr_matrix((sm.shape[0],nx+4))],format='csr')
    M=vstack([M,TT,-TT,SM,-SM],format='csr');b=np.r_[b,trust,trust,np.full(2*sm.shape[0],.0045)]
    sig=1+np.sum(abs(k),axis=1)
    # Sum of the component derivative bounds stays below one for a full chart step.
    fb=np.r_[.0015,np.tile(.04/(6.284*len(k)*sig),2)]
    bounds=[(None,None)]*off2+[(-v,v) for v in np.repeat(fb,2)]+[(-.002,.002)]*2+[(-.0015,.002),(-.07,.004)]
    M0=M;b0=b;history=[];retained=None
    u,du=target.values(q);metric=target.M
    rays,_,_=missed(A,0.,0.,e0,0.,180,-.033)
    for exchange in range(11):
        RR=[];bb=[]
        for j,(st,a,geo) in enumerate(ph):
            sub=[(i,sign,v) for jt,i,sign,v in rays if jt==j]
            if not sub:continue
            ids=np.array([x[0] for x in sub]);sign=np.array([x[1] for x in sub]);v=np.array([x[2] for x in sub])
            cov=np.einsum('...ji,...j->...i',Q[ids],v)
            phys=st.metric(ids,np.einsum('...ij,...j->...i',a['J'][ids],cov))@P[j]
            w=np.einsum('...ij,...j->...i',D[ids],cov);mw=w@metric
            dw=trig_modes(q[ids],k,w);val=trig_modes(q[ids],k)
            dh=val[:,:,None]*du[ids,None,:]+2*dw[:,:,None]*mw[:,None,:]/np.sum(mw*w,axis=1)[:,None,None]
            left=sum(total[:j]);nrow=len(ids)
            R=hstack([csr_matrix((nrow,left)),csr_matrix(sign[:,None]*phys),csr_matrix((nrow,off2-left-total[j])),
                      csr_matrix(-(sign+e0)[:,None]*dh.reshape(nrow,-1)),csr_matrix((nrow,3)),csr_matrix(-np.ones((nrow,1)))],format='csr')
            RR.append(R)
            bb.extend(e0-sign*(np.einsum('ni,nij,nj->n',v,A[j,ids],v)-1.))
        M=vstack([M,*RR],format='csr');b=np.r_[b,bb]
        c=np.zeros(ng);c[-1]=1.
        sol=linprog(c,A_ub=M,b_ub=b,bounds=bounds,method='highs',
                    options=dict(time_limit=120.,primal_feasibility_tolerance=2e-8,dual_feasibility_tolerance=2e-8))
        if not sol.success:
            history.append(dict(exchange=exchange,status=sol.status,message=sol.message));break
        x=sol.x;pc=(S@x[:off2]).reshape(n,nw);cc=x[off2:off2+nx].reshape(nr,2)
        lim=rigorous_lipschitz(k,cc)
        if lim>=1:raise ArithmeticError('complete chart positivity')
        dW=tensor_deltas(ph,pc,Q)
        vel,dv=field(q,k,cc)
        dD=dv@D
        w0=D.swapaxes(1,2)@metric@D
        term=dD.swapaxes(1,2)@metric@D
        dl=np.sum(du*vel,axis=1)
        hu=target.density_scale*np.exp(u)
        dh=Q@((hu[:,None,None])*(term+term.swapaxes(1,2)+dl[:,None,None]*w0))@Q.swapaxes(1,2)
        rays,count,ex=missed(A,dW,dh,e0,x[-1],110,7e-7)
        bound=float(e0+x[-1]+max(0.,ex))
        row=dict(exchange=exchange,remaining=count,excess=float(ex),estimated=float(e0+x[-1]),safe_linear_bound=bound,
                 physical_rows=M0.shape[0],physical_slack=float(np.min(b0-M0@x)),map_lipschitz=float(lim))
        history.append(row)
        print('new physically coupled intrinsic-chart step',row,flush=True)
        if retained is None or bound<retained:
            retained=bound
            np.savez_compressed(out/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz',
                times=tt,shape=shape,xyz=pc[:,:-3].reshape(n,3,*shape).transpose(0,2,3,1),return_derivative=pc[:,-3:],
                frame=data['frame'],target=data['target'],target_increment=np.zeros_like(data['target']),target_shape=data['target_shape'],
                cap=cap,relative_cap=x[-2],endpoint_translation_increment=x[-4:-2],base=e0,
                extra_chart_frequency=k,extra_chart_coefficients=cc)
        (out/'reduced-world-cones-with-a-genuine-smooth-common-torus-target.json').write_text(
            json.dumps(dict(initial=e0,best_linear=retained,phases=reports,history=history),indent=2)+'\n')
        if count==0:break
    if retained is None:raise ArithmeticError(history)
    print('reduced physical direction with full marked-area and tube rows',e0,retained,flush=True)


if __name__=='__main__':main()
