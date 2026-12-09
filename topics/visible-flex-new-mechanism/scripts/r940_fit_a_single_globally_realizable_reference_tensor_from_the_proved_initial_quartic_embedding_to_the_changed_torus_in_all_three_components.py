"""Price the intrinsic metric of one independently proved thick embedding,
using an exact degree-one global coordinate map and one physical similarity.
The proved initial endpoint of the 75-segment family is exactly its raw
biquintic control surface. Only this one endpoint supplies the new target."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from complete_registered_tensor import spatial
from canonical_joint_normal import report
from geometry import Basis

CAP=2.632816509409
def unpack(G):
    return np.stack((G[:,0],G[:,1],G[:,1],G[:,2]),axis=-1).reshape(-1,2,2)
def selected(score,cell,n):
    order=np.lexsort((-score,cell));v=cell[order];out=order[np.r_[True,v[1:]!=v[:-1]]]
    return np.unique(np.r_[out[np.argsort(score[out])[-n:]],np.argsort(score)[-12:]])
class Samples:
    def __init__(self,y,G,ctrl,sh):
        self.z=y.reshape(-1,2);self.g=unpack(G.reshape(-1,3));self.X=ctrl;self.sh=sh;self.n=np.prod(sh)
        self.B,self.Bx,self.By=spatial(self.z,sh);self.cell=(np.floor(self.z*sh).astype(int)@np.array([sh[1],1]))%self.n
    def eval(self,L,b,c,s,grad=False,fix=None):
        q=((self.z+self.B@c)@L.T+b)%1
        w=Basis(q,*self.X.shape[:2],2 if grad else 1).jets(self.X);T=w[:,1:3]
        J=L@(np.eye(2)+np.stack((self.Bx@c,self.By@c),axis=-1))
        tang=J.transpose(0,2,1)@T;h=s*s*(tang@tang.transpose(0,2,1))
        Q=np.linalg.inv(np.linalg.cholesky(h));S=Q@self.g@Q.transpose(0,2,1);v,V=np.linalg.eigh(S);V=Q.transpose(0,2,1)@V
        ans=np.array([v[:,0].min(),v[:,1].max()]);err=max(1-ans[0],ans[1]-1)
        if not grad:return err,ans
        rows=[];values=[];active=[]
        for k,sg in ((0,-1),(1,1)):
            e=sg*(v[:,k]-1);ii=selected(e,self.cell,42) if fix is None else fix[k];active.append(ii)
            for idx in ii:
                vv=V[idx,:,k];d=J[idx]@vv;X=T[idx];H=w[idx,[3,4,4,5]].reshape(2,2,3)
                vel=d@X;pos=2*(np.einsum('i,ijd->jd',d,H)@vel)
                dq=self.B[idx,:,None]*(pos@L)[None,:]
                dJ=(self.Bx[idx]*vv[0]+self.By[idx]*vv[1])[:,None]*((2*X@vel)@L)[None,:]
                u=-sg*v[idx,k];rows.append(np.r_[u*s*s*(dq+dJ).ravel(),u*s*s*pos,u*2.])
                values.append(e[idx])
        return err,ans,np.array(rows),np.array(values),active

def lip(c,sh):
    a=c.reshape(*sh,2);return sh[0]*np.linalg.norm(a-np.roll(a,1,0),axis=-1).max()+sh[1]*np.linalg.norm(a-np.roll(a,1,1),axis=-1).max()
def calib(G,y,base):
    x=Samples(y,G,base,(1,1));c=np.zeros((1,2));ans=[]
    # Pullbacks differing by an integer basis or a translation are still the
    # same globally embedded comparison surface.
    for a,b in ((1,1),(1,-1),(-1,1),(-1,-1)):
        for L in (np.diag([a,b]),np.array([[0,a],[b,0]]),np.array([[a,b],[0,b]]),np.array([[a,0],[a,b]])):
            for i in range(6):
                for j in range(6):
                    off=np.array([i/6,j/6]);_,v=x.eval(L,off,c,1)
                    sc=np.clip(np.sqrt((v[0]+v[1])/2),.989,1.075)
                    score=max(1-v[0]/sc**2,v[1]/sc**2-1)
                    ans.append((score,L,off,sc))
    return sorted(ans,key=lambda a:a[0])

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'full_three_grams_and_registered_coordinates_on_the_area_compared_four_step_torus_for_realizable_metric_design.npz')
    z,G,area=f['coord'],f['gram'],f['area']
    shape=(81,89,3);base=np.memmap(p/'canonical-period-world-knots.bin',dtype='<f8',mode='r',shape=(np.size(np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')['times']),*shape))[0]
    if base.shape!=shape or not np.all(np.isfinite(base)):raise ArithmeticError('full proved reference')
    sh=(5,7);n=np.prod(sh);C=np.zeros((n,2));norm=G*(area[0]/area)[:,None,None]
    proposal=calib(G[::7,::89],z[::7,::89],base)[0];_,L,off,sc=proposal
    # Separate both stages and material indices before checking the full table.
    tr=Samples(z[::2,::5],G[::2,::5],base,sh);ho=Samples(z[1::2,2::7],G[1::2,2::7],base,sh)
    orig=[tr.eval(L,off,C,sc)[0],ho.eval(L,off,C,sc)[0]]
    ut=np.random.default_rng(14651).normal(size=2*n+3)*.002
    der=tr.eval(L,off,C,sc,True);D=der[2];ids=der[4];eh=2**-19
    def check(t):return tr.eval(L,off+t*ut[-3:-1],C+t*ut[:-3].reshape(n,2),sc*np.exp(t*ut[-1]),True,ids)[3]
    error=float(abs((check(eh)-check(-eh))/(2*eh)-D@ut).max())
    if error>3e-5:raise ArithmeticError(('realizable target world-frame derivative',error))
    history=[];trust=1.
    for it in range(16):
        r=tr.eval(L,off,C,sc,True);h=ho.eval(L,off,C,sc,True);rr=np.r_[r[3],h[3]];M=csr_matrix(np.vstack((r[2],h[2])))
        A=hstack((M,-M,-np.ones((len(rr),1))));limits=trust*np.r_[np.full(2*n,.008),[.022,.022,.027]]
        plus=limits.copy();minus=limits.copy();plus[-1]=min(plus[-1],np.log(1.08/sc));minus[-1]=min(minus[-1],np.log(sc/.9885))
        reg=np.r_[np.full(2*n,.001),.0007,.0007,.0003]
        sol=linprog(np.r_[reg,reg,1.],A_ub=A,b_ub=-rr,bounds=[(0,max(b,0)) for b in np.r_[plus,minus]]+[(0,9.)],method='highs')
        if not sol.success:history.append(dict(step=it,status=sol.message));break
        dc=sol.x[:len(reg)]-sol.x[len(reg):-1];hit=False;at=[]
        for hstep in (1.,.5,.25,.125,.0625,.03125,.015625):
            c=np.rint((C+hstep*dc[:-3].reshape(n,2))*2**38)/2**38
            if lip(c,sh)>.71:continue
            b=np.rint((off+hstep*dc[-3:-1])*2**38)/2**38
            s=np.rint(sc*np.exp(hstep*dc[-1])*2**38)/2**38
            if s<.98845:continue
            e0=tr.eval(L,b,c,s)[0];e1=ho.eval(L,b,c,s)[0];at.append([hstep,e0,e1])
            if e0<r[0]-2e-7 and e1<h[0]-2e-7:C,off,sc=c,b,s;hit=True;break
        history.append(dict(step=it,accepted=hit,trials=at))
        if not hit:trust*=.43
        if trust<.035:break
    def all_price(GG):
        ans=[]
        for k in range(0,len(z),3):
            bank=Samples(z[k:k+3],GG[k:k+3],base,sh);ans.append(bank.eval(L,off,C,sc)[1])
        a=np.array(ans);return [float(a[:,0].min()),float(a[:,1].max())]
    raw=all_price(G);normal=all_price(norm)
    np.savez_compressed(o/'a_proved_embedded_single_torus_as_the_common_tensor_with_one_global_material_pullback.npz',
        marking=L,translation=off,spatial_shape=sh,coefficients=C,scale=sc,source_time=0.,parent_dimensions=shape)
    # Dyadic controls below a strict .75 derivative cap are covered by the
    # rational squared edge test, with each norm rounded upwards independently.
    from fractions import Fraction as F
    from math import isqrt
    Dn=2**50;c=C.reshape(*sh,2);bounds=[]
    for i in (0,1):
        dd=np.roll(c,-1,i)-c;qmax=max(sum(F(float(x))**2 for x in v) for v in dd.reshape(-1,2))
        bounds.append(F(isqrt((qmax.numerator*Dn**2+qmax.denominator-1)//qmax.denominator)+1,Dn))
    bound=sum(k*v for k,v in zip(sh,bounds))
    if bound>=F(3,4) or F(float(sc))*F(266501,10**6)<F(2632816509409,10**13):raise ArithmeticError('actual target diffeomorphism or reach transfer')
    res=dict(history=history,initial_sampled_errors=orig,material_pullback_derivative_fd=error,complete_raw_spectrum=raw,
        complete_equal_area_spectrum=normal,uniform_rational_chart_lip=str(bound),proved_scaled_reference_tube_lower=sc*.266501,
        reference_true_diameter_upper=sc*2.66501,physical_target_scale=sc,marking=L.tolist(),original_target_intrinsic_K_range=[-11.767652,4.716654],
        physical_area_inspection=area[0],target_area_strict=[sc**2*14.78513887,sc**2*14.78513939],full_registered_rows=len(z)*z.shape[1])
    report(o,'realizable_proved_quartic_comparison_metric_on_the_four_step_torus.json',res)
    print('globally realizable thick comparison metric at an actual common torus target',res,flush=True)
if __name__=='__main__':main()
