"""Exact endpoint rates, transverse arclength inverse and the derivatives of every measured moment."""
import numpy as np
import r829_circulation_and_shift_derivatives as old
import r846_exact_source_fillet_stress_and_material_waves as wave

FOOT,END=.623,.751
WINDOWS=((.625,.627),(.747,.749),(.628,.6295),(.743,.745))
ClosureUnavailable=old.ChartUnavailable


def count(degree):
    if degree not in (3,5):raise ValueError('Unknown native material degree.')
    return 3


def extend(x,degree):
    if np.shape(x)!=(count(degree),):raise ValueError('Missing paired axial, pre-shift or rotation amplitude.')
    return np.asarray(x).copy()


def cuts():
    return [FOOT,END,.625,.630,.686,.742,.749,*[a+(b-a)*i/12 for a,b in WINDOWS for i in range(13)]]


def rise(e,a,b):
    z=np.clip((e-a)/(b-a),0.,1.);return old.step(z),30*z*z*(1-z)**2/(b-a)


def source_wave(e,s,half,phase):
    v=np.clip((e-.630)/(.742-.630),0.,1.);f=(4*v*(1-v))**3
    df=192*v**2*(1-v)**2*(1-2*v)/(.742-.630)
    angular=wave.angular(s-half,2*half);k=2*wave.SCALE*phase
    I,Ip=rise(e,.628,.630);z,zp=rise(e,.742,.743)
    return k*np.stack((f*angular[0],df*angular[0],f*angular[1])),I*(1-z),Ip*(1-z)-I*zp


def rates(e):
    C=rise(e,FOOT,.625)[0]*(1-rise(e,.749,END)[0]);w=[]
    for a,b in WINDOWS:
        t=np.clip((e-a)/(b-a),0.,1.);v=(t*(1-t))**3
        norm=old.cumulative(e,v)[-1]
        if not norm>0.:raise ClosureUnavailable('The represented radial rule misses an active material window.')
        w.append(v/norm)
    return C,w[1]-w[0],w[3]-w[2]


def moments(s,jets,cross):
    P,U,S=jets
    h=np.linalg.norm(S[:,1:],axis=1)
    if not np.isfinite(h).all() or np.min(h)<=1.e-12:
        raise ClosureUnavailable('The complete transverse material shell lacks a positive represented speed.')
    arc=old.cumulative(s,h);H=arc[-1]
    two=old.cumulative(s,old.dot(old.cross_x(P,1),S))[-1]
    m=old.cumulative(s,old.dot(U,S)-cross)[-1]
    if not np.isfinite((H,two,m)).all() or abs(two)<=1.e-10*H**2:
        raise ClosureUnavailable('The true projected signed area has insufficient measured margin.')
    return dict(h=h,arclength=arc,L=H,two_A=two,m=m,W=H**2/two,K=m/two)


def moment_columns(s,P,row,D):
    dP,dU,dS=D;F,U,S=P
    dh=old.d_dot(S[:,1:],dS[:,1:])/row['h'][:,None]
    dl=old.cumulative(s,dh);dH=dl[-1]
    dA=old.cumulative(s,old.d_dot(old.cross_x(F,1),dS)+old.d_dot(S,old.cross_x(dP,1)))[-1]
    dm=old.cumulative(s,old.d_dot(U,dS)+old.d_dot(S,dU))[-1]
    two,H=row['two_A'],row['L']
    return dict(h=dh,arclength=dl,L=dH,two_A=dA,m=dm,
                W=(2*H*dH-row['W']*dA)/two,K=(dm-row['K']*dA)/two)


def primitive(e,y):
    arr=old.cumulative(e,y);v=arr[-1].copy()
    z=rise(e,FOOT,END)[0].reshape((-1,)+(1,)*(arr.ndim-1))
    return arr-z*v,v


def motion(e,W,k,b,tau):
    C,p,d=rates(e)
    J,D,K=old.cumulative(e,np.stack((W*p,W*d,C*k),axis=1))[-1]
    if not np.isfinite((J,D,K)).all() or abs(J)<=1.e-10:
        raise ClosureUnavailable('The two measured transverse fillet windows have unresolved holonomy difference.')
    Q=-(K+b*D)/J
    q0=b*d+tau*Q*p;al=-tau*(C*k+W*(b*d+Q*p))
    q,eq=primitive(e,q0);a,ea=primitive(e,al)
    return dict(q=q,alpha=a,Q=Q,K=K,J=J,D=D,W=W,k=k,C=C,p=p,d=d,b=b,tau=tau,
                raw_endpoint=np.array([eq,ea]),q_rate=q0,alpha_rate=al,
                exact_circulation_scaled=(1-tau*C)*k+(1-tau)*W*b*d)


def motion_columns(e,r,dW,dk,db,dt):
    C,p,d=r['C'][:,None],r['p'][:,None],r['d'][:,None]
    dJ=old.cumulative(e,dW*p)[-1];dD=old.cumulative(e,dW*d)[-1];dK=old.cumulative(e,C*dk)[-1]
    b,t,Q,W=r['b'],r['tau'],r['Q'],r['W'][:,None]
    v=b*d+Q*p;dv=db*d-(dK+b*dD+r['D']*db+Q*dJ)/r['J']*p
    dQ=-(dK+b*dD+r['D']*db+Q*dJ)/r['J']
    drq=db*d+(dt*Q+t*dQ)*p
    dra=-dt*(C*r['k'][:,None]+W*v)-t*(C*dk+dW*v+W*dv)
    q,eq=primitive(e,drq);a,ea=primitive(e,dra)
    return dict(q=q,alpha=a,Q=dQ,J=dJ,D=dD,K=dK,raw_endpoint=np.stack((eq,ea)))
