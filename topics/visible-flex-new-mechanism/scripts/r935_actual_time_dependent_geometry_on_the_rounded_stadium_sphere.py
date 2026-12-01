"""Evaluate the fixed first form, curvature, ordered normal balls, two-hand material data and hard-circle meridians."""
import numpy as np
from scipy.spatial import cKDTree
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest
from r935_material_stadium_between_two_displaced_parallel_planar_ports import MATERIAL,D_UPPER,MARKS,HEIGHT
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


class Mesh:
    def __init__(self,W,qzero,spec):
        ny,na,off=spec
        y=np.unique(np.r_[1.,2.,3.,4.,.004,.05,.94,1.06,1.94,2.004,2.016,2.047,2.10,2.19,
                          2.81,2.90,2.953,2.984,2.996,3.06,3.94,4.06,4.95,4.996,
                          5*(np.arange(ny)+off)/(ny+1)])
        p=2*np.pi*(np.arange(na)+off)/na
        U,P=np.meshgrid(y,p,indexing='ij')
        self.u=np.r_[U.ravel(),0.,5.];self.p=np.r_[P.ravel(),0.,0.]
        self.n=len(self.u);self.interior=np.arange(self.n-2);self.W=W
        self.X=W.six(self.u,self.p,0.,qzero);T=self.X[:-2,1:3]
        self.target=T@T.swapaxes(1,2);self.inv=np.linalg.inv(np.linalg.cholesky(self.target))
        self.d2,self.i,self.j=farthest(self.X[:,0]);self.D=np.sqrt(self.d2)
        self.tau=.1*D_UPPER

    def location(self,i):return [float(self.u[i]),float(self.p[i])]

    def measure(self,q,beta,need,limit):
        W=self.W;Y=W.six(self.u,self.p,beta,q)
        X=Y[:,0];A=Y[:-2,1:3];G=A@A.swapaxes(1,2)
        L=self.inv;V=L@A;values,vec=np.linalg.eigh(V@V.swapaxes(1,2))
        err=values-1;order=np.argsort(abs(err).ravel())[::-1];worst,j=np.unravel_index(order[0],err.shape)
        metric=[(i,k) for i,k in zip(*np.unravel_index(order[:limit],err.shape))]
        cr=np.cross(A[:,0],A[:,1]);vol=np.linalg.norm(cr,axis=1)
        if np.min(vol)<2e-10 or not np.isfinite(vol).all():raise ValueError('singular true material chart')
        n=cr/vol[:,None];normal=np.vstack((n,[0.,0.,1.],[0.,0.,-1.]))
        II=np.einsum('nd,nid->ni',n,Y[:-2,3:]);M=II[:,[0,1,1,2]].reshape(-1,2,2)
        C=np.linalg.inv(np.linalg.cholesky(G));kv,ev=np.linalg.eigh(C@M@C.swapaxes(1,2))
        ksort=np.argsort(abs(kv).ravel())[::-1]
        curv=[(i,j) for i,j in zip(*np.unravel_index(ksort[:limit],kv.shape))]
        ki,kj=curv[0];tau=self.tau
        tree=cKDTree(X);contacts=[];idx=np.arange(len(X))
        for sign in (-1.,1.):
            c=X+sign*tau*normal;dd,near=tree.query(c,k=2);other=np.where(near[:,0]==idx,near[:,1],near[:,0])
            delta=X[other]-X
            rem=(delta*delta).sum(axis=1)-2*sign*tau*(normal*delta).sum(axis=1)
            for i in np.argsort(rem)[:limit]:contacts.append((float(rem[i]),int(i),int(other[i]),sign))
        contacts.sort();contacts=contacts[:limit]
        dist,pair=tree.query(X,k=2);di=int(np.argmin(dist[:,1]))
        rows=[]
        if need:
            ids=np.unique([i for i,k in metric+curv]+[k for _,i,j,_ in contacts for k in (i,j)])
            _,d=W.six(self.u[ids],self.p[ids],beta,q,True);lookup={int(i):k for k,i in enumerate(ids)}
            for i,k in metric:
                t=vec[i,:,k]@L[i];v=t@A[i];J=d[lookup[i]]
                row=2*np.einsum('d,i,idk->k',v,t,J[1:3])
                rows.append(('metric',float(abs(err[i,k])),np.sign(err[i,k])*row))
            for i,k in curv:
                v=ev[i,:,k]@C[i];h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                J=d[lookup[i]];T=v@A[i];H=h@Y[i,3:]
                gamma=np.linalg.solve(G[i],A[i]@H)
                dh=np.einsum('d,dk->k',n[i],np.einsum('i,idk->dk',h,J[3:])-np.einsum('i,idk->dk',gamma,J[1:3]))
                dg=2*np.einsum('d,i,idk->k',T,v,J[1:3])
                rows.append(('curvature',float(tau*abs(kv[i,k])-1),tau*np.sign(kv[i,k])*(dh-kv[i,k]*dg)))
            for gap,i,j,sign in contacts:
                diff=X[j]-X[i];J=d[lookup[i]];diffJ=d[lookup[j],0]-J[0]
                if i>=self.n-2:ndiff=np.zeros(len(q))
                else:
                    coeff=np.linalg.solve(G[i],A[i]@diff)
                    ndiff=-np.einsum('a,d,adk->k',coeff,n[i],J[1:3])
                dgap=2*diff@diffJ-2*sign*tau*(normal[i]@diffJ+ndiff)
                rows.append(('ball',-gap/tau**2,-dgap/tau**2))
        a,i,j,sign=contacts[0]
        return dict(beta=float(beta),eta=float(np.max(abs(err[worst]))),
                    rms=float(np.sqrt(np.mean(err**2))),gram_point=self.location(worst),
                    gram_eigenvalues=values[worst].tolist(),actual_gram=G[worst].tolist(),target_gram=self.target[worst].tolist(),
                    k_tau=float(tau*abs(kv[ki,kj])),curvature_point=self.location(ki),minimum_signed_squared_ball=a,
                    ball=[self.location(i),self.location(j),sign],closest=[self.location(di),self.location(pair[di,1]),float(dist[di,1])]),rows

    def shared_chords(self,q,ph,need,limit):
        times=np.unique(np.r_[0.,ph]);tau=.1*self.D
        subset=np.unique(np.r_[np.linspace(0,self.n-1,min(self.n,480),dtype=int),self.n-2,self.n-1])
        X=np.array([self.W.six(self.u[subset],self.p[subset],b,q)[:,0] for b in times])
        pairs=np.unique(np.concatenate([cKDTree(v).query_pairs(2*tau,output_type='ndarray') for v in X]),axis=0)
        gamma=np.sqrt((1+1e-6)/(1-1e-6));rows=[];report=[]
        for chunk in np.array_split(pairs,max(1,len(pairs)//12000+1)):
            if not len(chunk):continue
            i,j=chunk.T;all_l=np.linalg.norm(X[:,i]-X[:,j],axis=2);short=np.argmin(all_l,axis=0);long=np.argmax(all_l,axis=0)
            ar=np.arange(len(i));ll=all_l[long,ar];ls=all_l[short,ar]
            alpha=np.minimum(ll/(2*tau*gamma),np.pi/2);gap=(2*tau*np.sin(alpha)-ls)/tau
            for k in np.argsort(gap)[-limit:]:
                report.append((float(gap[k]),int(i[k]),int(j[k]),int(short[k]),int(long[k]),float(ls[k]),float(ll[k]),float(alpha[k])))
        doc=[]
        for gap,i,j,short,long,ls,ll,a in sorted(report,reverse=True)[:limit]:
            ids=subset[[i,j]]
            doc.append(dict(normalized_debt=gap,labels=[self.location(k) for k in ids],short_time=float(times[short]),
                            long_time=float(times[long]),short_chord=ls,long_chord=ll))
            if need and ls>1e-13:
                ds=[]
                for tag,leng in [(short,ls),(long,ll)]:
                    Z,J=self.W.six(self.u[ids],self.p[ids],times[tag],q,True)
                    ds.append((Z[0,0]-Z[1,0])@(J[0,0]-J[1,0])/leng)
                rows.append(('chord',gap,((np.cos(a)/gamma)*ds[1]-ds[0])/tau))
        return doc,rows

    def residuals(self,q,ph,need,limit):
        read=[];rows=[]
        for beta in ph:
            r,g=self.measure(q,beta,need,limit);read.append(r);rows.extend(g)
        ch,cr=self.shared_chords(q,ph,need,limit);rows+=cr
        return dict(shared_chord=max((v['normalized_debt'] for v in ch),default=0.),short_long_partners=ch,phases=read,eta=max(a['eta'] for a in read),rms=float(np.mean([a['rms'] for a in read])),
                    k_tau=max(a['k_tau'] for a in read),ball=min(a['minimum_signed_squared_ball'] for a in read),
                    min_distinct_node_distance=min(a['closest'][-1] for a in read),sample_D=float(self.D),
                    actual_geometry_test_radius=self.tau,shared_chord_necessary_radius=.1*self.D,initial_D_upper=D_UPPER,material_lower_over_initial_upper_D=float(MATERIAL/D_UPPER)),rows

    def registered(self,q,ph):
        # Paid per-material observations on a subset in addition to the analytic two hard label bound.
        idx=np.unique(np.r_[np.linspace(0,self.n-1,min(510,self.n),dtype=int),self.n-2,self.n-1])
        return [dict(beta=float(t),two_handed=registration(self.X[idx,0],self.W.six(self.u[idx],self.p[idx],t,q)[:,0]))
                for t in ph]
