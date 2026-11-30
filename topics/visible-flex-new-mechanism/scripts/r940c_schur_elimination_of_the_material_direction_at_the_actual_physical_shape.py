"""Eliminate the full finite material tangent field at one fixed C surface and fit real spatial displacements."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940c_material_disk_maps_and_smooth_local_spatial_normal_shifts import disk_jet,MaterialWorld,NormalWorld
from r940c_real_spherical_Dirichlet_response_and_both_principal_curvature_spatial_controls import spectra,gradients
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def metric_matrix(T,g):
    return np.einsum('nai,nbi->nab',T,T)/np.sqrt(g[:,:,None]*g[:,None,:])


def pack(G):
    return np.stack((G[:,0,0],np.sqrt(2.)*G[:,0,1],G[:,1,1]),axis=1)


def metric_variation(T,T1,g):
    H=T@T1.swapaxes(1,2);return pack((H+H.swapaxes(1,2))/np.sqrt(g[:,:,None]*g[:,None,:]))


def geometry_sites(mer,rows,level):
    n=29+6*level;m=53+4*level;p0=2*np.pi*(np.arange(m)+.217)/m
    radii=np.unique(np.r_[np.linspace(.015,.987,n),mer.ends[:-1]])
    x=list(np.repeat(radii,m));p=list(np.tile(p0,len(radii)));seen=set()
    for row in rows:
        for field in ('eta_site','curvature_site'):
            k,t,ang=row[field];key=(k,t,ang)
            if key in seen:continue
            seen.add(key);y=mer.chart(k,np.array([t]))[0][0]
            for d in (-.013,-.004,0,.004,.013):
                xx=y+d
                if .0007<xx<.9997:
                    x.extend([xx]*5);p.extend(ang+np.array([-.075,-.025,0,.025,.075]))
    return np.asarray(x),np.asarray(p)


class Linearization:
    @measured('C_actual_relative_three_Gram_tensor_and_both_principal_curvatures_for_spatial_and_gauge_fields')
    def __init__(self,w,mer,atoms,rows,tau,level):
        x,p=geometry_sites(mer,rows,level);self.x=x;self.p=p;self.atoms=atoms
        self.Y,g=mer.read(w,x,p);Y=self.Y;self.metric=g;T=Y[:,1:3]
        G=metric_matrix(T,g);self.err=pack(G-np.eye(2))
        self.val,ref=spectra(Y,g,tau);self.tau=tau
        n=len(x);nb=atoms.n;nt=2*len(atoms.map_indices)
        self.normal=np.zeros((n,3,nb));self.curve=np.zeros((n,2,nb));self.chart=np.zeros((n,3,nt))
        self.normal_jets=np.zeros((n,6,nb));self.support=self.normal_jets[:,0];er=np.column_stack((np.cos(p),np.sin(p)));ep=np.column_stack((-er[:,1],er[:,0]))
        Z=disk_jet(x,p);map_index={j:i for i,j in enumerate(atoms.map_indices)}
        for j in range(nb):
            ids,b=atoms.one(Z,j)
            if not len(ids):continue
            N=atoms.normal[j];d=b[:,:,None]*N
            self.normal_jets[ids,:,j]=b;self.normal[ids,:,j]=metric_variation(T[ids],d[:,1:3],g[ids])
            self.curve[ids,:,j]=gradients(d,tuple(a[ids] for a in ref),tau)[:,:2]
            if j not in map_index:continue
            for a in range(2):
                # This coefficient shifts the material Cartesian chart by scale*b*e_a.
                e=er[ids,a];t=ep[ids,a];scale=atoms.scale[j];xx=x[ids]
                vx=e*b[:,0];vp=t*b[:,0]/xx
                ux=e*b[:,1];up=e*b[:,2]+t*b[:,0]
                px=t*(b[:,1]/xx-b[:,0]/xx**2);pp=(t*b[:,2]-e*b[:,0])/xx
                def c(f):return f[:,None]
                y=Y[ids]
                tx=c(vx)*y[:,3]+c(vp)*y[:,4]+c(ux)*y[:,1]+c(px)*y[:,2]
                tp=c(vx)*y[:,4]+c(vp)*y[:,5]+c(up)*y[:,1]+c(pp)*y[:,2]
                self.chart[ids,:,2*map_index[j]+a]=metric_variation(T[ids],scale*np.stack((tx,tp),axis=1),g[ids])
        self.finite_scales=np.linalg.eigvalsh(G)-1

    def signed(self,w,mer):
        a=self.atoms;idx=np.unique(np.r_[np.linspace(0,len(self.x)-1,51,dtype=int),np.argsort(np.max(self.val[:,:2],axis=1))[-12:]])
        n=a.n;m=len(a.map_indices);q=.013*np.sin(np.arange(n)*.73+.141)
        ct=.011*np.sin(np.arange(2*m)*.35+.38);C=ct.reshape(-1,2)*a.scale[a.map_indices,None]
        h=2.5e-5;forms=[];geo=[]
        for s in (-h,h):
            actual=NormalWorld(w,mer,a,s*q);full=MaterialWorld(actual,mer,a,s*C)
            Y,g=mer.read(full,self.x[idx],self.p[idx]);forms.append(pack(metric_matrix(Y[:,1:3],g)))
            source,g=mer.read(actual,self.x[idx],self.p[idx]);geo.append(spectra(source,g,self.tau)[0][:,:2])
        expected=self.normal[idx]@q+self.chart[idx]@ct;measured=(forms[1]-forms[0])/(2*h)
        ref=self.curve[idx]@q;delta=(geo[1]-geo[0])/(2*h)
        # At repeated curvature eigenvalues sorted directional derivatives need not exist.
        distinct=np.abs(np.diff(np.sort(np.column_stack((-self.val[idx,0],self.val[idx,1])),axis=1),axis=1)[:,0])>2e-5
        rel=lambda z,r:float(np.max(abs(z-r)/np.maximum(1.,abs(r)),initial=0.))
        return dict(three_metric_entries=rel(measured,expected),two_spatial_curvatures=rel(delta[distinct],ref[distinct]),
                    sites=len(idx),distinct_principal_sites=int(np.sum(distinct)))

    def direction(self,curvature,map_penalty,normal_penalty,priority,spatial_only=False):
        a=self.atoms;n=len(self.x);nq=a.n;nt=self.chart.shape[-1]
        # Penalize both signs of the true shape operator at active physical sites in their old physical labels.
        relative=np.max(abs(self.finite_scales),axis=1)
        peak=np.maximum(1e-8,relative.max())
        weight=np.sqrt((.12+(relative/peak)**priority)/n)
        N=(self.normal*weight[:,None,None]).reshape(-1,nq)
        U=(self.chart*weight[:,None,None]).reshape(-1,nt);r=(self.err*weight[:,None]).ravel()
        Nalign,Ualign,aim=self.material_alignment
        N=np.vstack((N,.9*Nalign));U=np.vstack((U,.9*Ualign));r=np.r_[r,.9*aim]
        ks=self.val[:,:2];limit=.975
        active=ks>.86
        wk=curvature*np.sqrt(np.maximum(.0,(ks-.86)/max(.04,float(ks.max()-.86))) / max(1,int(np.sum(active))))
        K=(self.curve*wk[:,:,None])[active];k=((ks-limit)*wk)[active]
        R=np.sum(N*N,axis=0)+np.sum(K*K,axis=0)
        shape_penalty=normal_penalty*(.008+R)
        NN=N.T@N+K.T@K+np.diag(shape_penalty)
        rhs=N.T@r+K.T@k
        if spatial_only:
            q=cho_solve(cho_factor(NN),-rhs);u=np.zeros(nt)
        else:
            UU=U.T@U
            material_penalty=map_penalty*(.005+np.diag(UU))
            factor=cho_factor(UU+np.diag(material_penalty))
            cross=U.T@N;b=U.T@r
            # Positive regularization prevents rigid gauge directions entering the Schur pivot.
            P=NN-cross.T@cho_solve(factor,cross)
            q=cho_solve(cho_factor((P+P.T)/2),-rhs+cross.T@cho_solve(factor,b))
            u=-cho_solve(factor,b+cross@q)
        after=r+N@q+U@u;curve=k+K@q;f0=float(r@r+k@k)
        F=q[:,None]*a.normal;sampled_displacement=np.linalg.norm(self.support@F,axis=1).max()
        j=a.map_indices;shift=u.reshape(-1,2)*a.scale[j,None]
        scale=min(1.,.24/max(1.e-12,float(sampled_displacement)),.35/max(1.e-12,float(np.linalg.norm(shift,axis=1).max())))
        return q*scale,shift*scale,dict(weighted_initial=f0,weighted_linear_after=float(after@after+curve@curve),
            max_sampled_spatial_displacement_at_unit_gain=float(sampled_displacement),coefficient_scale=float(scale),
            material_Lipschitz_bound=a.lip(shift*scale),chart_columns=nt,normal_columns=nq,site_count=n,
            curvature_weight=curvature,material_penalty=map_penalty,normal_penalty=normal_penalty,
            power=priority,spatial_only=spatial_only)

    def score(self,q,shift):
        # The physical Cartesian normal displacement is affine at fixed labels. The chart
        # part here is a first variation; every selected joint trial later composes both exact maps.
        a=self.atoms;d=np.einsum('nik,kd->nid',self.normal_jets,q[:,None]*a.normal,optimize=True)
        yy=self.Y+d;v,_=spectra(yy,self.metric,self.tau)
        norm=pack(metric_matrix(yy[:,1:3],self.metric)-np.eye(2))
        u=(shift/a.scale[a.map_indices,None]).ravel();norm+=self.chart@u
        val=np.linalg.eigvalsh(norm[:,[0,1,1,2]].reshape(-1,2,2)/np.array([[1.,np.sqrt(2.)],[np.sqrt(2.),1.]]))
        return dict(metric_with_first_material_variation=float(np.max(abs(val))),actual_at_original_labels=float(np.max(v[:,:2])),
                    maximum_spatial_displacement=float(np.linalg.norm(d[:,0],axis=1).max()),
                    mean_square=float(np.mean(norm**2)))
