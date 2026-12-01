"""Coupled C2 time controls for real covariant, tangent and contact changes of one closed sphere."""
import numpy as np
from scipy import sparse
from scipy.linalg import qr
from scipy.sparse.linalg import lsmr
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r938_covariant_cartesian_two_jets_from_the_actual_145_change_translating_sphere import contracted_jets
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

from r938_two_ordered_integrated_contact_rows_in_a_full_time_cell_of_the_translating_sphere import weights as original_weights,spatial_at as original_spatial_at

WINDOWS=((.79,.060),(.5775,.060))

def extra_weights(t):
    values=[]
    for center,width in WINDOWS:
        z=(t-center)/width
        envelope=max(0.,1.-z*z)**3
        values.extend((envelope,z*envelope))
    return np.asarray(values)

def weights(nodes,t):
    return np.r_[original_weights(nodes,t),extra_weights(t)]

def spatial_at(nodes,q,t):
    n=2*len(nodes)-1
    value=original_spatial_at(nodes,q[:n],t)
    for w,c in zip(extra_weights(t),q[n:],strict=True):
        if w:value=value+w*c
    return value

def active_block(nodes,cell,local):
    n=len(nodes)
    old=[] if local else [i for i in (cell-1,cell,n+cell-1) if i>0]
    extra=[2*n-1+2*j+k for j,(c,w) in enumerate(WINDOWS)
           if nodes[cell-1]<=c<=nodes[cell] for k in (0,1)]
    return old+extra

def window_times(nodes,cell):
    out=[]
    for c,w in WINDOWS:
        if nodes[cell-1]<=c<=nodes[cell]:
            out.extend(c+w*j for j in (-1.,-.80,-.55,-.32,0.,.32,.55,.80,1.))
    return out

def coupled(meshes,node_times,coefficients,cell,phases,tau,reg,trust,hot,sweep,width):
    n=len(node_times);m=coefficients.shape[1]
    block=active_block(node_times,cell,False)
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
    sel=np.unique(np.r_[piv[:width],shifted[:12],meshes[0].new_cartesian_indices[::2],np.arange(m-2,m)])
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

from scipy.optimize import linprog
from r938_two_rigid_parities_for_the_labelled_material_amplitude import kabsch

def minimax(meshes,nodes,q,cell,times,tau,trust,hot,width,local=False,neighborhood=False):
    m=q.shape[1];block=active_block(nodes,cell,local)
    if not block:raise ValueError("no new supported time field in this cell")
    rows=[];floors=[];families={};maxima=np.zeros(4)
    for mesh in meshes:
        for time in times:
            mesh.select(time);z=spatial_at(nodes,q,time)
            r,pack=mesh.sample(np.stack((z,np.zeros_like(z))),1.,tau)
            Y,N,G,directions,eig,axes,k,spheres,P,_=pack;b=mesh.b
            dual=np.linalg.solve(G,Y[:,1:3])
            w=weights(nodes,time)[block]
            def row(fam,J,val):
                if np.isfinite(J).all() and np.isfinite(val) and np.any(J):
                    rows.append((fam,J,w.copy(),float(val)))
                    maxima[fam]=max(maxima[fam],val)
            for j in range(2):
                v=directions[:,:,j]
                for ix in np.unique(np.r_[np.argsort(-eig[:,j])[:hot],np.argsort(eig[:,j])[:hot]]):
                    a,bb=v[ix];vel=a*Y[ix,1]+bb*Y[ix,2]
                    J=2.*(a*b[ix,1]+bb*b[ix,2])[:,None]*vel
                    row(0,J,eig[ix,j]-1.);row(1,-J,1.-eig[ix,j])
                for ix in np.argsort(-abs(k[:,j]))[:hot]:
                    c=k[ix,j];a,bb=axes[ix,:,j];sg=np.sign(c)
                    Z=a*a*Y[ix,3]+2*a*bb*Y[ix,4]+bb*bb*Y[ix,5]
                    t=a*Y[ix,1]+bb*Y[ix,2]
                    H=a*a*b[ix,3]+2*a*bb*b[ix,4]+bb*bb*b[ix,5]-(dual[ix]@Z)@b[ix,1:3]
                    J=tau*sg*(H[:,None]*N[ix]-2*c*(a*b[ix,1]+bb*b[ix,2])[:,None]*t)
                    row(2,J,tau*abs(c)-1.)
            for score,i,j,sg in spheres[:hot]:
                if score<.65:continue
                if (i,j) in mesh.short.index:
                    J=score*mesh.short.log_row(i,j,N,dual)
                else:
                    d=P[j]-P[i];nd=N[i]@d;rr=d@d
                    if nd==0 or rr<=0:continue
                    v=N[i]/nd-2*d/rr
                    J=score*((b[j,0]-b[i,0])[:,None]*v-((dual[i]@d)@b[i,1:3])[:,None]*N[i]/nd)
                row(3,J,score-1.)
            if time==1.:
                ids=[mesh.labels.index(tuple(v)) for v in r['diameter']]
                d=P[ids[1]]-P[ids[0]];d/=max(1.e-12,np.linalg.norm(d))
                floors.append(((b[ids[1],0]-b[ids[0],0])[:,None]*d,w.copy(),.602-r['D'],'image diameter'))
                rec=mesh.regval
                if rec['all_labelled_chord_comparison']['lower_millionths']>=rec['binary_lower_millionths']:
                    i,j=rec['all_labelled_chord_comparison']['indices'];d=P[j]-P[i];L=np.linalg.norm(d)
                    initial=np.linalg.norm(mesh.f[j,0]-mesh.f[i,0])
                    if L>0:floors.append((.5*np.sign(L-initial)*(b[j,0]-b[i,0])[:,None]*d/L,w.copy(),.1801-.5*abs(L-initial),'material pair'))
                else:
                    for part in rec['components']:
                        ids=part['support'];wt=np.asarray(part['weights']);wt/=wt.sum()
                        _,_,res=kabsch(mesh.f[ids,0],P[ids],wt,part['parity'])
                        rms=np.sqrt(np.einsum('n,nd,nd->',wt,res,res))
                        if rms>0:
                            J=np.einsum('n,nj,nd->jd',wt,b[ids,0],res)/rms
                            floors.append((J,w.copy(),.1801-rms,'registered probability'))
    if not rows:raise ArithmeticError('no finite two-jet rows in the minimax correction')
    # Keep the Gram lower side independently active even if the upper side exceeds one.
    urgency=np.array([1./(.25+v) for v in maxima])
    scores=np.zeros(m)
    for family,J,w,v in rows:
        factor=urgency[family]/(1.+max(0.,maxima[family]-v))
        scores+=factor*np.linalg.norm(J,axis=1)*np.linalg.norm(w)
    rank=np.argsort(-scores);new=meshes[0].new_cartesian_indices
    if neighborhood:ids=np.unique(np.r_[new,rank[:8]])
    else:ids=np.unique(np.r_[rank[:width],new[np.argsort(-scores[new])[:12]]])
    dim=3*len(ids)*len(block);mat=[];rhs=[]
    def expand(J,w):
        return np.einsum('n,jd->njd',w,J[ids]).ravel()
    for fam,J,w,v in rows:
        a=np.zeros(dim+4);a[:dim]=expand(J,w);a[dim+fam]=-1.;mat.append(a);rhs.append(-v)
        families[fam]=families.get(fam,0)+1
    for J,w,v,name in floors:
        a=np.zeros(dim+4);a[:dim]=-expand(J,w);mat.append(a);rhs.append(-v)
    cost=np.r_[np.zeros(dim),urgency*np.array([1.,1.15,1.25,1.15])]
    result=linprog(cost,A_ub=np.asarray(mat),b_ub=np.asarray(rhs),
        bounds=[(-trust/np.sqrt(3.),trust/np.sqrt(3.))]*dim+[(0.,None)]*4,method='highs')
    if not result.success:raise ArithmeticError('minimax direction: '+result.message)
    direction=np.zeros_like(q)
    for h,j in enumerate(block):direction[j,ids]=result.x[:dim].reshape(len(block),len(ids),3)[h]
    return direction,dict(selected_spatial_indices=ids.tolist(),time_rows=block,
          active_constraint_families=families,initial_maximum_excesses=maxima.tolist(),
          estimated_remaining_maxima=result.x[dim:].tolist(),material_and_image_lower_rows=[v[-1] for v in floors])
