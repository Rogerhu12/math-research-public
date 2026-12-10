"""Mode-block high-precision preconditioning for the complete compact physical Jacobian.

Arb supplies inverse block midpoints only as a numerical preconditioner. Every
Krylov product, every reported complete linear residual and every nonlinear
acceptance is evaluated with the full extended-precision physical equations.
No ball-matrix call here certifies the nonlinear cap or the full PDE inverse.

The public API used is documented at:
https://python-flint.readthedocs.io/en/stable/arb_mat.html
https://python-flint.readthedocs.io/en/stable/arb.html
"""
import time
import numpy as np
from scipy.linalg import lstsq
from flint import arb,arb_mat,ctx

LD=np.longdouble


def norm(v):
    return np.sqrt(np.sum(v*v,dtype=LD))


def exact_binary(x):
    x=LD(x)
    if not np.isfinite(x):raise ArithmeticError("nonfinite physical Jacobian entry")
    if not x:return arb(0)
    fraction,exponent=np.frexp(x)
    bits=np.finfo(LD).nmant+1
    mantissa=int(np.ldexp(fraction,bits))
    return arb((mantissa,int(exponent)-bits))


def midpoint(x):
    if not x.is_finite():raise ArithmeticError("nonfinite inverse-block enclosure")
    return LD(x.mid().str(45,radius=False))


def blocks_for(size,N):
    if (size-1)%N:raise ValueError("inconsistent complete mode blocks")
    count=(size-1)//N
    if count<2:raise ValueError("the amplitude mode is absent")
    result=[]
    for mode in range(count):
        ids=np.arange(mode*N,(mode+1)*N)
        if mode==1:ids=np.r_[ids,size-1]
        result.append(ids)
    joined=np.concatenate(result)
    if len(joined)!=size or not np.array_equal(np.sort(joined),np.arange(size)):
        raise ArithmeticError("the mode/beta/pole partition is not complete")
    return result


def inverse_blocks(A,N,precisions=(192,288,416),regularizations=("0","1e-28","1e-22")):
    blocks=[];records=[]
    oldprec=ctx.prec
    try:
        for number,ids in enumerate(blocks_for(len(A),N)):
            a=A[np.ix_(ids,ids)].copy()
            began=time.monotonic();success=False;attempts=[]
            for regularization in regularizations:
                value=LD(regularization)
                b=a+value*np.eye(len(a),dtype=LD)
                for precision in precisions:
                    ctx.prec=precision
                    try:
                        matrix=arb_mat(len(ids),len(ids),[exact_binary(x) for x in b.ravel()])
                        inverse=matrix.inv()
                        R=np.array([midpoint(x) for x in inverse.entries()],dtype=LD).reshape(b.shape)
                        # This diagnostic is for the literal rounded inverse applied
                        # to the actual extended matrix, not for its enclosing ball.
                        left=a@R-np.eye(len(a),dtype=LD)
                        right=R@a-np.eye(len(a),dtype=LD)
                        residual=max(np.sum(abs(left),axis=1).max(),np.sum(abs(right),axis=1).max())
                        record={"precision":precision,"regularization":regularization,
                                "actual_block_inverse_residual":str(residual),
                                "largest_inverse_entry":str(abs(R).max())}
                        attempts.append(record)
                        if np.isfinite(R).all() and np.isfinite(residual):
                            blocks.append((ids,R));success=True;break
                    except Exception as error:
                        attempts.append({"precision":precision,"regularization":regularization,"failure":str(error)})
                if success:break
            row={"mode":number,"size":len(ids),"seconds":time.monotonic()-began,"attempts":attempts,"formed":success}
            records.append(row)
            if not success:raise ArithmeticError(("no finite inverse preconditioner",row))
    finally:ctx.prec=oldprec
    return blocks,records


def apply_blocks(blocks,v):
    result=np.empty_like(v)
    for ids,R in blocks:result[ids]=R@v[ids]
    return result


def complete_mode_block_step(J,v,N,restart=32,cycles=5,linear_tolerance="1e-10"):
    """Return one complete-equation proposal and its actual residual history."""
    if np.finfo(LD).nmant<112:raise ArithmeticError("113 real mantissa bits required")
    began=time.monotonic()
    J=np.asarray(J,dtype=LD);v=np.asarray(v,dtype=LD)
    n=len(v)
    rows=np.maximum(abs(J).max(axis=1),LD("1e-280"))
    A=J/rows[:,None]
    columns=np.maximum(abs(A).max(axis=0),LD("1e-280"))
    A/=columns[None,:]
    b=-v/rows
    blocks,details=inverse_blocks(A,N)
    u=np.zeros(n,dtype=LD)
    nv=max(norm(v),LD("1e-280"));nb=max(norm(b),LD("1e-280"))
    best=(LD(1),u.copy())
    history=[]
    threshold=LD(linear_tolerance)
    for cycle in range(cycles):
        residual=b-A@u;beta=norm(residual)
        if not np.isfinite(beta):break
        if beta<np.finfo(LD).tiny:break
        V=np.zeros((restart+1,n),dtype=LD)
        Z=np.zeros((restart,n),dtype=LD)
        H=np.zeros((restart+1,restart),dtype=LD)
        V[0]=residual/beta
        latest=u.copy()
        for k in range(restart):
            Z[k]=apply_blocks(blocks,V[k])
            w=A@Z[k]
            if not np.isfinite(w).all():
                history.append({"cycle":cycle,"step":k,"failure":"nonfinite full preconditioned product"})
                break
            # Two complete modified Gram-Schmidt passes in extended arithmetic.
            for repeat in range(2):
                for j in range(k+1):
                    h=np.sum(V[j]*w,dtype=LD)
                    H[j,k]+=h;w-=h*V[j]
            hn=norm(w);H[k+1,k]=hn
            if hn>0:V[k+1]=w/hn
            # The small coefficient problem only proposes a combination. The
            # complete physical residual below decides its actual quality.
            small=H[:k+2,:k+1]
            hscale=max(abs(small).max(),beta,LD("1e-280"))
            rhs=np.zeros(k+2);rhs[0]=float(beta/hscale)
            coefficient,_,rank,_=lstsq(np.asarray(small/hscale,float),rhs,
                cond=1e-14,lapack_driver="gelsy",check_finite=True)
            latest=u+coefficient.astype(LD)@Z[:k+1]
            if (k+1)%4==0 or hn==0 or k+1==restart:
                step=latest/columns
                physical=norm(J@step+v)/nv
                balanced=norm(b-A@latest)/nb
                row={"cycle":cycle,"step":k+1,"small_rank":int(rank),
                     "physical_relative":str(physical),"balanced_relative":str(balanced),
                     "arnoldi_tail":str(hn)}
                history.append(row)
                if np.isfinite(physical) and physical<best[0]:best=(physical,latest.copy())
                if physical<threshold:
                    report={"method":"complete-mode-block-extended-Krylov","converged_linear":True,
                            "physical_relative":str(physical),"blocks":details,"history":history,
                            "seconds":time.monotonic()-began,
                            "scope":"numerical preconditioned proposal; all complete physical rows retained"}
                    return step,report
            if hn==0:break
        u=latest
        if not np.isfinite(u).all():break
    final=best[1]/columns
    report={"method":"complete-mode-block-extended-Krylov","converged_linear":bool(best[0]<threshold),
            "physical_relative":str(best[0]),"blocks":details,"history":history,
            "seconds":time.monotonic()-began,
            "scope":"numerical preconditioned proposal; all complete physical rows retained"}
    return final,report
