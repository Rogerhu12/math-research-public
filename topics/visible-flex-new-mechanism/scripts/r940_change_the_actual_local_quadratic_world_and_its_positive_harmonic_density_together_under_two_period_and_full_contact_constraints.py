"""Joint changes of a closed world surface and a spatially positive common metric.
The positive integer material atlas stays fixed. Each candidate is evaluated
at the same material labels, and both marked periods are measured again."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from scipy.spatial import cKDTree
from actual_bowl_harmonic_atlas import LocalWorld
from moving_quadratic_world_recovery import Slice,bowl,frame
from registered_period_return import patches,chart,spline,lift_inverse,mix
from period_focal_repair import CAP
from physical_ridge_work import signed
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from exact_periods import Periods


def broad_patch(W,a,h):
    d=W[:,0]-a;T=W[:,1:3];H=W[:,3:]
    k=np.maximum(0,1-np.einsum('pi,pi->p',d,d)/h**2)
    kd=-2*np.einsum('pd,pid->pi',d,T)/h**2
    p,q=[0,0,1],[0,1,1]
    kdd=-2*(np.einsum('pd,pid->pi',d,H)+np.sum(T[:,p]*T[:,q],axis=-1))/h**2
    return np.column_stack((k**4,4*k[:,None]**3*kd,
        12*k[:,None]**2*kd[:,p]*kd[:,q]+4*k[:,None]**3*kdd))


def density_basis(u):
    k=np.array([(i,j) for i in range(4) for j in range(-3,4)
                if 0<i*i+j*j<=10 and (i>0 or j>0)])
    v=2*np.pi*u@k.T
    return np.column_stack((np.ones(len(u)),np.cos(v),np.sin(v)))


class Fields:
    def __init__(self,p):
        self.world=LocalWorld(p)
        at=np.load(p/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')
        self.R=patches(at['integer_periodic_quintic_controls'].astype(float))/float(14400*int(at['control_denominator']))
        self.S=patches(at['target_log_control'])/14400
        self.tp,self.offset,self.B=at['times'],at['translations'],at['base_tensor']
        self.codes,self.weights=at['extra_material_coordinates'],at['extra_weights']
        self.sign=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
        p0=np.load(p/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz')
        self.eyes=p0['held_feet']
        self.contact=p0['centers']
        self.broad=material((5,6),.388)
        # Use a single continuous formula for the affine parent between all
        # saved snapshots. Its endpoints are the original exact binary data.
        t=np.unique(np.r_[list(self.world.parent.saved),p0['working'][:,0],self.eyes[:,0],self.tp])
        self.aff_t=t;self.aff=np.stack([self.world.parent.correction(float(z)) for z in t])
        self.world.parent.correction=lambda z:mix(float(z),self.aff_t,self.aff)

    def signed(self,ends):
        X,Y=ends
        return np.array([max(signed(X[:17],Y[:17],r)[0],
            signed(X,Y,dict(labels=list(range(len(X))),sign=r['sign'],weights=w.tolist()))[0])/CAP
            for r,w in zip(self.sign,self.weights)])


class Station(Slice):
    def __init__(self,f,t,base,shape,extra):
        self.t=t;self.shape=shape;self.n=len(base)
        B=mix(t,f.tp,f.R);off=mix(t,f.tp,f.offset)
        marks=lift_inverse(f.codes+off,B)[0] if t in (0.,1.) else np.empty((0,2))
        self.q=np.vstack((base,extra,marks))
        self.mark_ids=np.arange(len(self.q)-len(marks),len(self.q))
        self.W=f.world.physical(t,self.q)
        u,J=chart(self.q,B);u=(u-off)%1
        H=(J.transpose(0,2,1)@f.B@J)*np.exp(spline(u,f.S,False)[:,0])[:,None,None]
        self.seedQ=np.linalg.inv(np.linalg.cholesky(H))
        self.phi=density_basis(u);kd=cKDTree(self.W[:,0]);self.dr=[]
        A=f.world.physical(t,np.vstack((f.broad,f.contact)))
        U=A[:,1].copy();U/=np.linalg.norm(U,axis=1)[:,None]
        N=np.cross(A[:,1],A[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
        E=np.cross(N,U)
        for i,v in enumerate(A):
            if i<len(f.broad):spec=[(.45,None),(.91,None)]
            else:spec=[(.19,U[i]),(.19,E[i]),(.19,(U[i]+E[i])/np.sqrt(2))]
            for h,e in spec:
                ids=np.array(kd.query_ball_point(v[0],h),int)
                fs=broad_patch(self.W[ids],v[0],h) if e is None else bowl(self.W[ids],v[0],e,h)
                self.dr.append((ids,fs,N[i]))
        self.H0=None

    def period(self,c,grad):
        W=self.value(c)[:self.n];T=W[:,1:3]
        obj=Periods(T.reshape(*self.shape,2,3))
        H=obj.H[0].copy()
        if not grad:return H
        rho=obj.density.ravel();I=obj.inverse.reshape(-1,2,2);D=obj.D.reshape(-1,2,2)
        Z=I@D;P=[]
        for j in (0,1):
            product=np.einsum('pi,pi->p',D[:,:,0],Z[:,:,j])
            a=Z[:,:,0,None]*Z[:,None,:,j]
            K=rho[:,None,None]*(product[:,None,None]*I-a-a.transpose(0,2,1))@T/self.n
            row=[]
            for ids,fs,n in self.dr:
                ok=ids<self.n
                row.append(float(np.einsum('qid,qi,d->',K[ids[ok]],fs[ok,1:3],n)))
            P.append(row)
        return H,np.asarray(P)

    def price(self,c,phi,A0,grad):
        self.Q=self.seedQ*np.exp(-.5*(self.phi@phi))[:,None,None]
        ret=self.eval(c,A0,grad,True)
        if not grad:return ret
        stat,m,ft,W,values,types,keys=ret
        D=np.zeros((len(keys),len(phi)))
        for j,(kind,i,b,sg) in enumerate(keys):
            if kind=='metric':D[j]=-sg*(1+sg*values[j])*self.phi[i]
        return stat,m,ft,W,D,values,types


class Bank:
    def __init__(self,f,ts,shape,offset,extras,knots):
        self.tk=knots;self.nodes=[]
        base=material(shape,offset)
        extras=np.unique(np.round(extras%1,11),axis=0)
        for t in ts:self.nodes.append(Station(f,float(t),base,shape,extras))
        self.A0=frame(self.nodes[0].W)[1][:len(base)].mean()
        self.m=len(self.nodes[0].dr);self.d=self.nodes[0].phi.shape[1]

    def evaluate(self,C,b,grad=False,per=False):
        data=[];ends=[];foot=[];matrix=[];rhs=[];hs=[];raw=np.zeros(C.size+len(b)+1)
        drange=.000004
        for k,node in enumerate(self.nodes):
            t=node.t;i,h=time_pair(t,self.tk);c=(1-h)*C[i]+h*C[i+1]
            ret=node.price(c,b,self.A0,grad);data.append([t,*ret[0]]);foot.append([t,*ret[2]])
            if t in (0.,1.):ends.append(ret[1])
            if per or (grad and k%3==0) or (grad and k==len(self.nodes)-1):
                if node.H0 is None:node.H0=node.period(np.zeros(self.m),False)
                pv=node.period(c,grad)
                hs.append([t,*(pv[0] if grad else pv),*node.H0])
                if grad:
                    val,PD=pv
                    for j in range(2):
                        row=raw.copy();row[i*self.m:(i+1)*self.m]=(1-h)*PD[j];row[(i+1)*self.m:(i+2)*self.m]=h*PD[j]
                        matrix.extend((row,-row));rhs.extend((node.H0[j]+drange-val[j],val[j]-node.H0[j]+drange))
            if grad:
                world,dens,v,kind=ret[3:]
                M=np.zeros((len(v),len(raw)));M[:,i*self.m:(i+1)*self.m]=world*(1-h);M[:,(i+1)*self.m:(i+2)*self.m]=world*h
                M[:,C.size:-1]=dens;M[kind=='metric',-1]=-1
                target=np.where(kind=='metric',0.,.99990)
                matrix.extend(M);rhs.extend(target-v)
        return np.asarray(data),ends,np.asarray(foot),np.asarray(matrix),np.asarray(rhs),np.asarray(hs)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);f=Fields(p)
    old=f.eyes
    extras=np.vstack((old[:,1:3],old[:,3:5],old[:,5:7]))
    ts=np.unique(np.r_[np.linspace(0,1,21),(.32+np.arange(12))/12,old[::8,0],.891588])
    knots=np.linspace(0,1,7)
    work=Bank(f,ts,(39,43),.283,extras,knots)
    C=np.zeros((len(knots),work.m));b=np.zeros(work.d)
    init=work.evaluate(C,b);ft=init[2]
    add=np.vstack((extras,ft[:,1:3],ft[:,3:5],ft[:,5:7]))
    eye=Bank(f,np.unique(np.r_[0,1,old[:,0],(.387+np.arange(17))/17]),(57,67),.661,add,knots)
    init_e=eye.evaluate(C,b);hist=[]
    def maxima(d):return d[0][:,2:].max(axis=0)
    trust=1.;basew=maxima(init);basee=maxima(init_e)
    for it in range(7):
        d,en,foot,M,rhs,ps=work.evaluate(C,b,True);last=maxima((d,));prev=eye.evaluate(C,b);max_e=maxima(prev)
        # A minimum complete-metric epigraph and actual one-sided contact/period constraints.
        A=csr_matrix(M[:,:-1]);sparse=hstack((A,-A,csr_matrix(M[:,-1:])),format='csr')
        limits=np.r_[np.tile(np.r_[np.full(2*len(f.broad),.012),np.full(work.m-2*len(f.broad),.095)],len(knots)),np.full(len(b),.018)]*trust
        limits[:work.m]=0.
        if it==0:limits[C.size:]=0.
        regular=np.r_[np.tile(np.r_[np.full(2*len(f.broad),.005),np.full(work.m-2*len(f.broad),.0001)],len(knots)),np.full(len(b),.0005)]
        sol=linprog(np.r_[regular,regular,1.],A_ub=sparse,b_ub=rhs,bounds=[(0,x) for x in np.r_[limits,limits]]+[(.15,.55)],method='highs')
        if not sol.success:
            hist.append(dict(it=it,error=sol.message));break
        delta=sol.x[:len(limits)]-sol.x[len(limits):-1];accepted=False;trials=[]
        for h in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            cc=np.rint((C+h*delta[:C.size].reshape(C.shape))*2**40)/2**40
            bb=np.rint((b+h*delta[C.size:])*2**40)/2**40
            probe=work.evaluate(cc,bb);pk=maxima(probe);sig=f.signed(probe[1])
            if pk[0]>=last[0]-2e-7 or max(pk[1:])>=1 or min(sig)<.3004:
                trials.append([h,*pk,*sig]);continue
            he=eye.evaluate(cc,bb);ee=maxima(he);sg=f.signed(he[1])
            trials.append([h,*pk,*sig,*ee,*sg])
            if ee[0]<max_e[0]-2e-7 and max(ee[1:])<1 and min(sg)>.3004:
                # Check actual two-period debt on every third work time.
                bank=[]
                for st in work.nodes[::3]:
                    z=mix(st.t,knots,cc);bank.append(st.period(z,False)-st.H0)
                if np.max(np.abs(bank))>2e-5:continue
                C,b=cc,bb;accepted=True;break
        hist.append(dict(it=it,accepted=accepted,trials=trials,world_step=float(np.max(abs(delta[:C.size]))),target_step=float(np.max(abs(delta[C.size:])))))
        if not accepted:trust*=.4
        if trust<.035:break
    result=work.evaluate(C,b);ec=eye.evaluate(C,b)
    wf=np.vstack((result[2],ec[2]));del work,eye
    other=Bank(f,np.unique(np.r_[0,1,old[::4,0],(.451+np.arange(37))/37]),(77,89),.846,np.vstack((add,wf[:,1:3],wf[:,3:5],wf[:,5:7])),knots)
    final=other.evaluate(C,b,per=True);zero=other.evaluate(0*C,0*b);worldonly=other.evaluate(C,0*b);targetonly=other.evaluate(0*C,b)
    target='broad_moving_world_fields_and_the_registered_common_positive_density_after_contact_recovery.npz'
    np.savez_compressed(o/target,control=C,density=b,times=knots,affine_times=f.aff_t,affine=f.aff,broad_centers=f.broad,
        contact_centers=f.contact,work=result[0],eye=ec[0],independent=final[0],independent_feet=final[2],periods=final[5],parent_independent=zero[0])
    info=dict(unknowns=[C.size,len(b)],material_integer_atlas='frozen positive 17-knot integer atlas',history=hist,
        start_work=basew.tolist(),start_registration=basee.tolist(),new_work=maxima(result).tolist(),new_registration=maxima(ec).tolist(),
        independent_parent=maxima(zero).tolist(),independent_world_only=maxima(worldonly).tolist(),independent_target_only=maxima(targetonly).tolist(),
        independent_combined=maxima(final).tolist(),signed_motion=f.signed(final[1]).tolist(),period_spread=np.ptp(final[5][:,1:3],axis=0).tolist(),
        period_difference_from_parent=np.max(abs(final[5][:,1:3]-final[5][:,3:]),axis=0).tolist(),complete_affine_knots=len(f.aff_t),
        probe=[len(other.nodes),len(other.nodes[0].q)],initial_world_exactly_fixed=bool(np.all(C[0]==0)),initial_diameter_upper=CAP)
    report(o,'joint-wide-world-and-registered-density-return-with-two-marked-periods-and-all-contact-rows.json',info)
    print('complete wide physical and density result',info,flush=True)
if __name__=='__main__':main()
