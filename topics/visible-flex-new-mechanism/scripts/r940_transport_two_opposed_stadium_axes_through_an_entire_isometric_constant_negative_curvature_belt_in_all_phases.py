"""Transport a whole circle of negative-curvature Cauchy data. The material clock is common at every phase."""
from math import comb
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq

D = .04
WIDTH = .30
COEFF = np.asarray([comb(64, 32-j) * (2 if j else 1) / 2**64 for j in range(33)])
J = np.arange(1, 33)
ORDER = 2*J
MEAN_RADIUS = 1 + 22*COEFF[0]
PERIOD = 2*np.pi*MEAN_RADIUS


def input_circle(phase, n):
    coeff = 22*COEFF[1:] * (1-phase+phase*(-1.)**J)
    def clock(t):
        return MEAN_RADIUS*t + np.sum(coeff*np.sin(ORDER*t)/ORDER)
    s = np.arange(n)*PERIOD/n
    th = np.asarray([brentq(lambda t: clock(t)-l, 0., 2*np.pi,
                            xtol=8e-15) for l in s])
    def sint(k):
        return np.sin(th[:,None]*k)/k
    def cost(k):
        return 2*np.sin(th[:,None]*k/2)**2/k
    x = MEAN_RADIUS*np.sin(th)+np.sum(coeff*(sint(ORDER-1)+sint(ORDER+1))/2, axis=1)
    half_x = 1 + 22*np.prod(np.arange(2,65,2)/np.arange(3,66,2))
    half_z = 1 + 22/65
    z = (-(1-phase)*half_z-phase*half_x + MEAN_RADIUS*(1-np.cos(th))
         +np.sum(coeff*(cost(1-ORDER)+cost(1+ORDER))/2, axis=1))
    radius = 1 + 22*((1-phase)*np.cos(th)**64+phase*np.sin(th)**64)
    zeros = np.zeros(n)
    C = np.stack((x,zeros,z),axis=1)
    E = np.stack((np.cos(th),zeros,np.sin(th)),axis=1)
    V = np.stack((zeros,zeros+1,zeros),axis=1)
    N = np.cross(E,V)
    return s,th,radius,C,E,V,N


def prepare(phase, n):
    s,th,radius,C,E,V,N = input_circle(phase,n)
    a = np.arctan(D*radius)[:,None]
    state = np.concatenate((a,a,C,E,V,N),axis=1)
    freq = (2j*np.pi*np.fft.fftfreq(n,d=PERIOD/n))[:,None]
    def ds(y):
        return np.fft.ifft(freq*np.fft.fft(y,axis=0),axis=0).real
    return s,th,state,ds


def parts(v,y):
    p,q = np.tan(y[:,0]),np.tan(y[:,1])
    k = 2*D/(p+q)
    m = D*(p-q)/(p+q)
    ncur = -k*p*q
    return p[:,None],q[:,None],k[:,None],m[:,None],ncur[:,None]


def rhs(v,y,ds):
    P = np.cosh(D*v)
    a = D*np.tanh(D*v)
    p,q,k,m,n = parts(v,y)
    da,db = np.split(ds(y[:,:2]),2,axis=1)
    E,V,N = y[:,5:8],y[:,8:11],y[:,11:14]
    return np.concatenate((q*(a-da/P),p*(a+db/P),V,m*N,n*N,-m*E-n*V),axis=1)


def output(v,y,ds):
    P,dp = np.cosh(D*v),D*np.sinh(D*v)
    p,q,k,m,n = parts(v,y)
    X,E,V,N = (y[:,j:j+3] for j in (2,5,8,11))
    jets=np.stack((X,V,P*E,n*N,dp*E+P*m*N,-P*dp*V+P*P*k*N),axis=1)
    jac = np.stack((ds(X)-P*E, ds(V)-jets[:,4], ds(P*E)-jets[:,5]),axis=1)
    Q=np.stack((E,V,N),axis=1)
    k1=D/np.tan((y[:,0]+y[:,1])/2)
    k2=-D*np.tan((y[:,0]+y[:,1])/2)
    errors = [np.max(np.linalg.norm(jac,axis=2)),
              np.max(np.abs(Q@Q.transpose(0,2,1)-np.eye(3))),
              np.max(np.abs(k*n-m*m+D**2))]
    return jets,N,np.stack((k1,k2),axis=1),errors


def solve(phase, n, steps, save):
    s,th,y,ds=prepare(phase,n)
    initial=y.copy()
    dt=WIDTH/steps
    snap=[]; nrm=[]; kapp=[]; sv=[]; errors=[]
    for j in range(steps+1):
        v=j*dt
        if j % (steps//8)==0:
            jets,N,k,err=output(v,y,ds)
            snap.append(jets.copy()); nrm.append(N.copy()); kapp.append(k.copy()); sv.append(v)
            errors.append(err)
        if j<steps:
            d1=rhs(v,y,ds)
            d2=rhs(v+dt/2,y+dt*d1/2,ds)
            d3=rhs(v+dt/2,y+dt*d2/2,ds)
            d4=rhs(v+dt,y+dt*d3,ds)
            y += dt*(d1+2*d2+2*d3+d4)/6
    fields=np.asarray(snap)
    if save:
        np.savez_compressed(save,s=s,theta=th,v=sv,phase=phase,jets=fields,
                            N=nrm,curvatures=kapp,angle_and_frame=y,angular_period=PERIOD)
    xyz=y[:,2:5]
    flat=initial[:,2:5]+WIDTH*initial[:,8:11]
    return y,dict(n=n,steps=steps,phase=phase,jet_residual=np.max(errors,axis=0).tolist(),
                  offset_from_extrusion=float(np.linalg.norm(xyz-flat,axis=1).max()),
                  max_principal=float(np.abs(kapp).max()),
                  rim_max_y_minus_min_y=float(np.ptp(xyz[:,1])))


def directed():
    from flint import arb,ctx
    ctx.prec=144
    a=arb
    Ix=a(1)
    for k in range(3,66,2):
        Ix *= a(k-1)/k
    A,B=1+22*Ix,1+a(22)/65
    gain=a('.95')*(A-B)
    U=a('.05')*(A-1)+a('.95')*(B-1)
    V=a('.05')*(B-1)+a('.95')*(A-1)
    far=(1+(U*U+V*V).sqrt())**2
    eps=a('.04')*a('.93')*a('.3')**2/2
    D0=2*(A*A+B*B+a('.3')**2).sqrt()+2*eps
    Dterm=2*(far+a('.3')**2).sqrt()+2*eps
    sec2=1+a('.93')**2
    m0=a('.04')*26
    width=a('.3')
    alpha=a('.04')**2*width
    comparison=1-sec2*(m0+alpha)*width
    tangent= (a('.92').atan()+width*alpha*a('.93')).tan()
    near=(a('.6')**2+(width*a('.04')).cosh()**2*a.pi()**2).sqrt()
    cut=a.pi()+2*a('.98').acos()
    deriv=max(float((a(1408)*(a(15)/16)**63).upper()),
              float((64*(1-(a(15)/16)**2).sqrt()/(a(15)/16)).upper()))
    if not (deriv<26 and comparison>0 and tangent<a('.93') and near<cut
            and 2-2*eps>2*a('.98') and D0<a('9.24')
            and gain>a('2.914') and (2*A-Dterm)/2>a('.10')):
        raise ArithmeticError((deriv,comparison,tangent,near,cut,D0,gain,2*A-Dterm))
    return {k:str(v) for k,v in dict(a=A,b=B,width=width,characteristic_reserve=comparison,
                p_upper=tangent,near=near,near_cut=cut,position_error=eps,
                initial_D=D0,terminal_D=Dterm,marked=gain,unmarked=(2*A-Dterm)/2).items()}


def main():
    out=Path('fields');out.mkdir(exist_ok=True)
    proof=directed()
    rows=[]
    for i,t in enumerate((0.,.25,.50,.75,.95)):
        y,data=solve(t,1024,96,None)
        doubled,check=solve(t,2048,192,out/f'negative-whole-circle-{i}.npz')
        check['difference_under_doubling']=float(np.max(np.abs(y-doubled[::2])))
        rows.append([data,check])
    summary={'bounds':proof,'world_fields':rows}
    (out/'summary.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2),flush=True)

if __name__=='__main__':
    main()
