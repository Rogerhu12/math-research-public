"""Price a genuinely regular squared-distance datum on the complete initial stereographic disk.

The hard open surface fixes its value, gradient and Hessian. All free
functions are local smooth functions in the bounded-condition initial chart.
The value psi must remain positive even in a relaxed gradient search.
"""
from pathlib import Path
import sys,json
import cvxpy as cp
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.signal import resample
import harmonic as h
from harmonic import surf,cap
RHO=.955

def psi(r):
    val=h.mul(r,r);val[:,0]-=RHO**2;return h.root(val)
def price(base,ops,c,ref):
    z=base+ops.apply(c);grad=np.linalg.norm(z[:,1:3],axis=1)
    excess=grad-.99996
    score=np.maximum(excess,.051-z[:,0]);i=int(score.argmax())
    return z,score,dict(min_psi=float(min(z[:,0])),max_gradient=float(max(grad)),
        minimum_support_square=float(min(RHO**2+z[:,0]**2*(1-grad**2))),maximum_violation=float(max(score)),
        largest_location=ref.table[i,:3].tolist(),largest_part=int(ref.labels[i]))
def exchange(ref,base,ops,xi,dA):
    c=np.zeros(ops.dim);samples=set();rows=[]
    pxz=xi[:,0];x,z=pxz.T
    bucket=ref.labels*10000+np.floor((x+1)*18).astype(int)*48+np.floor((z+1)*18).astype(int)
    order=np.argsort(bucket,kind='stable');sects=np.split(order,np.flatnonzero(np.diff(bucket[order]))+1)
    # Physical normal derivatives across the lower edge are exact, so keeping
    # the coefficients finite and smooth is meaningful throughout this price.
    ws=dA/max(np.sum(dA),1.e-12);H=sp.eye(ops.dim,format='csc')*1.e-6
    for i,scale in ((0,.05),(1,1),(2,1),(3,.012),(4,.024),(5,.012)):
        o=ops.op[i];H+=o.T@o.multiply((scale*ws)[:,None])
    L=np.linalg.cholesky(H.toarray()).T
    for it in range(22):
        field,score,row=price(base,ops,c,ref);rows.append(row)
        print('REGULAR_MATERIAL_SUPPORT',json.dumps(dict(iteration=it,**row)),flush=True)
        if row['maximum_violation']<=0:return True,c,rows
        near=[int(b[np.argmax(score[b])]) for b in sects if max(score[b])>-.00008]
        ids=sorted(near,key=lambda i:score[i],reverse=True)[:420];samples.update(ids)
        ids=np.array(sorted(samples))
        v=cp.Variable(ops.dim);eta=cp.Variable(nonneg=True)
        O,X,Y=[a[ids] for a in ops.op[:3]];u,g,k=base[ids,:3].T
        cones=cp.SOC(np.ones(len(ids))*(.99992+eta),cp.vstack((g+X@v,k+Y@v)),axis=0)
        problem=cp.Problem(cp.Minimize(eta+2.e-9*cp.sum_squares(L@v)),[cones,u+O@v>=.052])
        problem.solve(solver=cp.CLARABEL,max_iter=170,tol_gap_abs=2.e-9,tol_feas=2.e-9)
        row.update(solver=str(problem.status),active=len(ids))
        if v.value is None:return False,c,rows
        c=np.array(v.value);row['slack']=float(eta.value)
        np.savez_compressed('out/regular-support-exchange-'+str(it)+'.npz',coeff=c,active=ids,centers=ops.cen)
        if it>=4 and row['slack']>.001 and abs(row['maximum_violation']-rows[-2]['maximum_violation'])<2.e-7:break
    return False,c,rows

def equation(J,K):
    a,p,q,xx,xy,yy=J.T
    w=np.sqrt(RHO**2+a*a*(1-p*p-q*q));r=np.sqrt(RHO**2+a*a)
    b0=(a*xx+p*p-1)/w;b1=(a*xy+p*q)/w;b2=(a*yy+q*q-1)/w
    g=(b0*b2-b1*b1-K)*r/w
    mean=(b0+b2)/2;gap=np.sqrt((b0-b2)**2/4+b1*b1+1.e-27)
    return np.column_stack((g,mean-gap,mean+gap))
def optimize(ref,base,o,c,dA):
    B=ref.table[:,12:15];K=B[:,0]*B[:,2]-B[:,1]**2
    ids=np.flatnonzero(ref.mask);C=[x[ids] for x in o.op];tag=ref.labels[ids]
    w=np.sqrt(len(ids)/(4*np.bincount(tag)[tag]));records=[]
    for it in range(5):
        J,score,support=price(base,o,c,ref);U=equation(J,K)
        if np.any(~np.isfinite(U)):break
        z=U[ids].copy();z[:,1:]=np.sign(z[:,1:])*np.maximum(abs(z[:,1:])-1.04685,0)*.35
        us=J[ids];M=[sp.csr_matrix((len(ids),len(c))) for _ in range(3)]
        for j in range(6):
            trial=us.astype(complex);trial[:,j]+=1j*1.e-19
            d=equation(trial,K[ids]).imag/1.e-19
            for k in range(3):M[k]+=C[j].multiply((w*d[:,k]*(1 if k==0 else .35*(abs(z[:,k])>0)))[:,None])
        A=sp.vstack(M,format='csr');res=(z*w[:,None]).T.ravel()
        H=A.T@A+sp.diags(1.e-4+3.e-5*np.asarray(A.power(2).sum(axis=0)).ravel(),format='csr')
        dc=spsolve(H.tocsc(),-A.T@res);best=None
        start=float(np.max(abs(U[:,0])));peak=float(np.max(abs(U[:,1:])))
        row=dict(it=it,frame_source=start,curvature=peak,actual_support=support);records.append(row)
        for scale in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            d=c+scale*dc;T,sc,_=price(base,o,d,ref)
            if min(T[:,0])<=.03 or max(np.linalg.norm(T[:,1:3],axis=1))>=1:continue
            v=equation(T,K);q=v[ids].copy();q[:,1:]=.35*np.sign(q[:,1:])*np.maximum(abs(q[:,1:])-1.04685,0)
            if np.linalg.norm(q*w[:,None])>=np.linalg.norm(res):continue
            if max(abs(v[:,0]))>start*1.001 or np.max(abs(v[:,1:]))>max(1.0471,peak+.0005):continue
            best=d;row['accepted']=scale;break
        if best is None:break
        c=best
    return c,records

def main(t):
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(t)
    j,xi,r0,_=h.reference_fields(ref,None,'reference');b=h.Boundary(ref.raw[0],ref.hard.j)
    old=resample(ref.raw[0],len(ref.hard.j),axis=0);rh,_=h.stereographic(ref.hard.j);ro,_=h.stereographic(old)
    jets=b.rim_decomposition(psi(rh)-psi(ro));mask,lift=b.lifts(xi,[jets],True);base=psi(r0)+lift[0]
    area,meta=h.weights(xi,b);o=h.Basis(xi,mask,.115,b);ok,c,prices=exchange(ref,base,o,xi,area)
    report=dict(phase=t,working_chart=meta,finite_sites=len(ref.table),basis=o.dim,feasible=ok,prices=prices)
    (out/'material-chart-report.json').write_text(json.dumps(report,indent=2))
    if not ok:return
    c,steps=optimize(ref,base,o,c,area);J,unused,support=price(base,o,c,ref)
    rr=h.mul(J,J);rr[:,0]+=RHO**2;r=h.root(rr)
    np.savez_compressed(out/'complete-regular-initialization.npz',coeff=c,centers=o.cen,squared_radius_two_jet=rr,
        support=RHO**2+J[:,0]**2*(1-np.sum(J[:,1:3]**2,axis=1)),labels=ref.labels)
    report.update(final_support=support,scalar_steps=steps)
    (out/'material-chart-report.json').write_text(json.dumps(report,indent=2))
    for hard in (False,True):
        result=h.harmonic(ref,j,xi,r0,r,b,area,.115,hard,'0p1-'+str(int(hard)),phase=t)
        report['physical-'+str(hard)]=result
        (out/'material-chart-report.json').write_text(json.dumps(report,indent=2))
        print('REGULAR_SUPPORT_REAL_WORLD',json.dumps(result),flush=True)
if __name__=='__main__':main(float(sys.argv[1]))
