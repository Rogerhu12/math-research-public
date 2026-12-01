"""Finite-width asymptotic normal requests fitted to one physical Cartesian field at several real times."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def norm(A):return np.sqrt(np.sum(A*A,axis=(-2,-1)))


class SpatialWave:
    def __init__(self,knots,coefficients):
        self.knots=np.array(knots);self.C=np.asarray(coefficients)
        if len(self.knots)!=len(self.C) or self.knots[0]!=0. or self.knots[-1]!=1. or np.any(np.diff(self.knots)<=0.) or np.any(self.C[0]):
            raise ValueError('the actual position correction must start from the fixed first body')

    def at(self,table,z):
        j=min(len(self.knots)-2,int(np.searchsorted(self.knots,z,side='right')-1))
        u=np.clip((z-self.knots[j])/(self.knots[j+1]-self.knots[j]),0.,1.)
        p=u**3*(10.+u*(-15.+6.*u))
        return (1.-p)*table[j]+p*table[j+1]

    def second_bounds(self,table,lo,hi,segments):
        ans=0.
        for k,(a,b) in enumerate(zip(self.knots[:-1],self.knots[1:],strict=True)):
            if lo<b and a<hi:
                ans=np.maximum(ans,6.*norm(table[k+1]-table[k])/(segments*(b-a))**2)
        return ans


def shape(y):
    T=y[:,1:3];I=T@T.swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(I));P=L@T
    normal=np.cross(P[:,0],P[:,1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    coeff=np.einsum('nhc,nc->nh',y[:,3:],normal)
    II=coeff[:,[0,1,1,2]].reshape(-1,2,2);S=L@II@L.swapaxes(1,2)
    k,V=np.linalg.eigh(S)
    return P,normal,S,k,V


def velocity(y,geo,centre,radius,amplitude,hand,frequency,which_patch):
    P,N,S,k,V=geo;i=centre
    if k[i,0]*k[i,1]<0:
        j=np.array([np.sqrt(k[i,1]),hand*np.sqrt(-k[i,0])])/np.sqrt(k[i,1]-k[i,0])
    else:j=np.eye(2)[int(np.argmin(np.abs(k[i])))]
    e=V[i]@np.array([-j[1],j[0]]);axis=e@P[i]
    X=y[:,0];diff=X-X[i];r=np.linalg.norm(diff,axis=1)/radius
    phase=diff@axis/radius;g=(P@axis)/radius;gg=np.sum(g*g,axis=1)
    # In the analytical local formula the cutoff is supported strictly away from dtheta=0.
    ang=np.clip((gg*radius**2-.2)/.6,0.,1.)
    ang=ang**3*(10.-15.*ang+6.*ang**2)
    cut=amplitude*np.maximum(1.-r*r,0.)**4*ang*which_patch
    h=.5*np.trace(S,axis1=1,axis2=2);shift=S-h[:,None,None]*np.eye(2)
    v=2*np.einsum('nij,nj->ni',shift,g)/np.maximum(gg,1.e-14)[:,None]
    tang=np.einsum('ni,nic->nc',v,P)
    W=cut[:,None]*(np.cos(frequency*phase)[:,None]*N+np.sin(frequency*phase)[:,None]*tang/frequency)
    transverse=V[i]@j;mask=cut!=0.
    transverse_curvature=np.trace(S,axis1=1,axis2=2)-np.einsum('ni,nij,nj->n',g,S,g)/np.maximum(gg,1.e-14)
    if not np.any(mask):raise ArithmeticError('the requested open hyperbolic band contains no samples')
    sampled_band=dict(minimum=float(np.min(transverse_curvature[mask])),maximum=float(np.max(transverse_curvature[mask])),
                      cut_weighted_mean_square=float(np.sum(cut**2*transverse_curvature**2)/max(1.e-24,np.sum(cut**2))))
    return W,dict(whole_width_sampled_transverse_curvature=sampled_band,principal=k[i],centre_transverse_normal_curvature=float(transverse@S[i]@transverse),
                  width=radius,amplitude=amplitude,hand=hand,frequency=frequency,nonzero_labels=int(np.count_nonzero(cut)))


def width_risk(y,geo,centre,D,contacts):
    P,N,S,k,V=geo
    ratios=[]
    for a,b,sign,orientation in contacts:
        v=y[b,0]-y[a,0];dd=v@v
        if dd<=1.e-20*D**2:continue
        if min(np.linalg.norm(y[a,0]-y[centre,0]),np.linalg.norm(y[b,0]-y[centre,0]))>.35*D:continue
        ratios.append(float(1.-.2*D*sign*orientation*(N[a]@v)/dd))
    curvature=float(.1*D*np.max(np.abs(k[centre])))
    nearest=min(ratios,default=1.)
    debt=float(np.clip(max((curvature-.75)/.30,1.-2.*nearest),0.,1.))
    return debt,dict(source_kappa_ratio=curvature,local_ordered_ball_relative_margin=nearest,number_of_local_pairs=len(ratios))

@measured('B11_finite_width_normal_velocities_on_true_asymptotic_directions_and_global_Cartesian_position_fits')
def wave_fields(m,rows,parent,D,anchors,times,contacts=()):
    a=rows.atlas;ids=a.ids;names=a.g.names[ids];lookup={int(k):j for j,k in enumerate(ids)}
    ys=[rows.read(parent,t) for t in times];gs=[shape(y) for y in ys];last=ys[-1];kappa=gs[-1][3]
    valid=(kappa[:,0]*kappa[:,1]<-1.e-5/D**2)&~np.char.endswith(np.asarray(names,dtype=str),'disk')
    if not np.any(valid):return [],[dict(reason='no resolved negative-curvature sample away from marked disks')]
    T=a.L@last[:,1:3];eta=np.max(abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1.),axis=1)
    weight=np.sqrt(1.+np.minimum(5.,eta/max(1.e-9,float(np.mean(eta)))))
    P=a.B[0].toarray() if hasattr(a.B[0],'toarray') else np.asarray(a.B[0]);W=weight[:,None]*P
    H=W.T@W;diag=np.sqrt(np.maximum(np.diag(H),1.e-8))
    A=H/diag[:,None]/diag[None,:]+.006*np.eye(len(H));sf=cho_factor(A)
    centres=[];spec=eta+.12*np.minimum(2.,.1*D*np.max(abs(kappa),axis=1))
    for i in np.argsort(-spec):
        if valid[i] and all(np.linalg.norm(last[i,0]-last[j,0])>.18*D for j in centres):centres.append(int(i))
        if len(centres)==2:break
    obs=[]
    for aid,w,_ in anchors:
        ix=[lookup[int(v)] for v in aid];obs.append((ix,np.asarray(w)/max(1.e-14,np.sum(abs(w)))))
    result=[];reports=[];knots=[0.,*[m.clock(t) for t in times]]
    for j,c in enumerate(centres):
        risks=[width_risk(y,g,c,D,contacts) for y,g in zip(ys,gs,strict=True)]
        stress=max(a for a,b in risks)
        for hand,frequency,rad in ((1.,1.5-.25*stress,.21+.09*stress),(-1.,2.5-.65*stress,.32+.05*stress)):
            C=[np.zeros((P.shape[1],3))];notes=[]
            for z,(y,geo) in enumerate(zip(ys,gs,strict=True)):
                amplitude=(.14-.04*stress)*D*knots[z+1]
                v,where=velocity(y,geo,c,rad*D,amplitude,hand,frequency,names==names[c])
                if len(centres)>1:
                    other=centres[1-j]
                    minus,where2=velocity(y,geo,other,rad*D,amplitude,-hand,frequency,names==names[other])
                    # Keep the same relative sign at every time; the second centre is an independent physical location.
                    v-=minus;where['other']=where2
                coef=cho_solve(sf,(W.T@(weight[:,None]*v))/diag[:,None])/diag[:,None]
                fit=P@coef;C.append(coef)
                where.update(fitted_position_norm=float(np.linalg.norm(fit)),target_position_norm=float(np.linalg.norm(v)),
                             relative_l2_fit=float(np.linalg.norm(fit-v)/max(1.e-14,np.linalg.norm(v))))
                notes.append(where)
            signs=[(1.,0.),(-1.,0.)]
            if obs:
                for l,(sg,_) in enumerate(signs):
                    value=max(abs(np.linalg.norm(w@(last[ii,0]+sg*(P[ii]@C[-1])))-np.linalg.norm(w@a.Y[ii,0])) for ii,w in obs)
                    signs[l]=(sg,float(value))
            preferred=max(signs,key=lambda s:s[1])[0]
            for sg in (preferred,-preferred):
                field=SpatialWave(knots,np.stack(C)*sg)
                rec=dict(kind='full original Cartesian basis on transverse asymptotic requests',material_labels=[(str(names[i]),a.g.material[ids[i]]) for i in centres],
                         sign=sg,returned_radius_and_local_pairs=[b for _,b in risks],time_jets=notes,requested_sampled_material_moments=signs,finite_support_request_only=True)
                result.append((field,rec));reports.append(rec)
    return result,reports


@measured('B11_multiple_physical_waves_under_simultaneous_local_metric_curvature_contact_and_label_constraints')
def coupled_wave(m,rows,parent,waves,D,contacts,anchors,times):
    """Use one set of signed coefficients for the complete finite-time, finite-width position fields."""
    from scipy.optimize import linprog
    from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
    # wave_fields stores both signs consecutively. One signed column therefore spans both of them.
    columns=[item[0] for item in waves[::2]]
    if not columns:return None,None
    k=len(columns);a=rows.atlas;lookup={int(v):j for j,v in enumerate(a.ids)}
    M=[];bounds=[];category=[];cones=[];ball_cones=[]
    def add(A,b,kind):
        A=np.atleast_2d(A);M.append(A);bounds.append(np.broadcast_to(b,(len(A),)))
        category.extend([kind]*len(A))
    for t in times:
        raw=rows.read(parent,t);z=m.clock(t)
        Z=np.stack([a.delta(w.at(w.C,z)) for w in columns],axis=-1)
        E,K,V,L,N=spectra(raw,a.h)
        cones.append(FiniteCones(raw,Z,L,V,.1*D))
        ordered={(p,q) for i,j,sign,orientation in contacts for p,q in ((i,j),(j,i))}
        if ordered:ball_cones.append(OrderedBallCones(raw,Z,ordered,D))
        T=raw[:,1:3];I=T@T.swapaxes(1,2);A=L@T
        _,v0=np.linalg.eigh(A@A.swapaxes(1,2))
        dA=np.einsum('nij,njck->nick',L,Z[:,1:3])
        eye=np.eye(2);rel=A@A.swapaxes(1,2)-eye
        # Both eigendirections and their two 45-degree directions keep shear visible at a repeated eigenvalue.
        for u in (v0[:,:,0],v0[:,:,1],(v0[:,:,0]+v0[:,:,1])/np.sqrt(2.),(v0[:,:,0]-v0[:,:,1])/np.sqrt(2.)):
            val=np.einsum('ni,nij,nj->n',u,rel,u)
            au=np.einsum('ni,nic->nc',u,A);du=np.einsum('ni,nick->nck',u,dA)
            line=2*np.einsum('nc,nck->nk',au,du)
            for sign in (-1,1):add(sign*line,-sign*val,0)
        for i in range(2):
            v=V[:,:,i];vu=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
            H=np.einsum('nj,njc->nc',vu,raw[:,3:])
            gamma=np.linalg.solve(I,T@H[:,:,None])[:,:,0]
            dH=np.einsum('nh,nhck->nck',vu,Z[:,3:])-np.einsum('ni,nick->nck',gamma,Z[:,1:3])
            tangent=np.einsum('ni,nic->nc',v,T);dt=np.einsum('ni,nick->nck',v,Z[:,1:3])
            dk=.1*D*(np.einsum('nc,nck->nk',N,dH)-2*K[:,i,None]*np.einsum('nc,nck->nk',tangent,dt))
            for sign in (-1,1):add(sign*dk,1.-sign*.1*D*K[:,i],1)
        for i,j,sign,orientation in contacts:
            gap=raw[j,0]-raw[i,0];den=max(float(gap@gap),1.e-7*D**2)
            n=orientation*N[i];tg=np.linalg.solve(I[i],T[i]@gap)
            dn=-np.einsum('i,c,ick->k',tg,n,Z[i,1:3]);r=.1*D
            val=2*r*sign*(n@gap)-gap@gap
            der=2*(r*sign*n-gap)@(Z[j,0]-Z[i,0])+2*r*sign*dn
            add(der/den,-val/den,2)
        if t==1.:
            for ids,w,_ in anchors:
                ix=[lookup[int(v)] for v in ids];w=np.asarray(w);w=w/np.sum(abs(w))
                x=w@(a.Y[ix,0]-a.Y[ix[0],0]);y=w@(raw[ix,0]-raw[ix[0],0])
                size=np.linalg.norm(y);delta=np.einsum('n,nck->ck',w,Z[ix,0]-Z[ix[0],0])
                if size>1.e-12:
                    # Both directions of the true reverse triangle inequality; the contracting branch here is a local model.
                    sign=1. if size>=np.linalg.norm(x) else -1.
                    add(-sign*(y/size)@delta/D,abs(size-np.linalg.norm(x))/D-.3,3)
    # The common closed-position update has zero initial displacement. D is constant on this branch.
    box=np.zeros((2*k+1,2*k+4));box[:k,:k]=np.eye(k);box[k:2*k,:k]=-np.eye(k)
    box[:k,k:2*k]=-np.eye(k);box[k:2*k,k:2*k]=-np.eye(k);box[-1,k:2*k]=1.
    rec=dict(kind='simultaneous Cartesian finite-width fields on the original physical phases',times=times,signed_columns=k)
    for iteration in range(12):
        matrix=np.column_stack((np.vstack(M),-np.eye(4)[category]))
        rhs=np.concatenate(bounds)
        main=np.column_stack((matrix[:,:k],np.zeros((len(matrix),k)),matrix[:,k:]))
        result=linprog(np.r_[np.zeros(k),np.full(k,1.e-7),1.,5.,3.,1.5],A_ub=np.vstack((main,box)),
            b_ub=np.r_[rhs,np.zeros(2*k),1.],bounds=[(-1.,1.)]*k+[(0.,1.)]*k+[(0.,None)]*4,method='highs')
        rec.update(rows=len(rhs),solver_message=result.message)
        if not result.success:return None,rec
        co=result.x[:k];slacks=result.x[-4:];excess=np.zeros(3)
        cuts=[row for cone in cones for row in cone.maxima(co)]
        cuts.extend(row for model in ball_cones if (row:=model.maximum(co)) is not None)
        for kind,value,grad in cuts:
            err=value-slacks[kind];excess[kind]=max(excess[kind],err)
            if err>1.e-8 and iteration<11:add(grad,float(grad@co-value),kind)
        if np.max(excess)<=1.e-8:break
    rec.update(weights=co,slacks=slacks,finite_support_iterations=iteration+1,
        remaining_true_finite_metric_curvature_ball_support_excess=excess,
        same_fixed_initial_sampled_diameter=D,both_ball_signs_and_orders=True)
    if np.max(abs(co))<1.e-10:return None,rec
    return SpatialWave(columns[0].knots,np.tensordot(co,np.stack([w.C for w in columns]),axes=(0,0))),rec


class FiniteCones:
    """Evaluate finite metric and curvature supports of one affine Cartesian observation in the original fixed chart."""
    def __init__(self,Y,Z,L,principal,radius,diameter_change=None):
        T=Y[:,1:3];U=Z[:,1:3]
        self.T=L@T
        self.dT=np.einsum('nij,njck->nick',L,U)
        e=principal.swapaxes(1,2)
        self.P=e@T;self.dP=np.einsum('nij,njck->nick',e,U)
        I=T@T.swapaxes(1,2)
        gamma=np.linalg.solve(I,T@Y[:,3:].swapaxes(1,2)).swapaxes(1,2)
        oldH=Y[:,3:]-gamma@T
        deltaH=Z[:,3:]-np.einsum('nri,nick->nrck',gamma,U)
        form=[]
        for i,j in ((0,0),(0,1),(1,1)):
            p=e[:,i];q=e[:,j]
            form.append(np.column_stack((p[:,0]*q[:,0],p[:,0]*q[:,1]+p[:,1]*q[:,0],p[:,1]*q[:,1])))
        W=np.stack((form[0]+form[1],form[0]-form[1],form[2]+form[1],form[2]-form[1]),axis=1)
        self.H=radius*(W@oldH);self.dH=radius*np.einsum('nir,nrck->nick',W,deltaH)
        self.change=diameter_change
        self.original_D=10*radius
        if self.change is not None:
            self.Hnorm=np.linalg.norm(self.H,axis=2)
            self.young=np.maximum(1.e-10,np.linalg.norm(self.dH,axis=(2,3))/max(self.change.speed/self.original_D,1.e-12))
        self.dGram=np.einsum('nic,njck->nijk',self.T,self.dT)
        self.dFrame=np.einsum('nic,njck->nijk',self.P,self.dP)
        self.dGram+=self.dGram.swapaxes(1,2).copy()
        self.dFrame+=self.dFrame.swapaxes(1,2).copy()
        self.base_lower=self.T@self.T.swapaxes(1,2)

    def maxima(self,c):
        A=self.T+self.dT@c
        ev,axes=np.linalg.eigh(A@A.swapaxes(1,2))
        ii=int(np.argmax(ev[:,-1]));v=axes[ii,:,-1];t=v@A[ii]
        grad=2*np.einsum('c,i,ick->k',t,v,self.dT[ii])
        yield 0,float(ev[ii,-1]-1.),grad
        low,U=np.linalg.eigh(self.base_lower+self.dGram@c)
        ii=int(np.argmin(low[:,0]));v=U[ii,:,0]
        yield 0,float(1.-low[ii,0]),-np.einsum('i,ijk,j->k',v,self.dGram[ii],v)
        lower,U=np.linalg.eigh(np.eye(2)+self.dFrame@c)
        deltaH=self.dH@c;H=self.H+deltaH
        norms=np.linalg.norm(H,axis=2)
        vals=norms-lower[:,0,None]
        if self.change is not None:
            increment,slope=self.change(c);g=increment/self.original_D;dg=slope/self.original_D
            vals+=g*self.Hnorm+.5*(self.young*g*g+np.sum(deltaH*deltaH,axis=2)/self.young)
        ii,j=np.unravel_index(np.argmax(vals),vals.shape);v=U[ii,:,0]
        radial=H[ii,j]/norms[ii,j] if norms[ii,j]>0. else np.zeros(3)
        grad=radial@self.dH[ii,j]-np.einsum('i,ijk,j->k',v,self.dFrame[ii],v)
        if self.change is not None:
            grad+=(self.Hnorm[ii,j]+self.young[ii,j]*g)*dg+(deltaH[ii,j]@self.dH[ii,j])/self.young[ii,j]
        yield 1,float(vals[ii,j]),grad

class DiameterChange:
    """Bound the diameter increase on the specified set of initial material labels. A common translation cancels."""
    def __init__(self,columns):
        self.columns=columns
        self.speed=float(np.linalg.norm(np.ptp(columns,axis=0)))
        self.last=None;self.result=None

    def __call__(self,c):
        if self.last is not None and np.array_equal(c,self.last):return self.result
        z=self.columns@c
        hi=np.argmax(z,axis=0);lo=np.argmin(z,axis=0);axes=np.arange(3)
        widths=z[hi,axes]-z[lo,axes]
        size=float(np.linalg.norm(widths))
        self.last=c.copy()
        self.result=(size,(widths/size)@(self.columns[hi,axes]-self.columns[lo,axes])) if size>0. else (0.,np.zeros_like(c))
        return self.result


class OrderedBallCones:
    """R935 finite Cartesian curvature, section 4. Both signs are tested at each ordered source."""
    def __init__(self,Y,Z,pairs,D,diameter_change=None):
        ij=np.asarray(sorted(set((int(a),int(b)) for a,b in pairs if a!=b)),int).reshape(-1,2)
        i,j=ij.T
        self.count=len(i)
        if not len(i):return
        self.D=float(D)
        self.change=diameter_change
        T=Y[i,1:3]
        self.d=Y[j,0]-Y[i,0];self.dd=Z[j,0]-Z[i,0]
        v=np.linalg.solve(T@T.swapaxes(1,2),(T@self.d[:,:,None]))[:,:,0]
        self.r=self.d-np.einsum('ni,nic->nc',v,T)
        self.dr=self.dd-np.einsum('ni,nick->nck',v,Z[i,1:3])
        self.dnorm2=np.einsum('ni,ni->n',self.d,self.d)
        self.rnorm=np.linalg.norm(self.r,axis=1)
        self.rhs_grad=2*np.einsum('ni,nik->nk',self.d,self.dd)
        self.scale=np.maximum(self.dnorm2,1.e-9*D**2)
        if self.change is not None:
            self.young=np.maximum(1.e-10,np.linalg.norm(self.dr,axis=(1,2))/max(self.change.speed,1.e-12))

    def maximum(self,c):
        if not self.count:return None
        delta=self.dr@c
        r=self.r+delta
        norms=np.linalg.norm(r,axis=1)
        value=.2*self.D*norms-self.dnorm2-self.rhs_grad@c
        direction=np.divide(r,norms[:,None],out=np.zeros_like(r),where=norms[:,None]>0.)
        slope=.2*self.D*np.einsum('ni,nik->nk',direction,self.dr)-self.rhs_grad
        if self.change is not None:
            # With delta_D >= D(c)-D(0), bound delta_D*||r+dr|| by
            # delta_D*||r|| + (gamma*delta_D^2+||dr||^2/gamma)/2.
            growth,dgrowth=self.change(c)
            size=np.einsum('ni,ni->n',delta,delta)
            value+=.2*self.rnorm*growth+.1*(self.young*growth**2+size/self.young)
            slope+=.2*((self.rnorm+self.young*growth)[:,None]*dgrowth+
                       np.einsum('ni,nik->nk',delta,self.dr)/self.young[:,None])
        i=int(np.argmax(value/self.scale))
        return 2,float(value[i]/self.scale[i]),slope[i]/self.scale[i]
