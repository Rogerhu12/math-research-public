"""Prove an all-time periodic ruled annulus and integrate each whole angular circle across K=0."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.integrate import cumulative_simpson,solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import root


def ex(a):
    f=Fraction(str(a))
    return arb(f.numerator)/f.denominator

def around(c,h):
    return (c-h).union(c+h)

def absmax(x):
    return abs(x).upper()

def trig(x,interval):
    return (x.cos(),x.sin()) if interval else (np.cos(x),np.sin(x))

def waves(x,iv):
    return (*trig(3*x,iv),*trig(6*x,iv))

def values(z,ww,iv):
    C,A,B=z;c3,s3,c6,s6=ww
    ang=C+A*c3+B*c6
    cp,sp=trig(ang,iv)
    p=-3*A*s3-6*B*s6
    pp=-9*A*c3-36*B*c6
    h=(p*p+sp*sp).sqrt() if iv else np.hypot(p,sp)
    return cp,sp,p,pp,h

def integral(z,T,iv,N,alpha=None,deriv=False):
    ans=None
    pack=T if iv else [T]
    for W in pack:
        co,si,p,pp,h=values(z,W,iv)
        hq=None
        if alpha is None:
            row=[h,co*h,si*si]
        else:
            row=[h,si*si+alpha*co*h]
            if deriv:
                c3,s3,c6,s6=W
                for dq,dp in ((1,0),(c3,-3*s3),(c6,-6*s6)):
                    dh=(p*dp+si*co*dq)/h
                    row.extend((dh,2*si*co*dq+alpha*(co*dh-si*h*dq)))
        if iv:
            if ans is None:ans=row
            else:ans=[x+y for x,y in zip(ans,row)]
        else:return np.array([np.mean(x) for x in row])
    # Entire periodic trapezoidal bound on |Im(x)|<=.10, integrands <=16.
    # See the certificate for the analytic denominator, including all derivatives.
    err=32/((ex('.10')*N).exp()-1)
    return [around(x/N,err) for x in ans]

def quote(z):
    return [str(x) for x in z]

def ratio(a,b):
    return (a/b).upper()

def certify(cfg,out):
    N=cfg['quadrature'];na=cfg['angular_cells'];nt=cfg['time_cells']
    step=2*arb.pi()/N
    grid=[waves(i*step,True) for i in range(N)]
    good=[waves((i*2*arb.pi()/na).union((i+1)*2*arb.pi()/na),True) for i in range(na)]
    gnum=waves(2*np.pi*np.arange(4096)/4096,False)
    z0=list(map(ex,cfg['initial']));start,end=ex(cfg['initial'][-1]),ex(cfg['last'])
    L,H,J=integral(z0,grid,True,N)
    alpha=-J/H
    w=ex(cfg['width']);r0=ex(cfg['ball']);support=ex(cfg['support'])
    assert ex('.70')<z0[0]<ex('.85') and absmax(alpha)<1
    # Complex strip used for each exact trapezoidal rule. At |Im ξ|≤.1
    # parameter boxes C ∈ [.75,.81], |A|≤.03, |B|≤.008 are checked below.
    ci=ex('.03')*(ex('.3')).sinh()+ex('.008')*(ex('.6')).sinh()
    xc=ex('.03')*ex('.3').cosh()+ex('.008')*ex('.6').cosh()
    vmax=ex('.09')*ex('.3').cosh()+ex('.048')*ex('.6').cosh()
    rad=(ex('.75')-xc).sin()**2-ci.sinh()**2-vmax**2
    trmax=ci.cosh()
    upper_h=(vmax**2+trmax**2).sqrt()
    dz=ex('.6').cosh()
    dh=(vmax*6*dz+trmax**2*dz)/rad.sqrt()
    tall=max(upper_h,trmax*upper_h,trmax**2,(2*trmax**2+trmax*upper_h)*dz+trmax*dh,dh)
    assert rad>ex('.38') and tall<16

    def jac(q):
        out=np.array(q[2:]).reshape(3,2).T
        return out
    ca=np.asarray(cfg['initial'][:2],float)
    al=float(alpha.mid());ln=float(L.mid())
    def numer(B):
        def fv(v):return integral([*v,B],gnum,False,N,al,True)
        want=lambda c:fv(c)[:2]-np.array([ln,0.])
        res=root(want,ca,jac=lambda c:jac(fv(c))[:,:2],tol=2.e-12)
        if np.linalg.norm(want(res.x),np.inf)>1.e-12:raise ValueError('numerical center')
        return res.x
    rec=dict(common_alpha=str(alpha),mean_speed=str(L),complex_radicand_lower=str(rad.lower()),complex_integrand_upper=str(tall.upper()),boxes=[])
    path=out/'directed.json'
    def save():path.write_text(json.dumps(rec,indent=2)+'\n')
    save();previous=None;last_root=None;hmin=[];smin=[];kmax=[];ep=None
    for jt in range(nt):
        edge=[start+(end-start)*j/nt for j in (jt,jt+1)]
        mid=(edge[0]+edge[1])/2;Bc=edge[0].union(edge[1])
        cand=numer(float(mid.mid()))
        c=[ex(format(float(x),'.16g')) for x in cand]
        radx=[ex(x) for x in cfg['box_radius']]
        X=[around(x,h) for x,h in zip(c,radx)]
        if not (X[0]>ex('.75') and X[0]<ex('.81') and absmax(X[1])<ex('.03') and absmax(Bc)<ex('.008')):
            raise ValueError('candidate outside analytic parameter bound')
        p=integral([*c,mid],grid,True,N,alpha,True)
        jacob=integral([*X,Bc],grid,True,N,alpha,True)
        ja=[[jacob[2+2*j+i] for j in range(2)] for i in range(2)]
        inv=np.linalg.inv(np.array([[float(p[2+2*j+i].mid()) for j in range(2)] for i in range(2)]))
        P=[[arb(int(np.rint(v*2**35)))/2**35 for v in row] for row in inv]
        zeros=[p[0]-L,p[1]]
        F=[zeros[i]+jacob[6+i]*(Bc-mid) for i in range(2)]
        E=[[arb(int(i==j))-sum(P[i][k]*ja[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        Y=[c[i]-sum(P[i][k]*F[k] for k in range(2))+sum(E[i][j]*(X[j]-c[j]) for j in range(2)) for i in range(2)]
        contraction=max(sum(absmax(E[i][j])*radx[j]/radx[i] for j in range(2)) for i in range(2))
        if not contraction<1 or not all(y.lower()>x.lower() and y.upper()<x.upper() for x,y in zip(X,Y)):
            raise ValueError('root-enclosure failure '+str((jt,quote(X),quote(Y),contraction)))
        if jt==0 and not all(v.lower()>box.lower() and v.upper()<box.upper() for v,box in zip(z0[:2],X)):
            raise ValueError("initial root not identified")
        if previous and not all(y.lower()>x.lower() and y.upper()<x.upper() for x,y in zip(X,previous)):
            raise ValueError('the adjacent root image missed the next uniqueness box')
        previous=Y
        allv=[values([*Y,Bc],bb,True) for bb in good]
        lim=lambda z:max(absmax(a) for a in z)
        err=max((absmax(alpha*h*si-si*co+1)**2+absmax(p)**2).sqrt().upper() for co,si,p,pp,h in allv)
        eta=2*arb.pi()*err/(3*arb(3).sqrt())
        A=around(arb(0),eta);Bg=around(arb(1),eta)
        if not Bg>0:raise ValueError('radial primitive enclosure '+str((jt,err,eta,Bg)))
        k=[];bvv=[];nvert=[];sd=[]
        for co,si,p,pp,h in allv:
            kval=(si*(si*co-pp)+2*p*p*co)/h**3
            k.append(kval)
            bvv.append((kval*(1+w*w)-alpha)/(1+w*w).sqrt())
            nvert.append((w*si*si-abs(p*si))/(h*(1+w*w).sqrt()))
            quadratic=co*si*si-support*h/2
            constant=si*Bg+co*p*A-support*h
            linear=co*si*(A+p)-Bg*p
            disc=4*quadratic*constant-linear**2
            if not (quadratic>0 and constant>0 and disc>0):
                raise ValueError('radial signed support uncertain '+str((jt,disc,eta)))
            sd.append(disc.lower())
        # |tr S|=sqrt(u)*|k+alpha*u|, u=(1+r²)^(-1)
        T=max(max(absmax(v),absmax(v+alpha)) for v in k)
        Bmax=(T+(T*T+4).sqrt())/2
        if not (all(v>0 for v in bvv) and all(v>0 for v in nvert) and r0*Bmax<1 and support>r0):
            raise ValueError('uniform real tube condition failed')
        entry=dict(tcell=jt,param=quote(Y),cos6=str(Bc),radial_primitive_error=str(eta.upper()),
             jacobian_determinant=str(ja[0][0]*ja[1][1]-ja[0][1]*ja[1][0]),contraction=str(contraction.upper()),
             kmax_upper=str(max(kv.upper() for kv in k)),normal_component=str(min(v.lower() for v in nvert)),
             edge_II=str(min(v.lower() for v in bvv)),curvature_bound=str(Bmax.upper()),support_discriminant=str(min(sd).lower()))
        rec['boxes'].append(entry);save()
        hmin.append(min(v.lower() for v in bvv));smin.append(min(v.lower() for v in nvert));kmax.append(Bmax.upper())
        ep=max(ki.upper() for ki in k)
    co,si,p,pp,h=values(z0,waves(arb(0),True),True)
    first=(si*(si*co-pp)+2*p*p*co)/h**3
    if not first>ep:raise ValueError('actual curvature extrema overlap')
    rec['entire_movie']=dict(ball=str(r0),support=str(support),min_edge_II=str(min(hmin)),min_signed_vertical=str(min(smin)),
        both_curvatures_upper=str(max(kmax)),initial_point_k=str(first),terminal_full_circle_k_upper=str(ep),
        distinct_central_curvatures=bool(first>ep))
    save()
    print('DIRECTED_WHOLE_MOVING_RULED_CYLINDER',json.dumps(rec['entire_movie']),flush=True)
    return al,ln,numer

def real_source(z,L,alpha,width,n):
    xi=np.linspace(0,2*np.pi,12289);co,si,p,pp,h=values(z,waves(xi,False),False)
    tangent=np.stack((si*np.cos(xi),si*np.sin(xi),co),axis=1)
    deriv=np.stack((p*co*np.cos(xi)-si*np.sin(xi),p*co*np.sin(xi)+si*np.cos(xi),-p*si),axis=1)
    e=deriv/h[:,None];f=np.cross(tangent,e)
    k=(si*(si*co-pp)+2*p*p*co)/h**3
    gamma=cumulative_simpson((alpha*tangent+f)*h[:,None],x=xi,initial=0,axis=0)
    v=cumulative_simpson(h,x=xi,initial=0)
    close=float(np.linalg.norm(gamma[-1]));raw=abs(v[-1]-2*np.pi*L)
    gamma-=gamma[:-1].mean(axis=0)
    table=np.column_stack((tangent,e,f,k,gamma));table[-1]=table[0]
    grid=np.arange(n)*2*np.pi*L/n
    vals=CubicSpline(v*2*np.pi*L/v[-1],table,bc_type='periodic')(grid)
    d=vals[:,:3];e=vals[:,3:6];f=vals[:,6:9];k=vals[:,9];gamma=vals[:,10:13]
    pp=np.hypot(1,width)
    X=gamma+width*d;T=(width*e+f)/pp;N=(-e+width*f)/pp
    return X,d,T,N,(k*pp**2-alpha)/pp,np.full_like(k,-1/pp),close,raw

def collar(z,L,alpha,w,delta,n):
    X,d,T,N,V,M,cerr,serr=real_source(z,L,alpha,w,n)
    freq=2*np.pi*np.fft.fftfreq(n,d=2*np.pi*L/n)[:,None]
    def dv(a):return np.fft.ifft(1j*freq*np.fft.fft(a,axis=0),axis=0).real
    def coefficients(t):
        c=1/(1+w*w)**1.5;p0=np.hypot(1,w);d0=w/p0;s=t/delta
        return p0+t*d0+c*delta**2*(s*s/2-s**3/3),d0+c*delta*(s-s*s),c*(1-2*s)
    def jets(t,fields):
        P,P1,P2=coefficients(t);rate=P1/P
        X,d,T,N=np.split(fields[:,:12],4,axis=1)
        V,M=fields[:,12],fields[:,13];E=(-P*P2+M*M)/V
        A=(M-alpha*E)/P
        W=(V-alpha*M)/P
        Vd,Md,Ed=dv(np.column_stack((V,M,E))).T
        deriv=np.column_stack((d,E[:,None]*N,A[:,None]*N,-E[:,None]*d-A[:,None]*T,
            Md+rate*(V-2*alpha*M+(P*P+alpha*alpha)*E),Ed+rate*(alpha*E-M)))
        return deriv,(X,d,T,N,V,M,E,W,P,P1,P2)
    ini=np.column_stack((X,d,T,N,V,M))
    rhs=lambda t,arr:jets(t,arr.reshape(n,14))[0].ravel()
    sol=solve_ivp(rhs,(0,delta),ini.ravel(),method='DOP853',rtol=2e-11,atol=1e-12,max_step=delta/10,t_eval=np.linspace(0,delta,11))
    if not sol.success:raise RuntimeError(sol.message)
    fis=sol.y.T.reshape(-1,n,14)
    reads=[]
    for t,arr in zip(sol.t,fis):
        ds,data=jets(t,arr);X,d,T,N,V,M,E,W,P,P1,P2=data
        Xu=dv(X);target=alpha*d+P*T
        Btri=np.array([(1+alpha**2/P**2)*E-2*alpha*M/P**2+V/P**2]).ravel()
        Gauss=-P2/P
        bend=np.max((abs(Btri)+np.sqrt(np.maximum(Btri*Btri-4*Gauss,0.)))/2)
        actual=np.column_stack((np.sum(d*d,axis=1)-1,np.sum(d*Xu,axis=1)-alpha,np.sum(Xu*Xu,axis=1)-(alpha*alpha+P*P)))
        frame=np.stack((d,T,N),axis=2)
        reads.append(dict(radial=float(t),K=float(Gauss),min_n=float(V.min()),max_k=float(bend),
            gram=float(np.max(abs(actual))),position_integrability=float(np.max(abs(Xu-target))),
            frame_integrability=float(np.max(abs(dv(d)-(P1*T+M[:,None]*N)))),
            frame_orthogonality=float(np.max(abs(frame.transpose(0,2,1)@frame-np.eye(3)))),
            vertical=[float(N[:,2].min()),float(N[:,2].max())]))
    return fis,reads,cerr,serr

def run(cfg,out):
    ctx.prec=130;out.mkdir(exist_ok=True,parents=True)
    alpha,L,lookup=certify(cfg,out)
    rec={'frames':[]};path=out/'collars.json'
    for j,t in enumerate(cfg['physical_times']):
        B=(1-t)*float(cfg['initial'][-1])+t*float(cfg['last']);z=np.r_[lookup(B),B]
        for n in cfg['angular_modes']:
            W,rows,cerr,serr=collar(z,L,alpha,float(cfg['width']),float(cfg['collar_width']),n)
            name=f'positive-outer-circle-{j}-{n}.npz'
            np.savez_compressed(out/name,fields=W,z=z,alpha=alpha,mean_speed=L)
            rec['frames'].append(dict(t=t,n=n,z=z.tolist(),stages=rows,closure=cerr,length_error=serr,data=name))
            path.write_text(json.dumps(rec,indent=2)+'\n')
            print('REAL_WHOLE_TYPE_CHANGE',j,n,json.dumps(rows[-1]),flush=True)
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
