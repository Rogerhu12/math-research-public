"""Build nonrigid global spatial control fields from the prescribed radial velocities of true fifth-sphere latitudes."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix,diags,kron,hstack,vstack,block_diag
from scipy.sparse.linalg import lsmr

class DiskFields:
    """Clamped physical displacements at the waist, constant on an open polar disk."""
    def __init__(self):
        self.knots=np.r_[np.zeros(6),.008,.016,.028,.043,.064,.084,np.arange(.11,.98,.032),np.ones(6)]
        self.basis=BSpline(self.knots,np.eye(len(self.knots)-6),5,extrapolate=False)
        self.k=8;self.na=1+2*self.k;self.nrad=len(self.knots)-6-9+1
        self.keep=np.r_[np.arange((self.nrad-1)*self.na),(self.nrad-1)*self.na]
    def radial(self,y,d):
        b=self.basis(y,nu=d)
        q=np.c_[b[:,3:-6],b[:,-6:].sum(1)]
        if d:q[y>=self.knots[-7]]=0.
        return q
    def angular(self,u,d):
        arr=[np.full(len(u),float(d==0))]
        for k in range(1,self.k+1):
            a=2*np.pi*k
            arr.extend([a**d*np.cos(a*u+d*np.pi/2),a**d*np.sin(a*u+d*np.pi/2)])
        return np.stack(arr,axis=1)
    def product(self,y,u,d,e):
        return kron(csr_matrix(self.radial(y,d)),csr_matrix(self.angular(u,e)),format='csr')[:,self.keep]
    def matrix(self,q):
        y,u=q.T;b=[self.radial(y,d) for d in range(3)];v=[self.angular(u,e) for e in range(3)]
        return [csr_matrix(np.einsum('ni,nj->nij',b[d],v[e]).reshape(len(q),-1)[:,self.keep])
                for d,e in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

def prescribed_velocity(z,z0):
    U=z[:,2];S=z[:,5];A=z[:,1];A0=z0[:,1];U0=z0[:,2];S0=z0[:,5]
    speed=np.linalg.norm(U,axis=1);radius=np.linalg.norm(A0,axis=1)
    e1=U/speed[:,None];along=(S*e1).sum(1);curv=S-along[:,None]*e1
    second=np.linalg.norm(curv,axis=1);regular=second>1e-8*(1+np.linalg.norm(S,axis=1))
    e2=curv/np.maximum(second,1e-14)[:,None]
    for i in np.flatnonzero(~regular):
        candidate=A[i]-e1[i]*(A[i]@e1[i])
        if np.linalg.norm(candidate)<1e-9:candidate=np.cross(e1[i],np.eye(3)[np.argmin(abs(e1[i]))])
        e2[i]=candidate/np.linalg.norm(candidate)
    e3=np.cross(e1,e2);a0=(A0*U0).sum(1)/speed
    b0=((A0*S0).sum(1)-a0*along)/np.maximum(second,1e-14)
    b0[~regular]=(A*e2).sum(1)[~regular]
    a=np.clip(a0,-radius,radius);room=np.sqrt(np.maximum(0.,radius*radius-a*a));b=np.clip(b0,-room,room)
    sign=np.where((A*e3).sum(1)>=0,1.,-1.)
    v=a[:,None]*e1+b[:,None]*e2+(sign*np.sqrt(np.maximum(0.,room*room-b*b)))[:,None]*e3
    infeasible=np.maximum(0.,(a0*a0+b0*b0)/np.maximum(radius**2,1e-20)-1.)
    return v,infeasible,regular

def physical_rows(z,q,B,r,t,cylinder,contact):
    """Signed first variations at actual focal and material-pair contacts; all accepted worlds are repriced."""
    m,info=contact(z,z,r,cylinder(float(t),q));N=info['N']
    pos,dy,du,dyy,dyu,duu=B
    matrices=[];target=[]
    def add(cols,goal,weight):
        matrices.append(weight*hstack(cols,format='csr'));target.append(weight*goal)
    for i in np.argsort(-info['focal'])[:12]:
        if info['focal'][i]<.94:continue
        A=z[i,1:3];G=A@A.T;H=np.linalg.inv(np.linalg.cholesky(G));h=(z[i,3:]@N[i])[[0,1,1,2]].reshape(2,2)
        k,V=np.linalg.eigh(H@h@H.T);j=int(np.argmax(abs(k)));v=H.T@V[:,j];cur=k[j]
        v0,v1=v;d2=np.array([v0*v0,2*v0*v1,v1*v1]);w=z[i,3:].T@d2;aa=np.linalg.solve(G,A@w)
        tr=v0*dy[i]+v1*du[i]
        cov=d2[0]*dyy[i]+d2[1]*dyu[i]+d2[2]*duu[i]-aa[0]*dy[i]-aa[1]*du[i]
        sgn=np.sign(cur);tang=v@A
        add([r*sgn*(N[i,k]*cov-2*cur*tang[k]*tr) for k in range(3)],min(0.,.985-r*abs(cur)),6.)
    for i in np.argsort(-info['dscore'])[:14]:
        sc=info['dscore'][i]
        if sc<.94:continue
        j=int(info['endpoint'][i]);s=np.array([1.,1.,-1. if j>=len(z) else 1.]);j%=len(z)
        d=z[j,0]*s-z[i,0];sq=d@d
        if sq<1e-14:continue
        normal=N[i];sgn=np.sign(normal@d);T=z[i,1:3];aa=np.linalg.solve(T@T.T,T@d)
        tr=aa[0]*dy[i]+aa[1]*du[i]
        add([(2*r*sgn*normal[k]-2*sc*d[k])*(s[k]*pos[j]-pos[i])/sq-2*r*sgn*normal[k]*tr/sq for k in range(3)],
            min(0.,.985-sc),5.)
    if m[3]>-.004:
        loc=np.asarray(info['where']['material']);i=int(np.argmin(np.sum((q-loc)**2,axis=1)));one=z[i:i+1]
        cy=cylinder(float(t),q[i:i+1]);sg=np.array([1.,1.,-1.])
        def side(w):return cy(np.concatenate((w,w*sg)))[0]
        grad=np.zeros((3,3))
        for a in range(3):
            step=2e-6*(1+np.linalg.norm(one[0,a]))
            for k in range(3):
                p=one.copy();h=one.copy();p[0,a,k]+=step;h[0,a,k]-=step
                grad[a,k]=(side(p)-side(h))/(2*step)
        add([grad[0,k]*pos[i]+grad[1,k]*dy[i]+grad[2,k]*du[i] for k in range(3)],min(0.,-.001-m[3]),18.)
    if not matrices:return csr_matrix((0,3*B[0].shape[1])),np.zeros(0)
    return vstack(matrices,format='csr'),np.asarray(target)

def fit_fields(z,z0,B,mode,geometric):
    pos,dy,du,dyy,dyu,duu=B
    T=z[:,1];U=z[:,2];T0=z0[:,1];U0=z0[:,2]
    e=(T0*T0).sum(1);g=(U0*U0).sum(1);f=(T0*U0).sum(1)
    new,debt,rank=prescribed_velocity(z,z0)
    def project(t,m):return hstack([m.multiply(t[:,k:k+1]) for k in range(3)],format='csr')
    w=1/np.sqrt(e);s=1/np.sqrt(g);inv=diags(w);weights=(.24,.85) if mode==0 else (.85,.48)
    a=weights[0];g0=weights[1]
    M0=block_diag([a*(inv@dy)]*3,format='csr')
    M=vstack([M0,2*g0*project(U/g[:,None],du),
              .7*project(U*(w*s)[:,None],dy)+.7*project(T*(w*s)[:,None],du),
              1.15*project(T/e[:,None],dy)],format='csr')
    rhs=np.r_[a*((new-T)*w[:,None]).T.ravel(),g0*(g-(U*U).sum(1))/g,
              .7*(f-(T*U).sum(1))*w*s,.575*(e-(T*T).sum(1))/e]
    K,d=geometric;M=vstack((M,K),format='csr');rhs=np.r_[rhs,d]
    reg=vstack([.27*pos,.16*dy,.09*du,.0018*dyy,.0026*dyu,.0015*duu],format='csr')
    M=vstack((M,block_diag([reg]*3,format='csr')),format='csr');rhs=np.r_[rhs,np.zeros(3*reg.shape[0])]
    # Normalize the physical control columns before applying the Krylov method.
    diag=np.maximum(np.sqrt(np.asarray(M.power(2).sum(axis=0)).ravel()),.002);scaled=M@diags(1/diag)
    sol=lsmr(scaled,rhs,atol=2e-6,btol=2e-6,conlim=1e6,maxiter=180)
    c=(sol[0]/diag).reshape(3,-1).T
    record=[float(debt.max()),int((debt>1e-7).sum()),int(rank.sum()),int(sol[1]),int(sol[2]),float(np.linalg.norm(rhs)),float(sol[3])]
    return c,record

def radial_gram_class(z,z0):
    """Measure the radial Schur profiles supplied by spatial pose, scale, scale rate and arbitrary angular registrations."""
    n=len(z);U=z[:,2];T=U/np.linalg.norm(U,axis=1)[:,None];X=z[:,0]-z[:,0].mean(0)
    U0=z0[:,2];T0=U0/np.linalg.norm(U0,axis=1)[:,None]
    V0=z0[:,1]-np.sum(z0[:,1]*T0,axis=1)[:,None]*T0
    H=np.sum(V0*V0,axis=1)
    def fraction(u):
        v=np.linalg.norm(u,axis=1);k=np.r_[0.,np.cumsum((v+np.roll(v,-1))/(2*n))]
        return k/k[-1]
    st=fraction(U)[:-1];s0=fraction(U0);H0=np.r_[H,H[0]]
    col=[np.broadcast_to(e,(n,3)) for e in np.eye(3)]
    col.extend([np.cross(e,X) for e in np.eye(3)])
    col.extend((z[:,1],X));C=np.stack(col,axis=-1)
    B=C-T[:,:,None]*np.einsum('ni,nij->nj',T,C)[:,None,:]
    terms=np.array([(B[:,:,i]*B[:,:,j]).sum(1) for i in range(8) for j in range(i,8)]).T
    norm=np.maximum(np.linalg.norm(terms,axis=0),1e-20)
    Q,sig,V=np.linalg.svd(terms/norm,full_matrices=False)
    beta=np.arange(128)/128
    targets=np.stack([np.interp((st+shift)%1.,s0,H0) for shift in beta],axis=1)
    errs=[]
    for cut in (2e-14,2e-10):
        take=Q[:,sig>cut*sig[0]]
        residual=targets-take@(take.T@targets);per=np.sqrt(np.mean(residual*residual,axis=0))/np.mean(H)
        i=int(np.argmin(per));errs.append([int(take.shape[1]),float(beta[i]),float(per[i])])
    s8=np.linalg.svd(B.reshape(-1,8),compute_uv=False)
    return dict(angular_rows=n,phase_trials=len(beta),relative_least_squares=errs,smallest_velocity_singular_value=float(s8[-1]),
                radial_schur_minimum=float(H.min()),radial_schur_maximum=float(H.max()))

def run(actual,grid,cylinder,r,output,previous,parent,times,contact):
    import os
    root=Path(os.environ.get('GITHUB_WORKSPACE','.'))/'auxiliary'
    full_jets=list(root.rglob('two-global-bishop-covariant-latitude-fields.npz'))
    if full_jets:
        if len(full_jets)!=1:raise ValueError('ambiguous attained covariant cap fit')
        from r940_fit_the_fifth_sphere_from_a_joint_gram_matrix_of_true_cartesian_positions_normals_and_material_frames import run as recover_gram
        from r940_reconstruct_the_complete_covariant_two_jets_of_true_fifth_sphere_latitudes_from_their_bishop_frames import interpolate
        return recover_gram(actual,grid,cylinder,r,output,full_jets[0],times,contact,DiskFields(),interpolate)
    completed=list(root.rglob('five-band-physical-latitude-corrections-with-signed-foot-constraints.npz'))
    if completed:
        if len(completed)!=1:raise ValueError('ambiguous attained finite-cone latitude field')
        from r940_reconstruct_the_complete_covariant_two_jets_of_true_fifth_sphere_latitudes_from_their_bishop_frames import solve
        return solve(actual,grid,cylinder,r,output,completed[0],times,contact,DiskFields())
    archives=list(root.rglob('clamped-nonrigid-fifth-latitude-world-fields.npz'))
    if archives:
        if len(archives)!=1:raise ValueError('ambiguous recovered spatial velocity field')
        old=json.loads((archives[0].parent/'nonrigid-spatial-latitudes-from-the-common-initial-radial-metric-and-both-foot-types.json').read_text())
        return finite_contact_correction(actual,grid,cylinder,r,output,old,archives[0],times,contact)
    basis=DiskFields();ny=40;nu=66
    y=np.unique(np.r_[.0012,.0071,.0181,.024,.038,.054,.072,.13,.94,.958,.986,(np.arange(ny)+.384)/ny])
    u=(np.arange(nu)+.237)/nu
    Y,U=np.meshgrid(y,u,indexing='ij');qfit=np.c_[Y.ravel(),U.ravel()]
    work_basis=[basis.product(y,u,d,e) for d,e in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    z0=actual(0.,qfit);target,_,_=prescribed_velocity(z0,z0)
    baseline=np.max(np.linalg.norm(z0[:,1]-target,axis=1)/(1+np.linalg.norm(z0[:,1],axis=1)))
    if baseline>5e-5:raise ArithmeticError(('target radial velocity at its own initial surface',baseline))
    hot=[]
    for v0 in previous['fresh']:
        for rr in v0['contacts']:hot.extend(rr)
    geom_q=grid(11,23,.511,hot);geom_basis=basis.matrix(geom_q)
    controls=[[],[]];diagnostics=[[],[]];profile_gate=[]
    for t in times:
        z=actual(float(t),qfit) if t else z0
        geometric=physical_rows(actual(float(t),geom_q),geom_q,geom_basis,r,t,cylinder,contact) if t else None
        if t:
            rings=z.reshape(len(y),nu,6,3);rings0=z0.reshape(rings.shape)
            for j in np.unique(np.abs(y[:,None]-np.array([.11,.23,.38,.53,.66,.79,.89])).argmin(axis=0)):
                profile_gate.append([float(t),float(y[j]),radial_gram_class(rings[j],rings0[j])])
        for k in range(2):
            if t:row,test=fit_fields(z,z0,work_basis,k,geometric)
            else:row=np.zeros((len(basis.keep),3));test=[0.,0,0,0,0,0.,0.]
            controls[k].append(row);diagnostics[k].append(test)
    controls=np.asarray(controls)
    output=Path(output);np.savez_compressed(output/'clamped-nonrigid-fifth-latitude-world-fields.npz',times=times,controls=controls,knots=basis.knots)
    rec=dict(actual_parent=parent,self_velocity_relative_error=float(baseline),projection=diagnostics,finite_regression_of_the_rigid_radial_schur_profiles=profile_gate,work=[],fresh=[])
    dest=output/'nonrigid-spatial-latitudes-from-the-common-initial-radial-metric-and-both-foot-types.json'
    def save():
        f=dest.with_suffix('.partial');f.write_text(json.dumps(rec,separators=(',',':')));f.replace(dest)
    save()
    def loadjet(t,b,mode):
        k=int(np.clip(np.searchsorted(times,t,'right')-1,0,len(times)-2));u=(t-times[k])/(times[k+1]-times[k])
        c=(1-u)*controls[mode,k]+u*controls[mode,k+1]
        return np.stack([m@c for m in b],axis=1)
    qq=np.array([[.243,.316],[.5963,.2242],[.8612,.8288]]);v=np.array([.28,-.39]);eps=2e-5
    mid=loadjet(.727,basis.matrix(qq),1);zp=loadjet(.727,basis.matrix(qq+eps*v),1);zm=loadjet(.727,basis.matrix(qq-eps*v),1)
    fd=(zp[:,1:3]-zm[:,1:3])/(2*eps);ex=np.stack((v[0]*mid[:,3]+v[1]*mid[:,4],v[0]*mid[:,4]+v[1]*mid[:,5]),axis=1)
    dif=float(np.max(abs(fd-ex)/(1+abs(ex))))
    if dif>3e-5:raise ArithmeticError(('actual clamped material two-jet',dif))
    rec['world_second_jet_error']=dif
    hot=[]
    for v0 in previous['fresh']:
        for rr in v0['contacts']:hot.extend(rr)
    tw=np.unique(np.r_[times,.9253472222222222,.9930555555555556]);work=grid(19,37,.288,hot)
    def price(q,tt,models,name):
        b=basis.matrix(q);z0=actual(0.,q);out={p:dict(model=p,rows=[],contacts=[]) for p in models}
        for t in tt:
            z=actual(float(t),q);cyl=cylinder(float(t),q);ds=[loadjet(t,b,k) for k in range(2)]
            for k,gain in models:
                v=z+gain*ds[k];m,I=contact(v,z0,r,cyl)
                i=int(np.argmax(I['dscore']));j=int(I['endpoint'][i])
                out[k,gain]['rows'].append([float(t),*m.tolist()])
                out[k,gain]['contacts'].append([q[np.argmax(I['gram_error'])].tolist(),q[np.argmax(I['focal'])].tolist(),q[i].tolist(),q[j%len(q)].tolist()])
        for v in out.values():v['peak']=np.asarray(v['rows'])[:,1:].max(0).tolist()
        rec[name]=list(out.values());save();return out
    models=[(0,0.),*[(k,gain) for k in range(2) for gain in (.03125,.09375,.1875,.375,.625,1.)]]
    m=price(work,tw,models,'work')
    def merit(v):
        g,f,b,c=v['peak'];return g+1.5*max(f-1.,0.)+1.2*max(b-1.,0.)+2*max(c,0.)
    best=sorted(models[1:],key=lambda z:merit(m[z]))[:3]
    print('NONRIGID RADIAL VELOCITIES ON PHYSICAL FIFTH LATITUDES',baseline,dif,[(p,m[p]['peak']) for p in best],flush=True)
    for row in m.values():
        for rr in row['contacts']:hot.extend(rr)
    fq=grid(29,61,.673,hot);tt=np.unique(np.r_[tw,.131,.284,.598,.848,.976,(tw[:-1]+tw[1:])/2])
    f=price(fq,tt,[(0,0.),*best],'fresh');pick=min(best,key=lambda p:merit(f[p]));rec['selected']=pick;save()
    print('FRESH NONRIGID FIFTH LATITUDE BOUNDARY VALUE MOVIES',parent,pick,f[0,0.]['peak'],f[pick]['peak'],flush=True)

def finite_contact_correction(actual,grid,cylinder,r,output,old,archive,times,contact):
    """Solve finite Lorentz constraints on genuine nonrigid clamped physical fields, exchanging real newly exposed feet."""
    import clarabel
    from scipy.sparse import csc_matrix
    from scipy.linalg import eigh
    basis=DiskFields();archive=np.load(archive);saved=archive['controls']
    times=np.asarray(times,float);out=Path(output)
    if not np.array_equal(archive['times'],times) or not np.array_equal(archive['knots'],basis.knots):
        raise ValueError('the recovered fields use different material or time parameters')
    if np.any(saved[:,0]!=0):raise ValueError('moving initial material')
    rad=basis.keep//basis.na;ang=(basis.keep%basis.na+1)//2
    # The two attained velocity fields are decomposed into Cartesian, frequency and radial controls.
    centres=np.linspace(0,len(np.unique(rad))-1,5)
    hats=np.maximum(0.,1.-np.abs(rad[:,None]-centres[None,:])/(centres[1]-centres[0]))
    if not np.allclose(hats.sum(1),1.):raise ArithmeticError('radial decomposition')
    bands=np.stack((ang<=1,(ang>=2)&(ang<=4),ang>=5),axis=1)
    def dictionary(k):
        cols=[]
        for mode in range(2):
            for axis in range(3):
                for mask in bands.T:
                    for hat in hats.T:
                        col=np.zeros_like(saved[mode,k])
                        col[:,axis]=saved[mode,k,:,axis]*mask*hat;cols.append(col)
        return np.stack(cols,axis=-1)
    allhot=[]
    for candidate in old['fresh']:
        for row in candidate['contacts']:allhot.extend(row)
    # Protect both feet of every stored, independently observed peak.
    q=grid(22,43,.462,allhot);B=basis.matrix(q);z0=actual(0.,q)
    exposed=[]
    nco=len(basis.keep);nc=90;coef=np.zeros((len(times),nco,3));history=[];fresh=[]
    dest=out/'simultaneous-physical-lorentz-windows-on-the-recovered-nonrigid-latitudes.json'
    def save():
        tmp=dest.with_suffix('.partial')
        tmp.write_text(json.dumps(dict(times=times.tolist(),records=history,fresh=fresh),separators=(',',':')));tmp.replace(dest)
        np.savez_compressed(out/'five-band-physical-latitude-corrections-with-signed-foot-constraints.npz',
                            times=times,coefficients=coef,knots=basis.knots)
    def merit(m):
        return m[0]+1.6*max(0.,m[1]-1.)+1.4*max(0.,m[2]-1.)+3.*max(0.,m[3])
    def extreme(v,k):
        return np.argsort(-np.asarray(v))[:k]
    for k,t in enumerate(times):
        if not t:continue
        z=actual(float(t),q);cy=cylinder(float(t),q);C=dictionary(k)
        W=np.stack([(block@C.reshape(nco,-1)).reshape(len(q),3,nc) for block in B],axis=1)
        base,info=contact(z,z0,r,cy);m=base;trial=z;weights=np.zeros(nc);best=weights.copy();bestM=base.copy()
        # Four common nonnegative debts, for singular-value error, focal, chord and cylindrical support.
        nv=nc+4;blocks=[];rhs=[];cones=[]
        def linear(row,scal):
            blocks.append(-np.asarray(row,float).reshape(1,nv));rhs.append(float(scal));cones.append(clarabel.NonnegativeConeT(1))
        def cone(index,scalar,linear_part,xyz,derivative):
            h=np.zeros((4,nv));h[0,:nc]=linear_part;h[0,nc+index]=1.;h[1:,:nc]=derivative
            blocks.append(-h);rhs.extend([float(scalar),*map(float,xyz)]);cones.append(clarabel.SecondOrderConeT(4))
        lower=np.zeros(nv)
        for j in range(nv):
            ee=lower.copy();ee[j]=1
            linear(ee,.16 if j<nc else 0.)
            if j<nc:linear(-ee,.16)
        vis=set();trace=[]
        for it in range(5):
            for i in extreme(info['gram_error'],38):
                A=z[i,1:3];At=trial[i,1:3];T0=z0[i,1:3]
                _,dirs=eigh(At@At.T,T0@T0.T)
                for v in dirs.T:
                    u=v@A;du=np.einsum('i,ijk->jk',v,W[i,1:3])
                    cone(0,1.,np.zeros(nc),u,du)
                    # Polar support at the fixed base tangent is a globally valid lower singular window for this v.
                    b=u/np.linalg.norm(u);rr=lower.copy();rr[:nc]=b@du;rr[nc]=1.;linear(rr,b@u-1.)
            for i in extreme(info['focal'],35):
                A=z[i,1:3];At=trial[i,1:3]
                G=A@A.T;ht=trial[i,3:]@info['N'][i]
                _,dirs=eigh(ht[[0,1,1,2]].reshape(2,2),At@At.T)
                for v in dirs.T:
                    v=v/np.linalg.norm(v@A);s=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    d=s@z[i,3:];alpha=np.linalg.solve(G,A@d);u=v@A
                    du=np.einsum('i,ijk->jk',v,W[i,1:3])
                    dz=np.einsum('i,ijk->jk',s,W[i,3:])-np.einsum('i,ijk->jk',alpha,W[i,1:3])
                    cone(1,1.,2*u@du,r*(d-alpha@A),r*dz)
            for i in extreme(info['dscore'],42):
                jj=int(info['endpoint'][i]);key=(int(i),jj)
                if key in vis:continue
                vis.add(key);j=jj%len(z);sg=np.array([1.,1.,-1. if jj>=len(z) else 1.])
                d=sg*z[j,0]-z[i,0];dsq=d@d
                if dsq<1e-18:continue
                dd=sg[:,None]*W[j,0]-W[i,0];A=z[i,1:3]
                alpha=np.linalg.solve(A@A.T,A@d)
                dz=dd-np.einsum('i,ijk->jk',alpha,W[i,1:3])
                cone(2,1.,2*d@dd/dsq,2*r*(d-alpha@A)/dsq,2*r*dz/dsq)
            loc=np.asarray(info['where']['material'])
            i=int(np.argmin(np.sum((q-loc)**2,axis=1)));one=trial[i:i+1].copy()
            own=cylinder(float(t),q[i:i+1]);sg=np.array([1.,1.,-1.])
            def score(a):return float(own(np.concatenate((a,a*sg)))[0])
            grad=np.zeros((3,3))
            for j in range(3):
                for l in range(3):
                    step=1.5e-6*(1+np.linalg.norm(one[0,j]));dz=np.zeros_like(one);dz[0,j,l]=step
                    grad[j,l]=(score(one+dz)-score(one-dz))/(2*step)
            g=np.einsum('ij,ijk->k',grad,W[i,:3]);rr=lower.copy()
            rr[:nc]=-g;rr[nc+3]=1.;linear(rr,-score(one)+g@weights)
            settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=130
            cost=np.r_[np.zeros(nc),2.,1.6,1.4,3.]
            result=clarabel.DefaultSolver(diags(np.r_[np.full(nc,.015),np.zeros(4)],format='csc'),cost,
                       csc_matrix(np.vstack(blocks)),np.array(rhs),cones,settings).solve()
            if result.x is None or str(result.status) not in ('Solved','AlmostSolved'):
                trace.append(['solver',str(result.status)]);break
            proposal=np.array(result.x[:nc]);candidates=[]
            for gain in (1.,.5,.25):
                w=weights+gain*(proposal-weights)
                new=z+np.einsum('nijk,k->nij',W,w)
                mm,ii=contact(new,z0,r,cy);candidates.append((merit(mm),w,mm,ii,new))
            _,weights,m,info,trial=min(candidates,key=lambda row:row[0])
            if merit(m)<merit(bestM):best=weights.copy();bestM=m.copy()
            ai=int(np.argmax(info['dscore'])); aj=int(info['endpoint'][ai])%len(q)
            exposed.extend((q[np.argmax(info['gram_error'])],q[np.argmax(info['focal'])],q[ai],q[aj],np.asarray(info['where']['material'])))
            trace.append([it,m.tolist(),bestM.tolist(),str(result.status)])
        coef[k]=np.einsum('ijk,k->ij',C,best)
        history.append(dict(t=float(t),base=base.tolist(),accepted=bestM.tolist(),weights=best.tolist(),iterations=trace))
        save()
        print('FINITE PHYSICAL LATITUDE CONES AT TIME',t,base,bestM,flush=True)
    extras=grid(31,61,.733,[*allhot,*exposed]);freshbasis=basis.matrix(extras);fixed=actual(0.,extras)
    testtimes=np.unique(np.r_[times,(times[:-1]+times[1:])/2,.284,.598,.848,.92534722222,.976,.99305555556])
    for t in testtimes:
        j=min(len(times)-2,max(0,np.searchsorted(times,t,'right')-1));v=(t-times[j])/(times[j+1]-times[j])
        increment=np.stack([b@((1-v)*coef[j]+v*coef[j+1]) for b in freshbasis],axis=1)
        zz=actual(float(t),extras);cy=cylinder(float(t),extras);base,_=contact(zz,fixed,r,cy)
        mm,ii=contact(zz+increment,fixed,r,cy);i=int(np.argmax(ii['dscore']));jj=int(ii['endpoint'][i])%len(extras)
        fresh.append(dict(t=float(t),base=base.tolist(),candidate=mm.tolist(),material=[extras[np.argmax(ii['gram_error'])].tolist(),
                      extras[np.argmax(ii['focal'])].tolist(),extras[i].tolist(),extras[jj].tolist(),np.asarray(ii['where']['material']).tolist()]))
        save()
    print('INDEPENDENT WHOLE FIFTH SPHERE AFTER FINITE NONRIGID LORENTZ CORRECTIONS',
          np.max([d['base'] for d in fresh],axis=0),np.max([d['candidate'] for d in fresh],axis=0),flush=True)
