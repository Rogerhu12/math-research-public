"""R796 full-time complete-head solve with the signed two-jet shape Hessian."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, cg
import bent_spindle_cap_flare_normal as old
import bent_spindle_cap_flare_fields as field

fixed,transformed,clock,stats,dot=old.fixed,old.transformed,old.clock,old.stats,old.dot
far_constraints,objective=old.far_constraints,old.objective
ref=old.ref


def stress_at(tables,base,coeff,floor,par):
    # Half of the exact second derivative of ||g-I||_F^2 from the quadratic tensor diff.
    # This R791 displacement is linear in its physical coefficients. All additional waist
    # moment stresses are included. Hessians of auxiliary nonsmooth penalties are omitted
    # from this trial model; every signed trial is evaluated in the original nonlinear objective.
    k=len(coeff)
    blocks=np.zeros((3,k,k));scores=[];saved=[]
    for (B,weight,_,groups),f0 in zip(tables,base):
        F=field.apply(f0,B,coeff,floor,False)[0]
        va,vb=F[:,1],F[:,2]
        aa=dot(va,va)-1.;ab=dot(va,vb);bb=dot(vb,vb)-1.
        scores.append(aa*aa+2*ab*ab+bb*bb);saved.append((aa,ab,bb))
    losses=np.concatenate(scores);npeak=min(len(losses),par["gram_peak_count"])
    use=np.argpartition(losses,len(losses)-npeak)[-npeak:]
    extra=np.zeros(len(losses));extra[use]=par["gram_peak_weight"]**2/npeak
    start=0
    for ((B,w,pos,groups),f0,(aa,ab,bb)) in zip(tables,base,saved):
        weights=2*(w*w+extra[start:start+len(B)]);start+=len(B)
        harmonic=np.zeros((len(B),3))
        if groups:
            ww=2*par["waist_moment_weight"]**2/len(groups)
            for station,ids,projection in groups:
                tensor=np.stack((aa[ids],ab[ids],bb[ids]),axis=1)
                harmonic[ids]+=ww*(projection.T@(projection@tensor))
        for j in range(0,len(B),par["jac_chunk"]):
            ix=slice(j,j+par["jac_chunk"])
            D=field.apply(f0[ix],B[ix],coeff,floor,True)[1]
            c11=weights[ix]*aa[ix]+harmonic[ix,0]
            c12=weights[ix]*ab[ix]+harmonic[ix,1]
            c22=weights[ix]*bb[ix]+harmonic[ix,2]
            for a in range(3):
                P,Q=D[:,1,:,a],D[:,2,:,a]
                blocks[a]+=P.T@(c11[:,None]*P+c12[:,None]*Q)+Q.T@(c12[:,None]*P+c22[:,None]*Q)
    return .5*(blocks+blocks.transpose(0,2,1))


def ritz_model(total,stress,dimension,budget):
    return ref.stress_ritz_model(total, stress, dimension, budget)


def shape_step(tables,values,W,Z,par):
    return ref.compressed_shape_step(LinearOperator, cg, field, old, ritz_model, stress_at, tables, values, W, Z, par)
