"""Full-amplitude paired cap steps using the exact edgewise infinitesimal-bending midpoint identity."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from scipy.spatial import ConvexHull,distance
import clarabel
import r940_construct_a_positive_common_overlay_of_the_two_actual_enclosed_cap_disks_and_solve_their_barycentric_metric_defect as base
def state(z):
    obj=base.Trial.__new__(base.Trial);obj.tri=z['triangles'];obj.grad=z['paired_material_grad'];obj.l=z['material_l']
    obj.base=z['initial_shapes'];obj.fix=z['fixed_collar'];obj.n=len(obj.base[0]);obj.free=np.tile(~np.isin(np.arange(obj.n),obj.fix),2).repeat(3)
    ed={}
    for f,t in enumerate(obj.tri):
        for a,b in zip(t,np.roll(t,-1)):ed.setdefault(tuple(sorted((a,b))),[]).append(f)
    obj.nei=np.array([[*f,*e] for e,f in ed.items() if len(f)==2]);obj.hard=[]
    q=np.linspace(0,base.g.PERIOD,128,endpoint=False);w=base.g.rim_width(q)[0]
    for t in [1.,.02]:
        scene=base.g.Body(t);obj.hard.append(np.concatenate([scene.eval(q,y*w)[0] for y in [0,.5,1]]))
    return obj
def forms(X,tr,grad,freeidx):
    n=len(grad)
    F=[base.frames(x,tr,grad) for x in X];C=(base.fundamental(F[0])+base.fundamental(F[1]))/2
    L=np.linalg.cholesky(C);D=[np.linalg.solve(L,f) for f in F]
    A=(D[0]+D[1])/2;B=(D[1]-D[0])/2;Q=np.linalg.solve(L,grad.transpose(0,2,1)).transpose(0,2,1)
    S=A@B.transpose(0,2,1)+B@A.transpose(0,2,1)
    ix=3*tr[:,:,None]+np.arange(3);nxyz=3*len(X[0]); rr=np.broadcast_to(np.arange(n)[:,None,None],ix.shape).ravel()
    def mat(val):return sparse.coo_matrix((val.ravel(),(rr,ix.ravel())),shape=(n,nxyz)).tocsc()[:,freeidx]
    def sym(T,i,j):return mat(Q[:,:,i,None]*T[:,j,None,:]+Q[:,:,j,None]*T[:,i,None,:])
    MM=[[sym(T,i,j) for i,j in [(0,0),(1,1),(0,1)]] for T in (A,B)]
    return S,MM,F,mat
def makeprog(model,X,rho,trust):
    tr=model.tri;vfree=~np.isin(np.arange(model.n),model.fix);freeidx=vfree.repeat(3);nvar=int(freeidx.sum());K=len(tr)
    S,(SD,MD),frames,mat=forms(X,tr,model.grad,freeidx)
    A=[];b=[];cones=[]
    def push(D,c,cone):
        A.append(D);b.append(np.asarray(c).ravel());cones.extend(cone)
    # s >= 0, giving a real sufficient all-face result whenever a completed solve attains s=0.
    push(sparse.csr_matrix(([-1.],([0],[nvar])),shape=(1,nvar+1)),[0.],[clarabel.NonnegativeConeT(1)])
    def grouped(arrs,cs,dim):
        stacked=sparse.vstack(arrs,format='csr');num=len(cs[0]);perm=np.arange(dim*num).reshape(dim,num).T.ravel()
        return stacked[perm],np.stack(cs,axis=1).ravel()
    for sig in (-1,1):
        f=[rho*u+sig*v for u,v in zip(MD,SD)];d0=rho+sig*S[:,0,0];d1=rho+sig*S[:,1,1];d2=sig*S[:,0,1]
        mats=[-(f[0]+f[1])/2,-(f[0]-f[1])/2,-f[2]];cs=[(d0+d1)/2,(d0-d1)/2,d2]
        arr=[]
        for j,row in enumerate(mats):arr.append(sparse.hstack((row,-np.ones((K,1)) if j==0 else sparse.csc_matrix((K,1))),format='csr'))
        a,v=grouped(arr,cs,3);push(a,v,[clarabel.SecondOrderConeT(3)]*K)
    # Metric distortion bound per true face for both states, valid for every scalar fraction of the proposed step.
    for frame in frames:
        LL=np.linalg.cholesky(base.fundamental(frame));Q=np.linalg.solve(LL,model.grad.transpose(0,2,1)).transpose(0,2,1)
        mats=[sparse.csc_matrix((K,nvar+1))];cs=[np.full(K,trust)]
        for i in range(2):
            for j in range(3):
                E=np.zeros((K,3,3));E[:,:,j]=Q[:,:,i]
                mats.append(sparse.hstack((mat(E),sparse.csc_matrix((K,1)))));cs.append(np.zeros(K))
        a,v=grouped(mats,cs,7);push(a,v,[clarabel.SecondOrderConeT(7)]*K)
    # A global 0.24 displacement box in Euclidean norm at every free material vertex.
    nv=nvar//3;I=sparse.eye(nvar,format='csr');m=[sparse.csr_matrix((nv,nvar+1))]
    cs=[np.full(nv,.24)]
    for j in range(3):m.append(sparse.hstack((I[j::3],sparse.csc_matrix((nv,1)))));cs.append(np.zeros(nv))
    a,v=grouped(m,cs,4);push(a,v,[clarabel.SecondOrderConeT(4)]*nv)
    AA=sparse.vstack(A,format='csc');bb=np.concatenate(b);q=np.r_[np.zeros(nvar),1.]
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=120;settings.time_limit=60.;settings.max_threads=1
    settings.tol_feas=2e-8;settings.tol_gap_abs=2e-8;settings.tol_gap_rel=2e-8
    solver=clarabel.DefaultSolver(sparse.csc_matrix((nvar+1,nvar+1)),q,AA,bb,cones,settings)
    sol=solver.solve();z=np.asarray(sol.x);v=np.zeros((model.n,3));v[vfree]=z[:-1].reshape(-1,3)
    return v,dict(status=str(sol.status),slack=float(z[-1]),program_rows=AA.shape[0],iterations=sol.iterations,
                  finite_epsilon_upper_from_reported_slack=rho+max(0.,float(z[-1]))/(1-trust)**2,stationarity=float(np.max(abs(AA.T@np.asarray(sol.z)+q))),eq=float(np.max(abs(AA@z+np.asarray(sol.s)-bb))))
def stress(x,model):
    ed=base.edges(model.tri);i,j=ed.T;A=(x[0]+x[1])/2;B=(x[1]-x[0])/2
    a=A[i]-A[j];b=B[i]-B[j];den=np.maximum(1e-11,np.sum(a*a+b*b,axis=1))
    rhs=-2*np.sum(a*b,axis=1)/den
    val=2*a/den[:,None];dim=3*model.n;cols=np.stack((3*i[:,None]+np.arange(3),3*j[:,None]+np.arange(3)),axis=1)
    rows=np.broadcast_to(np.arange(len(i))[:,None,None],cols.shape)
    mat=sparse.coo_matrix((np.stack((val,-val),axis=1).ravel(),(rows.ravel(),cols.ravel())),shape=(len(i),dim)).tocsc()
    free=~np.isin(np.arange(model.n),model.fix).repeat(3);active=~(np.isin(i,model.fix)&np.isin(j,model.fix))
    D=mat[active][:,free];b=rhs[active];s=lsmr(D,b,atol=1e-11,btol=1e-11,maxiter=2400);w=b-D@s[0]
    # Every displacement in the 0.24 Euclidean ball also has coordinatewise sup norm <=0.24.
    budget=np.linalg.norm(D.T@w,1)*.24;bound=(float(b@w)-budget)/max(np.linalg.norm(w,1),1e-12)
    return dict(edges=len(rhs),active=len(b),projected_linf=float(abs(w).max()),force_residual_linf=float(abs(D.T@w).max()),
                bounded_midpoint_edge_lower_float=float(max(0,bound)),unconstrained_iterations=s[2]),w
def main(out,restore):
    st=time.perf_counter();z=np.load(restore/'coupled-initial-and-terminal-complete-cap-disks.npz')
    m=state(z);weights=np.array([1,1.4,.8,2.6,12.]);x=z['X'].copy()
    ob=m.evaluate(x,weights,False)[1];start=ob;trace=[];stress0,w=stress(x,m)
    np.savez_compressed(out/'original-fixed-midpoint-signed-edge-force.npz',omega=w)
    for step in range(4):
        rho=max(.15,ob['optimal_two_state_error']-.035)
        v,rep=makeprog(m,x,rho,.45);notes=[];accepted=False
        for h in [1,.6,.3,.15,.075,.0375]:
            y=x+np.stack((-h*v,h*v));_,r,_,_=m.evaluate(y,weights,False);notes.append((h,r))
            # Guard both full measured diameter and nonlocal signed ball penetration at both states.
            geom=all(n[2]<=max(.002,o[2])+.003 and n[1]<=max(1.,o[1])*1.03+1e-7 for o,n in zip(ob['metrics'],r['metrics']))
            if (r['optimal_two_state_error']<ob['optimal_two_state_error']-2e-8 and geom
                    and r['metrics'][0][3]<=max(10.,ob['metrics'][0][3])+1e-7):
                x=y;ob=r;accepted=True;break
        trace.append(dict(proposal=rep,target=rho,trial=notes,accepted=accepted))
        if not accepted:break
    stress1,w1=stress(x,m)
    np.savez_compressed(out/'fixed-midpoint-final-complete-cap-pair-and-stress.npz',X=x,tri=m.tri,material_l=m.l,
                        fixed_collar=m.fix,omega=w1,delta=(x[1]-x[0])/2,midpoint=(x[1]+x[0])/2)
    res=dict(start=start,final=ob,actual_attempts=trace,first_stress=stress0,last_stress=stress1,seconds=time.perf_counter()-st)
    (out/'summary.json').write_text(json.dumps(res,indent=2)+'\n')
    print('MIDPOINT_TRUE_CAP',json.dumps(res),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]),Path(sys.argv[2]))
