"""Joint Cartesian, upper rigid and radial-material directions on one physical shell and one initial metric."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r938_two_fixed_collar_radial_clocks_on_the_actual_scale_four_bending_sphere import co_state,gram_data
from r938_all_material_disk_contacts_for_the_earlier_hinge_and_transferred_mild_fold import measure,disk_jet,hard_disks
from r938_twelve_boundary_exits_with_the_two_actual_generating_speeds import read as exit_read
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import EXT,layout

def components(mesh,t,indices,vecs):
    # vecs[n,6,3] are physical covectors on one complete position six-jet.
    b=mesh.b[indices]
    xyz=np.einsum('njk,nja->nka',b,vecs,optimize=True).reshape(len(indices),-1);rr,tr=mesh.pose_columns[t]
    rot=np.einsum('njka,nja->nk',rr[indices],vecs,optimize=True)
    trans=np.einsum('nj,nja->na',tr[indices],vecs,optimize=True)
    return np.concatenate((xyz,rot,trans),axis=1)

def parts(mesh,q,t,c,tau,penalty):
    result,pack=co_state(mesh,q,t,c,tau);data,P,F,Fr,reg,lam,clockB=pack
    Y,n,G,_,_,eig,curv,balls,pos,normals=data
    move=mesh.moving;N=len(move);nshape=(mesh.nvar+2)*3;nclock=c.size
    proj=lambda a,v:np.einsum('nia,ni->na',a,v)
    raw=Y[:,1:3];g=Fr[:,1:3]@Fr[:,1:3].transpose(0,2,1);Wh=np.linalg.inv(np.linalg.cholesky(g))
    D=Wh@G@Wh.transpose(0,2,1);ev,U=np.linalg.eigh(D)
    # Extremal and distributed true physical labels, with the original crossed bend times in the caller.
    loss=np.max(abs(ev-1),axis=1)
    ii=np.unique(np.r_[move[::max(1,N//175)],move[np.argsort(loss[move])[-60:]],move[np.argsort(ev[move,0])[:60]]])
    matrices=[];right=[]
    def add(x,h,y,weight):
        w=np.asarray(weight)
        if w.ndim==0:w=np.full(len(y),float(w))
        matrices.append(sparse.csr_matrix(np.column_stack((x,h))*w[:,None]));right.append(np.asarray(y)*w)
    axes=np.eye(2)[[0,1]]
    for dir0 in (axes[0],axes[1],(axes[0]+axes[1])/np.sqrt(2),(axes[0]-axes[1])/np.sqrt(2),'small'):
        small=isinstance(dir0,str)
        v=np.einsum('nia,ni->na',Wh[ii],U[ii,:,0]) if small else np.einsum('a,nai->ni',dir0,Wh[ii])
        w=proj(raw[ii],v);w0=proj(Fr[ii,1:3],v)
        dP=v[:,0]*P[ii,1]+v[:,1]*P[ii,2]
        Fc=F[ii,3]*dP[:,None]+F[ii,4]*v[:,1,None]
        Gc=2*(np.sum(w0*Fc,axis=1)[:,None]*clockB[ii,0]+
              np.sum(w0*F[ii,1],axis=1)[:,None]*(v[:,0,None]*clockB[ii,1]+v[:,1,None]*clockB[ii,2]))
        fac=np.zeros((len(ii),6,3));fac[:,1]=2*v[:,0,None]*w;fac[:,2]=2*v[:,1,None]*w
        xyz=components(mesh,t,ii,fac)
        norm2=np.sum(w*w,axis=1)
        if small:
            sigma=np.sqrt(np.maximum(norm2,1.e-14))
            active=(sigma<.82);xyz=xyz/(2*sigma[:,None]);gc=-.5*sigma[:,None]*Gc
            goal=.82-sigma;weight=2*active/np.sqrt(len(ii))
        else:
            gc=-Gc;goal=1-norm2;weight=(1+.5*np.minimum(loss[ii],4))/np.sqrt(len(ii))
        add(xyz,gc,goal,weight)
    # Registered endpoint length is independent of this material clock. Its rows act on the shape.
    ss=mesh.s;mask=(ss>=EXT)&(ss<=layout()[3]);nodes=np.flatnonzero(mask);ds=np.diff(ss[nodes]);weights=np.r_[ds[0]/2,(ds[:-1]+ds[1:])/2,ds[-1]/2]
    rows=[];deb=[]
    for j in range(0,mesh.na,max(1,mesh.na//18)):
        ids=nodes*mesh.na+j;T=Y[ids,1];speed=np.linalg.norm(T,axis=1)
        fac=np.zeros((len(ids),6,3));fac[:,1]=weights[:,None]*T/speed[:,None]
        rows.append(components(mesh,t,ids,fac).sum(axis=0))
        deb.append(float(weights@(np.linalg.norm(mesh.fixed[ids,1],axis=1)-speed)))
    add(np.array(rows),np.zeros((len(rows),nclock)),deb,1.8/np.sqrt(len(rows)))
    # Variation of normal curvature uses the two physical principal directions of the attained raw surface.
    kk=np.max(abs(curv),axis=1);ids=move[np.argsort(kk[move])[-45:]];Ginv=np.linalg.inv(G[ids]);dual=Ginv@Y[ids,1:3]
    for k in (0,1):
        v=eig[ids,:,k];kr=curv[ids,k];a=v[:,0];b=v[:,1];op=np.stack((a*a,2*a*b,b*b),axis=1)
        H=proj(Y[ids,3:],op);u=proj(Y[ids,1:3],v);coef=dual@H[:,:,None]
        f=np.zeros((len(ids),6,3));f[:,3:]=op[:,:,None]*n[ids,None,:]
        f[:,1:3]=-coef*n[ids,None,:]-2*kr[:,None,None]*v[:,:,None]*u[:,None,:]
        add(components(mesh,t,ids,f)*tau,np.zeros((len(ids),nclock)),
            np.clip(kr*tau,-.88,.88)-kr*tau,(abs(kr)*tau>.88)*.7/np.sqrt(len(ids)))
    rr,contact,debt=measure(mesh,q,t,tau,rows=True,depth=1,count=16)
    caps=hard_disks(mesh,t,data,tau,1)
    for key,cap in caps.items():
        if cap['penetration']<-.02:continue
        lab=cap['upper_material'];index=len(Y) if lab[0]=='pole' else int(np.argmin(abs(ss-lab[0])))*mesh.na+int(np.argmin(abs(mesh.p-lab[1])))
        sg=-1 if key.endswith('-1') else 1
        source=0 if key.startswith('lower') else sg
        offset=sg*tau if key.startswith('lower') else (-sg*tau if key.startswith('opposed') else 0.)
        x0,n0=disk_jet(*cap['lower_material'],t);v=pos[index]+source*tau*normals[index]-x0-offset*n0
        v/=max(np.linalg.norm(v),1.e-14);row=mesh.covector(t,index,0,v)
        if source and index<len(Y):
            z=np.linalg.solve(G[index],Y[index,1:3])@v
            row-=source*tau*(mesh.covector(t,index,1,n[index])*z[0]+mesh.covector(t,index,2,n[index])*z[1])
        elif source:row[-2]+=source*tau*(mesh.pole_differentials[t]@v)
        contact.append(3.5*row);debt.append(3.5*cap['penetration'])
    for ratio,i,j,sg in balls[:16]:
        if ratio<.95:continue
        d=pos[j]-pos[i];v=d-sg*tau*normals[i];length=np.linalg.norm(v);v=v/max(length,1.e-14)
        row=mesh.covector(t,j,0,v)-mesh.covector(t,i,0,v)
        if i<len(Y):
            z=np.linalg.solve(G[i],Y[i,1:3])@v
            row+=sg*tau*(mesh.covector(t,i,1,n[i])*z[0]+mesh.covector(t,i,2,n[i])*z[1])
        elif i==len(Y):row[-2]-=sg*tau*(mesh.pole_differentials[t]@v)
        wt=min(18.,max(1.,.08/(d@d+1.e-16)));contact.append(wt*row);debt.append(wt*(tau-length))
    exits,ex,ey=exit_read(mesh,q,t,data,.1*mesh.initial_D,True)
    contact.extend(ex);debt.extend(ey)
    if contact:add(np.asarray(contact).reshape(len(contact),nshape),np.zeros((len(contact),nclock)),debt,2.2/np.sqrt(len(contact)))
    return sparse.vstack(matrices,format='csr'),np.concatenate(right),dict(metric_rows=len(ii),contact_rows=len(contact),
           exit_estimates=exits,hard_disks=caps,complete_read=result)

def solve(meshes,q,t,c,tau,trust):
    a=[];b=[];records=[]
    for mesh in meshes:
        A,r,meta=parts(mesh,q,t,c,tau,.035);a.append(A);b.append(r);records.append(meta)
    A=sparse.vstack(a,format='csr');r=np.concatenate(b);nshape=(meshes[0].nvar+2)*3
    # The new full-time upper pose remains fixed during this family of full-shoulder steps.
    active=np.r_[np.arange(nshape-6),np.arange(nshape,nshape+c.size)]
    A=A[:,active];reg=np.r_[np.full(nshape-6,.065),np.full(c.size,.10)]
    scale=1/np.maximum(.035,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg*reg))
    mat=sparse.vstack((A.multiply(scale),sparse.diags(reg*scale)),format='csr')
    sol=lsmr(mat,np.r_[r,np.zeros(len(scale))],atol=1.e-7,btol=1.e-7,maxiter=470)
    x=np.zeros(nshape+c.size);x[active]=scale*sol[0];dx=x[:nshape].reshape(-1,3);dc=x[nshape:].reshape(c.shape)
    L=min(1.,trust/max(1.e-14,np.linalg.norm(dx,axis=1).max()));dx*=L
    # Keep the registered-coordinate change modest in the same physical length units.
    dc*=min(L,.052/max(1.e-14,np.max(abs(dc))))
    return dx,dc,dict(rows=A.shape[0],columns=A.shape[1],iterations=int(sol[2]),mesh=records)
