"""Positive harmonic coordinates on the three whole physical disks with the altered initial cap."""
import os
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from matplotlib.tri import Triangulation
from r940_factor_the_physical_disk_area_registration_into_two_positive_conditional_integrals import coords,radius,metrics
from r940_evaluate_the_complete_new_initial_cap_with_two_oblique_physical_planes import Inclined
from r940_vary_the_complete_initial_cap_and_both_physical_return_disks_in_one_common_tensor_fit import Base
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import jet

PI=np.pi
def cross2(p,q):return p[:,0]*q[:,1]-p[:,1]*q[:,0]
def norm(x):return np.linalg.norm(x,axis=1)

def mesh(n,m):
    t=np.repeat(np.arange(1,n+1)/n,m)
    a=np.tile(2*PI*np.arange(m)/m,n)
    r=np.r_[0.,t];theta=np.r_[0.,a]
    P=np.column_stack([r*np.cos(theta),r*np.sin(theta)])
    j=np.arange(m);jp=(j+1)%m
    T=[np.column_stack([0*j,1+j,1+jp])]
    for i in range(1,n):
        a=1+(i-1)*m+j;b=1+(i-1)*m+jp
        c=a+m;d=b+m
        if i%2:T.extend([np.column_stack((a,c,d)),np.column_stack((a,d,b))])
        else:T.extend([np.column_stack((a,c,b)),np.column_stack((c,d,b))])
    return r,theta,P,np.concatenate(T)

def flatten(X,r,a,T,clock):
    n=len(X);rows=[];cols=[];weights=[]
    for i in range(3):
        j,k=T[:,(i+1)%3],T[:,(i+2)%3];i=T[:,i]
        u=X[j]-X[i];v=X[k]-X[i];d=norm(u);e=norm(v)
        tan=norm(np.cross(u,v))/(d*e+np.sum(u*v,axis=1))
        for f,w in [(j,tan/d),(k,tan/e)]:
            rows.extend([i,i]);cols.extend([i,f]);weights.extend([w,-w])
    L=coo_matrix((np.concatenate(weights),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    inside=np.flatnonzero(r<1);rim=np.flatnonzero(r==1)
    uv=np.empty((n,2))
    uv[rim]=np.column_stack([np.cos(clock),np.sin(clock)])
    uv[inside]=spsolve(L[inside][:,inside],-L[inside][:,rim]@uv[rim])
    orient=cross2(uv[T[:,1]]-uv[T[:,0]],uv[T[:,2]]-uv[T[:,0]])
    if np.min(orient)<=0:raise ArithmeticError(('nonpositive harmonic triangle',orient.min()))
    return uv,float(orient.min())

def true_forms(obj,P,T,U,xy):
    tri=Triangulation(U[:,0],U[:,1],triangles=T)
    ii=tri.get_trifinder()(xy[:,0],xy[:,1])
    if np.any(ii<0):raise ArithmeticError('test point outside the common polygon')
    faces=T[ii];A=U[faces[:,0]];B=U[faces[:,1]]-A;C=U[faces[:,2]]-A
    den=cross2(B,C)
    inv=np.stack([C[:,1],-C[:,0],-B[:,1],B[:,0]],axis=1).reshape(-1,2,2)/den[:,None,None]
    shift=np.einsum('iab,ib->ia',inv,xy-A)
    from0=P[faces[:,0]]
    dp=np.stack([P[faces[:,1]]-from0,P[faces[:,2]]-from0],axis=2)
    at=from0+np.einsum('iab,ib->ia',dp,shift)
    inv=np.einsum('iab,ibc->iac',dp,inv)
    r=norm(at);a=np.arctan2(at[:,1],at[:,0])
    if r.min()<1.e-8:raise ArithmeticError('test hit polar coordinate center')
    dr=(np.cos(a)[:,None]*inv[:,0,:]+np.sin(a)[:,None]*inv[:,1,:])
    da=(-np.sin(a)[:,None]*inv[:,0,:]+np.cos(a)[:,None]*inv[:,1,:])/r[:,None]
    col=metrics(obj,r,a)
    return np.stack([col[0]*dr[:,j,None]+col[1]*da[:,j,None] for j in range(2)],axis=1),r

def main():
    n=int(os.environ['RINGS']);m=4*n
    r,a,P,T=mesh(n,m)
    s,v,_=coords(r,a)
    objs=[Inclined(1400),Base(.83,.9294921875),Base(.66,.9091796875)]
    X=[o.surface(o.axis(s,v))[0] for o in objs]
    rim=np.flatnonzero(r==1)
    ell=norm(np.roll(X[0][rim],-1,axis=0)-X[0][rim])
    arc=np.r_[0.,np.cumsum(ell[:-1])]*(2*PI/ell.sum())
    rows=[]
    for kind,clock in [('polar',a[rim]),('arc',arc)]:
        # Fill the common convex polygon strictly inside its outer chords.
        nt=6300;angle=(np.arange(nt)+.435)*2.399963229728653
        tr=.999*np.sqrt((np.arange(nt)+.23)/nt)
        xy=np.column_stack((tr*np.cos(angle),tr*np.sin(angle)))
        charts=[flatten(x,r,a,T,clock) for x in X]
        forms=[true_forms(o,P,T,uv,xy) for o,(uv,_) in zip(objs,charts)]
        ref=forms[0][0]
        E0=np.sum(ref[:,0]**2,axis=1);F0=np.sum(ref[:,0]*ref[:,1],axis=1)
        A0=norm(np.cross(ref[:,0],ref[:,1]))
        prices=[]
        for (ds,f),(_,sign) in zip(forms,charts):
            E=np.sum(ds[:,0]**2,axis=1);F=np.sum(ds[:,0]*ds[:,1],axis=1);G=np.sum(ds[:,1]**2,axis=1)
            x=E/E0-1;w=(F-E*F0/E0)/A0;z=(G-2*F*F0/E0+E*(F0/E0)**2)*E0/A0**2-1
            err=(np.abs(x+z)+np.hypot(x-z,2*w))/2
            ratios=norm(np.cross(ds[:,0],ds[:,1]))/A0
            prices.append(dict(relative_q=np.quantile(err,[.5,.9,.99,1.]).tolist(),
               rms=float(np.sqrt(np.average(x*x+2*w*w+z*z,weights=A0))),
               signed_area_min=sign,area_ratio_q=np.quantile(ratios,[0,.1,.5,.9,1.]).tolist(),
               true_area=float(PI*np.mean(norm(np.cross(ds[:,0],ds[:,1])))),initial_belt_range=[float(f.min()),float(f.max())]))
        out=dict(rings=n,vertices=len(P),triangles=len(T),clock=kind,c=objs[0].c,prices=prices)
        rows.append(out);print('THREE_TRUE_HARMONIC_DISKS',json.dumps(out),flush=True)
    Path('positive-harmonic-disks.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':
    main()
