"""Choose the initial parallel, its area, its two periods and its full metric together.

Each candidate uses six physical controls at time knots. Its static early
interval is unchanged in time. The later controls are corrected back to
that candidate's periods and tested with its own initial diameter.
"""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.linalg import expm
from scipy.optimize import linprog
import shoot_actual_periods_and_project_contact as shoot
from shoot_actual_periods_and_project_contact import Base,Station,E,sync,material
from gauss_support_on_two_period_return import physical
from special_conformal_after_periods_and_area import compiler
from constant_area_parallel_repair import report

def gram(T):return T@T.swapaxes(1,2)

class Family:
    def __init__(self,base,shape,off,extra,d):
        self.base=base;self.shape=shape;self.q=np.vstack((material(shape,off),extra))
        self.n=int(np.prod(shape));self.d=d;self.D=2.63241983+2*d
        st=Station(base,0.,shape,self.q,1.,None)
        self.X0=st.X-d*st.N;T0=st.T-d*st.D
        G=gram(T0);self.area=np.sqrt(np.linalg.det(G[:self.n])).mean()
        self.Q=np.linalg.inv(np.linalg.cholesky(G))
    def at(self,t):
        return Station(self.base,t,self.shape,self.q,self.area,self.Q)

def motion(X,Y,meas,D):
    result=[]
    for w in meas:
        ids=w['labels'];v=np.array(w['weights']);v=v/v.sum()
        x=X[ids]-v@X[ids];y=Y[ids]-v@Y[ids]
        B=(x*v[:,None]).T@y;sv=np.linalg.svd(B,compute_uv=False)
        r=v@((x*x+y*y).sum(axis=1))-2*(sv[0]+sv[1]+w['sign']*np.linalg.slogdet(B)[0]*sv[2])
        result.append(np.sqrt(max(0.,r))/D)
    return result

def terminal(st,y,f,m):
    C=expm(np.tensordot(y[:5],E,axes=1))
    T=(st.T[:st.n]-y[5]*st.D[:st.n])@C.T
    s=np.sqrt(f.area/np.sqrt(np.linalg.det(gram(T))).mean())
    Y=s*(st.X[-m['count']:]-y[5]*st.N[-m['count']:])@C.T
    return np.r_[motion(f.X0[-m['count']:],Y,m['measure'],f.D),(np.linalg.norm(Y[-1]-Y[-2])-f.D)/2]

def optimize(st,y,f,tar,m):
    end=st.t==1.
    def score(z,term):
        a=max(0.,z[1:].max()-.995)
        pric=.035*z[0]+a
        if end:pric+=12*max(0.,.303-term[0],.303-term[1],.02-term[2])
        return pric
    used=0
    for _ in range(5):
        h,J,z,v,r,tags,*_=st.model(y,True)
        term=terminal(st,y,f,m) if end else np.array([1.,1.,1.])
        A=np.column_stack((r,-(tags==0).astype(float),-(tags!=0).astype(float),np.zeros(len(r))))
        rhs=-v
        if end:
            dd=2e-6*np.eye(6)
            j=np.array([(terminal(st,y+h,f,m)-terminal(st,y-h,f,m))/(4e-6) for h in dd]).T
            A=np.vstack((A,np.c_[-j,np.zeros((3,2)),-np.ones(3)]))
            rhs=np.r_[rhs,term-np.array([.303,.303,.02])]
        eq=np.c_[J,np.zeros((2,3))]
        sol=linprog([0.]*6+[.035,1.,12.],A_ub=A,b_ub=rhs,A_eq=eq,b_eq=tar-h,
                    bounds=[(-.022,.022)]*5+[(-.007,.007),(0.,None),(.995,None),(0.,None)],method='highs')
        if not sol.success:break
        old=score(z,term);ok=False
        for a in (1.,.5,.25,.125,.0625):
            yy=y+a*sol.x[:6];yy,_=shoot.shoot(st,yy,tar,5)
            h1,_,z1,*_=st.model(yy,False)
            term1=terminal(st,yy,f,m) if end else term
            if np.linalg.norm(h1-tar)<3e-7 and score(z1,term1)<old-2e-6:
                y=yy;used+=1;ok=True;break
        if not ok:break
    return y,used

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    file=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    labels=file['exact_material_labels']
    chord=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')['raw_chord_labels']
    tail=np.vstack((labels,chord));meta=dict(count=len(tail),measure=file['signed_measures'])
    parent=np.load(p/'balanced_signed_parallel_after_the_conformal_marked_period_return.npz')
    extras=parent['feet'][::5].reshape(-1,2)
    extras=np.unique(extras,axis=0);extras=np.vstack((extras,tail))
    base=Base(p);fun=compiler()
    ts=np.unique(np.r_[0.,1/16,1/16+15/16*base.f.time,np.linspace(0,1,29)])
    ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(61)+.331)/61])
    ans={};summaries=[]
    for tag,d in enumerate((.001,.004,.0075)):
        f=Family(base,(25,31),.407,extras,d);shoot.R=f.D/10
        y=np.r_[np.zeros(5),d];z0=y.copy()
        target=f.at(0.).model(y,False,False)[0]
        active=[];steps=0;knots=[]
        for t in ts:
            st=f.at(t)
            if t>1/16:
                y,_=shoot.shoot(st,y,target);y,n=optimize(st,y,f,target,meta);steps+=n
            pp=st.model(y,False);knots.append(np.linalg.norm(pp[0]-target))
            active.append(y.copy())
        C=np.rint(np.array(active)*2**38)/2**38
        C[ts<=1/16,5]=d
        interp=PchipInterpolator(ts,C,axis=0)
        M=Family(base,(45,51),.737,extras,d);target2=M.at(0.).model(z0,False,False)[0]
        values=[];feet=[];last=None
        for t in ht:
            st=M.at(t);yy=interp(t);X,T,N,dN,s=physical(st,yy)
            G=gram(T);Q=np.linalg.inv(np.linalg.cholesky(G))
            k=np.linalg.eigvalsh(-Q@(T@dN.swapaxes(1,2))@Q.swapaxes(1,2))
            e=np.linalg.eigvalsh(M.Q@G@M.Q.swapaxes(1,2))
            edges=np.empty_like(k);fun(len(X),np.ascontiguousarray(X),np.ascontiguousarray(N),edges)
            per=st.model(yy,False,False)[0]
            values.append([*(per-target2),e[:,0].min(),e[:,1].max(),abs(k).max()*shoot.R,abs(edges).max()*shoot.R,
                           np.sqrt(np.linalg.det(G[:M.n])).mean()/M.area-1])
            feet.append(M.q[[e[:,0].argmin(),e[:,1].argmax(),np.argmax(abs(k))//2,np.argmax(abs(edges))//2]])
            if t==1:last=terminal(st,yy,M,meta)
        v=np.array(values)
        summary=dict(initial_offset=d,D_upper=M.D,r_test=shoot.R,initial_area=M.area,period_target=target2.tolist(),
                     accepted=steps,maximum_shoot_residual=max(knots),held_drift=abs(v[:,:2]).max(0).tolist(),
                     spectral_relative_to_actual_initial=[v[:,2].min(),v[:,3].max()],
                     full_pair_and_focus=[v[:,4].max(),v[:,5].max()],terminal_marks_and_image=last.tolist(),
                     largest_affine=np.linalg.norm(C[:,:5],axis=1).max(),area_quadrature_check=abs(v[:,6]).max())
        summaries.append(summary);ans['control'+str(tag)]=C;ans['prices'+str(tag)]=v;ans['feet'+str(tag)]=np.array(feet)
        print('new true initial parallel, two physical periods and endpoint motions',summary,flush=True)
    np.savez_compressed(out/'three_released_initial_parallel_complete_shoots_with_actual_period_curvature_and_motion.npz',times=ts,held=ht,**ans)
    report(out,'three_new_initial_intrinsic_metrics_with_their_own_diameter_and_rolling_requirements.json',
           dict(nodes=len(ts),independent_times=len(ht),sites=len(M.q),variants=summaries))
if __name__=='__main__':main()
