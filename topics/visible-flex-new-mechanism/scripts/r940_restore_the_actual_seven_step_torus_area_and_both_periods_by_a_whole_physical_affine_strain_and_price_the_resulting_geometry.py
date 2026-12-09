"""Price and correct the actual area and both marked periods of the seven-step torus with a whole-world physical affine strain at each true phase."""
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import cg
from canonical_joint_normal import at_coeff,report
from geometry import Basis
from exact_periods import Periods
from repair_terminal_focal import Repair,bump,time_weight
from saturated_two_endpoint_world import mix,secant_jets
from coordinate_accepted_torus import contact,fullchart
from shared_covector import signed
import json

ACTIONS=np.array([[[1,0,0],[0,0,0],[0,0,0]],[[0,0,0],[0,1,0],[0,0,0]],[[0,0,0],[0,0,0],[0,0,1]],
                  [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]],float)
def sqrtp(c):
    lam,U=np.linalg.eigh(np.eye(3)+np.einsum('n,nij->ij',c,ACTIONS))
    if np.min(lam)<=.92:raise ArithmeticError('excessive affine strain')
    return (U*np.sqrt(lam))@U.T

def invariants(T,c,jac=False):
    op=Periods(T@sqrtp(c));rho,I,D=op.density,op.inverse,op.D
    out=np.r_[op.H[0],np.log(rho.mean())]
    if not jac:return out
    Z=I@D;V=np.einsum('...ij,...jk->...ik',T.swapaxes(-1,-2),Z)
    U=T.swapaxes(-1,-2)@I@T
    ds=np.einsum('...ab,kab->...k',U,ACTIONS)*.5
    rows=[]
    for i in range(2):
        e=(D[:,:,:,0]*Z[:,:,:,i]).sum(axis=2)
        w=np.einsum('...a,kab,...b->...k',V[:,:,:,0],ACTIONS,V[:,:,:,i])
        rows.append((rho[:,:,None]*(ds*e[:,:,None]-w)).mean(axis=(0,1)))
    rows.append((rho[:,:,None]*ds).mean(axis=(0,1))/rho.mean())
    return out,np.array(rows)


def grid(shape):
    return (np.indices(shape).reshape(2,-1).T/np.asarray(shape))


class W:
    def __init__(self,p):
        self.base=Repair(p);self.patch=np.load(p/'physical-terminal-focal-patch-for-the-eight-step-torus.npz')
        self.pco=self.patch['coefficients'][:,None]*self.patch['normals'];a=np.load(p/'two-ended-saturated-convex-material-secant-torus-physical-controls.npz')
        self.P=a['coefficients'];self.tk=a['time_knots'];self.shape=a['spatial_shape'];self.anchor=a['anchor_labels'];self.ac=self.chart(self.anchor)
        d=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
        self.marks=fullchart(np.array(d['material_sites']),self.base.f.layers)[0];self.measures=d['measures']
        self.markc=self.chart(self.marks)
        self.target=np.load(p/'full-three-component-positive-comparison-tensor-on-the-corrected-eight-step-torus.npz')
        self.r=.263486453

    def chart(self,z):
        q=self.base.f.charts(z);dv=bump(z,self.patch['centers'],self.patch['widths'])@self.pco
        B=[u.toarray() for u in Basis(z,*self.shape,2).b]
        return q,dv,B

    def field(self,t,args):
        q,d,B=args;AA=self.base.frame(t,self.ac[0])+time_weight(t)*self.ac[1]
        O=self.base.frame(t,q)+time_weight(t)*d;c=at_coeff(t,self.tk,self.P)
        return mix(O,secant_jets(O,AA[:,0]),B,c)

    def frames(self,ts,shape):
        z=grid(shape);q=self.chart(z);w=self.base;graf=Basis(z,*w.ctr_shape,1)
        O=[];Q=[]
        for t in ts:
            X=self.field(t,q);O.append(X)
            from saturated_two_endpoint_world import World
            Q.append(World.target_at(self,t,z,graf))
        return O,Q

    def solve(self,out):
        ts=np.unique(np.r_[self.tk,np.linspace(0,1,25),(np.arange(10)+.29)/10])
        shape=(41,49);W0,Q=self.frames(ts,shape);c=np.zeros((len(ts),6));target=None
        history=[];old=[];new=[];firstfd=None
        for i,t in enumerate(ts):
            T=W0[i][:,1:3].reshape(*shape,2,3)
            z,J=invariants(T,c[i],True)
            if target is None:
                target=z.copy()
                v=np.array([.03,-.04,.02,.04,-.03,.02]);h=3e-4
                firstfd=float(np.max(abs((invariants(T,h*v)-invariants(T,-h*v))/(2*h)-J@v)))
                if firstfd>1e-7:raise ArithmeticError(('physical metric period/area differential',firstfd))
            old.append(z);sv=[]
            for step in range(6):
                a,J=invariants(T,c[i],True);s=np.linalg.svd(J,compute_uv=False);sv.append(float(s[-1]))
                residual=a-target
                if np.max(abs(residual))<3e-11:break
                if s[-1]<.01:raise ArithmeticError(('loss of whole-shape affine period sensitivity',t,s))
                d=J.T@np.linalg.solve(J@J.T,-residual);c[i]+=d
            new.append(invariants(T,c[i]));ev=np.linalg.eigvalsh(sqrtp(c[i]))
            S=W0[i]@sqrtp(c[i]);TT=Q[i]@S[:,1:3];e=np.max(abs(np.linalg.eigvalsh(TT@TT.transpose(0,2,1))-1))
            f,_,v=contact(S,self.r)
            history.append([float(t),np.max(abs(new[-1]-target)),min(sv),ev.min(),ev.max(),e,max(f),max(v)])
        old,new,history=map(np.array,(old,new,history))
        if np.any(c[0]!=0) or np.max(abs(new-target))>2e-8:raise ArithmeticError('unreturned initial reference')
        # Store a single explicitly interpolated physical path and independently reprice it.
        alt=np.unique(np.r_[ts,(np.arange(47)+.359)/47]);fine=(65,71);Wp,R=self.frames(alt,fine)
        fref=invariants(Wp[0][:,1:3].reshape(*fine,2,3),c[0]);held=[]
        for i,t in enumerate(alt):
            C=at_coeff(t,ts,c);Y=Wp[i]@sqrtp(C);T=R[i]@Y[:,1:3]
            obs=invariants(Wp[i][:,1:3].reshape(*fine,2,3),C)
            f,_,v=contact(Y,self.r)
            held.append([float(t),*abs(obs-fref),np.max(abs(np.linalg.eigvalsh(T@T.transpose(0,2,1))-1)),max(f),max(v)])
        held=np.array(held)
        x=self.field(0.,self.markc)[:,0];y=self.field(1.,self.markc)[:,0]@sqrtp(c[-1])
        macro=np.array(signed(x,y,self.measures))/2.634864521179
        np.savez_compressed(out/'area-and-period-affine-correction-of-the-current-two-ended-physical-torus.npz',
            time=ts,strain=c,target=target,old=old,new=new,working=history,held=held,signed=macro,
            parent_controls=self.P,parent_knots=self.tk,macro_comparison_diameter=2.634864521179)
        return dict(working=len(ts),independent=len(alt),initial_invariants=target.tolist(),
            uncorrected_spread=(old.max(axis=0)-old.min(axis=0)).tolist(),returned_error=float(np.max(abs(new-target))),
            response_smin=float(history[:,2].min()),min_affine_stretch=float(history[:,3].min()),max_affine_stretch=float(history[:,4].max()),
            derivative_error=firstfd,working_gram_focal_ball=history[:,5:].max(axis=0).tolist(),
            held_invariants_gram_focal_ball=held[:,1:].max(axis=0).tolist(),both_signed=macro.tolist())


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    r=W(p).solve(out);report(out,'independently-priced-affine-periods-area-and-real-geometry-of-the-two-ended-torus.json',r)
    print('whole affine area/period response on the actual seven-step torus',r,flush=True)


if __name__=='__main__':main()
