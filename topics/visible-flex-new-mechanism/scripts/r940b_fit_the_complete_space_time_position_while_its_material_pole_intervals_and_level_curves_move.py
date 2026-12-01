"""Variable projection on the full spatial jets for disjoint moving material-time poles of the B1 surface."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_material_level_curves_and_positive_separated_time_poles_on_the_whole_sphere import changed,seeds
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import select_frame
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra


class Fit:
    def __init__(self,model,records,D):
        self.base=model;self.rows=[];self.linear=model.count
        rhs=[]
        for t,y,S,ref,g,target in records:
            a,b,L,W,G,_,_=select_frame(y,ref,g,D)
            E,K,*_=spectra(y,g)
            wt=np.sqrt((.3+np.minimum(3.,np.max(abs(E),axis=1))+
                    np.minimum(4.,.1*D*np.max(abs(K),axis=1)))/(len(records)*len(y)))
            # Every material position and its two slopes and three covariant
            # second derivatives use one fixed set of weights throughout this least square.
            field=model.original.at_time(model.original.field(S),t)
            mats=(t,S,L,W,G,wt,D)
            original=self.block(field,mats)
            self.rows.append((mats,original))
            rhs.extend((a*wt[:,None,None],b*(.052*D*wt[:,None,None]),
                        ((target-y[:,0])*(.82/D*wt[:,None]))[:,None,:]))
        self.rhs=np.concatenate([r.reshape(-1,3) for r in rhs])
        base=self.design(np.zeros(6*len(model.poles.mid)+1))
        self.reg=.009*np.maximum(np.linalg.norm(base,axis=0),.03)
        self.right=np.vstack((self.rhs,np.zeros((self.linear,3))))

    @staticmethod
    def block(K,meta):
        t,S,L,W,G,wt,D=meta;size=K.shape[-1]
        return np.concatenate(((L@K[:,1:3]*wt[:,None,None]).reshape(-1,size),
            (W@(K[:,3:]-G@K[:,1:3])*(.052*D*wt[:,None,None])).reshape(-1,size),
            K[:,0]*(.82/D*wt[:,None])))
    def design(self,control,part=False):
        model=changed(self.base,control);arr=[]
        for meta,original in self.rows:
            t,S=meta[:2]
            K=model.D*model.poles.at_time(model.poles.field(S),t)
            local=self.block(K,meta)
            arr.append(local if part else np.concatenate((original,local),axis=1))
        return np.concatenate(arr)
    def evaluate(self,control):
        A=np.vstack((self.design(control),np.diag(self.reg)))
        factor=cho_factor(A.T@A,lower=True)
        q=cho_solve(factor,A.T@self.right)
        residual=A@q-self.right
        return float(np.linalg.norm(residual)**2),q,A,residual,factor
    def corrections(self,control):
        val,q,A,r,H=self.evaluate(control);m=len(control)
        cut=self.base.original.count;variable=q[cut:];data=A.shape[0]-self.linear
        jac=np.empty((r.size,m));step=2.e-5
        for j in range(m):
            d=np.zeros(m);d[j]=step
            P=(self.design(control+d,True)-self.design(control-d,True))/(2*step)
            direct=np.zeros_like(r);direct[:data]=P@variable
            term=A.T@direct
            term[cut:]+=P.T@r[:data]
            # Differentiate both the moving column span and its true least-square
            # coefficient. The residual term is nonzero at a general spatial donor.
            jac[:,j]=(direct-A@cho_solve(H,term)).ravel()
        scale=np.maximum(np.linalg.norm(jac,axis=0),.002)
        B=jac/scale
        dz=-np.linalg.solve(B.T@B+.012**2*np.eye(m),B.T@r.ravel())/scale
        dz/=max(1.,np.max(abs(dz))/.50)
        return dz,dict(old_loss=val,finite_parameter_difference=step,
                    maximum_gradient=float(np.max(abs(jac.T@r.ravel()))))

    def trials(self):
        output=[];history=[]
        for name,control in seeds(self.base):
            loss,q,*_=self.evaluate(control)
            output.append((name,control.copy(),q))
            history.append(dict(seed=name,loss=loss))
        ranked=sorted(range(len(output)),key=lambda i:history[i]['loss'])
        for i in dict.fromkeys((0,ranked[0])):
            name,center,_=output[i];step,rec=self.corrections(center)
            trace=[]
            for gain in (.28,.72,1.):
                cfg=center+gain*step;val,q,*_=self.evaluate(cfg)
                output.append((name+'_spatially_refitted_'+str(gain),cfg,q))
                trace.append(dict(gain=gain,loss=val))
            history[i].update(reduced_variation=rec,refitted=trace)
        return output,history
