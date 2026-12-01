"""Finite homogeneous quaternion rotor fields, their all-time quadratic curl, and a closed Cartesian recovery."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.spatial.transform import Rotation
from r940b_two_noncommuting_rotation_fields_from_desingularized_green_material_loads import MomentProjection,rotate
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import sqrt_matrix,to_matrix
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def imaginary_product(a,b):
    # Twice the imaginary part of conjugate(a) times b; scalar component first.
    return 2*(a[...,0,None]*b[...,1:]-a[...,1:]*b[...,0,None]-np.cross(a[...,1:],b[...,1:]))


def proper_rotation(L):
    u,_,vt=np.linalg.svd(L)
    u[:,:,-1]*=np.linalg.det(u@vt)[:,None]
    return u@vt


class Homogeneous(MomentProjection):
    def coefficient_states(self,co):
        return self.H@co,self.H1@co,self.H2@co

    def numerator(self,co):
        q,q1,q2=self.coefficient_states(co);d=np.sum(q*q,axis=-1)
        b1=imaginary_product(q,q1);b2=imaginary_product(q,q2)
        n=np.cross(b1,self.T[:,1])-np.cross(b2,self.T[:,0])
        return q,q1,q2,b1,b2,n,d

    def field(self,co):
        q,_,_,b1,b2,n,d=self.numerator(co)
        if not np.isfinite(d).all() or d.min()<=1.e-10:
            raise ArithmeticError('homogeneous quaternion field approaches zero')
        R=Rotation.from_quat(q[:,[1,2,3,0]]).as_matrix()
        A=rotate(R,self.T);f=rotate(R,n/d[:,None])
        div=rotate(R,self.lapX+(np.cross(b1,self.T[:,0])+np.cross(b2,self.T[:,1]))/d[:,None])
        return A,f,div,R

    def linearized(self,co,columns):
        q,q1,q2,_,_,n,d=self.numerator(co)
        if d.min()<=1.e-10:raise ArithmeticError('singular fitted quaternion')
        h,h1,h2=columns
        b1=imaginary_product(h,q1[:,None,:])+imaginary_product(q[:,None,:],h1)
        b2=imaginary_product(h,q2[:,None,:])+imaginary_product(q[:,None,:],h2)
        dn=np.cross(b1,self.T[:,None,1,:])-np.cross(b2,self.T[:,None,0,:])
        dd=2*np.sum(q[:,None,:]*h,axis=-1)
        val=n/d[:,None]
        J=(dn-val[:,None,:]*dd[:,:,None])/d[:,None,None]
        return val,J.swapaxes(1,2)

    def source_columns(self):
        def build(H):
            return np.einsum('nr,ab->nrab',H,np.eye(4)).reshape(len(H),self.r*4,4)
        return build(self.H),build(self.H1),build(self.H2)

    def temporal_control(self,co,depth=2):
        margins=[];left=co[:-1];right=co[1:]
        for _ in range(depth):
            mid=(left+right)/2;left=np.stack((left,mid),axis=1).reshape(-1,self.r,4)
            right=np.stack((mid,right),axis=1).reshape(-1,self.r,4)
        for a,b in zip(left,right,strict=True):
            q0,*_,n0,d0=self.numerator(a);q1,*_,n2,d2=self.numerator(b)
            _,*_,nm,dm=self.numerator((a+b)/2)
            n1=2*nm-(n0+n2)/2;d1=2*dm-(d0+d2)/2
            D=np.stack((d0,d1,d2),axis=1);N=np.stack((n0,n1,n2),axis=1)
            nn=np.linalg.norm(N,axis=-1);v=q1-q0;ss=np.sum(v*v,axis=1)
            t=np.clip(-np.sum(q0*v,axis=1)/np.maximum(ss,1.e-30),0,1)
            chord=np.sum((q0+t[:,None]*v)**2,axis=1)
            if chord.min()<=1.e-11:raise ArithmeticError('time interpolation meets a zero quaternion on the spatial rule')
            fallback=nn.max(axis=1)/chord
            use=D.min(axis=1)>1.e-11
            fallback[use]=np.minimum(fallback[use],(nn[use]/D[use]).max(axis=1))
            margins.append((float(chord.min()),float(fallback.max())))
        return dict(time_cells=len(margins),minimum_squared_norm=min(v[0] for v in margins),
                    whole_time_curl_upper_on_sampled_space=max(v[1] for v in margins),every_cell=margins,
                    whole_material_verified=False)

    def fit_quaternions(self,R,prior):
        qu=Rotation.from_matrix(R).as_quat()[:,[3,0,1,2]]
        dots=np.sum(qu*(self.H@prior),axis=1)
        qu*=np.where(dots>=0.,1.,-1.)[:,None]
        lhs=(self.H*self.w[:,None]).T@self.H
        stiffness=(self.H1*self.w[:,None]).T@self.H1+(self.H2*self.w[:,None]).T@self.H2
        s=.0003*stiffness+.00003*np.eye(self.r)
        return np.linalg.solve(lhs+s,(self.H*self.w[:,None]).T@qu+s@prior)

    def desired_path(self,nodes,frame,anchor,lam,width):
        P=to_matrix(frame);ident=np.zeros((self.r,4));ident[0,0]=1.
        ids,w,kind=anchor;sphere=self.H[:,1:4];e=np.stack((self.H1[:,1:4],self.H2[:,1:4]),axis=1)
        load=np.zeros((len(sphere),2))
        for i,z in zip(ids,w,strict=True):
            c=sphere@sphere[i]
            load+=z*np.einsum('nrd,d->nr',e,sphere[i])/(1-c+width**2)[:,None]
        physical=np.einsum('nr,nrd->nd',load,self.T)
        rms=np.sqrt(self.w@np.sum(physical*physical,axis=1))
        if not np.isfinite(rms) or rms<=1.e-12:raise ArithmeticError('zero smoothed Green directional load')
        endpoint,_=self.position(nodes[-1],sqrt_matrix(P[-1]));mom=w@endpoint[ids];initial=w@self.X[ids]
        sign=1 if np.linalg.norm(mom)>=np.linalg.norm(initial) else -1
        if np.linalg.norm(mom)<=1.e-12:raise ArithmeticError('undetermined physical moment direction')
        target=sign*mom/np.linalg.norm(mom)
        co=[ident]
        for j in range(1,len(nodes)):
            s=j/(len(nodes)-1);_,U=self.position(nodes[j],sqrt_matrix(P[j]))
            # The smoothed pole field chooses a candidate. Evaluation below uses the subtracted original Green kernel.
            L=U.swapaxes(1,2)@self.T
            scale=np.sqrt(self.w@np.sum(L*L,axis=(1,2)))/rms
            L+=lam*s*s*(3-2*s)*scale*target[None,:,None]*physical[:,None,:]
            co.append(self.fit_quaternions(proper_rotation(L),co[-1]))
        return np.stack(co),dict(anchor_kind=kind,indices=ids,weights=w,sign=sign,physical_direction=target,
                                 smoothed_only_for_proposal=width,load_amplitude=lam)

    def closure_fit(self,co,weight):
        target=co.copy();m=self.r*4;count=(len(co)-1)*m;cols=self.source_columns()
        stiff=(self.H*self.w[:,None]).T@self.H+.02*((self.H1*self.w[:,None]).T@self.H1+(self.H2*self.w[:,None]).T@self.H2)
        H0=np.kron(stiff,np.eye(4))+.001*np.eye(m);reg=.12
        def evaluate(c):
            ans=0.
            for i in range(len(c)-1):
                for s in (.211324865405187,.788675134594813):
                    *_,n,d=self.numerator((1-s)*c[i]+s*c[i+1]);ans+=.5*self.w@(np.sum(n*n,axis=1)/np.maximum(d*d,1.e-18))
            e=(c[1:]-target[1:]).reshape(-1,m)
            return weight*ans+reg*np.sum((e@H0)*e)
        obj=[float(evaluate(co))]
        for _ in range(3):
            lhs=np.kron(np.eye(len(co)-1),reg*H0);grad=(reg*(co[1:]-target[1:]).reshape(-1,m)@H0).ravel()
            for i in range(len(co)-1):
                for s in (.211324865405187,.788675134594813):
                    v,J=self.linearized((1-s)*co[i]+s*co[i+1],cols)
                    W=.5*weight*self.w
                    K=np.einsum('nci,n,ncj->ij',J,W,J,optimize=True)
                    g=np.einsum('nci,n,nc->i',J,W,v,optimize=True)
                    blocks=[(k-1,h) for k,h in ((i,1-s),(i+1,s)) if k>0]
                    for k,h in blocks:
                        a=slice(k*m,(k+1)*m);grad[a]+=h*g
                        for z,l in blocks:lhs[a,z*m:(z+1)*m]+=h*l*K
            step=cho_solve(cho_factor(lhs),-grad).reshape(len(co)-1,self.r,4)
            for t in (1.,.4,.15,.04):
                trial=co.copy();trial[1:]+=t*step;v=float(evaluate(trial))
                if np.isfinite(v) and v<obj[-1]:co=trial;obj.append(v);break
            else:break
        return co,obj

    def derivative_check(self,co):
        v=np.sin(.41+np.arange(co.size)*1.738).reshape(co.shape)
        v/=np.linalg.norm(v);raw,J=self.linearized(co,self.source_columns())
        pred=np.einsum('nck,k->nc',J,v.ravel());out=[]
        for h in (1.e-4,3.e-5):
            *_,n1,d1=self.numerator(co+h*v);*_,n2,d2=self.numerator(co-h*v)
            reading=(n1/d1[:,None]-n2/d2[:,None])/(2*h)
            out.append(float(np.max(abs(reading-pred)/(1+abs(pred)))))
        return out

    @measured('B11_finite_Green_polar_targets_and_coupled_polarized_quaternion_curl_on_all_physical_segments')
    def sequences(self,nodes,frame,more):
        P=to_matrix(frame);targets,_=self.anchors(nodes[-1],P[-1]);out=[]
        if not targets:raise ArithmeticError('no distinct nonlinear material anchor')
        self.failed=[]
        for j,(lam,width,penalty) in enumerate(((.50,.22,.04),(1.8,.16,.12),(3.4,.12,.08),(-1.1,.23,.15))):
            try:
                a=targets[j%min(len(targets),2)]
                if np.linalg.norm(a[1]@self.position(nodes[-1],sqrt_matrix(P[-1]))[0][a[0]])<1.e-12:continue
                co,rec=self.desired_path(nodes,frame,a,lam,width)
                co,obj=self.closure_fit(co,penalty);fq=self.field(co[-1]);gq=more.field(co[-1])
                ii,w,_=a
                rec.update(closure_objective=obj,work_time_control=self.temporal_control(co),
                    distinct_time_control=more.temporal_control(co),true_finite_cubature_Green=self.green(fq[0],fq[2],ii,w)[:,0],
                    distinct_rule_same_anchored_field=more.green(gq[0],gq[2],ii,w,self,fq[0],fq[2])[:,0])
                rec['signed_numerator_derivative_relative_errors']=self.derivative_check(co[len(co)//2])
                if max(rec['signed_numerator_derivative_relative_errors'])>2.e-6:
                    raise ArithmeticError('signed homogeneous curl variation disagrees')
                out.append((co,rec))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                self.failed.append(dict(index=j,load_amplitude=lam,pole_width=width,reason=str(exc)))
        return out

    @measured('B11_actual_closed_physical_positions_target_quaternion_recovery_and_interior_divergence_check')
    def physical(self,nodes,frame,co):
        P=to_matrix(frame);out=[nodes[0]];records=[]
        for j in range(1,len(co)):
            S=sqrt_matrix(P[j]);_,T=self.position(nodes[j],S);A,_,_,_=self.field(co[j])
            out.append(nodes[j]+self.recover(A-T)@np.linalg.inv(S))
        out=np.stack(out)
        for i in range(len(out)-1):
            for t in (0.,.25,.5,.75,1.):
                c=(1-t)*co[i]+t*co[i+1];q=(1-t)*out[i]+t*out[i+1];S=sqrt_matrix((1-t)*P[i]+t*P[i+1])
                A,f,div,_=self.field(c);_,T=self.position(q,S);lap=(self.lapX+self.lapB@q)@S
                records.append(dict(segment=i,local_time=t,actual_tangent_error=np.linalg.norm(T-A,axis=2).max(),
                              actual_div_error=np.linalg.norm(lap-div,axis=1).max(),curl=np.linalg.norm(f,axis=1).max()))
        return out,records
