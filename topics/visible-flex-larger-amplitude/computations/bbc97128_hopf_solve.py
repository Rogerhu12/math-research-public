"""Solve and independently develop a cap/waist-matched scalar mean-curvature field on the full shoulder."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from bbc97128_crossed_cap_body import current,CurvedRaw,REF,sha
from bbc97128_hopf_world_input import source
from bbc97128_hopf_moments import Half,convolution
from bbc97128_hopf_development import audit

def checked_cylinder():
    n=64;t=np.linspace(0.,.6,65);r=1+t;u=2*np.pi*np.arange(n)/n
    co=np.cos(u);sn=np.sin(u);R=1.7
    def end(rad):
        z=rad*co/R;X=np.stack((R*np.sin(z),rad*sn,R*(1-np.cos(z))),axis=1)
        x=np.stack((np.cos(z),0*z,np.sin(z)),axis=1);v=x*0;v[:,1]=1.
        e=co[:,None]*x+sn[:,None]*v;f=-sn[:,None]*x+co[:,None]*v
        return X,np.stack((e,f,np.cross(e,f)),axis=2)
    xx,ff=end(1.);cx,cf=end(r[-1]);a,b,c=[np.tile(v,(len(t),1))/R for v in (co*co,-co*sn,sn*sn)]
    data=dict(t=t,s=t,y=np.log(r),r=r,rprime=0*t+1,K=0*t,X0=xx,F0=ff,capX=cx,capF=cf,H=(a+c)/2,d=(a-c)/2,b=b,
              II0=np.stack((a[0],b[0],c[0])),capII=np.stack((a[-1],b[-1],c[-1])),max_radial_Gauss_FD_change=0.)
    d=audit(data,a,b,c,3);m=Half(data,8,7);x=np.zeros(m.n);e=m.diagnostics(x)
    if d['world_gram']>1.e-8 or max(d['one_rigid_cap_six'])>1.e-7 or e['Gauss_max']>.001:
        raise ArithmeticError('failed true cylindrical-polar signed-mode development '+json.dumps([d,e]))
    print(json.dumps(dict(analytic_cylinder_world=d,analytic_cylinder_moments=e)),flush=True)
def fixed(data,old,project=False):
    t,s,r,rp,y=[data[k] for k in ['t','s','r','rprime','y']]
    N=data['H'].shape[1];u=2*np.pi*np.arange(N)/N;r2=r*r;ry=r*rp;tau=y/y[-1];chi=tau*(1-tau)
    def coef(x):return np.fft.fft(x,axis=1)/N
    V=coef(r2[:,None]*(data['d']+1j*data['b']-data['H']));hc=coef(data['H'])
    H=np.zeros((len(t),N));d=H.copy();b=H.copy();mismatch=0.
    for n in range(0,N//2,2):
        h=np.interp(t,old['t'],old['Hcos'][:,n]) if n<old['Hcos'].shape[1] else np.zeros_like(t)
        P,p=convolution(y,n,r,ry,False);off=p*V[0,n].real
        if n:M,m=convolution(y,n,r,ry,True);other=m*V[-1,-n].real
        if project:
            # Continuum definition: the actual cap/waist Fourier integrals set endpoint data at every degree.
            h+=(1-tau)*(hc[0,n].real-h[0])+tau*(hc[-1,n].real-h[-1])
            E=[P[-1]];rhs=[V[-1,n].real-off[-1]]
            Q=[chi*r*(ry+n*r)*np.exp(-n*(y[-1]-y))]
            if n:
                E.append(M[0]);rhs.append(V[0,-n].real-other[0]);Q.append(chi*r*(ry-n*r)*np.exp(-n*y))
            E=np.array(E);Q=np.array(Q).T;Q/=np.max(abs(Q),axis=0)
            mat=E@Q;rs=np.max(abs(mat),axis=1)
            h+=Q@np.linalg.solve(mat/rs[:,None],(np.asarray(rhs)-E@h)/rs)
        z=P@h+off;mismatch=max(mismatch,abs(z[-1]-V[-1,n].real))
        if n:
            w=M@h+other
            mismatch=max(mismatch,abs(w[0]-V[0,-n].real));co=np.cos(n*u);si=np.sin(n*u)
            H+=2*h[:,None]*co;d+=(2*h+(z+w)/r2)[:,None]*co;b+=((z-w)/r2)[:,None]*si
        else:H+=h[:,None];d+=(h+z/r2)[:,None]
    return H,d,b,float(mismatch)
def full(data,H,d,b):
    g=H*H-d*d-b*b-data['K'][:,None];q=np.unravel_index(abs(g).argmax(),g.shape)
    return dict(gauss_max=float(np.max(abs(g))),gauss_rms=float(np.sqrt(np.mean(g*g))),worst_t_v=[float(data['t'][q[0]]),float(2*np.pi*q[1]/H.shape[1])],
                focal_peak=float(np.max(abs(H)+np.hypot(d,b))),cap_II_max=float(np.max(abs(np.stack((H[-1]+d[-1],b[-1],H[-1]-d[-1]))-data['capII']))),
                waist_II_max=float(np.max(abs(np.stack((H[0]+d[0],b[0],H[0]-d[0]))-data['II0']))),
                genuine_world=audit(data,H+d,b,H-d))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['solve','check']);p.add_argument('ref');p.add_argument('world')
    p.add_argument('file');p.add_argument('--nr',type=int,default=112);p.add_argument('--nu',type=int,default=128);p.add_argument('--order',type=int,default=18)
    p.add_argument('--splines',type=int,default=14);p.add_argument('--steps',type=int,default=30);z=p.parse_args()
    if sha(z.ref)!=REF:raise ValueError('wrong original metric reference')
    if z.nu%4:raise ValueError('angular grid must contain complete symmetric quadrants')
    checked_cylinder()
    ref=CurvedRaw(z.ref);raw=current(z.world,ref);data=source(raw,ref,z.nr,z.nu)
    if z.mode=='check':
        with np.load(z.file,allow_pickle=False) as saved:
            if str(saved['source'])!=sha(z.world):raise ValueError('changed true waist')
            for project in [False,True]:
                H,d,b,err=fixed(data,saved,project)
                print(json.dumps(dict(fixed_candidate=('true_continuum_moment_projection' if project else 'original_saved_finite_H'),
                                      actual=full(data,H,d,b),end_moment=err,nr=z.nr,nu=z.nu)),flush=True)
        return
    m=Half(data,z.order,z.splines);x=np.zeros(m.n)
    vec=.003*np.cos(np.arange(m.n)+.32);dt=2.e-5
    fd=(m.residual(x+dt*vec)-m.residual(x-dt*vec))/(2*dt)
    derr=float(np.max(abs(fd-m.residual(x,True)@vec)))
    if derr>1.e-5:raise ValueError('actual scalar Jacobian failed '+str(derr))
    print(json.dumps(dict(restart=m.diagnostics(x),world=full(data,*m.fields(x)),actual_Gauss_Jacobian_error=derr)),flush=True)
    fit=least_squares(m.residual,x,jac=lambda v:m.residual(v,True),max_nfev=z.steps,x_scale='jac',ftol=1.e-11,xtol=1.e-11,gtol=1.e-11)
    H,d,b=m.fields(fit.x);C=np.fft.rfft(H,axis=1).real/z.nu;C[:,1::2]=0.;C[:,-1]=0.
    np.savez_compressed(z.file,t=data['t'],Hcos=C,source=sha(z.world),coefficients=fit.x,nu=z.nu,
                        definition='H(t,v) uses piecewise linear radial interpolation of these exact saved Fourier amplitudes')
    print(json.dumps(dict(final=m.diagnostics(fit.x),world=full(data,H,d,b),cost=float(fit.cost),evaluations=fit.nfev,
                          max_gradient=float(np.max(abs(fit.grad))),field_sha256=sha(z.file))),flush=True)
    with np.load(z.file,allow_pickle=False) as saved:
        HH,dd,bb,err=fixed(data,saved,True)
    print(json.dumps(dict(fixed_candidate='true_continuum_moment_projection',actual=full(data,HH,dd,bb),
                          end_moment=err,nr=z.nr,nu=z.nu)),flush=True)
if __name__=='__main__':main()
