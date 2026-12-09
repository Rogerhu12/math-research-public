"""Couple a single positive spatial metric, anchored charts, and actual affine shapes.

The entire affine coefficient ball has the previously proved ambient reach
margin. The objective here fits complete metric matrices on that ball;
the final comparisons use fresh physical world tangents.
"""
from pathlib import Path
import numpy as np
from scipy.linalg import expm,expm_frechet
from scipy.optimize import linprog,minimize
from scipy.sparse import hstack,vstack
from geometry import Basis
from anchored_positive_physical_pairs import Anchors
from constant_area_parallel_repair import report
from released_world_and_full_metric import Base,E,sync,weights
from register_both_after_gauss_support import Movie,Lookup,chart,points,mix,step,grams,spectrum,peak

size=(13,15)
radius=.00155

class Shape(Movie):
    def at_control(self,t,p):
        self.t=t;self.coef=np.r_[p,sync(t)[1]];self.raw_control=None
        self.raw_in=self.station(self.integral)
        T=self.raw_in.T-self.coef[5]*self.raw_in.D
        L=expm(np.tensordot(p,E,axes=1))
        TL=T@L.T
        self.scale=np.sqrt(self.area/np.sqrt(np.linalg.det(grams(TL))).mean())
    def direct(self,p,q,layers,W,der=False):
        y,J=chart(q,layers)
        st=self.station(y)
        V=J.transpose(0,2,1)@(st.T-self.coef[5]*st.D)
        V0=self.raw_in.T-self.coef[5]*self.raw_in.D
        P=np.tensordot(p,E,axes=1);L=expm(P)
        V=V@L.T;V0=V0@L.T
        G=grams(V0);rho=np.sqrt(np.linalg.det(G))
        s=self.area/rho.mean()
        T=W@V;A=s*grams(T)
        if not der:return A
        inv=np.linalg.solve(G,V0);Li=np.linalg.inv(L)
        jac=[]
        for H in E:
            B=expm_frechet(P,H,compute_expm=False)@Li
            ds=-rho@np.einsum('nij,nij->n',inv,V0@B.T)/rho.sum()
            half=T@B@T.transpose(0,2,1)
            jac.append(ds*A+s*(half+half.transpose(0,2,1)))
        return A,np.array(jac)

def frame(B,c):
    T=(B@c).reshape(-1,2,2)+np.eye(2)
    return np.linalg.inv(np.linalg.cholesky(T))

def eval_bank(A,S):
    e,V=np.linalg.eigh(S[None]@A@S.transpose(0,2,1)[None])
    return e,S.transpose(0,2,1)[None]@V

def radius_bank(e):
    return max(1-e[:,:,0].min(),e[:,:,1].max()-1)

def target(A,B,c):
    # Three symmetric controls per spatial spline coefficient. Independent
    # coefficient bounds imply a strict lower eigenvalue throughout T2.
    nt,n=A.shape[:2];history=[]
    for _ in range(14):
        S=frame(B,c);e,V=eval_bank(A,S);initial=radius_bank(e);rows=[];ys=[]
        for j,sg in ((0,-1),(1,1)):
            value=sg*(e[:,:,j]-1)
            for k in range(nt):
                idx=np.unique(np.r_[np.argsort(-value[k])[:24],np.linspace(0,n-1,18).astype(int)])
                v=V[k,idx,:,j];d=-sg*e[k,idx,j]
                bb=B[idx]
                rows.append(hstack((bb.multiply((d*v[:,0]**2)[:,None]),
                                    bb.multiply((2*d*v[:,0]*v[:,1])[:,None]),
                                    bb.multiply((d*v[:,1]**2)[:,None]))))
                ys.extend(-value[k,idx])
        mat=vstack(rows);mat=hstack((mat,-np.ones((mat.shape[0],1))),format='csr')
        flatten=c[:,[0,1,3]].T.reshape(-1)
        lim=np.repeat([.29,.14,.29],B.shape[1])
        bounds=[(max(-.055,-l-x),min(.055,l-x)) for x,l in zip(flatten,lim)]
        sol=linprog(np.r_[np.zeros(len(flatten)),1.],A_ub=mat,b_ub=ys,bounds=bounds+[(0.,2.)],method='highs')
        if not sol.success:break
        z=sol.x[:-1].reshape(3,-1).T;dc=z[:,[0,1,1,2]]
        for a in (1.,.5,.25,.125,.0625):
            new=c+a*dc;now=radius_bank(eval_bank(A,frame(B,new))[0])
            if now<initial-4.e-6:c=new;history.append([initial,now]);break
        else:break
    return c,history

def actual_affine(f,p,q,layers,W):
    A,dA=f.direct(p,q,layers,W,True)
    e,V=np.linalg.eigh(A);J=[];rhs=[]
    for j,sg in ((0,-1),(1,1)):
        z=sg*(e[:,j]-1);idx=np.argsort(-z)[:120];v=V[idx,:,j]
        J.extend(sg*radius*np.einsum('ni,knij,nj->nk',v,dA[:,idx],v));rhs.extend(z[idx])
    J=np.array(J);rhs=np.array(rhs);old=peak(e);u0=p/radius
    def cons(x):return x[-1]-rhs-J@(x[:5]-u0)
    jac=np.c_[-J,np.ones(len(J))]
    sol=minimize(lambda x:x[-1],np.r_[u0,old],jac=lambda x:np.r_[np.zeros(5),1.],method='SLSQP',
          constraints=[dict(type='ineq',fun=cons,jac=lambda x:jac),dict(type='ineq',fun=lambda x:.999**2-x[:5]@x[:5],jac=lambda x:np.r_[-2*x[:5],0.])],
          bounds=[(-1.,1.)]*5+[(0.,2.)],options=dict(maxiter=45,ftol=1.e-11))
    if not sol.success:return p,False
    for a in (1.,.5,.25,.125):
        rr=np.rint((p+a*(radius*sol.x[:5]-p))*2**40).astype(np.int64)
        if sum(int(v)**2 for v in rr)*20000**2>31**2*2**80:continue
        pp=rr/2**40
        if peak(np.linalg.eigvalsh(f.direct(pp,q,layers,W)))<old-1.e-7:return pp,True
    return p,False

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);base=Base(p)
    data=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    raw=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    sup=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    old=np.load(p/'four_spatially_and_temporally_global_anchored_layers_on_two_saved_physical_tori.npz')
    anc=Anchors(p);f=Shape(base,data,raw,sup,0)
    ts=old['times'];layers=old['control0'];P=np.array([weights(t)@data['affine'] for t in ts])
    # The new physical clock interpolates complete matrices in the convex
    # radius ball. Both endpoint matrices remain the original values.
    extra=np.unique(old['feet0'].reshape(-1,2),axis=0)
    q=np.vstack((points((33,41),.476),extra,anc.m))
    W=f.target_frame(q);B=Basis(q,*size,0).b[0]
    c=np.zeros((B.shape[1],4))
    def physical_bank(P,layers):
        out=[]
        for t,pp,s in zip(ts,P,layers):
            f.at_control(t,pp);out.append(f.direct(pp,q,s,W))
        return np.array(out)
    A=physical_bank(P,layers);c,hi=target(A,B,c);history=[hi];phys=[];more=[];mins=[];saved_i=[]
    eps_before=radius_bank(eval_bank(A,frame(B,c))[0])
    Wfit=frame(B,c)@W
    for j,t in enumerate(ts):
        f.at_control(t,P[j]);pp,ok=(P[j],False) if j==0 or j==len(ts)-1 else actual_affine(f,P[j],q,layers[j],Wfit)
        P[j]=pp;phys.append(ok);f.at_control(t,pp);look=Lookup(f,(65,75));row=list(layers[j]);lo=[];idx=[]
        for k in range(2):
            C,z,low,ac=step(k,anc,q,look,Wfit,row);row.append(C);idx.append(z);lo.append(low)
        more.append(row);mins.append(lo);saved_i.append(idx)
    layers=np.array(more)
    A=physical_bank(P,layers);c,hi=target(A,B,c);history.append(hi)
    c=np.rint(c*2**35)/2**35
    if np.max(abs(c[:,[0,3]]))>.2900001 or np.max(abs(c[:,1]))>.1400001:raise ArithmeticError('global tensor')
    hq=np.vstack((points((47,55),.8131),anc.m,extra));Wh=f.target_frame(hq)
    S=frame(Basis(hq,*size,0).b[0],c)
    ht=np.unique(np.r_[old['held_times'],(np.arange(89)+.267)/89])
    rr=[];feet=[]
    for t in ht:
        pp=mix(ts,t,P);f.at_control(t,pp);la=mix(ts,t,layers)
        aa=f.direct(pp,hq,la,S@Wh);ev=np.linalg.eigvalsh(aa)
        pold=weights(t)@data['affine'];f.at_control(t,pold)
        eo=np.linalg.eigvalsh(f.direct(pold,hq,mix(ts,t,old['control0']),Wh))
        rr.append([eo[:,0].min(),eo[:,1].max(),ev[:,0].min(),ev[:,1].max()])
        feet.append(hq[[ev[:,0].argmin(),ev[:,1].argmax()]])
    r=np.array(rr);mx=np.max(np.linalg.norm(P,axis=1))
    from fractions import Fraction as F
    bound=max(sum(F(float(y))**2 for y in pp) for pp in P)
    if bound>F(31,20000)**2:raise ArithmeticError('physical affine radius')
    summary=dict(world_steps=int(sum(phys)),before_new_charts=eps_before,additional_target_steps=[len(h) for h in history],
        nodes_with_added_shear=int(np.count_nonzero(np.min(mins,axis=1)<1)),work=radius_bank(eval_bank(A,frame(B,c))[0]),held=len(ht),
        sites=len(hq),old_spectrum=[r[:,0].min(),r[:,1].max()],new_spectrum=[r[:,2].min(),r[:,3].max()],
        physical_norm_upper=mx,positive_relative_tensor_lower=.569999,chart_product_lower=float(np.prod(np.min(old['lower0'],axis=0))*np.prod(np.min(mins,axis=0))))
    print('true thick world with a shared positive tensor and six layered registrations',summary,flush=True)
    np.savez_compressed(o/'the_complete_thick_torus_with_new_affines_six_anchored_layers_and_one_positive_tensor.npz',
           times=ts,affine=P,controls=layers,rational_added=saved_i,tensor=c,shape=size,held=ht,spectra=r,feet=feet,world_steps=phys)
    report(o,'all_three_world_metric_and_shape_responses_inside_the_continuous_thick_radius.json',summary)
if __name__=='__main__':main()
