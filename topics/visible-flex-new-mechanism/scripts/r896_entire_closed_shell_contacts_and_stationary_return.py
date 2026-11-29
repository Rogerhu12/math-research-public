"""All components of the real two-ended shoulder, the stationary return, both disks and their contacts."""
import numpy as np
from r885_whole_closed_shell_and_budget_rows import frames,extrema,dot,rot
from r885_registered_full_shell_mesh_and_fixed_hold import ply
from r896_complete_coaxial_world_and_two_ended_spatial_columns import stationary_return,HALF,WIDTH,OUTER,TOP,RIM,TAU,BUDGET

def return_samples(book,angles,n):
    from r885_complete_named_scientific_operands import aid
    key=[aid(angles),n]
    def build():
        # Material chart y increases toward the bridge. The sampled arrays
        # use v=1-y so the upper normals remain consistently oriented.
        v=.5*(1-np.cos(np.linspace(0,np.pi,n)))
        Y,A=np.meshgrid(1-v,angles,indexing='ij');r=stationary_return(Y,A)
        f=np.moveaxis(r['six'],-2,1).copy();f[:,1]*=-1;f[:,4]*=-1
        return dict(six=f,target_y=r['g'],coordinate=v,radius=r['canonical_radius'],
                    height=r['canonical_height'])
    return book.unit('complete_stationary_coaxial_return_and_its_exact_metric',[key],build)

def joined(rows,fixed):
    a,b=rows[-1],fixed['six'][0]
    def normalized(k):
        sp=np.linalg.norm(k[1],axis=-1)
        p=k[1]/sp[:,None]
        ss=(k[3]-p*np.sum(p*k[3],axis=-1)[:,None])/sp[:,None]**2
        st=(k[4]-p*np.sum(p*k[4],axis=-1)[:,None])/sp[:,None]
        return np.stack((k[0],p,k[2],ss,st,k[5]))
    d=normalized(a)-normalized(b)
    return np.concatenate((rows,fixed['six'][1:]),axis=0),d

def geometry_cloud(rows,fixed,cut,ids):
    ff,seams=joined(rows,fixed)
    f=np.concatenate(ff,axis=1)
    ends=cut['all_six'].reshape(-1,6,3)[ids]
    return ff,seams,np.concatenate((f,ends.transpose(1,0,2)),axis=1)

def full_geo(rows,p,f0,x,cut):
    # Preserve original field indices for signed variational rows. An
    # unresolved sub-1e-11 material separation is recorded as a near
    # pair of labels and receives no continuum certificate.
    X,A=np.meshgrid(x,p,indexing='ij')
    baseline=np.column_stack((X.ravel(),A.ravel()))
    raw=np.column_stack((cut['capacity_radius'].ravel(),cut['actual_material_phi'].ravel()))
    seen={};near=[]
    def slot(u,a):
        return int(np.rint(u*1.e11)),int(np.rint(np.cos(a)*1.e11)),int(np.rint(np.sin(a)*1.e11))
    for j,(u,a) in enumerate(baseline):seen[slot(u,a)]=('work',int(j))
    ids=[]
    for i,(u,a) in enumerate(raw):
        k=slot(u,a)
        if k in seen:near.append([i,*seen[k]])
        else:seen[k]=('true_cut',i);ids.append(i)
    ff,seams,f=geometry_cloud(rows,f0,cut,ids)
    P=f[0];N,area,k,vectors=frames(f)
    tests=extrema(P,N,TAU)
    tests={name:(v-1,tag) for name,(v,tag) in tests.items()}
    def add(name,val,tag):
        if name not in tests or val>tests[name][0]:tests[name]=(float(val),tag)
    refl=np.array([1.,1.,-1.]);lo=P*refl;m=len(p)
    for i,(pos,norm) in enumerate(zip(P,N,strict=True)):
        for sign in (-1,1):
            d=lo-pos;a2=dot(d,d)
            if np.min(a2)<1.e-22:raise ValueError('opposite material patches meet')
            mval=2*sign*TAU*(d@norm)/a2-1;j=int(np.argmax(mval))
            add('reflected_'+str(sign),mval[j],['mirror',i,j,sign])
            # Reflection interchanges the upper-to-lower and lower-to-upper
            # sets, with their individual normals and signed values.
            c=pos+sign*TAU*norm;z=np.clip(c[2],-HALF,HALF)
            d2=np.sum((P[:m,:2]-c[:2])**2,axis=1)+(z-c[2])**2;j=int(np.argmin(d2))
            add('to_cyl_'+str(sign),1-d2[j]/TAU**2,['cyl',i,j,float(z),sign])
            z=np.clip(pos[2],-HALF,HALF)
            d2=np.sum((pos[:2]-P[:m,:2]-sign*TAU*N[:m,:2])**2,axis=1)+(pos[2]-z)**2;j=int(np.argmin(d2))
            add('from_cyl_'+str(sign),1-d2[j]/TAU**2,['rev_cyl',i,j,float(z),sign])
            for orient in (1,-1):
                zz=orient*TOP
                p1=c[:2]*min(1.,RIM/max(1.e-300,np.linalg.norm(c[:2])))
                p2=pos[:2]*min(1.,RIM/max(1.e-300,np.linalg.norm(pos[:2])))
                d2=np.sum((p1-c[:2])**2)+(c[2]-zz)**2
                add('to_disk_'+str((sign,orient)),1-d2/TAU**2,['flat',i,*p1,zz,sign])
                d2=np.sum((p2-pos[:2])**2)+(pos[2]-zz-sign*orient*TAU)**2
                add('from_disk_'+str((sign,orient)),1-d2/TAU**2,['rev_flat',i,*p2,zz,sign])
    # Each relative angle of the marked patches is covered by their common
    # enclosing cylinder. Exact stationary disk pairs retain their graph bound.
    rad=np.linalg.norm(P[:,:2],axis=1)
    mark=np.hypot(np.maximum(0.,rad-.020),np.maximum(0.,np.abs(np.abs(P[:,2])-TOP)-.0001))
    i=int(np.argmin(mark));add('all_phase_marker',2*TAU-mark[i],['mark',i])
    j=np.unravel_index(np.argmax(abs(k)),k.shape);add('curvature',TAU*abs(k[j])-1,['curvature',*map(int,j),int(np.sign(k[j]))])
    w=np.linalg.norm(P,axis=1);i=int(np.argmax(w));add('diameter_envelope',w[i]/BUDGET-1,['radius',i])
    w=np.linalg.norm(P+np.array([.885,0.,0.]),axis=1);i=int(np.argmin(w));add('pi_witness',.84-w[i],['witness',i])
    return dict(tests=tests,n=N,curvature=k,vectors=vectors,six=ff,cut_debits=seams,
                max_violation=max(0.,*[v[0] for v in tests.values()]),area=area,
                finite_only=True,stationary_target=f0['target_y'],cut_indices=ids,near_material_duplicates=near)

def frozen_rows(rows,fixed,geo,cut):
    ff,seams,F=geometry_cloud(rows,fixed,cut,geo['cut_indices']);P=F[0]
    N=np.cross(F[2],F[1]);N/=np.linalg.norm(N,axis=1)[:,None];out=[]
    for name,(prior,tag) in geo['tests'].items():
        typ,i,*rest=tag
        if typ in ('cap','mirror'):
            j,e=rest;p=P[j] if typ=='cap' else P[j]*[1.,1.,-1.]
            d=p-P[i];v=2*e*TAU*np.dot(N[i],d)/np.dot(d,d)-1
        elif typ in ('cyl','rev_cyl'):
            j,z,e=rest;g=np.r_[P[j,:2],z]
            d=P[i]+e*TAU*N[i]-g if typ=='cyl' else P[i]-g-e*TAU*N[j]
            v=1-np.dot(d,d)/TAU**2
        elif typ in ('flat','rev_flat'):
            x,y,z,e=rest;g=np.array([x,y,z])
            d=P[i]+e*TAU*N[i]-g if typ=='flat' else P[i]-g-[0.,0.,np.sign(z)*e*TAU]
            v=1-np.dot(d,d)/TAU**2
        elif typ=='curvature':
            j,e=rest;x=geo['vectors'][i,:,j];T=x[0]*F[1,i]+x[1]*F[2,i]
            h=x[0]**2*F[3,i]+2*x[0]*x[1]*F[4,i]+x[1]**2*F[5,i]
            v=e*TAU*np.dot(N[i],h)/np.dot(T,T)-1
        elif typ=='radius':v=np.linalg.norm(P[i])/BUDGET-1
        elif typ=='mark':
            v=2*TAU-np.hypot(max(0.,np.linalg.norm(P[i,:2])-.020),max(0.,abs(abs(P[i,2])-TOP)-.0001))
        elif typ=='witness':v=.84-np.linalg.norm(P[i]+[.885,0.,0.])
        else:raise ValueError('unrecognized ordered contact')
        out.append(v if prior>0 else 0.)
    return np.asarray(out)

def mesh(rows,phi,phase):
    from r891_separator_mesh_and_stationary_disks import disk
    upper=[rot(z[0],phase) for z in rows];lower=[p*np.array([1.,1.,-1.]) for p in upper[::-1]]
    middle=upper[0].copy();middle[:,2]=0.
    rings=lower+[middle]+upper;n=len(phi)
    points=list(np.concatenate(rings));faces=[];held=[];height=[0.]*len(points)
    for r in range(len(rings)-1):
        for j in range(n):
            a=r*n+j;b=r*n+(j+1)%n
            faces.extend(((a,b,b+n),(a,b+n,a+n)))
    for sign,r in [(-1,0),(1,len(rings)-1)]:
        P,t,dh=disk(phi,sign)
        P=P.copy();P[:,2]=sign*TOP+dh
        if np.max(abs(rings[r]-P[:n]))>1.e-10:raise ValueError('stationary marked disk failed its material anchor')
        ids=np.r_[np.arange(r*n,(r+1)*n),np.arange(len(points),len(points)+len(P)-n)]
        points.extend(P[n:]);faces.extend(ids[t]);held.extend(ids);height.extend(dh[n:])
    P=np.asarray(points);F=np.asarray(faces,dtype=np.int32)
    ed=np.vstack((F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]))
    un,c=np.unique(np.sort(ed,axis=1),axis=0,return_counts=True)
    if np.any(c!=2) or len(P)-len(un)+len(F)!=2:raise ArithmeticError('closed topology failed')
    return dict(P=P,F=F,hold=np.asarray(held),marked_height_offset=np.asarray(height))
