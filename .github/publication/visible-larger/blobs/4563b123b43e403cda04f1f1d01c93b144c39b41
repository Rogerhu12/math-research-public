"""Five real spherical arcs and an exact-polynomial allocation on the full six-waypoint hull."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from continuous_dwell_material_jets import (Jet,jet,sin,cos,tanh,acos,sqrt,dot,add,scale,
                                            pick,clipclock,stable_positive)

R=.17
ANCHORS=(0,5,2,3)
QUAD,WEIGHT=leggauss(16)
QUAD=(1+QUAD)/2;WEIGHT=WEIGHT/2


def sphere(phi,yaw):
    return [cos(phi),sin(phi)*cos(yaw),sin(phi)*sin(yaw)]


def vertices(g):
    t,x,y,h,k=g;z=0*t
    return [[1+z,z,z],sphere(np.pi/4+x,t+h),[z,cos(t),sin(t)],
            [z,cos(t),-sin(t)],sphere(3*np.pi/4+y,-t+k),[z-1,z,z]]


def arc_frames(V):
    out=[]
    for A,B in zip(V,V[1:]):
        co=dot(A,B);d=acos(co)
        if np.any(d.v.real<=.005) or np.any(d.v.real>=2.1):
            raise ArithmeticError("the actual rational spherical arc is degenerate")
        sd=sin(d)
        E=[(b-co*a)/sd for a,b in zip(A,B)]
        k=sd/(1+co)
        out.append((A,E,B,d,k))
    return out


def reserved(V,arcs,step=None):
    mass=jet(0.);G=[jet(0.)]*3
    dm=jet(0.);dg=[jet(0.)]*3
    if step is not None:
        D=[[jet(0.)]*3 for _ in V]
        for i,h in ((1,step[0]),(4,step[1])):
            D[i]=[0*h,-V[i][2]*h,V[i][1]*h]
    for i,(A,_,B,d,k) in enumerate(arcs):
        mass+=R*d;G=add(G,scale(R*k,add(A,B)))
        if step is None:continue
        dd=-(dot(D[i],B)+dot(A,D[i+1]))/sin(d)
        dm+=R*dd
        dg=add(dg,add(scale(R*(1+k*k)*dd/2,add(A,B)),scale(R*k,add(D[i],D[i+1]))))
    return mass,G,dm,dg


def four(t,b):
    M,X,Y,Z=b;Y=Y/cos(t);Z=Z/sin(t)
    return [(M-Y+X)/2,(M-Y-X)/2,(Y+Z)/2,(Y-Z)/2]


def product(a):
    r=jet(1.)
    for v in a:r*=v
    return r


def geometry(raw,world,G):
    a=[tanh(j) for j in raw[:5]]
    lo,hi=world.yaw_range;theta=(lo+hi)/2+(hi-lo)*a[0]/2
    spread={"short-gc":.045,"middle-gc":.085,"long-gc":.14}[world.family]
    desired=[spread*a[3],spread*a[4]]
    g=[theta,.28*a[1],.28*a[2],theta*0,theta*0]
    def remainder(g,step=None):
        V=vertices(g);arcs=arc_frames(V)
        m,v,dm,dv=reserved(V,arcs,step)
        return four(theta,[world.central-m,*[x-y for x,y in zip(G,v)]]),four(theta,[-dm,*[-x for x in dv]])
    m,_=remainder(g)
    use=product([clipclock((x-.001)/.001) for x in m])
    active=use.v.real>0
    step=[y/12 for y in desired];sq=dot(step,step)
    C=1/cos(theta);S=1/sin(theta)
    constants=[.8+1.7*(1+C)]*2+[1.7*(C+S)]*2
    for _ in range(12):
        w,wp=remainder(g,step)
        surplus=[pick(active,x-y/4,1.) for x,y in zip(w,m)]
        if any(np.any(z.v.real<=0) for z in surplus):raise ArithmeticError("true retained four-corner margin vanished")
        A=sqrt(1.e-24+sum((x/y)**2 for x,y in zip(wp,surplus)))
        B=sqrt(1.e-24+.5*sq*sum(x/y for x,y in zip(constants,surplus)))
        for i in range(2):g[3+i]+=step[i]/(1+A+B)
    for i in range(2):g[3+i]=use*g[3+i]+(1-use)*desired[i]
    V=vertices(g);arcs=arc_frames(V);mass,vec,_,_=reserved(V,arcs)
    rhs=[world.central-mass,*[a-b for a,b in zip(G,vec)]]
    return theta,V,arcs,rhs,m,four(theta,rhs)


def clip_polygon(points,c):
    if not len(points):return points
    out=[];a=points[-1];va=c[0]+c[1]*a[0]+c[2]*a[1]
    for b in points:
        vb=c[0]+c[1]*b[0]+c[2]*b[1]
        if (va>=0)!=(vb>=0):out.append(a+(b-a)*va/(va-vb))
        if vb>=0:out.append(b)
        a,va=b,vb
    return np.asarray(out)


def six_fibre(theta,V,b,w):
    # No sampling of the target hull: clip its whole two-dimensional affine
    # fibre. At fixed real support, the degree <=25 integrands and their
    # parameter derivatives are integrated exactly by the 16x16 Duffy rule.
    M=b[0];A=four(theta,[M,*scale(M,V[1])]);B=four(theta,[M,*scale(M,V[4])])
    coeff=[(w[i],-A[i],-B[i]) for i in range(4)]+[(0*M,M,0*M),(0*M,0*M,M)]
    poly=np.array([[0.,0.],[1.,0.],[1.,1.],[0.,1.]])
    for col in coeff:
        real=np.array([float(jet(v).v.real) for v in col])
        poly=clip_polygon(poly,real)
    if len(poly)<3:raise ArithmeticError("continuous six-waypoint endpoint fibre has no strict interior")
    origin=np.mean(poly,axis=0);x=[];y=[];weights=[]
    for a,c in zip(poly,np.roll(poly,-1,axis=0)):
        e=a-origin;f=c-origin;det=abs(e[0]*f[1]-e[1]*f[0])
        if det==0:continue
        u,v=np.meshgrid(QUAD,QUAD,indexing='ij')
        xy=origin+u[...,None]*e+(v*(1-u))[...,None]*f
        x.extend(xy[...,0].ravel());y.extend(xy[...,1].ravel())
        weights.extend((det*(1-u)*WEIGHT[:,None]*WEIGHT[None,:]).ravel())
    if not weights:raise ArithmeticError("zero area of actual six-waypoint fibre")
    x,y=np.asarray(x),np.asarray(y)
    rows=[c+a*x+b*y for c,a,b in coeff]
    # Positive scales cancel in the normalized answer, including all derivatives.
    norm=[float((c+a*origin[0]+b*origin[1]).v.real) for c,a,b in coeff]
    if min(norm)<=0:raise ArithmeticError("no positive six-waypoint residual at the actual fibre center")
    weight=jet(np.asarray(weights))*product([(r/n)**4 for r,n in zip(rows,norm)])
    def total(z):return Jet(np.sum(z.v),np.sum(z.d),np.sum(z.dd))
    denom=total(weight)
    return [total(weight*r)/denom for r in rows]


def allocate(theta,V,b,w,free):
    chi=product([clipclock((v-.0002)/.0005) for v in w])
    six=[v+0j if np.iscomplexobj(theta.v) else v for v in [*w,0*theta,0*theta]]
    # Real and complex-direction queries both use the actual nominal open face.
    fallback=np.flatnonzero(chi.v.real<1.)
    if len(fallback):
        vals=[[j.v.copy(),j.d.copy(),j.dd.copy()] for j in six]
        for k in fallback:
            z=six_fibre(theta.at(k),[[y.at(k) for y in a] for a in V],
                        [a.at(k) for a in b],[a.at(k) for a in w])
            for i,(base,alt) in enumerate(zip(six,z)):
                h=chi.at(k)*base.at(k)+(1-chi.at(k))*alt
                for out,input in zip(vals[i],(h.v,h.d,h.dd)):out[k]=input
        six=[Jet(*v) for v in vals]
    if any(np.any(u.v.real<=0) for u in six[:4]):raise ArithmeticError("true dwell base is nonpositive")
    v=four(theta,free);ratios=[a/u for a,u in zip(v,six)]
    sm=[stable_positive(r-1) for r in ratios]
    alpha=.75/(1+sum(sm))
    c=[u/4+u*alpha*(stable_positive(1-r)+sum(sm[j] for j in range(4) if j!=i))
       for i,(u,r) in enumerate(zip(six,ratios))]
    dwell=[c[0],six[4],c[2],c[3],six[5],c[1]]
    return dwell,alpha,chi
