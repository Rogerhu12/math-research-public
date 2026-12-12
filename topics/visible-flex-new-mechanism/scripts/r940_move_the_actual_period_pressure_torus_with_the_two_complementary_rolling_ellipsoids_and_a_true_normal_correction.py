"""Optimize actual non-affine images of a certified torus within its two transformed rolling ellipsoids."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from spatial_patch_blend import law,target
import actual_harmonic_shape_loads as parent
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP

OUT='two_complementary_rolling_ellipsoids_and_the_full_metric_of_the_actual_harmonic_torus.json'
PAR='nonaffine_normal_support_and_true_spatial_ellipsoid_on_nineteen_physical_torus_knots.npz'
NODES=np.array([0,2,6,12,35,67,102,149,198,238,270,283,297,326,348,376,411,431,435])
UNIT=1<<26
AXES=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,-1,0],[0,1,1],[0,1,-1],[1,0,1],[1,0,-1]])
FORMS=np.eye(3)+AXES[:,:,None]*AXES[:,None,:]/np.sum(AXES**2,axis=1)[:,None,None]

def time_weights(t):
    j=int(np.clip(np.searchsorted(NODES,t,side='right')-1,0,len(NODES)-2))
    s=(t-NODES[j])/(NODES[j+1]-NODES[j])
    return [(k,w) for k,w in ((j,1-s),(j+1,s)) if w]

def material(K,d,t,B,W):
    k=min(int(t),len(K)-2);u=t-k
    X=B.jets(((1-u)*K[k]+u*K[k+1])/d)
    T=X[:,1:3]
    N=np.cross(T[:,0],T[:,1]);rho=np.linalg.norm(N,axis=1);N=N/rho[:,None]
    c=np.stack([np.cross(X[:,3],T[:,1])+np.cross(T[:,0],X[:,4]),
                np.cross(X[:,4],T[:,1])+np.cross(T[:,0],X[:,5])],axis=1)
    dn=(c-np.einsum('bij,bj->bi',c,N)[:,:,None]*N[:,None,:])/rho[:,None,None]
    return W@T,W@dn,N

def new_tangents(tangent,dn,N,b,r):
    P=np.eye(3)+np.einsum('s,sij->ij',b[:-1],FORMS)
    ev,V=np.linalg.eigh(P)
    if ev[0]<=0:raise ArithmeticError('singular spatial world')
    A=(V*np.sqrt(ev))@V.T;inv=(V/np.sqrt(ev))@V.T
    v=N@inv;norm=np.linalg.norm(v,axis=1);n=v/norm[:,None]
    vi=dn@inv;ni=(vi-np.einsum('bij,bj->bi',vi,n)[:,:,None]*n[:,None,:])/norm[:,None,None]
    return tangent@A+b[-1]*r*(dn@A-ni)

def linear(cache,x,r):
    nr=len(NODES)*10;blocks=[];rhs=[]
    for t,frame in cache:
        tw=time_weights(t);pars=sum(a*x[i] for i,a in tw)/UNIT
        T=new_tangents(*frame,pars,r);ev,V=np.linalg.eigh(T@T.swapaxes(1,2))
        for side,sign in ((0,-1),(1,1)):
            error=sign*(ev[:,side]-1);ix=np.argsort(-error)[:30]
            v=V[ix,:,side];short=[a[ix] for a in frame];jac=[]
            for col in range(10):
                b=pars.copy();h=1.e-6 if col<9 else 1.e-5
                b[col]+=h;Y=new_tangents(*short,b,r);vp=np.einsum('bi,bij->bj',v,Y)
                b[col]-=2*h;Y=new_tangents(*short,b,r);vm=np.einsum('bi,bij->bj',v,Y)
                jac.append(sign*np.sum((vp-vm)*(vp+vm),axis=1)/(2*h))
            block=np.asarray(jac).T
            A=np.zeros((len(ix),nr+1))
            for i,a in tw:A[:,i*10:(i+1)*10]=a*block
            A[:,-1]=-1;blocks.append(sparse.csr_matrix(A));rhs.extend(-error[ix])
    return sparse.vstack(blocks,format='csr'),np.asarray(rhs)

def price(cache,x,r):
    lo=np.inf;hi=-np.inf;arg=[None,None]
    for t,frame in cache:
        b=sum(a*x[i] for i,a in time_weights(t))/UNIT
        T=new_tangents(*frame,b,r);v=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        i=np.argmin(v[:,0]);j=np.argmax(v[:,1])
        if v[i,0]<lo:lo=float(v[i,0]);arg[0]=[float(t),int(i)]
        if v[j,1]>hi:hi=float(v[j,1]);arg[1]=[float(t),int(j)]
    return dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),arg=arg)

def feasible(x):
    return bool((x[:,:-1]>=0).all() and not x[[0,-1],:-1].any() and abs(x[:,-1]).max()<=UNIT)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    old=json.loads((p/parent.OUT).read_text());row=old['trials'][old['selected']]
    if not old['finished'] or old['selected']!=1 or not row['endpoint']['valid'] or row['tube']['remaining_box_counts']!=[0,0] or set(row['tube']['certified_slabs'])!=set(range(435)):raise ValueError('incomplete accepted parent')
    with np.load(p/parent.PAR,allow_pickle=False) as a:
        K=a['controls'];d=int(a['spatial_denominator']);sh=hashlib.sha256(K.tobytes(order='C')).hexdigest();tau=a['clock']
        ref=a['reference_controls'];rd=int(a['reference_spatial_denominator']);f=a['log_metric'];fd=int(a['log_metric_denominator']);prod=a['initial_product']
        if int(a['choice'])!=1 or sh!=str(a['world_sha256'].item()):raise ValueError('wrong actual torus')
    cap=Fraction(*row['endpoint']['D_rational']);r=float(cap/10)
    def white(q):return target(q,ref,rd,prod[0]/8,prod[1]/prod[2],f,fd)
    def dataset(q,times):
        B=law.Basis(q,*law.SH,2);W=white(q)
        for t in times:yield float(t),material(K,d,t,B,W)
    oldgrid=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    points=np.array([[.07113659381866455,.0384242981672287],[.5542705804109573,.3491900861263275],
                     [(3+.6800537109375)/97,(70+.2445068359375)/101],
                     [(3+.651397705078125)/97,(70+.24993896484375)/101],
                     [(3+.742156982421875)/97,(70+.43426513671875)/101],
                     [(3+.843231201171875)/97,(70+.48040771484375)/101],oldgrid[4962],
                     law.grid((47,43),.529)[11093-len(oldgrid)-90],(oldgrid[4006]+[-.002,.002])%1])
    # The previous independent witness grid used between two and six nine-point stencils.
    candidate_grid=law.grid((49,51),.561)
    for _,_,idx in row['independent']['arg']:
        if idx<len(oldgrid):
            points=np.vstack((points,oldgrid[idx]))
        else:
            for centers in range(2,7):
                pos=idx-len(oldgrid)-9*centers
                if 0<=pos<len(candidate_grid):points=np.vstack((points,candidate_grid[pos]))
    ext=np.vstack([[(p+[a,b])%1 for a in (-.002,0,.002) for b in (-.002,0,.002)] for p in points])
    train=np.vstack([law.grid((43,47),.327),law.grid((37,41),.791),ext])
    check=np.vstack([law.grid((53,59),.691),law.grid((41,47),.207),ext])
    times=np.unique(np.r_[NODES,np.arange(0,435,7),np.arange(.5,435,11),.999755859375,.9998779296875])
    checktime=np.unique(np.r_[times,np.arange(0,435,4),np.arange(.5,435,9)])
    # Each material position and its true two jets are reused across physical trials.
    trainset=list(dataset(train,times));testset=list(dataset(check,checktime))
    zero=np.zeros((len(NODES),10),np.int64);baseline=price(testset,zero,r)
    stream=[];post=[]
    report=dict(finished=False,source=HARM_RUN,archive=HARM_ZIP,parent_control=sh,baseline=baseline,
                cap=row['endpoint']['D_rational'],signed=row['endpoint']['signed'],image=row['endpoint']['image'],candidates=stream,selected=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save()
    for start in (1.,-1.,.4,-.4):
        x=zero.copy();x[:,-1]=round(UNIT*start);value=baseline['peak']
        for it,(dp,dz) in enumerate(((.02,.30),(.015,.40),(.010,.25),(.006,.16))):
            A,b=linear(trainset,x,r);bounds=[]
            for j,a in enumerate(x/UNIT):
                bounds.extend([(max(-dp,-v),dp) if 0<j<len(NODES)-1 else (0.,0.) for v in a[:-1]])
                bounds.append((0.,0.) if it==0 else (max(-dz,-1-a[-1]),min(dz,1-a[-1])))
            sol=linprog(np.r_[np.zeros(x.size),1.],A_ub=A,b_ub=b,bounds=bounds+[(0.,2.)],method='highs')
            if not sol.success:break
            step=sol.x[:-1].reshape(x.shape);best=None
            for gain in (1.,.5,.25,.125):
                z=x+np.rint(UNIT*gain*step).astype(np.int64)
                if not feasible(z):raise ValueError('rounded world outside the true support cone')
                if not np.any((z[:,:-1].sum(axis=1)>0)&(z[:,-1]!=0)):continue
                result=price(testset,z,r);j=len(stream)
                stream.append(dict(start=start,iteration=it,gain=gain,model=float(sol.fun),tested=result,controls=z.tolist()))
                print('changed rolling ellipsoid and opposite parallel',j,result,flush=True);save()
                if result['peak']<value-1.e-9 and (best is None or result['peak']<best[0]):best=(result['peak'],z,j)
            if best is None:break
            value,x,j=best;post.append((value,j,x.copy()))
            hit=[testset[int(np.argmin(abs(checktime-t)))][0] for t,_ in stream[j]['tested']['arg']]
            freshrows=np.vstack([check[i] for _,i in stream[j]['tested']['arg']])
            trainset.extend(dataset(freshrows,np.asarray(hit)))
    del trainset,testset
    if post:
        fine=np.vstack([oldgrid,ext,law.grid((49,51),.561),np.vstack([check[i] for _,j,_ in post for _,i in stream[j]['tested']['arg']])])
        ft=np.unique(np.r_[np.arange(0,435.01,.5),.999755859375,.9998779296875])
        # Stream the fine true jets once. Keep only extrema per candidate.
        ranked=sorted(post,key=lambda a:a[0]);xs=[zero]+[z for _,_,z in ranked]
        vals=[dict(lower=1.e30,upper=-1.e30,arg=[None,None]) for z in xs]
        for t,frame in dataset(fine,ft):
            for z,out in zip(xs,vals):
                local=price([(t,frame)],z,r)
                for j,k in enumerate(('lower','upper')):
                    improves=local[k]<out[k] if j==0 else local[k]>out[k]
                    if improves:
                        out[k]=local[k];out['arg'][j]=local['arg'][j]
        for out in vals:out['peak']=max(1-out['lower'],out['upper']-1)
        report['fine_parent']=vals[0]
        winners=[]
        for (_,j,z),out in zip(ranked,vals[1:]):
            stream[j]['fine']=out
            if out['peak']<vals[0]['peak']-1.e-9:winners.append((out['peak'],j,z))
        if winners:
            _,j,z=min(winners,key=lambda a:a[0]);report['selected']=j
            np.savez_compressed(o/PAR,coefficients=z,unit=UNIT,nodes=NODES,axes=AXES,base_control_sha=sh,base_run=HARM_RUN,base_zip=HARM_ZIP,clock=tau,choice=j,radius=np.array([cap.numerator,10*cap.denominator],dtype=np.int64))
    report['finished']=True;save();print('retained full physical support split',report['selected'],flush=True)
if __name__=='__main__':main()
