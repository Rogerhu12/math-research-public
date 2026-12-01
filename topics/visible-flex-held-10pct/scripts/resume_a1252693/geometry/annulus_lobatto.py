"""Fourth-order implicit C1 Hermite collocation for the actual q151 annular determinant.

At each node both the state Y and radial derivative V are unknown. The full
undivided Gauss–Darboux determinant is imposed at nodes and midpoints, with
independent high-angular-frequency and off-collocation checks.
"""
import argparse, json, sys, tempfile
from pathlib import Path
import numpy as np
from scipy.interpolate import PPoly
from scipy.linalg.lapack import dgbsv
from scipy.linalg import solve_triangular
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'tail'))
from q151_annulus import Annulus, Q, R, W, fl, digest, SOURCES, polynomials, values


def physical(model,t,y,v,jac=False):
    """Return the undivided residual, optional local Jacobians, and diagnostics."""
    if not jac and len(t)>96:
        parts=[physical(model,t[i:i+96],y[i:i+96],v[i:i+96]) for i in range(0,len(t),96)]
        d=np.asarray([p[1] for p in parts])
        return np.vstack([p[0] for p in parts]),[d[:,0].min(),d[:,1].min(),d[:,2].max(),d[:,3].max()]
    m=model.M; k=2*m+1
    T=model.co; ut=y[:,:m]@model.dt[1:]; utt=y[:,:m]@model.dtt[1:]
    p=y[:,m:]@T; B=y[:,m:]@model.dt-ut; vp=v[:,m:]@T
    r,w,A=model.background(t); w=w[:,None]; A=A[:,None]; E=1+w*w
    S=1+p+E*utt; D=1-w*w*(ut*ut+(1+p)**2/E)
    N=A*(2*p+p*p+(1+p)*utt+w*w*ut*ut)-E*B*B
    det=S*vp+N
    Pr=model.project
    eq=np.column_stack((v[:,:m]+(1+A)*y[:,:m]-y[:,m+1:],det@Pr.T))
    diagnostics=[np.min(S),np.min(D),np.max(abs(det)),np.max(abs(det)*(w/r[:,None])**2/E)]
    if not jac: return eq,diagnostics
    J=np.zeros((len(t),k,k)); V=np.zeros_like(J)
    J[:,:m,:m]=(1+A[:,None,:])*np.eye(m); J[:,:m,m+1:]=-np.eye(m); V[:,:m,:m]=np.eye(m)
    def block(f,b):
        return np.einsum('ij,sj,kj->sik',Pr,f,b,optimize=True)
    # Every Fourier product is formed at the actual angular quadrature.
    for i in range(0,len(t),24):
        sl=slice(i,i+24)
        V[sl,m:,m:]=block(S[sl],T)
        J[sl,m:,:m]=block((E*vp+A*(1+p))[sl],model.dtt[1:])+block((2*A*w*w*ut+2*E*B)[sl],model.dt[1:])
        J[sl,m:,m:]=block((vp+A*(2+2*p+utt))[sl],T)+block((-2*E*B)[sl],model.dt)
    return eq,diagnostics,J,V


def interpolated(y,v,h,a):
    h=h[:,None]
    ym=(1-3*a*a+2*a**3)*y[:-1]+(3*a*a-2*a**3)*y[1:]+h*((a-2*a*a+a**3)*v[:-1]+(a**3-a*a)*v[1:])
    vm=(6*a-6*a*a)*(y[1:]-y[:-1])/h+(1-4*a+3*a*a)*v[:-1]+(-2*a+3*a*a)*v[1:]
    return ym,vm


def assemble(model,t,state,scale,jac=False):
    y,v=np.split(state,2,axis=1); n,k=y.shape; h=np.diff(t); h3=h[:,None,None]
    ym,vm=interpolated(y,v,h,.5)
    node=physical(model,t,y,v,jac); mid=physical(model,(t[:-1]+t[1:])/2,ym,vm,jac)
    model.scale=scale
    bc=model.bc(y[0],y[-1])
    res=np.concatenate((node[0],np.vstack((mid[0],bc))),axis=1).ravel()
    dom=min(node[1][1],mid[1][1])
    if not jac:return res,dom
    rows=[];cols=[];vals=[]; kr=np.arange(k)
    def append(blocks,i,j,ro,co):
        # Lexicographic (node,equation), (node,unknown), including cyclic BC.
        ii=np.broadcast_to((2*k*i+ro)[:,None,None]+kr[None,:,None],blocks.shape)
        jj=np.broadcast_to((2*k*j+co)[:,None,None]+kr[None,None,:],blocks.shape)
        mask=blocks!=0
        rows.append(ii[mask]);cols.append(jj[mask]);vals.append(blocks[mask])
    index=np.arange(n)
    append(node[2],index,index,0,0);append(node[3],index,index,0,k)
    index=index[:-1]; F,G=mid[2:]
    append(.5*F-1.5*G/h3,index,index,k,0)
    append(.5*F+1.5*G/h3,index,index+1,k,0)
    append(h3*F/8-G/4,index,index,k,k)
    append(-h3*F/8-G/4,index,index+1,k,k)
    Jlo,Jhi=model.bc_jac(y[0],y[-1])
    append(Jlo[None],np.array([n-1]),np.array([0]),k,0)
    append(Jhi[None],np.array([n-1]),np.array([n-1]),k,0)
    J=csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(2*n*k,)*2)
    return res,dom,J


def condensed_step(model,t,state,scale,parameter_rhs=False):
    """Block Gaussian elimination for 49-state runs without the 98-state sparse matrix.

    Only finite dimensional nodal Galerkin derivative blocks are pivoted.
    Residuals, line searches, and physical diagnostics use the undivided equation.
    """
    y,v=np.split(state,2,axis=1);n,k=y.shape;h=np.diff(t)
    zm=np.empty((n,k,k));w=np.empty((n,k))
    for i in range(0,n,24):
        sl=slice(i,i+24); f,_,fy,fv=physical(model,t[sl],y[sl],v[sl],True)
        solved=np.linalg.solve(fv,np.concatenate((fy,f[:,:,None]),axis=2))
        zm[sl]=solved[:,:,:k];w[sl]=solved[:,:,k]
    ym,vm=interpolated(y,v,h,.5);mid=(t[:-1]+t[1:])/2
    m=model.M;inside=m+1
    kl,ku=3*m+1,3*m
    qr=getattr(model,'qr',False)
    model.scale=scale
    bc=model.bc(y[0],y[-1]);jl,jr=model.bc_jac(y[0],y[-1])
    if np.any(jl[:m]) or np.any(jr[m:]):raise ValueError('Expected separated q151 boundary conditions')
    ncol=2 if parameter_rhs else 1
    if qr:
        def frame(constraint,target):
            q,tri=np.linalg.qr(constraint.T,mode='complete')
            coord=solve_triangular(tri[:inside].T,target,lower=True,check_finite=False)
            return q[:,inside:],q[:,:inside]@coord
        target=np.zeros((inside,ncol));target[:,0]=bc[m:]
        basis=np.empty((n,k,m));part=np.empty((n,k,ncol))
        basis[0],part[0]=frame(jl[m:],target)
        transfer=np.empty((n-1,m,m));source=np.empty((n-1,m,ncol))
    else:
        shape=(2*kl+ku+1,n*k)
        if m>=32:
            backing=tempfile.TemporaryFile(dir=Path.cwd())
            band=np.memmap(backing,dtype=np.float64,mode='w+',shape=shape,order='F')
        else:
            band=np.zeros(shape,order='F')
        rhs=np.empty(n*k)
    rid,cid=np.arange(k)[:,None],np.arange(k)[None,:]
    def insert(mx,row,col):
        rr=kl+ku+row-col+rid-cid
        band[rr,col+cid]=mx
    for i in range(0,n-1,24):
        j=min(n-1,i+24); sl=slice(i,j);adj=slice(i+1,j+1)
        f,_,fy,fv=physical(model,mid[sl],ym[sl],vm[sl],True)
        hh=h[sl,None,None]
        cv=hh*fy/8-fv/4;dv=-hh*fy/8-fv/4
        left=fy/2-1.5*fv/hh-cv@zm[sl]
        right=fy/2+1.5*fv/hh-dv@zm[adj]
        b=(f-(cv@w[sl,:,None]+dv@w[adj,:,None])[:,:,0])
        if qr:
            for idx in range(i,j):
                ii=idx-i
                # Work in the free coordinates of each accumulated boundary.
                # Back substitution never propagates transverse roundoff.
                orth,tri=np.linalg.qr(left[ii]@basis[idx],mode='complete')
                rhs_local=-(left[ii]@part[idx]);rhs_local[:,0]+=b[ii]
                out=orth.T@np.hstack((rhs_local,right[ii]))
                basis[idx+1],part[idx+1]=frame(out[m:,ncol:],out[m:,:ncol])
                reduced=out[:m,ncol:]
                rhs_free=out[:m,:ncol]-reduced@part[idx+1]
                col_free=reduced@basis[idx+1]
                upper=solve_triangular(tri[:m],np.hstack((rhs_free,col_free)),check_finite=False)
                source[idx]=upper[:,:ncol];transfer[idx]=upper[:,ncol:]
        else:
            for idx in range(i,j):
                row=inside+idx*k
                insert(left[idx-i],row,idx*k);insert(right[idx-i],row,(idx+1)*k)
            rhs[inside+i*k:inside+j*k]=b.ravel()
    if qr:
        right=np.zeros((m,ncol));right[:,0]=bc[:m]
        if parameter_rhs:right[:,1]=model.H/(R*W)
        sol=np.empty((n,k,ncol))
        coord=np.linalg.solve(jr[:m]@basis[-1],right-jr[:m]@part[-1])
        sol[-1]=part[-1]+basis[-1]@coord
        for i in range(n-2,-1,-1):
            coord=source[i]-transfer[i]@coord
            sol[i]=part[i]+basis[i]@coord
        solved=sol.reshape(n*k,ncol)
    else:
        rr=np.arange(inside)[:,None];cc=np.arange(k)[None,:]
        band[kl+ku+rr-cc,cc]=jl[m:]
        rr=n*k-m+np.arange(m)[:,None];cc=(n-1)*k+np.arange(k)[None,:]
        band[kl+ku+rr-cc,cc]=jr[:m]
        rhs[:inside]=bc[m:];rhs[-m:]=bc[:m]
        rhs=rhs[:,None]
        if parameter_rhs:
            dl=np.zeros(n*k)
            dl[-m:]=model.H/(R*W)
            rhs=np.asfortranarray(np.column_stack((rhs[:,0],dl)))
        _,_,solved,info=dgbsv(kl,ku,band,rhs,overwrite_ab=True,overwrite_b=True)
        if info:raise np.linalg.LinAlgError('Singular reduced q151 band solve')
    dy=solved[:,0].reshape(n,k)
    step=np.column_stack((dy,w-(zm@dy[:,:,None])[:,:,0]))
    if parameter_rhs:
        dz=solved[:,1].reshape(n,k)
        return step,np.column_stack((dz,-(zm@dz[:,:,None])[:,:,0]))
    return step


def restrict_or_lift(y,m):
    """Use the actual modal indices on both sides of the mean-slope slot."""
    old=(y.shape[-1]-1)//2; overlap=min(m,old)
    z=np.zeros((*y.shape[:-1],2*m+1))
    z[...,:overlap]=y[...,:overlap]
    z[...,m:m+overlap+1]=y[...,old:old+overlap+1]
    return z


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('restart','history','port','out'):p.add_argument('--'+key,type=Path,required=True)
    for key in ('tensor','field','basis'):
        p.add_argument('--'+key,type=Path,help='Frozen q151 Cartesian input, required when extending beyond the restart order.')
    p.add_argument('--qr',action='store_true',help='Use interval-wise orthogonal block elimination.')
    p.add_argument('--modes',type=int,default=8)
    p.add_argument('--step',type=float,default=.09)
    p.add_argument('--native-mesh',action='store_true',help='Keep the accepted original adaptive radial nodes.')
    p.add_argument('--native-stride',type=int,default=1,help='Subsample accepted source log-radius nodes while preserving all exact cell joins.')
    p.add_argument('--warm',type=Path,help='Continue an accepted Lobatto field on the same source geometry')
    p.add_argument('--scales',default='.30,.38,.44,.48,.52,.57,.65,.75,.88,1')
    p.add_argument('--angles',type=int,default=128)
    p.add_argument('--iterations',type=int,default=14)
    p.add_argument('--tol',type=float,default=3e-9)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    his=json.loads(args.history.read_text()); u=np.load(args.restart)
    if tuple(his['source_sha256'])!=SOURCES or not any(z.get('field_sha256')==digest(args.restart) and z.get('accepted') for z in his['history']):
        raise ValueError('A hash-matched accepted physical q151 starting field is required')
    m=args.modes; orig=(u['y'].shape[0]-1)//2
    assert 2<=m<=48 and orig==24 and args.angles>8*m
    group=[(Q(l),Q(h),list(map(Q,c))) for l,h,c in his['geometry']]
    fl.RO=Q(1,10**5); rad=fl.numerical(group)
    assert abs(rad[1]-u['x'][-1])<1e-12
    port=json.loads(args.port.read_text()); assert port['config_sha256']==fl.CONFIG and len(port['D'])>=m
    if port['graph_sha256']!=fl.GRAPH:
        assert port['verified_prefix_graph_sha256']==fl.GRAPH and digest(args.port.with_name('graph.json.gz'))==port['graph_sha256']
    H=u['Hphysical'][:m]/float(u['scale'])
    if m>orig:
        inputs=(args.tensor,args.field,args.basis)
        assert tuple(digest(i) for i in inputs)==SOURCES
        pol,definition=polynomials(*inputs); assert definition['exact_common_cartesian_twojet']
        H=np.array([float(values(pol[2,2*i],Q(1))[0]) for i in range(1,m+1)])
        assert np.max(abs(H[:orig]-u['Hphysical']/float(u['scale'])))<2e-16
    D=np.array(port['D'][:m])
    model=Annulus(rad,H,D,args.angles); checker=Annulus(rad,H,D,max(512,2*args.angles))
    model.qr=args.qr
    ends=np.r_[0.,model.breaks]
    t=np.unique(np.concatenate([np.linspace(l,b,1+max(1,int(np.ceil((b-l)/args.step)))) for l,b in zip(ends,ends[1:])]))
    if args.native_mesh:
        if args.native_stride==1:t=u['x'].copy()
        else:
            ids=np.searchsorted(u['x'],ends);ids=np.clip(ids,0,len(u['x'])-1)
            alt=np.maximum(0,ids-1); ids=np.where(abs(u['x'][alt]-ends)<abs(u['x'][ids]-ends),alt,ids)
            t=u['x'][np.unique(np.r_[np.arange(0,len(u['x']),args.native_stride),ids,len(u['x'])-1])]
    ref=PPoly.construct_fast(restrict_or_lift(u['c'],m),u['x'].copy(),extrapolate=False)
    state=np.column_stack((ref(t),ref(t,1)));scale0=float(u['scale']);prev=None;rows=[]
    if args.warm:
        warm=np.load(args.warm); wrows=json.loads((args.warm.parent/'history.json').read_text())
        assert warm['geometry'].item()==u['geometry'].item() and np.array_equal(warm['x'],t)
        assert any(r['accepted'] and r['field_sha256']==digest(args.warm) for r in wrows)
        state=np.column_stack((restrict_or_lift(warm['y'].T,m),restrict_or_lift(warm['dy'].T,m)));scale0=float(warm['scale'])
    for index,scale in enumerate(map(float,args.scales.split(','))):
        x=state*scale/scale0 if prev is None else state+(scale-scale0)/(scale0-prev[0])*(state-prev[1])
        converged=False; history=[]
        for it in range(args.iterations):
            if m<16:
                f,dom,J=assemble(model,t,x,scale,True)
            else:
                f,dom=assemble(model,t,x,scale)
            norm=float(np.max(np.abs(f))); history.append(norm)
            if norm<args.tol and dom>0:converged=True;break
            try:
                step=(splu(J,permc_spec='COLAMD').solve(f).reshape(x.shape)
                      if m<16 else condensed_step(model,t,x,scale))
            except (RuntimeError,np.linalg.LinAlgError):break
            merit=f@f
            changed=False
            for j in range(16):
                a=2.**(-j); z=x-a*step;fz,dz=assemble(model,t,z,scale)
                if dz>0 and fz@fz<(1-1e-4*a)*merit:
                    x=z;changed=True;break
            if not changed:break
        y,v=np.split(x,2,axis=1)
        checks=[]
        for frac in (0.,.25,.5,.75,1.):
            ys,vs=interpolated(y,v,np.diff(t),frac)
            eq,detail=physical(checker,t[:-1]+frac*np.diff(t),ys,vs)
            checks.append(dict(fraction=frac,projected=float(np.max(abs(eq))),S=float(detail[0]),D=float(detail[1]),raw=float(detail[2]),physical_Darboux=float(detail[3])))
        path=args.out/f'field-{index:03d}.npz'
        np.savez_compressed(path,x=t,y=y.T,dy=v.T,scale=scale,geometry=u['geometry'],Hphysical=scale*H)
        row=dict(scale=scale,accepted=converged,modes=m,radial_nodes=len(t),iterations=history,checks=checks,field_sha256=digest(path),
                 port_sha256=digest(args.port),source_sha256=SOURCES,boundary='derivative at zero of the real 1152-span deep map; complete outer rim heights truncated to the stated harmonic order')
        rows.append(row);(args.out/'history.json').write_text(json.dumps(rows,indent=2)+'\n')
        print(scale,converged,history[-1],min(d['S'] for d in checks),max(d['raw'] for d in checks),max(d['projected'] for d in checks),flush=True)
        if not converged:break
        if scale!=scale0:prev=(scale0,state)
        state=x;scale0=scale

if __name__=='__main__':main()

