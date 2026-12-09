"""Find free material support for both displacement witnesses on the jointly changed torus, including all registered shear layers."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
from actual_integrable_successor_validator import load_actual
from new_signed_material_points import Endpoint,choose,direction
from selected_embedded_reference import load_world,material
from affine_conformal_rows import Basis,points,SH,DEN,rational_jets
from endpoint_conformal_proof import quadratic
from constant_area_parallel_repair import report

def jets(q,e,K,g):
    t=0. if e==0 else 1.
    z,J=material(q%1,t,g);b=g['maps']['centers'][e]/int(g['maps']['denominator'])
    W=rational_jets(Basis(z,*SH,1).jets(K[e]/DEN),b)
    return W[:,0],J@W[:,1:3]

def objective(q,w,sign,K,g,rel):
    X,T=jets(q,0,K,g);Y,S=jets(q,-1,K,g);Y*=rel;S*=rel
    a=X-w@X;b=Y-w@Y
    l,sv,r=np.linalg.svd((a.T*w)@b)
    R=(l*np.array([1.,1.,sign*np.sign(np.linalg.det(l@r))]))@r
    delta=b-a@R
    v=np.sum(w[:,None]*delta**2)
    grad=2*w[:,None]*np.einsum('pik,pk->pi',S-T@R,delta)
    return -v,-grad.ravel()

def enclosure(z,w,sign,ends,lo,hi,D):
    xy=[[e.point(q) for q in z] for e in ends]
    from time_dependent_material_clocks_of_frozen_section import arbfloat
    w=np.array([arbfloat(float(v)) for v in w],object);w=w/sum(w)
    X=np.array(xy[0],object);Y=np.array(xy[1],object);X=X-w@X;Y=Y-w@Y
    A=sum(w[i]*sum(v*v for v in pos) for i,pos in enumerate(X)).lower()
    B=sum(w[i]*sum(v*v for v in pos) for i,pos in enumerate(Y)).lower()
    C=X.T@(w[:,None]*Y);C[0]*=sign
    q=np.empty((4,4),object);tr=sum(C[i,i] for i in range(3));q[0,0]=tr
    for i,(a,b) in enumerate(((2,1),(0,2),(1,0))):
        q[0,i+1]=q[i+1,0]=C[a,b]-C[b,a]
        for j in range(3):q[i+1,j+1]=C[i,j]+C[j,i]-(tr if i==j else 0)
    _,basis=np.linalg.eigh(np.asarray([[float(v.mid()) for v in row] for row in q]))
    U=np.array([[arbfloat(float(t)) for t in row] for row in basis],object)
    M=U.T@q@U;G=U.T@U
    gl=min((G[i,i]-sum(abs(G[i,j]) for j in range(4) if j!=i)).lower() for i in range(4))
    up=max((M[i,i]+sum(abs(M[i,j]) for j in range(4) if j!=i)).upper() for i in range(4))
    if not(gl>0 and up>0):raise ArithmeticError('signed quaternion support')
    C=(up/gl).upper()
    if C/B<lo:z=A+B*lo**2-2*C*lo
    elif C/B>hi:z=A+B*hi**2-2*C*hi
    else:z=A-C*C/B
    if not z>0:raise ArithmeticError('signed displacement bound')
    return (z.sqrt()/D).lower()

def main():
    ctx.prec=193;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    (K,ts,maps,pr),ident,_=load_actual();seed,_,g,_=load_world()
    if ident['target']!='immutable affine section 144':raise ArithmeticError('physical identity')
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    # Only the two material endpoints enter this functional. Both the old
    # linear material clock and the new smoothstep clock take their exact
    # stored endpoint controls there.
    g['extra']=[(ts,prior),*g['extra']]
    ends=[Endpoint(K,g,e) for e in (0,-1)]
    lo,hi=map(arb,pr['relative_scales']);rel=float(((lo+hi)/2).mid());D=arb(pr['raw_diameter'])
    grid=np.vstack((points((25,29)),points((47,53),.311),points((43,49),.791)))
    gx=jets(grid,0,K,g)[0];gy=rel*jets(grid,-1,K,g)[0]
    fields={};summary=[]
    for sign,prev in zip((1,-1),pr['signed']):
        allq=grid.copy();x=gx.copy();y=gy.copy();ww=np.zeros(len(grid));ww[prev['labels']]=prev['weights'];ww/=ww.sum()
        subsets=[];records=[]
        for iteration in range(4):
            w=choose(x,y,ww,sign);ix=np.flatnonzero(w>3e-10);w=w[ix];w/=w.sum();q=allq[ix].copy()
            best=float(-objective(q,w,sign,K,g,rel)[0])
            d=np.random.default_rng(190+iteration).normal(size=q.shape);d/=abs(d).max();h=1e-6
            L=lambda z: objective(z.reshape(-1,2),w,sign,K,g,rel)
            a,der=L(q.ravel());fd=(L((q+h*d).ravel())[0]-L((q-h*d).ravel())[0])/(2*h)
            de=float(abs(fd-der@d.ravel()));lim=.026/(1+.25*iteration)
            bnd=[(v-lim,v+lim) for v in q.ravel()]
            if de<=4e-5:
                ans=minimize(L,q.ravel(),jac=True,method='L-BFGS-B',bounds=bnd,options=dict(maxiter=65,ftol=2e-14,gtol=1e-9,maxls=30))
                newq=ans.x.reshape(-1,2);method='analytic active rotation'
            else:
                newq=q.copy();obj=a;method='direct point polls'
                for hlocal in (lim,lim/2,lim/4,lim/8):
                    for i in np.argsort(-w):
                        for axis in (0,1):
                            proposals=[]
                            for sig in (-1,1):
                                zz=newq.copy();zz[i,axis]=np.clip(zz[i,axis]+sig*hlocal,q[i,axis]-lim,q[i,axis]+lim)
                                proposals.append((L(zz.ravel())[0],zz))
                            trial=min(proposals,key=lambda vv:vv[0])
                            if trial[0]<obj:obj,newq=trial
            if L(newq.ravel())[0]>a:newq=q
            yq=np.rint((newq%1)*2**42).astype(np.int64)%2**42
            z=yq/2**42;val=-L(z.ravel())[0];subsets.append(z)
            valreal=enclosure(z,w,sign,ends,lo,hi,D)
            records.append(dict(sign=sign,iteration=iteration,labels=yq.tolist(),denominator=2**42,
                weights=w.tolist(),score=str(valreal),value_before=best,actual_value_after=val,gradient_check=de,method=method))
            allq=np.vstack((grid,*subsets));x=np.vstack((gx,*[jets(u,0,K,g)[0] for u in subsets]))
            y=np.vstack((gy,*[rel*jets(u,-1,K,g)[0] for u in subsets]));ww=np.zeros(len(allq));ww[-len(w):]=w
        best=max(records,key=lambda s:float(arb(s['score']).lower()))
        summary.append(dict(sign=sign,old=prev['lower'],best=best['score'],count=len(best['weights']),all_certified=[r['score'] for r in records],
                            accepted_methods=[r['method'] for r in records],maximum_gradient_discrepancy=max(r['gradient_check'] for r in records)))
        fields['labels_'+str(sign)]=np.asarray(best['labels'],dtype=np.int64);fields['weights_'+str(sign)]=best['weights']
    np.savez_compressed(out/'continuous_material_labels_and_two_true_signed_weights_of_the_joint_half_step.npz',denominator=2**42,**fields)
    report(out,'actual_both_orientation_motion_enclosures_with_continuously_optimized_registered_material_support.json',
           dict(moving_world=ident,diameter=pr['initial_physical_diameter'],comparison_grid=len(grid),signed=summary))
    print('full dyadic labeled true endpoint witnesses on the joint half step',summary,flush=True)
if __name__=='__main__':main()
