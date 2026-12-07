"""Uniform actual Euler sign for the R536 quintics and a finite thin metric control.
The physical input is the existing immutable jet cache; all cells are closed.
Scaled Taylor jets avoid dividing by the distance to the turning circle.
"""
import argparse,json,math,hashlib
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix,EPS
from root_density_derivatives import derivs
from turn_wave_coefficient import q160,decimal_box
from turn_germ_input import gather
from turn_germ_series import metric_series
from thin_metric_euler import T,V,D,addall,pjet,power_ball,exp_small,lower,upper,magnitude

PSI=[1.,5.,40.,600.,15000.,600000.,50000000.]
QDER=[4e-12,4e-11,3.1e-9,.000141,1.940,10090.]
def normalized(a,t):
    return T([a[i]*power_ball(t,i) for i in range(D+1)])
def scaled_euler(t,qbar,qt,a,b,c,d):
    r=qbar.sqrt().inv();r3=r*r*r;r5=r3*r*r;r7=r5*r*r
    U0=power_ball(t,3)*a.a*qt*qt*r5+power_ball(t,4)*b.a*qt*r3+power_ball(t,5)*c.a*r+power_ball(t,6)*d.a/r
    U1=power_ball(t,2)*a.b*qt*qt*r5+power_ball(t,3)*b.b*qt*r3+power_ball(t,4)*c.b*r+power_ball(t,5)*d.b/r
    U2=-2.5*a.v*qt*qt*r7-1.5*t*b.v*qt*r5-.5*t*t*c.v*r3+.5*t*t*t*d.v*r
    U3=2*a.v*qt*r5+t*b.v*r3
    return U0[0]-U1[1]+2*U2[2]-6*U3[3]
def execute(directory,turns,means,spec,angles,cells,power,amplitude,upper_power):
    paths=[directory/'meta.json',directory/'jets.bin']
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    expected={'meta.json':'ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b',
      'jets.bin':'55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5'}
    if hashes!=expected:raise ValueError('different actual physical jet cache')
    if power%2 or power<24:raise ValueError('use an exact even dyadic exponent at least 24')
    Z=Scalar(*paths);tr=turns['roots'][1];mean=means['result']['bounds'][1]
    rt=q160([tr['lowerQ160'],tr['upperQ160']]);join=q160(turns['southJoinQ160'])
    uco,_=metric_series(spec,tr,rt,1,8,join)
    for x in uco[4:]:
        if magnitude(x)>1e-35:raise ValueError('north is not the original cubic metric panel')
    uco=uco[:4];qco=[-uco[j+1]*(j+1) for j in range(3)];qco[0]=Ball(0.)
    terms=[v*(-1)**j for j,v in enumerate(gather(Z,rt,1))]
    top=2.**(-upper_power);idx=int(np.searchsorted(Z.times,rt.c))-1
    if rt.c-rt.r-top<=Z.times[idx]:raise ValueError('base field panel crossed')
    if top>=.00015110030:raise ValueError('R536 quintic root panel crossed')
    cs,sn=root_table(angles);aa=np.arange(angles);rows=[]
    for v in terms:
        row=[]
        for l,f in enumerate(derivs(v,2)):
            modes=np.arange(len(f.c));ii=modes[:,None]*aa%angles;tab=sn if l%2 else cs
            mid=dot_matrix(f,Ball(tab.c[ii],tab.r[ii]))
            rad=(Ball(f.mag())*Ball(modes)).sum()*(3.141592653589794/angles)
            row.append(Ball(mid.c,(mid.r+rad.mag())*(1+EPS)))
        rows.append(row)
    delta=Ball(2.**(-power));za=Ball(amplitude);sigma=za*power_ball(delta,1)*delta.sqrt()
    # All finite metric perturbation jets on delta<t<2delta, uniformly in |zeta|<=amplitude.
    # qbar means q(t(1+x))/t.  qt means q_t(t(1+x)).
    qerr=[sigma*PSI[j+2]*2**max(j-1,0)/math.factorial(j) for j in range(D+1)]
    qterr=[sigma*PSI[j+3]*2**j/math.factorial(j) for j in range(D+1)]
    uerr=[za*power_ball(delta,3)*delta.sqrt()*PSI[j+1]*2**j/math.factorial(j) for j in range(D+1)]
    gamma0=za*power_ball(delta,4)*delta.sqrt()
    w0=decimal_box(mean['physicalW']);emin=np.inf;emax=-np.inf
    wlmin=np.inf;qlmin=np.inf;kmin=np.inf;maxima=np.zeros(12)
    for cell in range(cells):
        t=Ball((cell+.5)*top/cells,top/(2*cells))
        u=normalized(pjet(uco,t),t)+T([Ball(0.,magnitude(e)) for e in uerr])
        qbar=T([addall(qco[j]*math.comb(j,i)*power_ball(t,j-1)
              for j in range(max(1,i),len(qco)))+Ball(0.,magnitude(qerr[i])) for i in range(D+1)])
        qt=T([addall(j*qco[j]*math.comb(j-1,i)*power_ball(t,j-1)
              for j in range(i+1,len(qco)))+Ball(0.,magnitude(qterr[i])) for i in range(D+1)])
        wl=-addall(uco[j]*power_ball(t,j+1)/(j+1) for j in range(len(uco)))
        wv=w0*exp_small(wl+Ball(0.,magnitude(gamma0)));wj=[wv]
        for j in range(1,D+1):wj.append(-t*addall(u[k]*wj[j-1-k] for k in range(j))/j)
        w=T(wj);w2=w*w
        def field(n,l):
            a=normalized(pjet([row[l] for row in rows],t,n),t)
            # q_m has actual physical angular degree at most 21.
            return a+T([Ball(0.,QDER[n+i]*21**l/math.factorial(i))*power_ball(t,i) for i in range(D+1)])
        # This slightly larger constant box also contains both original c_* and zero.
        v=field(0,0)+T(Ball(0.,8.95940e-11));p=-field(1,0);va=field(0,1)
        wd=V(w,w,0);ud=V(u,0,-1);w2d=wd*wd
        W=2*V(v)-(V(p)*p+V(va)*va)/w2d
        S=(V(field(2,0))-ud*p)/w2d-1
        C=(V(field(0,2))+ud*p)/w2d-1
        M=(V(-field(1,1))-ud*va)/w2d
        det=S*C-M*M;Q=-(wd*C)/W.sqrt()
        if min(lower(W.v[0]),lower(Q.v[0]),lower(qbar[0]))<=0:raise ValueError('actual optical sign')
        g=-ud+2*V(p)*det/(W*C)
        wt=-2*(V(p)*M+V(va)*C)/W
        a=Q/32;b=-Q*g/8
        c=Q*g*g/8-3*wd*wd*wd*det/(2*W*W.sqrt())
        d=-wd/(2*W.sqrt())-wt*wt/(8*Q)
        ee=scaled_euler(t,qbar,qt,a,b,c,d)
        emin=min(emin,lower(ee));emax=max(emax,upper(ee))
        wlmin=min(wlmin,lower(W.v[0]));qlmin=min(qlmin,lower(Q.v[0]));kmin=min(kmin,lower(qbar[0]))
        for j,item in enumerate([w[0],u[0],p[0],va[0],S.v[0],C.v[0],M.v[0],W.v[0],Q.v[0],g.v[0],wt.v[0],qt[0]]):
            maxima[j]=max(maxima[j],magnitude(item))
        if cell%8==7:print('UNIFORM_EULER_PROGRESS '+json.dumps({'through':cell+1,'euler':[emin,emax]}),flush=True)
    if emin<=0:raise ValueError('Euler positivity not resolved')
    return dict(status='whole R536 north germ and finite thin metric amplitude; strict directed Euler sign',
      inputHashes=hashes,thinDeltaPower=power,zetaAbs=amplitude,baseDistanceRange=[0,top],
      closedTimeCells=cells,closedAngularCells=angles,quinticRawRadialDerivatives=QDER,
      bumpDerivativeBounds=PSI,scaledEulerDensity=[emin,emax],WLower=wlmin,Qlower=qlmin,
      curvatureRatioLower=kmin,componentOrder=['w','u','p','va','S','C','M','W','Q','g','Wtheta/W','q_t'],
      componentAbs=maxima.tolist(),interpretation='The enlarged normalized interval includes every actual thin-shell point, all real angles, both R536 quintics, all |x|<=1e-6 (whose broad profile vanishes here), and all stated zeta. No nonlinear Gauss zero or full angular inverse is asserted.')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('directory',type=Path);a.add_argument('turns',type=Path)
    a.add_argument('means',type=Path);a.add_argument('metric',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--angles',type=int,default=512);a.add_argument('--cells',type=int,default=32)
    a.add_argument('--power',type=int,default=48);a.add_argument('--amplitude',type=float,default=100000000.)
    a.add_argument('--upper-power',type=int,default=23);z=a.parse_args()
    r=execute(z.directory,json.loads(z.turns.read_text()),json.loads(z.means.read_text()),
      json.loads(z.metric.read_text()),z.angles,z.cells,z.power,z.amplitude,z.upper_power)
    z.output.write_text(json.dumps(r,indent=2)+'\n')
    print('UNIFORM_EULER_OUTPUT '+json.dumps({'file':str(z.output),'sha256':hashlib.sha256(z.output.read_bytes()).hexdigest()}))
