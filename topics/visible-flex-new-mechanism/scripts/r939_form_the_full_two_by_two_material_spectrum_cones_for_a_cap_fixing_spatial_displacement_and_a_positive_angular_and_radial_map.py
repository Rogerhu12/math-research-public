"""Solve one full 2x2 material spectrum model with both an implicit-cap spatial field and a positive material chart."""
import numpy as np
from scipy import sparse
import clarabel
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as soc
import r939_move_material_points_inside_the_polar_shell_by_a_spatial_displacement_that_vanishes_exactly_on_the_complete_spindle_cap as shape
import r939_build_simultaneously_disjoint_scalar_spatial_repair_patches_at_the_actual_curvature_and_boundary_energy_hot_zones as patches

def choose(F,G0,op):
    T,G,N,X=map(F.get,('T','G','N','X'))
    L=np.linalg.inv(np.linalg.cholesky(G0))
    Z=L@T;mu,V=np.linalg.eigh(Z@Z.transpose(0,2,1))
    metric=np.max(abs(mu-1),axis=1);bend=np.max(abs(F['K']),axis=1)
    pools=[np.argsort(-metric),np.argsort(-bend),np.argsort((X[:,2]-1.33)**2-.45*metric)]
    pos=[0]*3;rows=[];radii=[];axes=[];first=[];second=[];selected=[]
    for j in range(op['regions']):
        k=[0,0,1,2][j%4];pool=pools[k]
        while pos[k]<len(pool):
            i=pool[pos[k]];pos[k]+=1
            R=min(op['radii'][j%len(op['radii'])],X[i,2]-.072)
            if R<.10 or any(np.linalg.norm(X[i]-c)<=R+r+.006 for c,r in zip(rows,radii)):continue
            v=V[i,:,1]@Z[i]/np.sqrt(mu[i,1]);c=np.clip(1.,mu[i,0],mu[i,1])/mu[i,1]
            e=N[i] if k==1 else np.sqrt(max(0.,1-c))*v+np.sqrt(c)*N[i]
            e,u,w=patches.tangent_frame(e,v if abs(e@v)<.96 else N[i])
            rows.append(X[i]);radii.append(R);axes.append(e);first.append(u);second.append(w)
            selected.append(i);break
    if not rows:raise ValueError('No admissible spatial support')
    return tuple(np.asarray(a) for a in (rows,radii,axes,first,second)),np.array(selected)

def derivatives(F,G0,x,u,layer,model,units):
    T,A=F['T'],F['acc'];n=len(T);L=np.linalg.inv(np.linalg.cholesky(G0));Z=L@T
    B,Bx,Bu=layer.tensor_basis(x,u)[:3];S=(Bx,Bu)
    def material_row(i,j,a):
        AZ=np.einsum('nk,nkd->nd',L[:,j],A[:,:,a])
        z=Z[:,i];d=B.multiply(np.sum(z*AZ,axis=1)[:,None])
        b=np.einsum('nd,nd->n',z,T[:,a])
        for k in range(2):d=d+S[k].multiply((b*L[:,j,k])[:,None])
        return d.multiply(((1 if a==0 else 2*np.pi)*layer.box[:,a])[None,:])
    blocks=[]
    for i,j in ((0,0),(0,1),(1,1)):
        rows=[];cols=[];values=[]
        for k,(ids,_,gr,__) in enumerate(model.data):
            e=model.axes[k]
            a=np.einsum('nd,nrd->nr',Z[ids,j],gr)*(Z[ids,i]@e)[:,None]
            a+=np.einsum('nd,nrd->nr',Z[ids,i],gr)*(Z[ids,j]@e)[:,None]
            rows.extend(np.repeat(ids,6));cols.extend(np.tile(6*k+np.arange(6),len(ids)));values.extend((a*units[6*k:6*k+6]).ravel())
        phys=sparse.csr_matrix((values,(rows,cols)),shape=(n,model.size))
        blend=[material_row(i,j,a)+material_row(j,i,a) for a in (0,1)]
        blocks.append(sparse.hstack((phys,*blend,sparse.csr_matrix((n,2))),format='csr'))
    return Z@Z.transpose(0,2,1)-np.eye(2),blocks,L

def curvature_rows(F,model,units,nv,r):
    T,A,N=F['T'],F['acc'],F['N']
    L=np.linalg.inv(np.linalg.cholesky(F['G']));ev,Q=np.linalg.eigh(L@F['II']@L.transpose(0,2,1))
    V=L.transpose(0,2,1)@Q
    ids=np.argsort(-np.max(abs(ev),axis=1))[:320]
    for k,(live,*_) in enumerate(model.data):
        if len(live):ids=np.r_[ids,live[np.argsort(-np.max(abs(ev[live]),axis=1))[:24]]]
    rows=[];rhs=[]
    for i in np.unique(ids):
        for a in range(2):
            v=V[i,:,a];kap=ev[i,a];W=v@T[i];AA=np.einsum('i,j,ijd->d',v,v,A[i])
            row=np.zeros(nv);row[-1]=-1.
            k,e,_,g,H=model.site(i)
            if k>=0:
                t=T[i]@g.T;ne=N[i]@e
                h=np.einsum('i,mij,j->m',W,H,W)+g@AA
                d=ne*(np.linalg.solve(F['G'][i],T[i]@AA)@t-h)-2*kap*(W@e)*(g@W)
                row[6*k:6*k+6]=r*np.sign(kap)*d*units[6*k:6*k+6]
            rows.append(row);rhs.append(1.-r*abs(kap))
    return rows,rhs

def solve(F,G0,x,u,layer,model,op,extra):
    units=.78/(6*shape.gauges((model.centers,model.radii,model.axes,model.first,model.second),op).ravel())
    H,E,L=derivatives(F,G0,x,u,layer,model,units)
    nv=E[0].shape[1];rows,rhs=curvature_rows(F,model,units,nv,op['r'])
    for derivative,offset,ceiling in extra:
        D=np.zeros(nv);D[:model.size]=derivative*units
        rows.extend((D,-D));rhs.extend((ceiling-offset,ceiling+offset))
    c=np.zeros(nv);c[-2:]=[1.,op['bend_weight']]
    lo=np.r_[-np.ones(nv-2),0.,0.];hi=np.r_[np.ones(nv-2),5.,2.]
    A,b,meta=soc.assemble(H,E,c,lo,hi,nv-2,sparse.csr_matrix(rows),np.asarray(rhs))
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_gap_abs=2e-10;settings.tol_gap_rel=2e-10;settings.tol_feas=2e-10;settings.max_threads=1
    cones=[clarabel.NonnegativeConeT(meta['linear_rows'])]+[clarabel.SecondOrderConeT(3)]*(2*len(H))
    ans=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),c,A,b,cones,settings).solve()
    z=np.asarray(ans.x);audit=soc.audit(A,b,c,z,ans.z,ans.s,meta)
    loads=soc.dual_covectors(ans.z,meta,L,F['G'])
    gate=max(audit['maximum_stationarity'],abs(audit['signed_primal_dual_gap']),audit['maximum_primal_equation'],
             -audit['minimum_actual_linear_margin'],-audit['minimum_actual_soc_margin'],
             -audit['minimum_dual_linear_margin'],-audit['minimum_dual_soc_margin'])
    idx=model.size;factor=1/max(1.,float(np.max(abs(z[:-2]))))
    return (z[:idx]*factor*units,(z[idx:-2]*factor).reshape(2,layer.size).T*layer.box,
            dict(status=str(ans.status),iterations=ans.iterations,solve_time=ans.solve_time,
                 gate=gate,uniform_box_scale=factor,**audit),
            dict(z=z,dual=ans.z,slack=ans.s,b=b,objective=c,units=units,model_peak=z[-2],model_bend=z[-1],**loads),A,E,H)
