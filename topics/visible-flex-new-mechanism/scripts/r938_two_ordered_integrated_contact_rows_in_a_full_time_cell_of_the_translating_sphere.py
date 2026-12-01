"""Coupled C2 time controls for real covariant, tangent and contact changes of one closed sphere."""
import numpy as np
from scipy import sparse
from scipy.linalg import qr
from scipy.sparse.linalg import lsmr
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r938_covariant_cartesian_two_jets_from_the_actual_145_change_translating_sphere import contracted_jets
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def weights(nodes,t):
    n=len(nodes)
    j=min(max(0,int(np.searchsorted(nodes,t,side='right')-1)),n-2)
    x=(t-nodes[j])/(nodes[j+1]-nodes[j])
    w=np.zeros(2*n-1)
    w[:n]=blend(nodes,np.eye(n),t)
    w[n+j]=64.*(x*(1.-x))**3
    return w

def spatial_at(nodes,q,t):
    # The old seven-node term is evaluated by exactly the same two-term operation as its donor.
    n=len(nodes);w=weights(nodes,t);i=int(np.searchsorted(nodes,t,side='right')-1)
    i=min(max(0,i),n-2)
    return blend(nodes,q[:n],t)+w[n+i]*q[n+i]

def coupled(meshes,node_times,coefficients,cell,phases,tau,reg,trust,hot,sweep,width):
    n=len(node_times);m=coefficients.shape[1]
    block=[j for j in (cell-1,cell,n+cell-1) if j>0]
    frames=[];probes=[]
    for mesh in meshes:
        for t in phases:
            mesh.select(t)
            q=spatial_at(node_times,coefficients,t)
            row,pack=mesh.sample(np.stack((q,np.zeros_like(q))),1.,tau)
            Y,N,G,dirs,eig,axes,k,balls,X,_=pack
            J=contracted_jets(mesh.op,Y)
            quality=np.max(abs(eig-1.),axis=1)+tau*np.max(abs(k),axis=1)
            select=np.unique(np.r_[np.linspace(0,len(J)-1,min(96,len(J)),dtype=int),
                                   np.argsort(-quality)[:3*hot],mesh.ids])
            ids=select[abs(mesh.K[select])*tau*tau<=1.]
            if len(ids)==0:raise ArithmeticError('no admissible source curvature in this sampled cell')
            rho=(.72,1.05,.52)[sweep%3]*tau
            target,II,score,_=frame_target(J[ids,:2],J[ids,2:],mesh.K[ids],1/tau,rho,1)
            raw=np.einsum('nkh,nhj->nkj',mesh.op[ids],mesh.b[ids],optimize=True)
            ell=np.array([1.,1.,rho,np.sqrt(2)*rho,rho])
            probe=raw*ell[None,:,None]
            probes.append(probe[::max(1,len(probe)//36)].reshape(-1,m))
            guard=[]
            if t==1.:
                loc={tuple(x):i for i,x in enumerate(mesh.labels)}
                guards=[(*mesh.ids[:2],np.linalg.norm(mesh.f[mesh.ids[0],0]-mesh.f[mesh.ids[1],0])+.3604),
                        (*(loc[tuple(x)] for x in row['diameter']),.603)]
                for i,j,floor in guards:
                    d=X[j]-X[i];l=np.linalg.norm(d)
                    if l<=0:raise ArithmeticError('coincident protected chord')
                    guard.append(((mesh.b[j,0]-mesh.b[i,0])[:,None]*d/l,min(0.,l-floor-.011)))
            contact=[]
            all_duals=None
            for ratio,i,j,sign in balls[:hot]:
                if ratio<.78:continue
                if (i,j) in mesh.short.index:
                    if all_duals is None:all_duals=np.linalg.solve(G,Y[:,1:3])
                    jac=mesh.short.log_row(i,j,N,all_duals)
                    if np.isfinite(jac).all():contact.append((jac,np.log(ratio)))
                    continue
                d=X[j]-X[i];l2=d@d;nd=N[i]@d
                if l2<=0 or nd==0.:continue
                dual=np.linalg.solve(G[i],Y[i,1:3])
                jac=(mesh.b[j,0]-mesh.b[i,0])[:,None]*(N[i]/nd-2*d/l2)
                jac-=(d@dual.T@mesh.b[i,1:3])[:,None]*N[i]/nd
                contact.append((jac,np.log(ratio)))
            eigids=select[np.argsort(-np.max(abs(eig[select]-1.),axis=1))[:2*hot]]
            direction=dirs[eigids].transpose(0,2,1)
            val=direction@Y[eigids,1:3];bt=direction@mesh.b[eigids,1:3]
            frames.append((weights(node_times,t)[block],probe,
                np.concatenate((target-J[ids,:2],II-J[ids,2:]),axis=1)*ell[None,:,None],
                score,bt,val,eig[eigids],guard,contact,mesh is meshes[-1],t))
    _,_,piv=qr(np.vstack(probes),mode='economic',pivoting=True,check_finite=False)
    # Rotate a subset of the remaining original columns as well as keeping current differential pivots.
    shifted=np.roll(piv[width:],-(sweep*11+cell*5)%max(1,len(piv)-width))
    sel=np.unique(np.r_[piv[:width],shifted[:12],np.arange(m-2,m)])
    rows=[];rhs=[];meta={};eye=np.eye(3)
    def add(J,b,w,scale,name):
        mat=sparse.csr_matrix(J);rows.append(sparse.hstack([mat*(v*scale) for v in w],format='csr'))
        rhs.append(np.asarray(b).ravel()*scale);meta[name]=meta.get(name,0)+mat.shape[0]
    for w,probe,want,score,bt,V,ev,chords,balls,fine,t in frames:
        base=(1. if fine else .83)/np.sqrt(len(want))
        pw=np.sqrt(1+np.minimum(5.,score/max(1.e-12,float(np.mean(score)))))
        mat=sparse.kron(sparse.csr_matrix((pw[:,None,None]*probe[:,:,sel]).reshape(-1,len(sel))),sparse.eye(3),format='csr')
        add(mat,pw[:,None,None]*want,w,base,'target tangent frame and bounded Gauss pair')
        for j in (0,1):
            J=((2*bt[:,j,sel])[:,:,None]*V[:,j,None,:]).reshape(len(ev),-1)
            add(J,1.-ev[:,j],w,1.8/np.sqrt(len(ev)),'signed extreme relative Gram')
        if balls:
            J=np.stack([a[sel].ravel() for a,b in balls]);b=np.array([b for a,b in balls])
            add(J,-np.maximum(b-np.log(.93),0.),w,2.7/np.sqrt(len(b)),'ordered normal-ball excess')
        for a,b in chords:add(a[sel].reshape(1,-1),[-b],w,15.,'two mobile material and physical image chords')
    mat=sparse.vstack(rows,format='csr');rhs=np.concatenate(rhs)
    sc=1/np.maximum(.09,np.sqrt(np.asarray(mat.power(2).sum(axis=0)).ravel()+reg**2))
    aug=sparse.vstack((mat.multiply(sc),sparse.diags(reg*sc)),format='csr')
    sol=lsmr(aug,np.r_[rhs,np.zeros_like(sc)],atol=3.e-7,btol=3.e-7,maxiter=190)
    ds=(sol[0]*sc).reshape(len(block),len(sel),3)
    ds/=max(1.,float(np.linalg.norm(ds,axis=2).max())/trust)
    out=np.zeros_like(coefficients)
    for j,i in enumerate(block):out[i,sel]=ds[j]
    return out,dict(cell=cell,times=phases,control_rows=block,spatial_indices=sel.tolist(),
        sparse_shape=list(mat.shape),rows=meta,iterations=int(sol[2]),common_three_dimensional_field=True)
