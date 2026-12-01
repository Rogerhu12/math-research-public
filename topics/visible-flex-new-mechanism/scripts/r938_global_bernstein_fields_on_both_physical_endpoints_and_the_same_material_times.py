"""Whole-cube Cartesian controls of the selectable coherent endpoint and its time path."""
from fractions import Fraction
from math import comb
import numpy as np
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import prod

def basis_1d(x,degree):
    d=np.asarray(x,dtype=float)*.5
    d[:,0]+=.5
    one=np.zeros_like(d);one[:,0]=1.
    powers=[one];complements=[one]
    for _ in range(degree):
        powers.append(prod(powers[-1],d));complements.append(prod(complements[-1],one-d))
    return [comb(degree,j)*prod(powers[j],complements[degree-j]) for j in range(degree+1)]

def bernstein(material,degree=3):
    A,B,C=[basis_1d(v,degree) for v in np.moveaxis(material,2,0)]
    return np.stack([prod(prod(a,b),c) for a in A for b in B for c in C],axis=2)

def clock(s,degree=3):
    if not 0.<=s<=1.:raise ValueError('parameter outside the full path')
    # The two endpoint blocks have independent physical values at s=0 and s=1.
    b=[comb(degree,j)*s**j*(1.-s)**(degree-j) for j in range(degree+1)]
    return np.asarray(b)

def extra(coeff,s):
    return np.einsum('i,ijd->jd',clock(s,len(coeff)-1),coeff,optimize=True)

def physical(current,Y,C,s):
    return Y+C@extra(current,s)

def metric(changed_reference,Y):
    G=changed_reference[:,1:3]@changed_reference[:,1:3].transpose(0,2,1)
    W=np.linalg.inv(np.linalg.cholesky(G))
    scaled=W@Y[:,1:3];R=scaled@scaled.transpose(0,2,1)
    vals=np.linalg.eigvalsh(R)
    A=abs(vals-1.);i,j=np.unravel_index(np.argmax(A),A.shape)
    component=abs(R-np.eye(2)[None])
    site,k,l=np.unravel_index(np.argmax(component),component.shape)
    return dict(maximum_operator_error=float(A[i,j]),gram_site=int(i),eigenvalues=vals[i].tolist(),
        least_eigenvalue=float(vals[:,0].min()),least_site=int(np.argmin(vals[:,0])),
        greatest_component=float(component[site,k,l]),component_site=int(site),component_indices=[int(k),int(l)]),W

RADIUS=1/64
PAIRS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))

def patch_centers(donor,maximum):
    from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
    source=donor['selected']+donor['independent']
    if not source:raise ValueError('the observed physical source labels are missing')
    compact=sorted((r for r in source if r['physical_time']==0.),key=lambda r:-r['curvature'][0])
    priority=[r['curvature'][1] for r in compact]
    for r in sorted(source,key=lambda row:-row['curvature'][0]):priority.extend((r['curvature'][1],r['minimum'][0]))
    priority.extend(r['gram_peak'][0] for r in sorted(source,key=lambda row:-row['operator']))
    labs=[];centers=[];q=Fraction.from_float
    for label in priority:
        p=chart([tuple(label)])[0,0]
        if any(sum((q(float(x))-q(float(y)))**2 for x,y in zip(p,c,strict=True))<=(2*q(RADIUS))**2 for c in centers):continue
        labs.append(list(label));centers.append(p.copy())
        if len(centers)==maximum:break
    if not centers:raise ValueError('no physical patch could be recovered')
    return labs,np.array(centers)

def physical_basis(material,centers):
    broad=bernstein(material,3);one=np.zeros_like(material[:,:,0]);one[:,0]=1.
    local=[]
    for c in centers:
        D=[(v-c[j]*one)/RADIUS for j,v in enumerate(np.moveaxis(material,2,0))]
        z=sum(prod(v,v) for v in D);h=one-z;h[h[:,0]<=0.]=0.
        h2=prod(h,h);w=prod(h2,h2)
        local.extend(prod(w,prod(D[j],D[k])) for j,k in PAIRS)
    return np.concatenate((broad,np.stack(local,axis=2)),axis=2)
