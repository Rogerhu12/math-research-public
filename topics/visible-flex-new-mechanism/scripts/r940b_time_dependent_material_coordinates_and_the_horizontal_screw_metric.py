"""An exact local elimination of the second screw and a global time-dependent recovery of both material potentials."""
import numpy as np
from scipy.linalg import lstsq
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import TwoCoordinates,observations
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class TimeCoordinates:
    """The old three scalar blocks, plus two independent temporal coefficients for the first coordinate."""
    def __init__(self,op):
        self.op=op;self.axis=op.axis;self.pitch=op.pitch;self.center=op.center;self.first=op.first
    def effective(self,t,q):
        n=len(q)//5;z=clock(t);q0=np.array(q[:3*n],copy=True)
        q0[:n]+=4.*z*(1.-z)*q[3*n:4*n]+z*(2.*z-1.)*q[4*n:]
        return q0
    def apply(self,X,S,t,q,derivative=False):
        c=self.effective(t,q);ret=self.op.apply(X,S,t,c,derivative)
        if not derivative:return ret
        Y,J=ret;n=len(c)//3;z=clock(t);K=J[:,:,:,:n]
        return Y,np.concatenate((J,4.*z*(1.-z)*K,z*(2.*z-1.)*K),axis=3)
    def field(self,S,t,q):return self.op.field(S,t,self.effective(t,q))


def quotient(op,q,phase,X,S,h,derivative):
    n=len(q)//5
    zero=np.array(q,copy=True);zero[n:3*n]=0.
    if derivative:Y,J=op.apply(X,S,phase,zero,True)
    else:Y=op.apply(X,S,phase,zero)
    T=Y[:,1:3];L=np.linalg.inv(np.linalg.cholesky(h));A=L@T
    vel=np.cross(op.axis,Y[:,0]-op.center)+op.pitch*op.axis
    length=np.linalg.norm(vel,axis=1)
    if np.min(length)<1.e-10*max(1.,op.first.d):
        raise ArithmeticError('the selected screw has a zero or unresolved spatial velocity')
    normal=vel/length[:,None];vertical=(A@normal[:,:,None])[:,:,0]
    tang=A-vertical[:,:,None]*normal[:,None,:]
    val,vec=np.linalg.eigh(tang@tang.swapaxes(1,2));ref=vec[:,:,0]*np.sqrt(np.maximum(0.,1.-val[:,0]))[:,None]
    u,_,_,W,w=op.field(S,phase,q)
    W=L@W[:,1:3];current=vertical+length[:,None]*(L@w[:,1:3,None])[:,:,0]
    dots=np.sum(ref*current,axis=1);desired=np.where(dots[:,None]<0.,-ref,ref)
    # Lower and upper constraints coincide at 1 for the maximal horizontal singular value squared.
    out=dict(value=val[:,1]-1.,smaller=val[:,0],target_vertical=desired,current_vertical=current,
             vertical_jac=length[:,None,None]*W,alternative_vertical=-desired)
    if derivative:
        cols=np.r_[np.arange(n),np.arange(3*n,5*n)]
        jx=J[:,:,:,cols];jvel=np.cross(op.axis,jx[:,0].swapaxes(1,2)).swapaxes(1,2)
        jn=(jvel-normal[:,:,None]*np.einsum('ni,nim->nm',normal,jvel)[:,None,:])/length[:,None,None]
        U=vec[:,:,1];t=np.einsum('ni,nij->nj',U,A);ht=np.einsum('ni,nij->nj',U,tang)
        dt=np.einsum('ni,nij,njcm->ncm',U,L,jx[:,1:3],optimize=True)
        out['jac']=2.*(np.einsum('nc,ncm->nm',ht,dt)-np.sum(t*normal,axis=1)[:,None]*np.einsum('nc,ncm->nm',ht,jn))
    return out


@measured('B0_integrable_first_material_potential_from_the_all_phase_screw_quotient_and_the_true_second_position_potential')
def recover(op0,q0,S,ph,h,D,pairs,orient,policy):
    op=TimeCoordinates(op0);n=len(q0)//3;q=np.r_[q0,np.zeros(2*n)]
    cols=np.r_[np.arange(n),np.arange(3*n,5*n)]
    def physical(c):
        y=observations(op,c,S,ph,h,D,pairs,orient)[0]
        return float(np.max(y)+.065*np.mean(np.maximum(y,0.)**2)**.5)
    def ruled(c,gradient=False):
        fields=[quotient(op,c,t,x,S,h,gradient) for t,x in ph]
        r=np.concatenate([v['value'] for v in fields])
        return fields,r,float(np.max(abs(r))+.18*np.mean(r*r)**.5)
    history=[];best=q.copy();best_score=physical(q)
    for it in range(4):
        fields,r,start=ruled(q,True);J=np.vstack([f['jac'] for f in fields]);weight=np.sqrt(.12+np.minimum(4.,abs(r))**2)
        mat=J*weight[:,None];rhs=-weight*r;sc=np.maximum(np.linalg.norm(mat,axis=0),1.e-7)
        step=lstsq(np.vstack((mat/sc,.065*np.eye(len(sc)))),np.r_[rhs,np.zeros(len(sc))],lapack_driver='gelsd')[0]/sc
        B=op.first.material_field(S)[1][:,0]
        peak=max(float(np.max(abs(B@(step[:n]+4.*clock(t)*(1.-clock(t))*step[n:2*n]+clock(t)*(2.*clock(t)-1.)*step[2*n:])))) for t,_ in ph)
        step*=min(1.,.85/max(peak,1.e-12))
        trials=[];take=None
        for gain in (1.,.5,.20,.065,-.12):
            c=q.copy();c[cols]+=gain*step
            try:newfields,rr,score=ruled(c)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                trials.append(dict(gain=gain,error=str(er)));continue
            trials.append(dict(gain=gain,quotient=score))
            if score<start-1.e-10 and (take is None or score<take[0]):take=(score,c,newfields)
        if take is not None:_,candidate,fields=take
        else:candidate=q.copy()
        A=[];b=[]
        for f in fields:
            desired=f['target_vertical'] if policy=='nearest' or it else f['alternative_vertical']
            d=desired-f['current_vertical'];wt=np.sqrt(.15+np.minimum(4.,np.linalg.norm(d,axis=1))**2)
            A.append((wt[:,None,None]*f['vertical_jac']).reshape(-1,2*n));b.append((wt[:,None]*d).ravel())
        a=np.vstack(A);r=np.concatenate(b);wsc=np.maximum(np.linalg.norm(a,axis=0),1.e-7)
        dw=lstsq(np.vstack((a/wsc,.055*np.eye(2*n))),np.r_[r,np.zeros(2*n)],lapack_driver='gelsd')[0]/wsc
        bound=max(float(np.max(abs(op.field(S,t,candidate)[3][:,0]@dw))) for t,_ in ph)
        dw*=min(1.,.58/max(1.e-12,bound))
        old=physical(q);sel=None;line=[]
        for g1 in (1.,.45,.12,0.):
            for g2 in (1.,.35,0.,-.15):
                c=q+g1*(candidate-q);c[n:3*n]+=g2*dw
                try:cost=physical(c)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as er:
                    line.append((g1,g2,None,str(er)));continue
                line.append((g1,g2,cost))
                if sel is None or cost<sel[0]:sel=(cost,c,g1,g2)
        rec=dict(index=it,initial_quotient_value=start,common_time_potential_trials=trials,actual_closed_position_trials=line)
        history.append(rec)
        if sel is None or sel[0]>=old-1.e-10:break
        cost,q,g1,g2=sel;rec.update(chosen=(g1,g2),true_cost=cost)
        if cost<best_score:best_score=cost;best=q.copy()
    return op,best,dict(second_sign=policy,steps=history,actual_peak_weighted_score=best_score)
