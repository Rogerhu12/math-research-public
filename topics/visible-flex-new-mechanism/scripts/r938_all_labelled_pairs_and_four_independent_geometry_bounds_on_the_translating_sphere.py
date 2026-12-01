"""A four-component minimax correction for one real time interval of the translating sphere."""
import numpy as np
from scipy.optimize import linprog
from r938_two_ordered_integrated_contact_rows_in_a_full_time_cell_of_the_translating_sphere import weights,spatial_at
from r938_two_rigid_parities_for_the_labelled_material_amplitude import kabsch
from r938_free_chord_comparisons_and_both_rigid_parities_on_the_entire_material_sample import endpoint_comparisons
from r938_stable_integrated_short_material_contacts_on_the_actual_translating_sphere import StableRolling

class FreeRolling(StableRolling):
    def sample(self,q,dummy,tau):
        row,pack=super().sample(q,dummy,tau)
        if self.phase!=1.:return row,pack
        key=q[0].tobytes()
        if getattr(self,'reg_key',None)!=key:
            self.regval=endpoint_comparisons(self,pack[8]);self.reg_key=key
        row=dict(row)
        row['material_binary_millionths']=self.regval['combined_binary_lower_millionths']
        row['current_strongest_chord_change']=self.regval['all_labelled_chord_comparison']
        row['current_strongest_chord_contraction']=self.regval['all_labelled_chord_shortening']
        return row,pack
    def parity(self,packet):
        if self.phase==1. and getattr(self,'regval',None) is not None:return self.regval
        return super().parity(packet)

def minimax(meshes,nodes,q,cell,times,tau,trust,hot,width):
    m=q.shape[1];block=[j for j in [cell-1,cell,len(nodes)+cell-1] if j>0]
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
    ids=np.argsort(-scores)[:min(width,len(scores))]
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
