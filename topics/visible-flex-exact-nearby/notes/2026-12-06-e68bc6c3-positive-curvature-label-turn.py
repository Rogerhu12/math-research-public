"""Floating positive-turn seed in total normal-curvature coordinates.

Input and output use the companion seven-harmonic-shoulder-port.mjs JSON
format. The Fourier interval is one material quadrant, phi=4*y.
An input time step in k is only a thin-transition diagnostic.
"""
import argparse
import json
import math

import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.integrate import cumulative_simpson


def periodic_spline(grid, values):
    return CubicSpline(np.r_[grid, 2*np.pi], np.r_[values, values[0]],
                       bc_type='periodic')


def evolve(port, modes, duration, curvature, ramp, max_step):
    q_in, p_in = np.array(port['q']), np.array(port['p'])
    m_in = len(q_in)
    angles = np.arange(m_in)*2*np.pi/m_in
    ax = np.asarray(port['info']['ax'])
    frames = np.array(port['f']).reshape(-1, 4, 3)
    w0, u0 = port['w0'], port['u0']
    frequency = lambda m: np.fft.fftfreq(m)*m
    period = 2*np.pi

    q0 = periodic_spline(angles, q_in)
    p0 = periodic_spline(angles, p_in)
    primitive = q0.antiderivative()
    mean = (primitive(period)-primitive(0))/period
    m = 2**math.ceil(math.log2(max(256, 8*modes+8)))
    fr = frequency(m)
    keep = abs(fr) <= modes
    y = period*np.arange(m)/m
    m0 = max(8192, 4*m)
    y0 = period*np.arange(m0)/m0
    physical = PchipInterpolator((primitive(np.r_[angles,period])-primitive(0))/mean,
                                 np.r_[angles,period])(y0)
    for _ in range(3):
        physical -= (primitive(physical)-primitive(0)-mean*y0)/q0(physical)
    arr = (p0(physical)+1j*np.sqrt(curvature))/q0(physical)
    spec = np.fft.fft(arr)/m0
    a = np.zeros(m, dtype=complex)
    a[keep] = 1j*spec[fr[keep].astype(int)%m0].imag

    def metric(t):
        k = curvature+ramp*t
        u = u0-curvature*t-ramp*t*t/2
        w = w0*np.exp(u0*t-curvature*t*t/2-ramp*t**3/6)
        return k, u, w

    # Reconstruct Q and P on any fixed material grid in the quadrant chart.
    def material(t, a, target):
        k, _, _ = metric(t)
        field = np.fft.ifft(a)*m
        harmonic = field.imag/a[0].imag
        if harmonic.min() <= 0:
            raise ValueError('lost positive coordinate Jacobian')
        integral = np.fft.fft(harmonic)/m
        integral[0] = 0
        integral[1:] /= 1j*fr[1:]
        th = y+(np.fft.ifft(integral)*m).real
        th -= th[0]
        exp_grid = np.r_[th,period]
        q = np.sqrt(k)/field.imag
        p = q*field.real
        qs = CubicSpline(exp_grid,np.r_[q,q[0]],bc_type='periodic')(target)
        ps = CubicSpline(exp_grid,np.r_[p,p[0]],bc_type='periodic')(target)
        return qs, ps, (k+ps*ps)/qs

    fangles = np.linspace(0,np.pi,len(frames))

    def rhs(t,a,fs):
        k,u,w = metric(t)
        A = np.fft.ifft(a)*m
        Ay = np.fft.ifft(4j*fr*a)*m
        B = abs(A)**2
        jb = np.fft.fft(B)/m
        jb[0] = 0
        jb[1:] /= 4j*fr[1:]
        J = (np.fft.ifft(jb)*m).real
        R = -u*(J*Ay+A.real+A*B) + 1j*ramp/(2*k)*A.imag
        da = 1j*(np.fft.fft(R)/m).imag + 4*fr*a[0].imag*a
        da[~keep] = 0
        _, p, s = material(t,a,fangles)
        dframes = np.empty_like(fs)
        dframes[:,0] = w*fs[:,1]
        dframes[:,1] = s[:,None]*fs[:,3]
        dframes[:,2] = p[:,None]*fs[:,3]
        dframes[:,3] = -s[:,None]*fs[:,1]-p[:,None]*fs[:,2]
        return da,dframes

    steps = math.ceil(duration/max_step)
    dt = duration/steps
    worst = 0
    for j in range(steps):
        t = j*dt
        y1, f1 = rhs(t,a,frames)
        y2, f2 = rhs(t+dt/2,a+dt*y1/2,frames+dt*f1/2)
        y3, f3 = rhs(t+dt/2,a+dt*y2/2,frames+dt*f2/2)
        y4, f4 = rhs(t+dt,a+dt*y3,frames+dt*f3)
        a += dt*(y1+2*y2+2*y3+y4)/6
        frames += dt*(f1+2*f2+2*f3+f4)/6
        q, p, s = material(t+dt,a,angles)
        _,_,w = metric(t+dt)
        worst = max(worst, np.max((abs(q+s)/2+np.hypot((q-s)/2,p))/w))

    k,u,w = metric(duration)
    q,p,s = material(duration,a,angles)
    fs = frames.reshape(-1,12)
    pole = []
    for row in [fs[0],fs[-1]]:
        pole.append([float(np.hypot(*row[:2])),float(row[2]),
                     float(np.arctan2(row[5],np.hypot(*row[3:5])))])
    basis = np.einsum('nik,njk->nij',frames[:,1:],frames[:,1:])
    L=5.553
    radius = np.hypot(fs[:,0],fs[:,1])
    fq,fp,_ = material(duration,a,fangles)
    z = fs[:,2]
    lo = np.max(np.maximum(np.abs(fs[:,0]),np.abs(fs[:,1]))-.4*z)
    hi = np.max(np.sum(np.abs(fs[:,:2]),axis=1)/np.sqrt(2)-.4*z)
    # Independent check of the angle Codazzi integration using radially
    # integrated frames. It measures both the input error and its variation.
    fc=np.stack([w*frames[:,2],
                 u*frames[:,2]+fp[:,None]*frames[:,3],
                 -u*frames[:,1]+fq[:,None]*frames[:,3],
                 -fp[:,None]*frames[:,1]-fq[:,None]*frames[:,2]],axis=1)
    pred=frames[0]+cumulative_simpson(fc,x=fangles/4,axis=0,initial=0)
    info=dict(r=w,ax=pole,qmin=float(q.min()),qmax=float(q.max()),
              peak=float(worst),lower=float(lo),upper=float(hi),
              gap=float((hi-lo)/np.sqrt(1.16)),minNZ=float(fs[:,11].min()),
              minU=float(fs[:,5].min()),minCone=float(np.min(
                  -(fs[:,0]*fs[:,9]+fs[:,1]*fs[:,10])/radius)),
              z=[float(z.min()),float(z.max())],rad=float(radius.max()),
              curvatureSwitch=float(np.min(w*L*(q-p*p/(w*L-q)))),
              numerical=dict(modes=modes,tau=duration,kSlope=ramp,
                  maxFrameAngularMismatch=float(abs(pred-frames).max()),
                  maxOrthonormalityError=float(np.max(abs(basis-np.eye(3)))),
                  spectralTail=float(np.max(abs(a[(abs(fr)>=modes-2)&keep])))))
    pspec=np.fft.fft(p)
    fmat=frequency(m_in)
    pp=np.zeros_like(pspec)
    pp[1:]=pspec[1:]/(4j*fmat[1:])
    dp=np.fft.ifft(4j*fmat*pspec).real
    ip=np.fft.ifft(pp).real
    return dict(q=q.tolist(),p=p.tolist(),sTrace=s.tolist(),dp=dp.tolist(),
                ip=ip.tolist(),w0=w,u0=u,k0=k,wide=pole[1],f=fs.tolist(),info=info)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input')
    ap.add_argument('output')
    ap.add_argument('--modes',type=int,default=86)
    ap.add_argument('--time',type=float,default=.0075)
    ap.add_argument('--k',type=float,default=.7)
    ap.add_argument('--ramp',type=float,default=0.)
    ap.add_argument('--step',type=float,default=.00015)
    args=ap.parse_args()
    result=evolve(json.load(open(args.input)),args.modes,args.time,args.k,args.ramp,args.step)
    with open(args.output,'w') as f:
        json.dump(result,f,separators=(',',':'))
    print(json.dumps(result['info']))

