"""Full field quadratic norm for joint Cartesian and material motion, plus a finite spectral bundle."""
import numpy as np
from scipy import sparse
from scipy.optimize import minimize
from scipy.sparse.linalg import splu
import r939_form_all_five_integrable_strain_components_and_separate_extremal_bands_on_the_explicit_spindle_sphere as five

bm=five.bm
trans=bm.T


def assemble(X,blocks,plan):
    total=None;load=None;samples=[]
    for z in blocks:
        s,u=z['s'],z['u'];G=z['reference'];tref=.5
        B=bm.Basis(s,u,X.pole-X.inner*X.S,plan['radial'],plan['angular'])
        cr=trans(np.linalg.inv(np.linalg.cholesky(G)))
        area=B.cell*np.sqrt(np.linalg.det(G));area/=area.sum()
        v0,v1=cr[:,:,0],cr[:,:,1];dm=[v0,v1,(v0+v1)/np.sqrt(2)]
        itmid=np.flatnonzero(z['times']==tref)[0]
        # Fixed, regular midpoint for the curvature and differential penalties.
        first,bend,mass,_=bm.sub_blocks(z['world'][itmid],G,B,0.)
        regular=sparse.block_diag([plan['regularizer'][i][0]*first+
                         plan['regularizer'][i][1]**2*bend+plan['regularizer'][i][2]*mass
                         for i in range(5)],format='csr')/B.cell.sum()
        idx=np.arange(len(s))
        for it in range(0,len(z['times']),plan['time_stride']):
            t=float(z['times'][it]);tau=five.time_coefficients(t,plan)
            if abs(tau).max()<1e-12:continue
            J=z['world'][it];P=five.tensor(J[1:3]);F=P@cr
            H=trans(F)@F
            eig=np.linalg.eigvalsh(H);err=np.max(abs(eig-1),axis=1)
            wt=area*(.15+plan['peak_weight']*(err/max(err.max(),.012))**plan['power'])
            local=regular.copy();rhs=np.zeros(B.n*5)
            A=[]
            for v in dm:
                y=(P@v[:,:,None])[:,:,0];a=five.strain_rows(B,J,idx,v,2*y,np.array([1.]))
                A.append(a)
            # The oblique unit ray has value half the trace plus the mixed entry.
            A[2]=np.sqrt(2)*(A[2]-.5*(A[0]+A[1]))
            residual=[1-H[:,0,0],1-H[:,1,1],-np.sqrt(2)*H[:,0,1]]
            for a,b in zip(A,residual):
                local+=bm.sparse_gram(a,wt);rhs+=a.T@(wt*b)
            L=sparse.kron(sparse.csr_matrix(np.outer(tau,tau)),local,format='csr')
            f=np.outer(tau,rhs).ravel()
            total=L if total is None else total+L
            load=f if load is None else load+f
            samples.append((B,cr,tau,J,P))
    total+=sparse.eye(total.shape[0],format='csr')*plan['ridge']
    # This same positive matrix acts on all physical and label coefficients.
    factor=splu(total.tocsc());x=factor.solve(load)
    return samples,factor,x,float(np.linalg.norm(total@x-load)/np.linalg.norm(load))


def separated(samples,x,plan,limit):
    values=[];rows=[];maximum=0.
    for B,R,T,J,P in samples:
        c=np.einsum('t,tnk->nk',T,five.unpack(x,plan,B))
        D=five.field_differential(B,J,c);H=trans((P+D)@R)@((P+D)@R)
        W=D@R;Hlow=H-trans(W)@W
        for sg,mat in [(1,H),(-1,Hlow)]:
            e,U=np.linalg.eigh(mat);a=int(sg>0);err=sg*(e[:,a]-1)
            ids=np.argsort(err)[-3:];maximum=max(maximum,float(err[ids[-1]]))
            v=(R[ids]@U[ids,:,a,None])[:,:,0]
            y=((P[ids]+(D[ids] if sg>0 else 0))@v[:,:,None])[:,:,0]
            A=five.strain_rows(B,J,ids,v,2*sg*y,T)
            rows.append(A);values.extend(err[ids]-(A@x))
    allrows=sparse.vstack(rows,format='csr');v=np.array(values)
    ids=np.argsort(v+allrows@x)[-limit:]
    return allrows[ids],v[ids],maximum


def directions(X,blocks,plan):
    data,fac,ls,res=assemble(X,blocks,plan);n=len(ls)
    x=ls.copy();allA=[];b=[];hist=[];best=np.inf;winner=x.copy()
    for _ in range(plan['bundle_rounds']+1):
        A,f,peak=separated(data,x,plan,plan['active'])
        if peak<best:best=peak;winner=x.copy()
        hist.append(float(peak))
        if len(hist)>plan['bundle_rounds']:break
        allA.append(A);b.append(f)
        M=sparse.vstack(allA,format='csr');offset=np.concatenate(b)+M@ls
        # Dual of 0.5 * rate * ||p-ls||_H^2 + max of the accumulated affine support planes.
        V=fac.solve(M.T.toarray())/plan['bundle_rate']
        H=M@V;H=(H+H.T)/2;nv=len(offset)
        def objective(w):return float(.5*w@H@w-offset@w),H@w-offset
        w0=np.zeros(nv);w0[np.argmax(offset)]=1
        opt=minimize(objective,w0,jac=True,method='SLSQP',bounds=[(0.,1.)]*nv,
                     constraints=[dict(type='eq',fun=lambda w:w.sum()-1,jac=lambda w:np.ones(nv))],
                     options=dict(maxiter=120,ftol=1e-11))
        w=np.maximum(opt.x,0.);w/=w.sum()
        # An interior combination limits finite Taylor losses in newly active coordinate directions.
        x=.45*x+.55*(ls-V@w)
    B=data[0][0]
    options=[('all-field',five.unpack(ls,plan,B)),('regular-bundle',five.unpack(winner,plan,B))]
    if abs(winner-ls).max()<1e-10:options=options[:1]
    # Spatial and material components may have different safe finite amplitudes.
    for name,sc,sp in [('material-damped',.40,1.),('world-damped',1.,.40)]:
        c=five.unpack(winner,plan,B).copy()
        c[:,:,:2]*=sc;c[:,:,2:]*=sp
        options.append((name,c))
    return options,dict(unknowns=n,frames=len(data),normal_residual=res,history=hist,
                        max_ls=float(abs(ls).max()),max_bundle=float(abs(winner).max()))
