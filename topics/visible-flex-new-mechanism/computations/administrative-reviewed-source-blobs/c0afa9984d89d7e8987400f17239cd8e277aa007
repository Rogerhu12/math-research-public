"""Finite common displacements on the two actual sphere sheets of two material coordinates."""
import numpy as np
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key,native_labels


def gram(t):
    return t@t.swapaxes(1,2)


def multiply(M,T):
    return np.einsum('nij,njk->nik',M,T,optimize=True)


def components(a,b):
    # Rows represent the three entries of dT T^T+T dT^T; columns are scalar field times XYZ.
    x0=a[:,0,:,None];x1=a[:,1,:,None]
    y0=b[:,0,None,:];y1=b[:,1,None,:]
    return np.stack((2*x0*y0,np.sqrt(2.)*(x0*y1+x1*y0),2*x1*y1),axis=1)


def voigt(G):
    return np.stack((G[:,0,0],np.sqrt(2.)*G[:,0,1],G[:,1,1]),axis=1)


class Sheets:
    def __init__(self,shell,fields,model,ids,count=37):
        self.model=model;self.D=model.D
        axes=model.poles.axes
        perpendicular=np.cross(axes[ids[0]],axes[ids[1]]);perpendicular/=np.linalg.norm(perpendicular)
        radial=axes[ids[0]];angular=np.cross(perpendicular,radial)
        i=np.arange(count);height=.2+.775*(i+.5)/count
        angle=i*np.pi*(3.-np.sqrt(5.))+.227
        xy=np.sqrt(1.-height**2)[:,None]*(np.cos(angle)[:,None]*radial+np.sin(angle)[:,None]*angular)
        pts=np.vstack((xy+height[:,None]*perpendicular,xy-height[:,None]*perpendicular))
        names,native=native_labels(pts)
        tags=[key((name,*uv)) for name,uv in zip(names,native,strict=True)]
        self.grid=Labels(shell,fields,(3,5,.309),list(dict.fromkeys(tags)),[],[],1)
        self.index=np.array([self.grid.index[t] for t in tags]);self.n=count
        self.fields=model.field(self.grid.sphere[self.index])
        rho=self.fields[1]
        ch=np.linalg.inv(rho[:,1:3][:,:,ids])
        G=multiply(ch,multiply(self.grid.h[self.index],ch.swapaxes(1,2)))
        self.whole=G;self.g=G[:count]+G[count:]
        self.L=np.linalg.inv(np.linalg.cholesky(self.g))
        self.pull=multiply(np.concatenate((self.L,self.L)),ch)
        self.target=multiply(np.concatenate((self.L,self.L)),multiply(G,np.concatenate((self.L,self.L)).swapaxes(1,2)))
        self.ownpull=multiply(np.linalg.inv(np.linalg.cholesky(G)),ch)
        k=2*(model.poles.degree+1)
        self.cols=np.concatenate([model.original.count+j*k+np.arange(k) for j in ids])
        self.axes=tuple(ids)
        self.error=float(np.max(abs(rho[:count,0][:,ids]-rho[count:,0][:,ids])))
        self.labels=tags

    def record(self,source,goal,t):
        # Registered labels use the fixed sphere coordinates even for a donor with a material map.
        g=self.grid;ii=self.index
        y,S=source.at(g,t,True);v,_=goal.at(g,t,True)
        mat=self.model.at_time(self.fields,t)
        return (t,y[ii],v[ii,0],mat)

    def system(self,frames,q,goals,linear):
        M=[];v=[];val=0.;N=self.n
        peak=0.;delta=0.
        for t,y,dest,full in frames:
            Y=y+full@q;T=multiply(self.pull,Y[:,1:3])
            Tself=multiply(self.ownpull,Y[:,1:3])
            A=full[:,:,self.cols]
            dT=multiply(self.pull,A[:,1:3]);avg=(dT[:N]+dT[N:])/2
            err=gram(T)-self.target
            diff=err[:N]-err[N:]
            peak=max(peak,float(np.max(abs(np.linalg.eigvalsh(diff)))))
            delta=max(delta,float(np.max(abs(dT[:N]-dT[N:]))))
            def add(x,B,weight):
                nonlocal val
                # All rows correspond to the same finite XYZ update in the two common layers.
                f=weight/(len(x)**.5);val+=float(np.sum((f*x)**2))
                if linear:M.append(f*B.reshape(x.size,-1));v.append((-f*x).ravel())
            B=components(avg,T[:N]-T[N:]) if linear else None
            add(voigt(diff),B,1.)
            own=gram(Tself)-np.eye(2)
            B=components(multiply(self.ownpull,A[:,1:3]),Tself) if linear else None
            add(voigt(own),B,.53)
            if t in goals:
                nrm=(Y[:,0]-dest)/self.D
                if linear:
                    B=A[:,0,None,:,None]*np.eye(3)[None,:,None,:]/self.D
                add(nrm,B,goals[t])
        if linear:return np.vstack(M),np.concatenate(v)
        return val,dict(difference_gram_norm=peak,shared_derivative_roundoff=delta)

    def updates(self,frames,q,goals):
        A,b=self.system(frames,q,goals,True)
        scale=np.maximum(np.linalg.norm(A,axis=0),.02)
        H=A.T@A;rhs=A.T@b
        dx=np.linalg.solve(H/scale[:,None]/scale[None,:]+.05**2*np.eye(len(rhs)),rhs/scale)/scale
        dx=dx.reshape(len(self.cols),3)
        baseline,details=self.system(frames,q,goals,False)
        best=(baseline,q);tries=[]
        for cap in (.14,.5,1.4):
            rate=min(1.,cap/max(1.e-14,float(np.max(abs(dx)))))
            z=q.copy();z[self.cols]+=rate*dx
            w,meta=self.system(frames,z,goals,False);tries.append(dict(rate=rate,loss=w,**meta))
            if w<best[0]:best=(w,z)
        mismatch=0.
        for t,y,dest,B in frames:
            T=multiply(self.pull,(y+B@q)[:,1:3]);Z=multiply(self.pull,(y+B@best[1])[:,1:3])
            S=Z-T
            common=(S[:self.n]+S[self.n:])/2
            cross=multiply(T[:self.n]-T[self.n:],common.swapaxes(1,2))
            change=gram(Z)-gram(T)
            mismatch=max(mismatch,float(np.max(abs(change[:self.n]-change[self.n:]-cross-cross.swapaxes(1,2)))))
        return best[1],dict(initial=baseline,initial_difference=details,sheet_axes=self.axes,
            checked_two_sheet_finite_gram_identity_roundoff=mismatch,
            shared_coordinate_roundoff=self.error,trials=tries)


def fit(packets,frames,q,targets):
    q=np.array(q,copy=True);history=[]
    for _ in range(2):
        for pair,records in zip(packets,frames,strict=True):
            q,d=pair.updates(records,q,targets);history.append(d)
    return q,history


def mixed_lower_bound(system,fields):
    """Evaluate the actual mixed residue divided by the explicit real-time interpolation constant at these labels."""
    n,m=system.u.shape;rate=system.shared.poles.rate
    count=4*m-1
    nodes=rate*(1.+np.cos(np.pi*(np.arange(count)+.5)/count))/2
    result=[]
    for j in range(m):
        u=system.u[:,j];d=system.dr[:,:,j];length=np.linalg.norm(d,axis=1)
        tangent=np.divide(np.column_stack((-d[:,1],d[:,0])),length[:,None],
            out=np.zeros_like(d),where=length[:,None]>0.)
        C=system.T+system.regular(fields[:,:,:,None],j)[:,:,:,0]
        mix=np.einsum('ni,nic,nc->n',tangent,C,fields[:,j])*length
        other=system.u[:,np.arange(m)!=j]
        terms=[]
        for i,s in enumerate(nodes):
            dif=nodes[np.arange(count)!=i]
            log_card=np.log(abs(1j*u[:,None]-dif)).sum(axis=1)-np.log(abs(s-dif)).sum()
            log_q=np.log(s*s+u*u)+2*np.log(s*s+other*other).sum(axis=1)
            terms.append(log_card+log_q)
        top=np.logaddexp.reduce(np.stack(terms),axis=0)
        log_h=top-np.log(2*u)-2*np.log(abs(other*other-u[:,None]**2)).sum(axis=1)
        score=abs(mix)*np.exp(-log_h);where=int(np.argmax(score))
        result.append(dict(layer=j,local_label_index=where,mixed_residue_modulus=float(abs(mix[where])),
            log_interpolation_factor=float(log_h[where]),floating_relative_error_lower=float(score[where])))
    return dict(real_parameter_interval=[0.,float(rate)],real_nodes=nodes,
                source='static physical X plus the four integrated position profiles',finite_material=True,
                floating_arithmetic=True,layers=result)
