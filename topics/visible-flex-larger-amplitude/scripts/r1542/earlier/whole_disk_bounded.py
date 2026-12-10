"""Global finite physical-XYZ solve on a two-signed cylinder and a fixed asymmetric receiver.

Only enclosed caps and the fixed receiver are hard; the two-regime shoulder
has free full position, mixed derivatives and a radial common material metric.
"""
import json
import numpy as np
from scipy.linalg import solve
from five_mark_cylindrical_hardware import cap,sw,RY,rot,collar,low,diameter,five_mark


def field(o,u,q,L):
    A,R,b,bl,de,psi,H,dx,tilt,sign=o
    # Numerical derivative here is exclusively in the independent coordinate;
    # finite Gram controls below use these tangent columns without imposing
    # radial curves or planar cross sections on the field.
    u,q=np.broadcast_arrays(u,q)
    _,_,_,zR=collar(R,b,1,4,8)
    t=u; w=t**3*(10-15*t+6*t*t)
    si=1+L*t*np.exp(-(t/.38)**4)
    so=R+L*(t-1)*np.exp(-((1-t)/.38)**4)
    co=np.cos(q);sn=np.sin(q); x=si*co
    Xi=np.stack([np.sin(A*x)/A,si*sn,sign*(np.cos(A*x)-1)/A],axis=-1) @ RY(tilt).T+[dx,0.,H]
    Xo=np.stack([so*co,so*sn,0*q+zR],axis=-1)
    return (1-w[...,None])*Xi+w[...,None]*Xo


def spaces(u,q,degree,frequency):
    u,q=np.broadcast_arrays(u,q)
    pu=64*u**3*(1-u)**3
    mats=np.stack([pu*np.polynomial.legendre.legval(2*u-1,[0.]*k+[1.]) for k in range(degree)],axis=-1)
    angles=np.stack([np.ones_like(q)]+[fn(j*q) for j in range(1,frequency+1) for fn in (np.cos,np.sin)],axis=-1)
    return (mats[...,None]*angles[...,None,:]).reshape(u.shape+(-1,))


def base(o,u,q,L,n,k):
    h=2e-4
    def val(u,q):
        return field(o,u,q,L),spaces(u,q,n,k)
    z0=val(u,q);pu=val(u+h,q);mu=val(u-h,q);pq=val(u,q+h);mq=val(u,q-h)
    pp=val(u+h,q+h);pm=val(u+h,q-h);mp=val(u-h,q+h);mm=val(u-h,q-h)
    def jets(j):
        z,a,b,c,d=z0[j],pu[j],mu[j],pq[j],mq[j]
        return [z,(a-b)/(2*h),(c-d)/(2*h),(a-2*z+b)/h**2,
                   (pp[j]-pm[j]-mp[j]+mm[j])/(4*h*h),(c-2*z+d)/h**2]
    return jets(0),jets(1)


def geom(Z):
    X,U,V,A,B,C=Z
    dot=lambda a,b:np.sum(a*b,axis=-1)
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    D=np.maximum(E*G-F*F,1e-18)
    N=np.cross(U,V)/np.sqrt(D)[...,None]
    l,m,n=dot(A,N),dot(B,N),dot(C,N)
    H=(G*l-2*F*m+E*n)/D
    K=(l*n-m*m)/D
    cur=(np.abs(H)+np.sqrt(np.maximum(0,H*H-4*K)))/2
    return E,F,G,cur,N,D


def data(Z):
    E,F,G,cur,N,D=geom(Z)
    a=E.mean(axis=1,keepdims=True); b=F.mean(axis=1,keepdims=True); c=G.mean(axis=1,keepdims=True)
    bnorm=np.sqrt(np.maximum(a*c,1e-20))
    return np.stack([(E-a)/a,(F-b)/bnorm,(G-c)/c],axis=-1),[a,b,c],cur,D


allocation=3.72
centerZ=.5

def train(o,L,n,k,ur,qr,iterations):
    u,q=np.meshgrid(np.linspace(.007,.993,ur),np.arange(qr)*2*np.pi/qr,indexing='ij')
    X,W=base(o,u,q,L,n,k);shape=(W[0].shape[-1],3)
    C=np.zeros(shape);prior=.0002;steps=[]
    targetC=10/float(allocation); tau=allocation/10.; origin=np.array([0.,0.,centerZ])
    # The coefficient blocks have exactly zero value, first and second jets at
    # both interfaces. The large-amplitude hard cylinder has infinite angular
    # Fourier support for every nonzero A.
    def objective(c):
        Z=[x+w@c for x,w in zip(X,W)]
        r,means,cur,D=data(Z)
        if not np.isfinite(cur).all():return np.inf,None
        score=np.mean(np.sum(r*r,axis=2))+.20*np.mean(np.maximum(np.log(np.maximum(cur,1.)/targetC),0.)**2)
        Xc=Z[0]-origin
        normal=np.cross(Z[1],Z[2])/np.sqrt(np.maximum(D,1e-18))[...,None]
        ballrad=np.linalg.norm(Xc-tau*normal,axis=-1)
        score+=8*np.mean(np.maximum(ballrad/(.4*allocation)-1.,0.)**2)
        score+=8*np.mean(np.maximum(np.linalg.norm(Xc,axis=-1)/(.5*allocation)-1.,0.)**2)
        score+=.1*np.mean(np.maximum(np.log(.18/np.sqrt(np.maximum(D,1e-18))),0.)**2)
        return score,(r,means,cur,D,Z)
    for it in range(iterations):
        old,z=objective(C);r,means,cur,D,Z=z
        a,b,c=means;U,V=Z[1],Z[2];du,dq=W[1],W[2]
        deriv=lambda base,v: base[...,None]*v[...,None,:]
        ju=2*deriv(du,U);jv=2*deriv(dq,V)
        jf=deriv(du,V)+deriv(dq,U)
        au=ju.mean(axis=1,keepdims=True);cv=jv.mean(axis=1,keepdims=True)
        ax=lambda z:z[...,None,None]
        dr1=(ju-au)/ax(a)-ax(r[:,:,0])*au/ax(a)
        dr2=(jf-jf.mean(axis=1,keepdims=True))/ax(np.sqrt(a*c))-ax(r[:,:,1])*.5*(au/ax(a)+cv/ax(c))
        dr3=(jv-cv)/ax(c)-ax(r[:,:,2])*cv/ax(c)
        J=np.stack([dr1,dr2,dr3],axis=2).reshape(-1,C.size);rr=r.reshape(-1)
        weights=np.repeat(np.maximum(1.,(np.max(np.abs(r),axis=2)/max(.025,np.quantile(np.abs(r),.85)))**.55).reshape(-1),3)
        P=J*weights[:,None]
        target=rr*weights
        # Differentiate the active physical principal curvature using a
        # generalized eigenvector of the true first and second forms.
        # At a repeated principal curvature this picks one valid active row.
        E,F,G,cc,N,D=geom(Z)
        dot=lambda a,b:np.sum(a*b,axis=-1)
        l,m,nn=[dot(v,N) for v in Z[3:6]]
        H2=(G*l-2*F*m+E*nn)/D
        kap=np.where(H2<0,-cc,cc)
        u1,v1=m-kap*F,kap*E-l
        u2,v2=nn-kap*G,kap*F-m
        pick=u1*u1+v1*v1>=u2*u2+v2*v2
        eu=np.where(pick,u1,u2);ev=np.where(pick,v1,v2)
        dead=eu*eu+ev*ev<1e-20
        eu=np.where(dead,1.,eu);ev=np.where(dead,0.,ev)
        normalize=np.sqrt(np.maximum(1e-20,eu**2*E+2*eu*ev*F+ev**2*G))
        eu/=normalize;ev/=normalize
        tangent=eu[...,None]*U+ev[...,None]*V
        second=(eu**2)[...,None]*Z[3]+(2*eu*ev)[...,None]*Z[4]+(ev**2)[...,None]*Z[5]
        ud=(G[...,None]*U-F[...,None]*V)/D[...,None]
        vd=(E[...,None]*V-F[...,None]*U)/D[...,None]
        wu=du*eu[...,None]+dq*ev[...,None]
        w2=W[3]*(eu**2)[...,None]+W[4]*(2*eu*ev)[...,None]+W[5]*(ev**2)[...,None]
        w2-=du*dot(second,ud)[...,None]+dq*dot(second,vd)[...,None]
        curJac=deriv(w2,N)-2*ax(kap)*deriv(wu,tangent)
        active=cc>targetC
        if np.any(active):
            row=(curJac[active]/kap[active,None,None]).reshape(-1,C.size)
            P=np.vstack((P,np.sqrt(.20)*row))
            target=np.r_[target,np.sqrt(.20)*np.log(cc[active]/targetC)]
        area=np.sqrt(D);thin=area<.18
        if np.any(thin):
            aj=-(ax(G)*ju-2*ax(F)*jf+ax(E)*jv)/(2*ax(D))
            P=np.vstack((P,np.sqrt(.1)*aj[thin].reshape(-1,C.size)))
            target=np.r_[target,np.sqrt(.1)*np.log(.18/area[thin])]
        centered=Z[0]-origin
        for offset,limit in ((0.,.5*allocation),(tau,.4*allocation)):
            vec=centered-offset*N
            length=np.linalg.norm(vec,axis=-1)
            gap=length>limit
            if np.any(gap):
                dirs=vec/np.maximum(length,1e-15)[...,None]
                positionRow=deriv(W[0],dirs)
                normalCoeff=du*dot(dirs,ud)[...,None]+dq*dot(dirs,vd)[...,None]
                row=(positionRow+offset*deriv(normalCoeff,N))/limit
                P=np.vstack((P,np.sqrt(8.)*row[gap].reshape(-1,C.size)))
                target=np.r_[target,np.sqrt(8.)*(length[gap]/limit-1.)]
        gram=P.T@P;rhs=P.T@target
        reg=prior*np.maximum(np.diag(gram),1.)
        dc=solve(gram+np.diag(reg),-rhs,assume_a='pos').reshape(shape)
        peak=np.max(np.abs(W[0]@dc));dc*=min(1.,.20/max(peak,1e-12))
        chosen=0.
        for turn in (1.,.5,.25,.125,.0625,.03125,.015625):
            if objective(C+turn*dc)[0]<old:
                C+=turn*dc;prior=max(2e-6,prior*.7);chosen=turn;break
        if not chosen:prior=min(1e3,prior*4)
        steps.append([it,old,chosen])
    return C,steps


def audit(o,L,n,k,C,nr,nq):
    mesh=np.meshgrid(np.linspace(0,1,nr),np.arange(nq)*2*np.pi/nq,indexing='ij')
    X,W=base(o,*mesh,L,n,k)
    Z=[x+w@C for x,w in zip(X,W)];E,F,G,cur,norm,det=geom(Z)
    a,b,c=[row.mean(axis=1,keepdims=True) for row in (E,F,G)]
    d=np.maximum(a*c-b*b,1e-30)
    tr=(c*E-2*b*F+a*G)/d-2
    dd=((E-a)*(G-c)-(F-b)**2)/d
    er=(np.abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*dd)))/2
    # Singular-seam samples never qualify as small Gram.
    q=mesh[1][0]
    capX,capN=cap(np.linspace(0,1,14),q,o)
    _,R,b0,bl,de,psi,_,_,_,_=o
    side,sn,w,zr=collar(R,b0,1,18,64);lo,ln,lower,tip=low(w,de,psi,18,64,bl)
    P=np.vstack((Z[0][::2,::3].reshape(-1,3),capX[:,::3].reshape(-1,3),side,lo,tip))
    N=np.vstack((norm[::2,::3].reshape(-1,3),capN[:,::3].reshape(-1,3),sn,ln,[0.,0.,-1.]))
    diam=diameter(P);D=diam
    for _ in range(3):D=max(D,diameter(P-.1*D*N)+.2*D)
    mark,mw=five_mark(o,tip)
    return dict(operator=float(np.max(er)),G=float(np.max(np.abs((G-c)/c))),
                F=float(np.max(np.abs((F-b)/np.sqrt(a*c)))),E=float(np.max(np.abs((E-a)/a))),
                C=float(cur.max()),curv95=float(np.quantile(cur,.95)),jacMin=float(np.sqrt(det).min()),
                Dcloud=diam,DconditionalInnerBall=D,mark=mark,markWeight=mw,minAbsRadius=float(np.sqrt(c).min()))


def main():
    candidates=[[1.6866704754903912,0.9443635692819953,0.3542596902884543,0.33160951127298177,0.05544618711248041,4.828057260832852,1.818333680164069,-0.07574447512626648,0.1051374590396881,1],[1.9983176656346768,1.069703189637512,0.3749477064050734,0.3413717564987019,0.08239349386561662,3.090512931948643,1.8085299168527127,0.09038475006818772,-0.058574808239936826,1],[2.041417148159817,1.1182794087938963,0.3680285494262353,0.445594814424403,0.0751491060219705,0.446973254664451,1.7707347487844527,-0.056295301914215085,0.08417800337076187,1]]
    allout=[]
    for j,o in enumerate(candidates):
        for n,k,ur,qr,L,it in [(4,4,17,32,1.15,18),(5,6,21,40,1.55,22)]:
            co,steps=train(o,L,n,k,ur,qr,it)
            z=dict(j=j,L=L,dimensions=list(co.shape),iters=len(steps),accepted=sum(y[2]>0 for y in steps),
                   baseline=audit(o,L,n,k,co*0,53,96),actual=audit(o,L,n,k,co,79,144))
            print('PHYSICAL_CYLINDER '+json.dumps(z),flush=True)
            allout.append(dict(**z,o=o,steps=steps,positionControls=co.tolist()))
    json.dump(allout,open('five_cylinder_real_shapes.json','w'))
if __name__=='__main__':main()
