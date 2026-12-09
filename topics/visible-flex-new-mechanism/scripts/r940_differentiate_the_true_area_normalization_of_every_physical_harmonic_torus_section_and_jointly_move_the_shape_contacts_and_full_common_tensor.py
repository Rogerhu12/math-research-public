"""Joint true-shape step on the precisely equal-area moving torus.

The material chart is fixed during this step. Each world trial is defined
by the exact area of its own dyadic raw section. Working quadrature and
independent quadrature are reported separately from the directed endpoint
checks. Only the original initial physical section is held fixed.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import vstack
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from eight_actual_world_and_one_full_tensor import Stage,TARGET,NC,control_decay
from world_covector_harmonic_torus import covectors,directions,addrow
from full_physical_mixture_simplex import target,AXES
from actual_between_site_two_contacts import dlower
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from certify_complete_areas_and_material_motion import gauss10,moments
from forward_bounds import I
from joint_after_post_parallel import compiled
from constant_area_parallel_repair import report

def area_and_gradient(P,B,gradient=False):
    T=B.jets(P)[:,1:3];cv=np.cross(T[:,0],T[:,1]);den=np.linalg.norm(cv,axis=1)
    total=den.mean()
    if not gradient:return total
    N=cv/den[:,None]
    V=B.b[1].T@np.cross(T[:,1],N)+B.b[2].T@np.cross(N,T[:,0])
    return total,V.reshape(*SH,3)/(len(T)*total)

def control_field(K,t,ts):
    return mix(ts,t,K).astype(float)/DEN

def evaluation(K,t,ts,B,BA,A0,f,tensor,q,r,func):
    P=control_field(K,t,ts);area=area_and_gradient(P,BA)
    scale=np.sqrt(A0/area)
    z,G=target(f,t,q)
    return Stage(scale*B.jets(P),None,q,z,G,tensor,r,func),scale

def price_rows(K,ts,times,B,BA,f,tensor,q,r,func):
    a0=area_and_gradient(K[0].astype(float)/DEN,BA);vals=[];coords=[]
    for t in times:
        S,scale=evaluation(K,t,ts,B,BA,a0,f,tensor,q,r,func)
        i,j=np.unravel_index(np.argmax(abs(S.edge)),S.edge.shape)
        coords.append(q[[S.e[:,0].argmin(),S.e[:,1].argmax(),np.argmax(abs(S.k))//2,i,S.ids[i,j]]])
        vals.append([*S.price,scale])
    return np.asarray(vals),np.asarray(coords)

def peaks(values):
    return [values[:,0].min(),values[:,1].max(),values[:,2].max(),values[:,3].max()]

def main():
    ctx.prec=180
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    prev=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    orig=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K=f['world']+prev['world_increment'];ts=f['time'];ct=prev['tensor']
    nD,dD=direct_diameter(K[0]);D=nD/dD;r=D/10;func=compiled()
    extra=np.unique(np.vstack((prev['feet'][-1,::7].reshape(-1,2),f['feet'][::11].reshape(-1,2))),axis=0)
    q=np.vstack((points((33,37),.258),extra));B=Basis(q,*SH,2)
    BA=Basis(points((51,61),.591),*SH,1)
    priort=np.unique(np.r_[np.linspace(0,1,101),ts[::4],1.])
    prior,priorfeet=price_rows(K,ts,priort,B,BA,f,ct,q,r,func)
    q=np.unique(np.vstack((q,priorfeet[::3].reshape(-1,2))),axis=0);B=Basis(q,*SH,2)
    selected=[0,len(ts)-1,*np.linspace(0,len(ts)-1,34).round().astype(int)]
    for k in range(4):
        for lo,hi in zip(np.arange(0,1,.125),np.arange(.125,1.001,.125)):
            ids=np.flatnonzero((priort>=lo)&(priort<=hi))
            ix=ids[np.argmax(((-1 if k==0 else 1)*prior[ids,k]))];j=np.searchsorted(ts,priort[ix])
            selected.extend((max(0,j-1),min(j,len(ts)-1)))
    index=np.unique(selected);tk=ts[index];nt=len(index);nd=33
    rows=[];rhs=[];basis=[];fd=[];ends=[];endfield=None
    nv=nt*nd+3*NC+2;A0=area_and_gradient(K[0].astype(float)/DEN,BA)
    for j,it in enumerate(index):
        P=K[it].astype(float)/DEN;t=ts[it];raw_area,al=area_and_gradient(P,BA,True)
        sc=np.sqrt(A0/raw_area);W=sc*B.jets(P);z,G=target(f,t,q)
        S=Stage(W,None,q,z,G,ct,r,func)
        R,val,kind,ggrad,info=covectors(S,B,11)
        # d(sP)=s(dP-P<grad(log A),dP>/2), with A0 fixed.
        primal=(R.reshape(len(R),-1)@P.reshape(-1))
        Q=sc*(R.reshape(len(R),*SH,3)-.5*primal[:,None,None,None]*al)
        modes=directions(Q,val,kind,info)
        affine=np.array([P@A.T for A in AXES])
        affine/=np.maximum(1.e-15,np.linalg.norm(affine,axis=-1).max(axis=(1,2)))[:,None,None,None]
        modes=np.concatenate((modes,affine));basis.append(modes.astype(np.float32))
        J=Q.reshape(len(R),-1)@modes.reshape(nd,-1).T
        for y,h,ty,g0 in zip(val,J,kind,ggrad):
            other=[(-2,-1.)] if ty==0 else [(-1,-1.)]
            loc=[(j*nd,h),(nt*nd,g0)] if ty==0 else [(j*nd,h)]
            addrow(rows,rhs,loc,nv,-y,other)
        if j in (0,nt//2,nt-1):
            u=modes[-2]+.2*modes[3]
            h=2e-7
            plus,minus=[area_and_gradient(P+a*u,BA) for a in (h,-h)]
            err=abs((np.log(plus)-np.log(minus))/(2*h)-np.sum(al*u));fd.append(float(err))
            if err>2e-7:raise ArithmeticError('wrong complete area pullback')
        if j in (0,nt-1):
            regs=points((25,29))+mix(f['shift_time'],float(t),f['registered_shift'])
            EB=Basis(regs,*SH,0);y=sc*EB.jets(P)[:,0];ends.append(y)
            if j==nt-1:
                dal=modes.reshape(nd,-1)@al.reshape(-1)
                endfield=np.array([sc*EB.jets(m)[:,0] for m in modes])-.5*dal[:,None,None]*y
    for sg,wt in zip((1.,-1.),orig['motion_weights']):
        y,_,g=control_decay(*ends,wt,sg)
        addrow(rows,rhs,[((nt-1)*nd,-np.einsum('ni,ani->a',g,endfield))],nv,y-.305*D)
    controls=np.array(basis)
    for j in range(1,nt):
        for i in range(3,SH[0],13):
            for k in range(3,SH[1],14):
                for coord in range(3):
                    vals=[(j*nd,controls[j,:,i,k,coord]),((j-1)*nd,-controls[j-1,:,i,k,coord])]
                    for sign in (1,-1):
                        addrow(rows,rhs,[(a,sign*b) for a,b in vals],nv,.0025)
    cbox=[(max(-.06,-.18-x),min(.06,.18-x)) for x in ct.ravel()]
    bounds=[(0.,0.)]*nd+[(-.004,.004)]*((nt-1)*nd)+cbox+[(.30,None),(.992,None)]
    sol=linprog(np.r_[np.zeros(nv-2),1.,18.],A_ub=vstack(rows,format='csr'),b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(str(sol.message))
    ws=sol.x[:nt*nd].reshape(nt,nd);delta=np.einsum('jk,jkxyc->jxyc',ws,controls,optimize=True)
    V=np.stack([np.rint(DEN*mix(tk,t,delta)).astype(np.int64) for t in ts]);assert not np.any(V[0])
    dc=np.rint(2**32*sol.x[nt*nd:-2].reshape(*TARGET,3))/2**32
    check=np.unique(np.r_[tk,priort,(np.arange(213)+.417)/213,1.])
    q2=np.unique(np.vstack((points((48,55),.417),extra,priorfeet[::3].reshape(-1,2))),axis=0)
    B2=Basis(q2,*SH,2);BA2=Basis(points((83,97),.233),*SH,1);gs=gauss10()
    I0=moments(I(K[0].astype(float)/DEN),gs,1)
    bank=[];feet=[];motion=[]
    steps=(0,8,24,64,128,256)
    for step in steps:
        KK=K+(step*V+128)//256
        v,where=price_rows(KK,ts,check,B2,BA2,f,ct+step*dc/256,q2,r,func)
        A1=moments(I(KK[-1].astype(float)/DEN),gs,1)
        sl=(I0[0]/A1[1]).sqrt().lower();su=(I0[1]/A1[0]).sqrt().upper()
        mac=[float(arb(x).lower()) for x in motion_interval(KK,orig['motion_weights'],f['registered_shift'][-1],sl,su,arb(nD)/dD)]
        bank.append(v);feet.append(where);motion.append(mac)
        print('exact-area physical chart joint finite trial',step,peaks(v),mac,flush=True)
    np.savez_compressed(out/'actual_equal_area_harmonic_torus_shape_and_shared_tensor_steps.npz',
        time=ts,increment=V,initial_tensor=ct,tensor_delta=dc,knots=tk,weights=ws,checks=check,
        steps=steps,values=bank,feet=feet,motion=motion,D=[nD,dD])
    report(out,'physical_derivative_of_exact_area_and_true_shape_metric_contact_joint_steps.json',
        dict(knots=nt,physical_variables=nt*nd-nd,shared_tensor=3*NC,work_rows=len(rhs),
             quadrature_logarea_fd=fd,training_epigraph=sol.x[-2:].tolist(),
             step_values=[peaks(v) for v in bank],directed_terminal_motion=motion))
if __name__=='__main__':main()
