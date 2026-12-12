"""Two different rolling radii from the actual two projective tangent balls at each old raw torus cell."""
import numpy as np
import two_sided_projective_contact as contact

projective=contact.projective


def pole_cover(world,t):
    j,b=contact.parent.at(t,world.knots)
    c=((1-b)*world.pole[j]+b*world.pole[j+1])/contact.DEN
    factor=((1-b)*world.amp[j]+b*world.amp[j+1])/contact.DEN
    r=float(world.radius)
    box=contact.normal_cover(world.K,world.tk,world.den,t,world.A,world.at,world.basis,world.sub)
    x,n,d,V=box;cn=np.linalg.norm(c);global_g=projective.safe_scale(V,c)
    if cn==0.:
        return n,np.minimum(1.,d/r),np.full(len(n),factor),np.full(len(n),factor)
    length=np.linalg.norm(x,axis=1);e=n@c;f=np.sum(x*n,axis=1);z=x@c;osc=np.minimum(2.,d/r)
    e0=np.maximum(-cn,e-cn*osc);e1=np.minimum(cn,e+cn*osc)
    rad=np.minimum(length+d,np.max(np.linalg.norm(V,axis=1)))
    f0=np.maximum(-rad,f-d-length*osc);f1=np.minimum(rad,f+d+length*osc)
    z0=np.maximum(z-cn*d,np.min(V@c));z1=np.minimum(z+cn*d,np.max(V@c))
    wl=1.+z0;wu=1.+z1;W=1.+np.max(V@c)
    if np.min(wl)<=0:raise ArithmeticError('lost projective denominator')
    mn=np.minimum.reduce([e0*f0,e0*f1,e1*f0,e1*f1])
    u2=1.+2*mn+cn*cn*contact.nearest_zero_square(f0,f1)
    beta=.5*(np.sqrt(4*wu+(rad*cn)**2)+rad*cn)
    norm_lo=np.sqrt(np.maximum(u2,(wl/beta)**2))
    ordered=W*beta**2/norm_lo
    gauges=[]
    for sign in (1,-1):
        ea,eb=(e0,e1) if sign>0 else (-e1,-e0)
        k0=z0+r*ea;k1=z1+r*eb
        R2=rad**2+2*r*(f1 if sign>0 else -f0)
        a=1+2*k1+cn*cn*R2
        off2=np.maximum(0.,cn*cn*(R2+r*r)-contact.nearest_zero_square(k0,k1))
        lam=.5*(a+1+np.hypot(a-1,2*np.sqrt(off2)))
        gauges.append(np.minimum(global_g,np.minimum(ordered,wu*lam/norm_lo)))
    m=contact.mix(t)
    source_scale=factor*((1-m)*global_g+m*max(np.max(g) for g in gauges))
    U=n+f[:,None]*c
    uq=np.linalg.norm(U,axis=1);center=U/uq[:,None]
    delta=osc+cn*(d+length*osc)
    xi=np.minimum(1.,2*delta/(uq+norm_lo))
    return center,xi,source_scale/gauges[0],source_scale/gauges[1]


def inherited(world,t,first,ft,matrix_law,mt,matrix_unit,matrix_basis):
    n,xi,rp,rm=pole_cover(world,t)
    i,b=contact.parent.at(t,ft);u,v=((1-b)*first[i]+b*first[i+1])/world.unit
    j,b=contact.parent.at(t,mt);p=((1-b)*matrix_law[j]+b*matrix_law[j+1])/matrix_unit
    A=np.tensordot(p[1:],matrix_basis,axes=1)
    # All stages keep the same material normal. Collapse the two supports before computing the new radii.
    D=A+2*p[0]*v*np.eye(3);a=u*p[0];l,L=np.linalg.eigvalsh(D)[[0,-1]]
    z=np.einsum('ij,ij->i',n@D,n)
    f0=np.maximum(l,z-(L-l)*xi);f1=np.minimum(L,z+(L-l)*xi)
    newp=a*rp-L+.5*f0;newm=a*rm+l-.5*f1
    # The previously proved uniform tube remains an independent bound on these same actual feet.
    return n,xi,np.maximum(1.,newp),np.maximum(1.,newm)


def gauge(local,A):
    n,xi,rp,rm=local;l,L=np.linalg.eigvalsh(A)[[0,-1]]
    f=np.einsum('ij,ij->i',n@A,n)
    lo=np.maximum(l,f-(L-l)*xi);hi=np.minimum(L,f+(L-l)*xi)
    return max(np.max((1+L-.5*lo)/rp),np.max((1-l+.5*hi)/rm))


def master_floor(local,A,t):
    l,L=np.linalg.eigvalsh(A)[[0,-1]];uniform=1+max(L-.5*l,.5*L-l);w=contact.mix(t)
    return (1-w)*uniform+w*gauge(local,A)


def add_local(A,local,k,rows,rhs,basis):
    n,xi,rp,rm=local
    l,L=np.linalg.eigvalsh(A)[[0,-1]]
    f=np.einsum('ij,ij->i',n@A,n)
    # Two sufficient support planes per sign enclose n^T A n on the actual normal cap.
    # Keep the tighter plane at the current iterate, then recompute the exact maximum for every true trial.
    lo1=f-(L-l)*xi;hi1=f+(L-l)*xi
    score_plus=(1+L-.5*np.maximum(l,lo1))/rp
    score_minus=(1-l+.5*np.minimum(L,hi1))/rm
    candidates=[]
    for sign,score in [(1,score_plus),(-1,score_minus)]:
        ii=np.argsort(-score)[:k]
        values=np.einsum('bi,kij,bj->bk',n[ii],basis,n[ii])
        for j,p in enumerate(ii):
            if sign==1:
                if l>=lo1[p]:row=np.r_[-rp[p],np.zeros(6),-.5,1.,0.]
                else:row=np.r_[-rp[p],-.5*values[j],-.5*xi[p],1+.5*xi[p],0.]
            else:
                if L<=hi1[p]:row=np.r_[-rm[p],np.zeros(6),-1.,.5,0.]
                else:row=np.r_[-rm[p],.5*values[j],-1.-.5*xi[p],.5*xi[p],0.]
            candidates.append(row)
    rows.extend(candidates);rhs.extend([-1.]*len(candidates))
