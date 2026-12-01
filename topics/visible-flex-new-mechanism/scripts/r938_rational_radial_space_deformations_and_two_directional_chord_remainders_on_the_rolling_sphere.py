"""Localized rational radial changes of the entire rolling sphere, including both short-chord rules."""
from fractions import Fraction
import numpy as np
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import compose,prod
from r938_local_normal_compression_of_the_translating_sphere_and_its_two_short_chord_moments import temporal
from r938_spatial_and_short_chord_derivatives_through_all_retained_transverse_fourier_shears import subset


def jet(Y,center,radius):
    z=(Y.copy());z[:,0]-=center;z/=radius
    den=sum(prod(z[:,:,i],z[:,:,i]) for i in range(3));den[:,0]+=1.
    v=den[:,0];inv=compose(den,1/v,-1/v**2,2/v**3)
    return radius*np.stack([prod(z[:,:,i],inv) for i in range(3)],axis=2)


def derivative(z,V):
    a=1+(z*z).sum(axis=1)
    return V/a[:,None]-2*((z*V).sum(axis=1)/a**2)[:,None]*z


def chord(z,v,h,r):
    # Secant and quadratic remainder divided by h and h^2 respectively.
    # No subtraction of close physical positions, including on very short rows.
    a=1+(z*z).sum(axis=1);b=2*(z*v).sum(axis=1);d=(v*v).sum(axis=1)
    newz=z+h[:,None]*v;end=1+(newz*newz).sum(axis=1)
    numerator=a[:,None]*v-b[:,None]*z
    U=r*(numerator-(h*d)[:,None]*z)/(a*end)[:,None]
    M=-r*((a*d)[:,None]*z+(b+h*d)[:,None]*numerator)/(a*a*end)[:,None]
    return U,M


def columns(mesh,Y,ms,s):
    c=np.asarray(s['center']);r=float(s['radius'])
    i,j=mesh.short.starts,mesh.short.ends
    z=(Y[i,0]-c)/r;q=(Y[j,0]-c)/r
    h=np.asarray([a[-1] for a in mesh.short.edges],float)
    tables=[]
    for m in ms:
        v=m[:,0]/r
        U,F=chord(z,v,h,r);_,B=chord(q,-v,h,r)
        tables.append(np.stack((U,derivative(z,m[:,1])+F,derivative(q,m[:,2])+B),axis=1))
    return jet(Y,c,r),tables


def applied(mesh,t,body,group):
    Y,ms=body;out=Y.copy();sm=[v.copy() for v in ms]
    for s in group:
        a=s['coefficient']*temporal(t,s)
        if a==0:continue
        E,K=columns(mesh,Y,ms,s);out+=a*E
        for z,k in zip(sm,K,strict=True):z+=a*k
    return out,sm


def rows(mesh,t,body,packet,group,tau,count):
    m,(Y,ms),p=subset(mesh,body,packet,count)
    _,N,G,directions,eig,principal,curv,balls=p
    parts=[]
    for s in group:
        w=temporal(t,s)
        if w:
            B,D=columns(m,Y,ms,s);parts.append((w*B,[w*x for x in D]))
        else:parts.append((np.zeros_like(Y),[np.zeros_like(x) for x in ms]))
    B=np.stack([v for v,_ in parts],axis=2)
    D=[np.stack([d[k] for _,d in parts],axis=2) for k in range(len(ms))]
    cut=[];dual=np.linalg.solve(G,Y[:,1:3])
    for j in (0,1):
        for i in np.argsort(-abs(eig[:,j]-1.))[:count]:
            v=directions[i,:,j];d=np.einsum('a,akd->kd',v,B[i,1:3])
            a=eig[i,j]-1.;cut.append((0,abs(a),2*np.sign(a)*(d@(v@Y[i,1:3]))))
        for i in np.argsort(-abs(curv[:,j]))[:count]:
            v=principal[i,:,j];k=curv[i,j]
            a=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
            dT=np.einsum('a,akd->kd',v,B[i,1:3])
            dH=np.einsum('a,akd->kd',a,B[i,3:])-np.einsum('a,akd->kd',dual[i]@(a@Y[i,3:]),B[i,1:3])
            dk=dH@N[i]-2*k*(dT@(v@Y[i,1:3]))
            cut.append((1,tau*abs(k),tau*np.sign(k)*dk))
    directed={(a,b) for _,x,y,_ in balls for a,b in ((x,y),(y,x))}
    for i,j in sorted(directed):
        pair=m.short.index.get((i,j))
        if pair is None:
            u=Y[j,0]-Y[i,0];du=B[j,0]-B[i,0];args=[(u,u,du,du)]
        else:
            z=pair[0];side=1 if m.short.starts[z]==i else 2
            args=[(a[z,0],a[z,side],b[z,0],b[z,side]) for a,b in zip(ms,D,strict=True)]
        for u,f,du,df in args:
            den=u@u
            if den<=0:continue
            proj=f@N[i];score=2*tau*abs(proj)/den
            d=(df-np.einsum('a,akd->kd',dual[i]@f,B[i,1:3]))@N[i]
            cut.append((2,score,(2*tau*np.sign(proj)*d-2*score*(du@u))/den))
    return cut


def terminal_weight(s):
    c=Fraction(s['phase']);r=Fraction(s['time_radius'])
    if c==1:return Fraction(1)
    u=(1-c)/r
    return max(Fraction(0),1-u*u)**3


def proof(parent,groups):
    e=sum((abs(Fraction(s['coefficient']))*Fraction(s['radius'])*terminal_weight(s)/2
           for g in groups for s in g),Fraction(0))
    L=[sum((abs(Fraction(s['coefficient'])) for s in g),Fraction(0)) for g in groups]
    D=Fraction(parent['initial_diameter_upper']);a=Fraction(parent['material_lower'])-e;b=Fraction(parent['image_lower'])-e
    return dict(initial_diameter_upper=str(D),terminal_displacement_from_fourteen_upper=str(e),material_lower=str(a),
        image_lower=str(b),new_ambient_group_lipschitz_bounds=list(map(str,L)),
        all_new_ambient_maps_globally_bilipschitz=all(v<1 for v in L),material_proved=a>=3*D/10,image_proved=b>0)


def descriptors(mesh,t,Y,packet,row,family,visit,radii,time_width):
    labels=([row['gram_peak'][0]],[row['curvature'][1]],row['balls'][1:3])[family]
    table={tuple(l):i for i,l in enumerate(mesh.labels)};group=[]
    # Opposite displacements of the center permit new second-derivative changes,
    # even when a centered isotropic field has zero Hessian at its own center.
    for number,label in enumerate(labels):
        i=table[tuple(label)];n=packet[1][i];v=Y[i,1];v=v/np.linalg.norm(v)
        r=radii[(visit+number+family)%len(radii)]
        w=min(time_width,.8*t,.8*(1-t)) if t<1. else min(time_width,.8)
        if not w>0.:continue
        for offset in (np.zeros(3),.64*n,-.64*n,.64*v):
            group.append(dict(center=(Y[i,0]+r*offset).tolist(),radius=r,phase=t,time_radius=w,
                material_label=list(label),family=family,coefficient=0.))
    return group
