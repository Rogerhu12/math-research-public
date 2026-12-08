"""Nonconformal genuine world maps on the B1 torus.

Each real log-affinity is symmetric and trace-free. The geometric similarity
guarantees from the original body are exact, while the finite harmonic
responses in this driver are numerical and audited on independent true grids.
"""
from fractions import Fraction
from pathlib import Path
import json,time
import numpy as np
from scipy import linalg
from flint import ctx
import r940_resolve_both_marked_harmonic_periods_on_the_two_actual_end_images_of_the_continuously_thick_corrected_torus as h
B=np.array([np.diag([1.,-1.,0.])/np.sqrt(2),np.diag([1.,1.,-2.])/np.sqrt(6)]+[(np.eye(3)[i,:,None]*np.eye(3)[j,None,:]+np.eye(3)[j,:,None]*np.eye(3)[i,None,:])/np.sqrt(2) for i,j in ((0,1),(0,2),(1,2))])
def matrix(z):return linalg.expm(np.einsum('i,ijk->jk',z,B))
def logcoeff(A):
    w,U=linalg.eigh(A.T@A);S=(U*(np.log(w)/2))@U.T;S-=np.eye(3)*(np.trace(S)/3)
    return np.einsum('aij,ij->a',B,S)
def gram(T):
    g=T@T.swapaxes(1,2);d=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    return np.stack([g[:,1,1],-g[:,0,1],g[:,0,0]],axis=1)/d[:,None],d
def normalized(M):return M/np.sqrt(np.linalg.det(M))
def objective(V,L):
    V=L@normalized(V)@L.T
    return np.array([(V[0,0]-V[1,1])/2,V[0,1]])
def projection(T,A,p,dims,mat,inv,load):
    T=T@A.T;co,J=gram(T)
    P=h.solve(co,p,*dims);X,Y=mat;f=X@P.reshape(-1,2)+[1,0];g=Y@P.reshape(-1,2)+[0,1]
    D=np.stack([f,g],axis=1)
    W=(T.swapaxes(1,2)@np.linalg.solve(T@T.swapaxes(1,2),D))
    G=W.swapaxes(1,2)@W;V=np.einsum('p,pij->ij',J,G)/len(p);N=np.cross(T[:,0],T[:,1])/J[:,None]
    if not load:return V,None,P
    cols=[]
    for b in B:
        tr=np.trace(b)-np.einsum('pi,ij,pj->p',N,b,N)
        dV=np.einsum('p,pij->ij',J,(tr[:,None,None]*G-2*(W.swapaxes(1,2)@b@W)))/len(p)
        Z=inv@((dV-.5*np.trace(np.linalg.solve(V,dV))*V)/np.sqrt(np.linalg.det(V)))@inv.T
        cols.append([(Z[0,0]-Z[1,1])/2,Z[0,1]])
    return V,np.array(cols).T,P
def body(m,z,t,p):
    w=h.dom.Map(m,z['controls'],z['labels'],t)
    mats=h.pieces(w)
    return np.concatenate([h.physical(w,mats,q)[:,1:] for q in np.array_split(p,(len(p)+1535)//1536)])
def main():
    tic=time.monotonic();ctx.prec=128;m=h.first.driver.World()
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    p=h.grid(199,109,(.319,.739));ph=h.grid(269,151,(.741,.141))
    dims=(48,28);mh=h.derivative_matrices(ph,60,32);mt=h.derivative_matrices(p,*dims)
    pts=np.concatenate((p,ph));training=[];coeff=[];A=np.eye(3);target=target_h=None
    Z=np.zeros(5);fd=None
    for k in range(17):
        full=body(m,z,Fraction(k,16),pts);u,v=full[:len(p)],full[len(p):]
        if k==0:
            V,_,_=projection(u,A,p,dims,mt,None,False);target=normalized(V)
            V,_,_=projection(v,A,ph,(60,32),mh,None,False);target_h=normalized(V)
            L=np.linalg.inv(np.linalg.cholesky(target));Lh=np.linalg.inv(np.linalg.cholesky(target_h))
        base=projection(v,np.eye(3),ph,(60,32),mh,None,False)[0]
        start=objective(base,Lh);history=[]
        for it in range(4):
            V,bank,_=projection(u,A,p,dims,mt,L,True);val=objective(V,L)
            ss=linalg.svdvals(bank);history.append([float(np.linalg.norm(val)),ss.tolist()])
            if k==8 and it==0:
                direction=np.array([.3,-.1,.21,.49,-.32]);eps=8.e-6;vp=[]
                for sg in (-1,1):
                    E=matrix(sg*eps*direction);V2=projection(u,E@A,p,dims,mt,None,False)[0]
                    vp.append(objective(V2,L))
                fd=float(np.max(abs((vp[1]-vp[0])/(2*eps)-bank@direction)))
            if np.linalg.norm(val)<2.e-10:break
            step=-(bank.T@np.linalg.solve(bank@bank.T+np.eye(2)*1e-10,val))
            step*=min(1.,.012/(np.linalg.norm(step)+1e-30))
            A=matrix(logcoeff(matrix(step)@A))
        Z=logcoeff(A);coeff.append(Z);V,_,_=projection(v,A,ph,(60,32),mh,None,False);err=objective(V,Lh)
        ss=linalg.svdvals(A);gamma=max(1.,1/ss[-1],ss[0]/ss[-1]**2)
        training.append(dict(t=k/16,before=start.tolist(),after=err.tolist(),true_trial_gap=float(np.linalg.det(V)-1),gamma=gamma,singular=ss.tolist(),steps=history))
        print('NEW ACTUAL AFFINE PHASE',k,training[-1],flush=True)
    held=[]
    for k in range(16):
        t=Fraction(2*k+1,32);v=body(m,z,t,ph);A=matrix((coeff[k]+coeff[k+1])/2)
        V=projection(v,A,ph,(60,32),mh,None,False)[0];before=projection(v,np.eye(3),ph,(60,32),mh,None,False)[0]
        held.append(dict(t=float(t),before=objective(before,Lh).tolist(),after=objective(V,Lh).tolist(),trial_gap=float(np.linalg.det(V)-1)))
        print('INDEPENDENT INTERPOLATED PHASE',held[-1],flush=True)
    q=dict(knots=len(coeff),independent=len(held),max_raw=max(np.linalg.norm(x['before']) for x in training+held),max_knot=max(np.linalg.norm(x['after']) for x in training),
           max_midpoint=max(np.linalg.norm(x['after']) for x in held),end=np.linalg.norm(training[-1]['after']),min_stress_sigma=min(y[1][-1] for x in training for y in x['steps']),
           largest_geometry_multiplier=max(x['gamma'] for x in training),full_true_stress_FD=fd,seconds=time.monotonic()-tic)
    np.savez_compressed('continuous-symmetric-tracefree-log-affinities-and-both-harmonic-period-targets.npz',coef=coeff,basis=B,Htrain=target,Hheld=target_h)
    Path('nonconformal-physical-period-continuation-of-the-thick-torus.json').write_text(json.dumps(dict(summary=q,train=training,midpoints=held)))
    print('RESULT '+json.dumps(q,separators=(',',':')),flush=True)
if __name__=='__main__':main()
