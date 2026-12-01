"""Finite noncommuting rotation fields driven by the Green moments of actual material labels."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.spatial.transform import Rotation
from r940b_rotate_the_full_material_differential_in_two_coordinates_and_recover_one_closed_position import Projection,push_omega
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import sqrt_matrix,to_matrix
from r940_joint_endpoint_design_and_squared_chord_growth import design
from r940_sparse_five_material_label_chords_for_two_changing_endpoints import five_material_chord
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def rotate(matrix,v):
    return np.einsum('ncd,n...d->n...c',matrix,v,optimize=True)


class MomentProjection(Projection):
    def base(self):return self.T,np.zeros_like(self.X),self.lapX

    def stage(self,data,coef):
        A,curl,div=data;omega=self.H@coef
        R=Rotation.from_rotvec(omega).as_matrix();A=rotate(R,A)
        o1=push_omega(omega,self.H1@coef);o2=push_omega(omega,self.H2@coef)
        return (A,rotate(R,curl)+np.cross(o1,A[:,1])-np.cross(o2,A[:,0]),
                rotate(R,div)+np.cross(o1,A[:,0])+np.cross(o2,A[:,1]))

    def spin_columns(self,data):
        A,f,div=data;r=self.r;n=len(A);count=3*r
        C=np.empty((n,3,count));D=np.empty_like(C);B=np.empty((n,2,3,count));I=np.eye(3)
        for j in range(r):
            for m in range(3):
                k=3*j+m;w=self.H[:,j,None]*I[m];v=self.H1[:,j,None]*I[m];z=self.H2[:,j,None]*I[m]
                C[:,:,k]=np.cross(w,f)+np.cross(v,A[:,1])-np.cross(z,A[:,0])
                D[:,:,k]=np.cross(w,div)+np.cross(v,A[:,0])+np.cross(z,A[:,1])
                B[:,:,:,k]=np.cross(w[:,None,:],A)
        return B,C,D

    def green(self,A,div,ids,w,anchor_grid=None,anchor_field=None,anchor_div=None):
        # The quadrature weights approximate spherical mean. The value at a pole uses the angular mean of its true limit.
        if abs(np.sum(w))>5.e-10:raise ValueError('the anchor weights must have zero total mass')
        n=self.H[:,1:4];e=np.stack((self.H1[:,1:4],self.H2[:,1:4]),axis=1)
        A=A.reshape(len(n),2,3,-1);div=div.reshape(len(n),3,-1)
        if anchor_grid is None:pos,axes,ref,der=n,e,A,div
        else:
            pos=anchor_grid.H[:,1:4];axes=np.stack((anchor_grid.H1[:,1:4],anchor_grid.H2[:,1:4]),axis=1)
            ref=anchor_field.reshape(len(pos),2,3,-1);der=anchor_div.reshape(len(pos),3,-1)
        total=np.zeros((3,A.shape[-1]))
        for i,s in zip(ids,w,strict=True):
            c=n@pos[i];den=1.-c;regular=den>5e-13;op=np.einsum('ndc,c->nd',e,pos[i]);rp=n@axes[i].T
            v=np.einsum('nd,ndcj->ncj',op,A)+c[:,None,None]*np.einsum('nd,dcj->ncj',rp,ref[i])
            v[regular]/=den[regular,None,None];v[~regular]=-der[i]
            total+=s*np.einsum('n,ncj->cj',self.w,v,optimize=True)
        return total

    def anchors(self,node,P):
        y,_=self.position(node,sqrt_matrix(P));x=self.X;out=[]
        d=design(x,y);f,_=five_material_chord(x,y)
        if f is not None:out.append((np.asarray(f['indices'],int),np.asarray(f['weights']),'five'))
        if d is not None:
            out.extend((np.asarray([i,j]),np.array([.5,-.5]),'pair') for i,j,_ in d['signed_pairs'])
        return out,y

    def move(self,data,anchor,y,other=None):
        A,f,div=data;B,C,D=self.spin_columns(data);ids,w,kind=anchor
        base=self.green(A,div,ids,w)[:,0];true=w@y[ids];start=w@self.X[ids]
        sign=1 if np.linalg.norm(true)>=np.linalg.norm(start) else -1
        u=true/max(np.linalg.norm(true),1.e-14)*sign
        grad=u@self.green(B,D,ids,w)
        n=len(A);mat=C.reshape(n*3,-1);sw=np.repeat(self.w,3)
        K=mat.T@(sw[:,None]*mat)
        N=(self.H*self.w[:,None]).T@self.H+(self.H1*self.w[:,None]).T@self.H1+(self.H2*self.w[:,None]).T@self.H2
        H=K+.025*np.kron(N,np.eye(3))+.0015*np.eye(K.shape[0])
        solver=cho_factor(H);z=cho_solve(solver,grad);fix=-cho_solve(solver,mat.T@(sw*f.ravel()))
        if other is not None:
            h=other.ravel();z-=h*(h@H@z)/max(h@H@h,1e-14)
        direction=z.reshape(self.r,3);peak=np.linalg.norm(self.H@direction,axis=1).max()
        if peak<1.e-12:raise ArithmeticError('zero finite rotation-field response to the chosen moment')
        direction/=peak
        k=fix.reshape(self.r,3);k/=max(1.,np.linalg.norm(self.H@k,axis=1).max()/.35)
        record=dict(indices=ids,weights=w,kind=kind,goal_sign=sign,old_true_moment=true,initial_true_moment=start,
             old_Green_moment=base,load_direction=u,Green_derivative_at_unit_max=float(grad@direction.ravel()),
             subtracted_pole_quadrature=True,continuous_Green_integral_verified=False)
        # A signed finite test uses the same subtracted poles and a genuine finite SO(3) change.
        ep=1.e-5;ap=self.stage(data,ep*direction);am=self.stage(data,-ep*direction)
        dp=self.green(ap[0],ap[2],ids,w)[:,0];dm=self.green(am[0],am[2],ids,w)[:,0]
        fd=float(u@(dp-dm)/(2*ep));pred=record['Green_derivative_at_unit_max']
        record.update(centered_finite_derivative=fd,relative_derivative_difference=abs(fd-pred)/(1+abs(pred)))
        return direction,k,record

    @measured('B11_two_noncommuting_finite_material_rotations_driven_by_full_sphere_desingularized_Green_loads')
    def controls(self,nodes,frame,more):
        P=to_matrix(frame);turn=self.attitude(nodes[-1],sqrt_matrix(P[-1]))
        base=self.stage(self.base(),turn);otherbase=more.stage(more.base(),turn);anchors,y=self.anchors(nodes[-1],P[-1])
        if not anchors:raise ArithmeticError('no nonconstant joint positions for the material rotations')
        out=[]
        for j in range(min(2,len(anchors))):
            first,fix,rep=self.move(base,anchors[j],y)
            for alpha in (.40,1.20):
                u=alpha*first+fix;trial=self.stage(base,u)
                # The second solve has the actual finitely rotated differential as its initial field.
                second,repair,rep2=self.move(trial,anchors[(j+1)%len(anchors)],y,first)
                for ratio in (.6,-.8):
                    v=ratio*alpha*second+repair;final=self.stage(trial,v);other=more.stage(more.stage(otherbase,u),v)
                    rows=[]
                    for ix,w,kind in anchors:
                        rows.append(dict(kind=kind,indices=ix,weights=w,old=self.green(base[0],base[2],ix,w)[:,0],
                          updated=self.green(final[0],final[2],ix,w)[:,0],true_before=w@y[ix],
                          independent_same_finite_rotor=more.green(other[0],other[2],ix,w,self,final[0],final[2])[:,0]))
                    cross=np.linalg.norm(np.cross(self.H@u,self.H@v),axis=1)
                    out.append((u,v,dict(first=rep,second=rep2,alpha=alpha,other_amplitude=ratio,
                        true_finite_rotation_moments_on_the_cubature=rows,largest_noncommuting_generator_product=float(cross.max()),
                        terminal_curl_max=float(np.linalg.norm(final[1],axis=1).max()))))
        return out

    @measured('B11_recover_the_finitely_rotated_spatial_position_and_recheck_both_endpoint_moments')
    def recover_motion(self,nodes,frame,u,v):
        P=to_matrix(frame);out=[nodes[0]];records=[];anchors,_=self.anchors(nodes[-1],P[-1])
        for j in range(1,len(nodes)):
            t=j/(len(nodes)-1);S=sqrt_matrix(P[j]);_,T=self.position(nodes[j],S)
            base=self.stage(self.base(),self.attitude(nodes[j],S))
            one=self.stage(base,t*u);A,f,div=self.stage(one,t*t*v)
            q=nodes[j]+self.recover(A-T)@np.linalg.inv(S);y,Z=self.position(q,S)
            error=(self.lapX+self.lapB@q)@S-div
            row=dict(keyframe=j,curl_max=float(np.linalg.norm(f,axis=1).max()),actual_div_residual_max=float(np.linalg.norm(error,axis=1).max()),
                     word_in_order=['parent','linear_fraction_first','squared_fraction_second'])
            if j==len(nodes)-1:
                row['moments']=[dict(indices=ix,weights=w,kind=h,true_position=w@y[ix],Green=self.green(A,div,ix,w)[:,0]) for ix,w,h in anchors]
            out.append(q);records.append(row)
        return np.stack(out),records
