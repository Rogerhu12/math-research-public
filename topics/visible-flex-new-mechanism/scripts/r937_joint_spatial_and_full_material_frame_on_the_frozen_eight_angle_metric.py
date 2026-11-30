"""Joint finite Cartesian and full material moves on the frozen eight-angle target."""
import numpy as np
from scipy.optimize import linprog
from r937_full_registered_two_component_material_inverse import FullInverse

def coframe(G,dG):
    D=np.sqrt(G[:,1,1]);c=G[:,0,1]/D**2;m=np.sqrt(np.linalg.det(G))/D;h=c*D
    W=np.zeros_like(G);W[:,0,0]=m;W[:,1,0]=h;W[:,1,1]=D
    dw=np.zeros_like(G);dd=dG[:,1,1]/(2*D);dh=(dG[:,0,1]-h*dd)/D
    dw[:,0,0]=(dG[:,0,0]-2*h*dh)/(2*m);dw[:,1,0]=dh;dw[:,1,1]=dd
    return W,dw

def spectrum(A):return np.linalg.eigvalsh(A.swapaxes(1,2)@A)

class Mesh:
    def __init__(self,record,frozen,basis,team=145):
        h=record.T@record.T.swapaxes(1,2);L=record.sites.L
        ev=np.linalg.eigvalsh(L@h@L.swapaxes(1,2));err=np.max(abs(ev-1),axis=1)
        coords=record.sites.x;t,p=coords.T
        bins=8*np.searchsorted(np.quantile(t,np.linspace(0,1,13)[1:-1]),t)+(p%(2*np.pi)*8/(2*np.pi)).astype(int)
        ids=np.unique(np.r_[np.argsort(err)[-team:], [r[np.argmax(err[r])] for b in np.unique(bins) if len(r:=np.flatnonzero(bins==b))]])
        self.x=coords[ids];self.eta=float(np.max(err));self.M=frozen;t,p=self.x.T
        G,dG=frozen.matrix(t,True,True);W,dW=coframe(G,dG);P=np.linalg.inv(W);self.P=P;self.Z=dW@P
        self.A0=record.T[ids].swapaxes(1,2)@P
        self.X=np.einsum('nib,nij->nbj',record.d[ids],P,optimize=True)
        b,bx,bp=basis.matrices(t,p);self.height=b*basis.span;self.pos=record.T[ids].copy()
        count=basis.size;n=len(t);self.steps=np.zeros((n,2,2,count,2))
        for k,f in enumerate((basis.span,1.)):
            row=np.stack((bx*f/basis.span,bp*f),axis=2)@P
            self.steps[:,:,:,:,k]=np.einsum('ni,nkj->nijk',W[:,:,k],row)
        self.steps=self.steps.reshape(n,2,2,2*count);self.tangent=self.steps.copy()
        self.tangent[:,:,:,::2]+=self.Z[:,:,:,None]*self.height[:,None,None,:]
        self.I=np.broadcast_to(np.eye(2),(n,2,2))
        self.space_shape=(self.X.shape[1],3);self.nspace=np.prod(self.space_shape);self.nall=self.nspace+2*count
        # Approximate trust envelopes guide the LP. The measured freeze at moved
        # labels is replayed exactly through Frozen.matrix(..., actual=True).
        slope=np.linalg.norm(self.Z,axis=(1,2));dist=np.minimum(t-basis.left,basis.right-t)
        self.radial_limit=np.maximum(0.,np.minimum.reduce((np.full(n,.003*basis.span),.025/(1+slope),np.maximum(0.,dist))))
        self.jet_limit=.24;variation=np.zeros(n);modulus=np.zeros(n)
        for s in (-1.,-.4,.4,1.):
            GG,gg=frozen.matrix(np.clip(t+s*self.radial_limit,basis.left,basis.right),True,True)
            V,dV=coframe(GG,gg);variation=np.maximum(variation,np.linalg.norm((V-W)@P,axis=(1,2)))
            modulus=np.maximum(modulus,np.linalg.norm((dV-dW)@P,axis=(1,2)))
        e=self.radial_limit*modulus+variation*self.jet_limit
        self.debt=2*(1+self.jet_limit+self.radial_limit*slope)*e+e*e

    def fields(self,x):
        q=x[:self.nspace].reshape(self.space_shape);v=x[self.nspace:]
        A=self.A0+np.einsum('nbj,bc->ncj',self.X,q,optimize=True)
        T=self.I+np.einsum('nijk,k->nij',self.tangent,v,optimize=True)
        J=np.einsum('nijk,k->nij',self.steps,v,optimize=True)
        return A,T,J,self.height@v[::2]

    def cuts(self,x,eta,count=14):
        A,T,J,dt=self.fields(x);a=1-eta;d=1+eta;E=self.debt[:,None,None]*self.I
        Tt=T.swapaxes(1,2);At=A.swapaxes(1,2);base=self.A0.swapaxes(1,2)@A
        low=a*(Tt@T+E)-base-base.swapaxes(1,2)+self.A0.swapaxes(1,2)@self.A0
        high=At@A-d*(Tt+T-self.I-E)
        mats=[];rhs=[];peak=0.;diagnostics={}
        for name,R,old,tar,sa,st in (('lower',low,self.A0,T,-2.,2*a),('upper',high,A,self.I,2.,-2*d)):
            val,V=np.linalg.eigh(R);v=V[:,:,-1];f=val[:,-1];ids=np.argsort(f)[-count:]
            vv=v[ids];ax=np.einsum('nij,nj->ni',old[ids],vv);wx=np.einsum('nbj,nj->nb',self.X[ids],vv)
            spatial=(sa*wx[:,:,None]*ax[:,None,:]).reshape(len(ids),-1)
            z=np.einsum('nij,nj->ni',tar[ids],vv)
            material=st*np.einsum('ni,nijk,nj->nk',z,self.tangent[ids],vv,optimize=True)
            rows=np.column_stack((spatial,material));mats.append(np.column_stack((rows,-np.ones(len(rows)))))
            rhs.append(rows@x-f[ids]);peak=max(peak,float(f.max()));diagnostics[name]=float(f.max())
        # These are trust limits, without the Gram slack.
        budget=np.zeros((len(dt),self.nall))
        budget[:,self.nspace::2]=self.height
        mats.extend([np.column_stack((sign*budget,np.zeros(len(dt)))) for sign in (-1.,1.)])
        rhs.extend((self.radial_limit,self.radial_limit))
        u,s,vt=np.linalg.svd(J,full_matrices=False)
        top=np.argsort(s[:,0])[-count:];rj=np.einsum('ni,nijk,nj->nk',u[top,:,0],self.steps[top],vt[top,0],optimize=True)
        mats.append(np.column_stack((np.zeros((len(top),self.nspace)),rj,np.zeros(len(top)))))
        rhs.append(np.full(len(top),self.jet_limit));diagnostics['target_frame_jet']=float(s[:,0].max())
        return mats,rhs,peak,diagnostics

    def actual(self,x,reg):
        A,_,_,_=self.fields(x);raw,J=reg.forward(*self.x.T,3)
        G=self.M.matrix(raw[:,0],True)[0];V=J@self.P;h=V.swapaxes(1,2)@G@V
        L=np.linalg.inv(np.linalg.cholesky(h));g=L@(A.swapaxes(1,2)@A)@L.swapaxes(1,2)
        e=np.linalg.eigvalsh(g);i,j=np.unravel_index(np.argmax(abs(e-1)),e.shape)
        return dict(eta=float(abs(e[i,j]-1)),raw=self.x[i],moved=raw[i],target_replayed=True)

def solve(jets,basis,physical,corners,trust,angular,ratio,iterations=12):
    n=jets[0].nall;ns=jets[0].nspace;step=np.zeros(n);rows=[];rhs=[]
    for record in physical:
        if record.name=='fixed_metric':continue
        D=np.column_stack((record.jac,np.zeros((len(record.value),n-ns+1))))
        rows.append(D);rhs.append(record.bound+2.e-6-record.value)
    bounds=[(-trust,trust)]*ns
    # Height and angle are separate physical units; a C2 cubic bump supplies both.
    for (a,b) in basis.bands:
        for k in basis.k:
            bounds.extend([(-angular*float(b-a)/(4+int(k)),angular*float(b-a)/(4+int(k))),(-angular/(1+int(k)),angular/(1+int(k)))])
    bounds.append((0.,None));history=[];best=None
    for it in range(iterations+1):
        diagnostic=[];worst=0.;add=[];rr=[]
        for j in jets:
            m,r,peak,d=j.cuts(step,min(.999,max(1.e-6,ratio*j.eta)))
            diagnostic.append(d);worst=max(peak,worst)
            if it:
                # The radial trust rows do not change with the center of this cut.
                m=m[:2]+m[-1:];r=r[:2]+r[-1:]
            add.extend(m);rr.extend(r)
        corner_rows,corner_rhs,cinfo=corners.cuts(step)
        add.extend(corner_rows);rr.extend(corner_rhs)
        history.append(dict(objective=worst,meshes=diagnostic,physical_corners=cinfo))
        if it and np.isfinite(step).all() and max(cinfo['max_frame_deficit'],cinfo['max_corner_deficit'])<.012 and (best is None or worst<best[0]):best=(worst,step.copy())
        if it==iterations or (it and worst<1.e-7 and max(cinfo['max_frame_deficit'],cinfo['max_corner_deficit'])<1.e-7):break
        rows.extend(add);rhs.extend(rr)
        fit=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
        if not fit.success:history[-1]['lp_status']=fit.message;break
        step=fit.x[:-1]
    if best is None:return [],history
    step=best[1];trials=[]
    for scale in (1.,.55,.28,.13,.06,.028):
        v=step*scale
        try:reg=FullInverse(basis,v[ns:].reshape(basis.size,2))
        except ValueError:continue
        trials.append((v[:ns].reshape(jets[0].space_shape),reg,
                       dict(line=scale,control_contraction=str(reg.lip),actual_selected=[j.actual(v,reg) for j in jets])))
    return trials,history
