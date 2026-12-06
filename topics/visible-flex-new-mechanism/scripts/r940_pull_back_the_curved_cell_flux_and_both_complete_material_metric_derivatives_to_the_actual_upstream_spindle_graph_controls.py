"""Differentiate the two existing area rules and pull any X/Tx/Tu load through physical graph stages."""
import numpy as np
import r940_invert_the_actual_three_generations_of_compact_spindle_graphs_on_registered_cartesian_two_jets_and_recover_their_upstream_surface as recovery
import r940_change_the_actual_spindle_contact_tapers_against_every_recovered_shell_and_both_complete_current_material_layouts as fit


def area_loads(sampling,layout,W,node_ids):
    ids=sampling.ids(layout)
    lookup=np.full(len(sampling.valid),-1,int);lookup[node_ids]=np.arange(len(node_ids));ids=lookup[ids]
    if ids.min()<0:raise ArithmeticError('A curved cell is missing a stored bare material node')
    a,b,d,e=np.asarray(layout,int).T
    dx=sampling.x[a+d]-sampling.x[a];du=2*np.pi*e/len(sampling.u)
    weight=np.outer([1.,4.,1.],[1.,4.,1.])[None,:,:]*((dx*du)/36)[:,None,None]
    X,T,U=W[:3,ids];n=np.cross(T,U);mass=np.linalg.norm(n,axis=-1)
    normal=n/mass[:,:,:,None];axis=normal[:,1,1];O=X[:,1,1]
    C=np.zeros_like(axis)
    # Per-cell position and tangent loads; shared grid nodes get summed below.
    local=np.zeros((3,*X.shape))
    for i,k,di,dk,which,scale,sign in ((0,0,1,0,1,dx,1.),(2,0,0,1,2,du,1.),
                                         (0,2,1,0,1,dx,-1.),(0,0,0,1,2,du,-1.)):
        mid=(i+di,k+dk);end=(i+2*di,k+2*dk)
        p=X[:,i,k];u=X[:,mid[0],mid[1]];v=X[:,end[0],end[1]]
        tang=T if which==1 else U
        tu=tang[:,mid[0],mid[1]];tv=tang[:,end[0],end[1]]
        A=.5*sign*axis;l=scale[:,None]/6.
        C+=.5*sign*(np.cross(p-O,v-p)+l*(4*np.cross(u-p,tu)+np.cross(v-p,tv)))
        e1=np.cross(v-p,A);e2=np.cross(A,p-O)
        c1=4*l*np.cross(tu,A);c2=l*np.cross(tv,A)
        local[0,:,i,k]+=e1-e2-c1-c2
        local[0,:,1,1]-=e1
        local[0,:,mid[0],mid[1]]+=c1;local[0,:,end[0],end[1]]+=e2+c2
        local[which,:,mid[0],mid[1]]+=4*l*np.cross(A,u-p)
        local[which,:,end[0],end[1]]+=l*np.cross(A,v-p)
    defect=C-np.einsum('naby,nab->ny',n,weight)
    d_axis=(defect-axis*np.sum(defect*axis,axis=1)[:,None])/mass[:,1,1,None]
    dual=weight[:,:,:,None]*(normal-axis[:,None,None,:])
    dual[:,1,1]+=d_axis
    local[1]+=np.cross(U,dual);local[2]+=np.cross(dual,T)
    other=np.zeros_like(local);direct=weight[:,:,:,None]*normal
    other[1]=np.cross(U,direct);other[2]=np.cross(direct,T)
    agg=np.zeros((2,3,W.shape[1],3))
    for kind,site in enumerate((local,other)):
        for slot in range(3):
            np.add.at(agg[kind,slot],ids.ravel(),site[slot].reshape(-1,3))
    val=(weight*mass).sum()
    return agg,np.array([val+np.sum(axis*defect),val])


def propagate_tangent_loads(W,stages,outer,apply_height,coordinates):
    """Yield position and two tangent columns only at active coefficient sites."""
    moves=[(k,i,f,c,h) for k,stage in enumerate(stages) for i,(f,c,h) in enumerate(stage)]
    current=W;positions=[];at=0
    for k,i,f,c,h in moves:
        old=current;new=recovery.graph(current,f,c,False)
        positions.append((old,new));current=apply_height(new,h)
    for index,(k,i,f,c,h) in enumerate(moves):
        if (k,i) not in coordinates:continue
        Z=coordinates[k,i]
        old,new=positions[index]
        B,z,v,s,axes=recovery.frame(f,old[0]);(z0,z1),(v0,v1)=B.domains
        ids=np.flatnonzero((abs(s)<f.depth)&(z>z0)&(z<z1)&(v>v0)&(v<v1))
        subset=slice(at,at+Z.shape[1]);at+=Z.shape[1]
        if not len(ids):continue
        def suffix(U):
            U=apply_height(U,h)
            for _,_,F,C,hs in moves[index+1:]:
                U=recovery.graph(U,F,C,False);U=apply_height(U,hs)
            return fit.replay(U,outer)
        for start in range(0,len(ids),512):
            ii=ids[start:start+512];n=len(ii)
            pre=old[:,ii];entry=new[:,ii]
            # D(Psi)e and the two mixed suffix Hessians are new measurements
            # of the spatial map at these same retained geometry points.
            test=np.zeros((6,2*n,3));test[0]=np.tile(entry[0],(2,1))
            test[1]=axes[2];test[2,:n]=entry[1];test[2,n:]=entry[2]
            result=suffix(test);Bvec=result[1,:n]
            if np.max(abs(result[1,n:]-Bvec),initial=0.)>2e-8:raise ArithmeticError('Suffix derivative depends on the affine test direction')
            C=np.stack([result[4,:n],result[4,n:]])
            zf=z[ii];vf=v[ii]
            bz0=np.nan_to_num(B.bases[0](zf));bz1=np.nan_to_num(B.bases[0](zf,nu=1))
            bv0=np.nan_to_num(B.bases[1](vf));bv1=np.nan_to_num(B.bases[1](vf,nu=1))
            bases=[np.einsum('ni,nj->nij',a,b).reshape(n,-1)@Z for a,b in ((bz0,bv0),(bz1,bv0),(bz0,bv1))]
            q,dq,_=recovery.depth_values(s[ii],f.depth,bool(getattr(f,'odd',False)))
            f0=bases[0]*q[:,None]
            cart=np.stack((bases[1]*q[:,None],bases[2]*q[:,None],bases[0]*dq[:,None]),axis=2)@axes
            df=np.einsum('ani,nki->ank',pre[1:3],cart)
            p=f0[:,:,None]*Bvec[:,None,:]
            dt=df[:,:,:,None]*Bvec[None,:,None,:]+f0[None,:,:,None]*C[:,:,None,:]
            yield ii,subset,p,dt


def area_control_rows(W,stages,outer,apply_height,coordinates,load):
    dim=sum(A.shape[1] for A in coordinates.values())
    derivative=np.zeros((len(load),dim))
    for ii,sl,p,dt in propagate_tangent_loads(W,stages,outer,apply_height,coordinates):
        derivative[:,sl]+=np.einsum('lni,nki->lk',load[:,0,ii],p)
        derivative[:,sl]+=np.einsum('lani,anki->lk',load[:,1:3,ii],dt)
    return derivative


def metric_control_rows(W,final,reference,stages,outer,apply_height,coordinates):
    dim=sum(A.shape[1] for A in coordinates.values())
    T=final[1:3].transpose(1,0,2)
    L=np.linalg.inv(np.linalg.cholesky(reference));P=L@T
    error=P@P.transpose(0,2,1)-np.eye(2)
    eig,V=np.linalg.eigh(error);dimensional=np.zeros((len(T),2,dim))
    for ii,sl,p,dt in propagate_tangent_loads(W,stages,outer,apply_height,coordinates):
        dP=np.einsum('nai,inkb->nakb',L[ii],dt)
        ray_P=np.einsum('nia,nib->nab',V[ii],P[ii])
        ray_dP=np.einsum('nia,nikb->nakb',V[ii],dP)
        dimensional[ii,:,sl]=2*np.einsum('nac,nakc->nak',ray_P,ray_dP)
    return eig,dimensional,V
