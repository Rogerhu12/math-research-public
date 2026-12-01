"""An actual end-map affine in a 3 by 3 increment, with independent center fitting and physical rows."""
from itertools import product
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,total,up
from r938_whole_image_circumradii_from_oriented_integer_normal_triangles import center_fit
from r938_simultaneous_upper_and_lower_gram_supports_for_four_cubic_cartesian_controls import weights


def terminal_table_maps(table,arcs):
    # The new field is G+Bq, where B starts with (F0,G-F0). The complete
    # physical field (G+Bq)K is therefore represented by qK plus K twice.
    n,k,_=table.shape
    factors=np.clip((np.arange(n)-(n-1-3*arcs))/(3*arcs),0.,1.)
    factors=factors*factors*(3-2*factors)
    maps=np.zeros((n,k,3,9))
    for a,b in product(range(3),repeat=2):
        i=3*a+b
        maps[:,:,b,i]=factors[:,None]*table[-1,:,a]
        maps[:,a,b,i]+=factors
        maps[:,3+a,b,i]+=factors
    return maps


def affine_proposal(table,gram,physical,peaks,V,z,limit,arcs,rad_weight):
    maps=terminal_table_maps(table,arcs);row=[];rhs=[];z=np.asarray(z)
    X=(V.lo+V.hi)/2
    r=max(np.linalg.norm(X-z,axis=1))
    # Variables: K(9), change of center(3), four physical epigraphs, radius/r.
    def support(k,val,d):
        a=np.zeros(17);a[:9]=d/peaks[k];a[12+k]=-1.
        row.append(a);rhs.append(-val/peaks[k])
    for val,e,side,J,origin in gram:
        d=np.einsum('hij,hijk->k',J,maps[3*e:3*e+4])
        support(0 if side==1 else 3,val-float(np.sum(J*origin)),d)
    for k,val,e,h,J in physical:
        if k not in (1,2):continue
        d=np.einsum('h,ij,hijk->k',weights(h),J,maps[3*e:3*e+4])
        support(k,val,d)
    def radius_planes(K,dz,count):
        gap=X+X@K-z-dz
        dist=np.linalg.norm(gap,axis=1)
        for i in np.argsort(-dist)[:count]:
            if not dist[i]:continue
            u=gap[i]/dist[i];row0=np.zeros(17)
            row0[:9]=np.outer(X[i],u).ravel()/r
            row0[9:12]=-u/r;row0[16]=-1.
            row.append(row0);rhs.append(float(-u@(X[i]-z)/r))
    radius_planes(np.zeros((3,3)),np.zeros(3),48)
    bounds=[(-limit,limit)]*9+[(-.1,.1)]*3+[(0.,1.03)]*4+[(0.,1.03)]
    cost=np.r_[np.zeros(12),1.,.42,.52,.38,rad_weight];meta=[]
    for _ in range(5):
        sol=linprog(cost,A_ub=np.asarray(row),b_ub=np.asarray(rhs),bounds=bounds,method='highs')
        if not sol.success:return None,None,dict(status=int(sol.status),message=sol.message,iterations=meta)
        K=sol.x[:9].reshape(3,3);dz=sol.x[9:12];R=float(sol.x[16])
        actual=float(np.max(np.linalg.norm(X+X@K-z-dz,axis=1))/r)
        meta.append(dict(predicted_radius_ratio=R,observed_outer_vertex_ratio=actual,rows=len(row)))
        if actual<=R+1.e-7:break
        radius_planes(K,dz,18)
    d=np.einsum('...k,k->...',maps,K.ravel())
    return d,K,dict(iterations=meta,center=(z+dz).tolist(),predicted=np.asarray(sol.x[12:16]*peaks).tolist())


def affine_radius_upper(V,K,oldq,newq,d0,d1):
    # Compare the rounded, stored end controls to the exact affine transform
    # of the previously stored controls. Subtract any common translation.
    Q=Box(np.asarray(oldq));T=Box(np.asarray(K));exact=Q+sum(Q[:,a,None]*T[a,None,:] for a in range(3))
    extra=np.zeros_like(oldq);extra[:3]=K;extra[3:6]=K
    delta=Box(np.asarray(newq))-exact-extra
    def s(i,j):return sum((Fraction(float(z)) for z in delta[i:j].abs().hi.flat),Fraction(0))
    # Constants at row 6 drop under translation in the circumradius.
    error=Fraction(d0)*s(0,3)+(Fraction(d0)+Fraction(d1))*s(3,6)+2*s(7,None)
    out=V+sum(V[:,a,None]*T[a,None,:] for a in range(3))
    z=center_fit(.5*(out.lo+out.hi))
    radius=Fraction(float(up(np.sqrt(total((out-z).sq(),axis=1).hi.max()))))+error
    pad=float(up(float(error)))
    outer=out+Box(-pad,pad)
    return outer,z,dict(upper=str(radius),rounding_modulo_translation=str(error),center=z.tolist(),
                        outer_vertices_relative_to_one_common_translation=True)
