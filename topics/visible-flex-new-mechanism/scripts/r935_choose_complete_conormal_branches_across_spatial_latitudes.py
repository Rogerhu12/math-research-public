"""Choose the conormal signs on genuine complete rings of one periodic Hermite chain."""
import numpy as np
from scipy.interpolate import BPoly
from r935_shared_cartesian_hermite_field_for_cauchy_circle_data import make_controls


def signs_for_chain(bank,field,indices,offers):
    """Minimize the integrated squared displacement derivatives of the finite interpolant.

    Offers contain the true targets and valid latitude ids for one global sign.
    A sign stays constant at every angle on its ring. The shared spatial interpolation
    connects consecutive choices without imposing an unverified Cauchy identity between rings.
    """
    if len(offers)!=2 or len(indices)<2:
        raise ValueError('two genuine branches and a connected radial chain are required')
    count=len(indices)
    coeff=[];allowed=[];signed=[]
    for _,values,rec,ids,_ in offers:
        coeff.append(make_controls(bank,values,field,indices))
        allowed.append(np.isin(indices,ids))
        signed.append(rec['branch'])
    # Six exact Gauss abscissas per cell integrate the degree-ten polynomials in
    # either variable for this particular tensor-product finite field in real arithmetic.
    q,w=np.polynomial.legendre.leggauss(6)
    delta=2*np.pi/field.count
    angles=(delta*np.arange(field.count)[:,None]+delta*(1+q[None,:])/2).ravel()
    wa=np.tile(w*delta/2,field.count)
    sets=[[a(angles) for a in field.interpolants(co)] for co in coeff]
    old=np.zeros((len(angles),3,3))
    states=[[-1]]+[list(np.flatnonzero(np.asarray(allowed)[:,i])) for i in range(count)]+[[-1]]
    if any(not len(s) for s in states):
        raise ValueError('a proposed mixed ring has neither allowable full-circle sign')
    path={-1:(0.,[])}
    tables=[];unit=np.eye(6).reshape(2,3,6)
    for j,(lo,hi) in enumerate(zip(field.knots[:-1],field.knots[1:],strict=True)):
        h=hi-lo
        rad=BPoly.from_derivatives([lo,hi],unit)
        yy=lo+(1+q)*h/2
        W=w*h/2
        # The positive fixed weights concern this preconditioner. Final shape is
        # selected by actual metric, reach proxies and complete physical replay.
        R=[rad(yy,nu=i) for i in range(3)]
        table={};new={}
        for left in states[j]:
            a=old if left<0 else sets[left][j-1]
            for right in states[j+1]:
                b=old if right<0 else sets[right][j]
                ab=np.concatenate((a,b),axis=1);cost=0.
                for penalty,matrix in zip((1.,.25,.0625),R,strict=True):
                    z=np.einsum('zk,pkc->zpc',matrix,ab)
                    cost+=penalty*np.einsum('i,j,ijc,ijc',W,wa,z,z)
                cost=float(cost)
                if not np.isfinite(cost):raise ArithmeticError('nonfinite complete Hermite bend cost')
                table[str((int(left),int(right)))]=cost
                val=path[left][0]+cost
                if right not in new or val<new[right][0]:
                    new[right]=(val,path[left][1]+([int(right)] if right>=0 else []))
        path=new;tables.append(table)
    cost,which=path[-1];first=offers[0][1]
    target=[a.copy() for a in first];ids=target[7]
    for k,ix in enumerate(indices):
        actual=np.flatnonzero(ids==ix)
        if len(actual)!=1:raise ValueError('requested ring does not have a complete conormal')
        m=actual[0];src=offers[which[k]][1]
        if not np.array_equal(ids,src[7]):raise ValueError('different sets of strict rings')
        for col in (2,3,5,8):
            target[col][m]=src[col][m]
    all_uniform={}
    for sign in (0,1):
        if np.all(allowed[sign]):
            ports=[-1]+[sign]*count+[-1]
            all_uniform[str(signed[sign])]=sum(t[str((a,b))] for t,a,b in zip(tables,ports[:-1],ports[1:],strict=True))
    actual_signs=[int(signed[i]) for i in which]
    return tuple(target),dict(branch='minimum finite Hermite bending cost',physical_sign_at_each_selected_ring=actual_signs,
         cost=cost,full_two_sign_tables=tables,uniform_sign_costs=all_uniform,
         zero_both_ends_for_displacement_and_two_radial_derivatives=True)
