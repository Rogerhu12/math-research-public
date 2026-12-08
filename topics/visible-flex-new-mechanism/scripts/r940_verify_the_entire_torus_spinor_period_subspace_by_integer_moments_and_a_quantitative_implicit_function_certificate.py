"""Independently prove or bound a nearby true root of all spatial period quadrics."""
import json
import pathlib
import time
from fractions import Fraction
import numpy as np
from scipy.linalg import solve_triangular
from flint import arb,fmpz_mat,ctx
import r940_enclose_the_actual_low_fourier_moments_of_a_biquintic_torus_and_its_two_registered_generating_curves_in_integer_matrices as moment
import r940_construct_one_material_spinor_subspace_with_zero_torus_harmonic_periods_and_zero_integrals_on_two_real_generating_curves as algebra
import r940_continue_quaternionic_dirac_eigenspaces_on_the_actual_periodic_torus_with_a_shared_density_and_six_world_periods as parent
ctx.prec=160
V=2**76;G=2**82;BQ=2**42


def quant(x,scale):
    return np.asarray([int(round(float(z)*scale)) for z in x.ravel()],dtype=object).reshape(x.shape)


def down_or_up(x,up):
    a=float(x)
    for _ in range(10):
        if (arb(a)>=x if up else arb(a)<=x):return a
        a=np.nextafter(a,np.inf if up else -np.inf)
    raise ArithmeticError('direct float endpoint')


def main():
    start=time.monotonic();fn=lambda name:next(pathlib.Path('.').rglob(name))
    d=np.load(fn('one-all-time-period-neutral-spin-space-and-two-full-physical-torus-motions.npz'))
    P=parent.lift.body.control(np.load(fn('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))['J'][0])
    T=moment.T;q=moment.shape_matrix_integers(P,parent.lift.body.D,6,4)
    U=quant(d['space'],V)
    n,dim=U.shape;N=n//4;idx=U.reshape(N,4,dim)
    first=U[:,0].copy();first[0]-=V
    if any(first):raise ArithmeticError('initial column must be precisely the constant quaternion')
    E=np.eye(4);mul=algebra.spin.mul;conj=algebra.spin.conj
    t=mul(mul(conj(E)[:,None,None],E[1:][None,:,None]),E[None,None])[...,1:].astype(int)
    qnorm=0;sg=[]
    for l in range(4):
        for z in range(3):
            S=q[l,z];cr=np.sum(S*S)
            for i in range(4):
                for j in range(4):
                    for c,g in enumerate(t[i,z,j]):
                        if g:sg.append((l,z,i,j,c,int(g)));qnorm+=cr
    rows=[(k,i,j) for k in range(12) for i in range(dim) for j in range(max(1,i),dim)]
    def assemble(U):
        idx=U.reshape(N,4,dim);mu=np.zeros((12,N,4,dim),dtype=object)
        for l,z,i,j,c,sign in sg:
            mu[3*l+c,:,i,:]+=sign*(q[l,z]@idx[:,j,:])
        mu=mu.reshape(12,n,dim)
        vals=[U.T@mu[k] for k in range(12)]
        res=np.array([vals[k][i,j] for k,i,j in rows],dtype=object)
        return mu,res
    original_U=U.copy();pre=[]
    for step in range(2):
        mu,res=assemble(U);a=np.asarray(mu/(T*V),dtype=float);f=np.asarray(res/(T*V*V),dtype=float)
        pre.append(float(np.linalg.norm(f)))
        if np.linalg.norm(f)<5e-15:break
        J=np.zeros((len(rows),dim-1,n))
        for z,(l,i,j) in enumerate(rows):
            if i:J[z,i-1]+=a[l,:,j]
            J[z,j-1]+=a[l,:,i]
        J=J.reshape(len(rows),-1)
        # Only supplies a closer dyadic starting point. The root certificate
        # below is independent of the accuracy of this floating prediction.
        dz=J.T@np.linalg.solve(J@J.T,-f)
        U[:,1:]+=quant(dz.reshape(dim-1,n).T,V)
    mu,resid=assemble(U);distance=arb(int(np.sum((U-original_U)**2))).sqrt()/V
    # Every nominal nonzero Jacobian block is one of only 12*dim vectors.
    # Assemble their exact integer Gram once, then reuse it in each overlapping row pair.
    flat=mu.transpose(0,2,1).reshape(12*dim,n)
    dense=fmpz_mat(flat.tolist());table=dense*dense.transpose()
    tags=[]
    for k,i,j in rows:
        b=[]
        if i:b.append((i,k*dim+j))
        if j:b.append((j,k*dim+i))
        tags.append(b)
    rows_n=len(tags);den=(T*V)**2
    g=np.empty((rows_n,rows_n),dtype=object)
    for i,bi in enumerate(tags):
        for j,bj in enumerate(tags[:i+1]):
            v=sum(int(table[a,b]) for p,a in bi for q,b in bj if p==q)
            g[i,j]=v;g[j,i]=v
    gf=np.asarray(g/den,dtype=float);val=np.linalg.eigvalsh(gf)
    Frob=(arb(int(np.sum(U*U))).sqrt()/V)
    errors=arb(n)/T
    gamma=arb(int(np.sum(resid*resid))).sqrt()/(T*V**2)+arb(rows_n).sqrt()*Frob**2*errors
    knorm=arb(int(qnorm)).sqrt()/T+arb(12).sqrt()*errors
    result=dict(dimension=dim,preconditioned_residuals=pre,center_shift_upper=down_or_up(distance,True),quadratic_constraints=rows_n,matrix_error_per_entry=down_or_up(arb(1)/T,True),
        residual_upper=down_or_up(gamma,True),quadratic_norm_upper=down_or_up(knorm,True),
        nominal_gram_spectrum=[float(val[0]),float(val[-1])],positive=False)
    if val[0]>0:
        s=Fraction(int(np.floor(np.sqrt(val[0])*.80*2**40)),2**40)
        g0=np.array([((2*int(a)*G+den)//(2*den)) for a in g.ravel()],dtype=object).reshape(g.shape)
        # s is dyadic; pick G large enough that the diagonal shift is exact.
        scaled=s*s*G
        if scaled.denominator!=1:raise ArithmeticError('increase the Gram quantization for this small eigenscale')
        for i in range(rows_n):g0[i,i]-=int(scaled)
        lower=np.linalg.cholesky(gf-float(s*s)*np.eye(rows_n))
        b=quant(solve_triangular(lower,np.eye(rows_n),lower=True),BQ)
        bm=fmpz_mat(b.tolist());gm=fmpz_mat(g0.tolist());sp=bm*gm*bm.transpose()
        bmass=np.sum(abs(b),axis=1);bt=sum(bmass)
        gs=[int(sp[i,i])-sum(abs(int(sp[i,j])) for j in range(rows_n) if j!=i)
            -int(bmass[i]*bt) for i in range(rows_n)]
        mine=min(gs);sig=arb(s.numerator)/s.denominator-2*arb(12).sqrt()*errors*Frob
        result.update(gershgorin_numerator=str(mine),gershgorin_denominator=str(BQ*BQ*G),
            true_differential_singular_lower=down_or_up(sig,False),scalar_factors=[s.numerator,s.denominator])
        if mine>0 and sig>0 and 4*knorm*gamma<sig*sig:
            width=2*gamma/sig
            result.update(positive=True,nearby_space_Frobenius_radius=down_or_up(width+distance+arb(n*dim)/(2*V),True),
                contraction_upper=down_or_up(4*knorm*gamma/(sig*sig),True))
    result['seconds']=time.monotonic()-start
    with open('directed-integer-period-space-nearby-root.json','w') as f:json.dump(result,f,sort_keys=True)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
