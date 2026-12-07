"""Integrate the periodic Gauss--Codazzi equations in the time dependent reciprocal coordinate."""
import ast
import json
import sys
from pathlib import Path

import numpy as np
from scipy.fft import rfft, irfft
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

config = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2])
out.mkdir(exist_ok=True, parents=True)
text = Path(config['profile_constructor']).read_text()
bootstrap = text[text.index('seat_source ='):text.index("period = float(g['P'])")]
environment = dict(Path=Path,config=config,ast=ast,np=np,solve_ivp=solve_ivp)
exec(compile(bootstrap,config['profile_constructor'],'exec'),environment)
g = environment['g']
period = g['P']
ramp = config['negative_width']
dmax = ramp*config['negative_slope']
height = config['hard_half_height']
nray = config['independent_material_rays']
s = np.arange(nray)*period/nray
xy, normal, tang, _, _ = g['profile'](s)
def world(x):
    return np.column_stack([x[:,0],np.zeros(len(x)),x[:,1]])
def inward_rays():
    return np.column_stack([np.unwrap(np.arctan2(normal[:,1],normal[:,0])),world(xy)+[0,height,0],world(tang),
                            np.tile([0,1,0],(nray,1)),-world(normal)])

# Values at these fixed material rays use Lagrange interpolation on eight consecutive angle nodes.
def interpolate(field, points):
    n = len(field)
    j = points*(n/(2*np.pi))
    i = np.floor(j).astype(np.int64)-3
    t = j-i
    w = np.ones((len(j),8))
    for k in range(8):
        for h in range(8):
            if h != k:
                w[:,k] *= (t-h)/(k-h)
    return np.einsum('ij,ij...->i...',w,field[(i[:,None]+np.arange(8))%n])

def maxnorm(x):
    return float(np.linalg.norm(x,axis=-1).max())

def solve(n):
    x = np.arange(n)*2*np.pi/n
    modes = np.arange(n//2+1)
    wave = (1j*modes).astype(complex)
    wave[-1] = 0
    inv = np.zeros(len(modes),complex)
    inv[1:-1] = 1/wave[1:-1]
    quarter = np.minimum(x%(np.pi),np.pi-(x%np.pi))
    sample = np.linspace(0,g['qq'],32769)
    orig = np.interp(quarter,g['sol'](sample)[0],sample)
    for _ in range(5):
        orig = np.clip(orig-(g['sol'](orig)[0]-quarter)/g['curvature'](orig)[0],0,g['qq'])
    initial = np.array([1/g['curvature'](orig)[0],np.zeros(n)])
    # State is flat for the RK stages: p,q then L,J,J',beta,axis x/y, followed by independent physical rays.
    offset = 2*n+6
    z = np.r_[initial.ravel(),[1.,1.,0.,0.,float(g['A']),height],inward_rays().ravel()]
    def parts(y):
        return y[:2*n].reshape(2,n),y[2*n:offset],y[offset:].reshape(nray,13)

    def partials(y,decay):
        (p,q),(length,J,j,beta,ax,ay),rays = parts(y)
        alpha = j/J
        C = q*q-(decay*p)**2
        primitive = irfft(rfft(C)*inv,n=n)
        B = alpha*(primitive-primitive[0])
        return p,q,length,J,j,alpha,C,B,beta,rays

    def rhs(y,decay):
        p,q,length,J,j,alpha,C,B,beta,rays = partials(y,decay)
        dx = irfft(rfft(np.stack([p,q]),axis=1)*wave,n=n,axis=1)
        dp = -B*dx[0]-dx[1]/length+alpha*p*(1-C)
        dq = -B*dx[1]-decay*decay*dx[0]/length-alpha*q*(1+C)
        xx = rays[:,0]
        pp,qq,bb = interpolate(np.column_stack([p,q,B]),xx).T
        m = qq/pp
        nn = qq*m-decay*decay*pp
        _,E,V,N = np.split(rays[:,1:],4,axis=1)
        raydot = np.column_stack([bb+qq/(length*pp),V,m[:,None]*N,nn[:,None]*N,
                                  -m[:,None]*E-nn[:,None]*V])
        return np.r_[dp,dq,alpha*length*C.mean(),j,decay*decay*J,decay*decay*p[0],
                     np.sin(beta),np.cos(beta),raydot.ravel()]
    def advance(start,until,y,d):
        v = start
        steps = 0
        while v < until-1.e-14:
            p,q,length,J,j,alpha,C,B,beta,rays = partials(y,d(v))
            speed = max(.001,np.abs(B).max()+d(v)/length)
            h = min(config['max_temporal_step'],.65*(2*np.pi/n)/speed,until-v)
            k1 = rhs(y,d(v))
            k2 = rhs(y+h*k1/2,d(v+h/2))
            k3 = rhs(y+h*k2/2,d(v+h/2))
            k4 = rhs(y+h*k3,d(v+h))
            y = y+h/6*(k1+2*k2+2*k3+k4)
            v += h
            steps += 1
            if not np.isfinite(y).all() or y[:n].min()<.25:
                raise ValueError(('lost positive p or finite state',n,v,float(np.min(y[:n]))))
        return y,steps

    def prefix(steps):
        c = steps.copy()
        k = 1
        while k < len(c):
            c[k:] = c[:-k]@c[k:]
            k *= 2
        return np.concatenate([np.eye(4)[None],c])

    def snapshots(y,v,decay,tag):
        p,q,L,J,j,alpha,C,B,beta,rays = partials(y,decay)
        _,blocks,_ = parts(y)
        dx = 2*np.pi/n
        def conn(pp,qq):
            a = np.zeros((n,4,4))
            a[:,0,1] = L*alpha*pp
            a[:,1,0] = -a[:,0,1]
            a[:,0,2] = -L
            a[:,2,0] = L
            a[:,1,2] = -L*qq
            a[:,2,1] = L*qq
            a[:,0,3] = L*pp
            return a
        a = conn(p,q)
        shift = np.exp(1j*modes*dx/2)
        pm,qm = irfft(rfft(np.array([p,q]),axis=1)*shift,n=n,axis=1)
        am = conn(pm,qm)
        ident = np.eye(4)
        k1 = a
        k2 = (ident+dx*k1/2)@am
        k3 = (ident+dx*k2/2)@am
        k4 = (ident+dx*k3)@np.roll(a,-1,axis=0)
        a0 = np.array([[0,np.sin(beta),-np.cos(beta),blocks[4]],
                       [0,np.cos(beta),np.sin(beta),blocks[5]],[1,0,0,0],[0,0,0,1]])
        frames = a0@prefix(ident+dx/6*(k1+2*k2+2*k3+k4))
        primitive = irfft(rfft(p)*inv,n=n)
        native = (L/J)*(p.mean()*x+primitive-primitive[0])
        actual_period = 2*np.pi*L*p.mean()/J
        # This inverse is computed independently of the evolved dx/dv material-ray equation.
        xx = CubicSpline(np.r_[native,actual_period],np.r_[x,2*np.pi])(s)
        px,qx = interpolate(np.column_stack([p,q]),xx).T
        fx = interpolate(frames[:-1,:3,:].reshape(n,12),xx).reshape(nray,3,4)
        E,V,Ni,X = fx.transpose(2,0,1)
        k = 1/px
        m = qx/px
        nn = qx*m-decay*decay*px
        W = np.stack([X,J*E,V,(J*J*k)[:,None]*Ni-J*j*V,
                      j*E+(J*m)[:,None]*Ni,nn[:,None]*Ni],axis=1)
        Xr,Er,Vr,Nr = np.split(rays[:,1:],4,axis=1)
        angle_error = (xx-rays[:,0]+np.pi)%(2*np.pi)-np.pi
        # A separate ring derivative check uses material-ray positions and tangents plus the analytic material jets.
        ds = 1j*np.arange(nray//2+1)*(2*np.pi/period)
        ds[-1] = 0
        er = irfft(rfft(np.stack([Xr,J*Er,Vr]),axis=1)*ds[None,:,None],n=nray,axis=1)-W[:,[1,3,4]].transpose(1,0,2)
        qs = irfft(rfft(q)*wave,n=n)*J/(L*p)
        first_focus = j*(1+q*q)-qs
        tight = -J/first_focus.min() if first_focus.min()<0 else np.inf
        jac_closure = float(np.max(np.abs(frames[-1]-a0)))
        principal = (k+nn+np.hypot(k-nn,2*m))/2
        negative = (k+nn-np.hypot(k-nn,2*m))/2
        summary = dict(angles=n,v=v,J=J,Jprime=j,reciprocal_period=L,material_period_error=float(actual_period-period),
                       frame_closure=jac_closure,material_angle_error=float(abs(angle_error).max()),
                       independent_world_X=maxnorm(X-Xr),independent_E=maxnorm(E-Er),
                       independent_V=maxnorm(V-Vr),independent_N=maxnorm(Ni-Nr),
                       radial_Xs_and_angular_Fss_Fvs=[maxnorm(e) for e in er],
                       max_q=float(abs(q).max()),max_qs=float(qs.max()),first_ruling_focus=float(tight),
                       maximum_positive_curvature=float(principal.max()),maximum_negative_magnitude=float(-negative.min()),
                       radial_range=[float(X[:,1].min()),float(X[:,1].max())],
                       strong_axis_xyz=X[0].tolist(),weak_axis_xyz=X[nray//4].tolist())
        print('reciprocal complete solution',tag,json.dumps(summary),flush=True)
        np.savez_compressed(out/f'{tag}-{n}.npz',material_s=s,reciprocal_x=x,material_at_x=native,p=p,q=q,q_s=qs,
                            reciprocal_x_at_material_s=xx,world_six=W,outward=-Ni,world_independent_rays=rays,
                            angular_curvature=k,mixed_curvature=m,longitudinal_curvature=nn,summary=json.dumps(summary))
        return W
    ramp_state,count = advance(0,ramp,z,lambda v:.12*v)
    observed = {'ramp':snapshots(ramp_state,ramp,dmax,'ramp')}
    end = ramp+config['drop_width']
    drop_state,count2 = advance(ramp,end,ramp_state,lambda v:max(0.,dmax*(end-v)/config['drop_width']))
    observed['flat-exit'] = snapshots(drop_state,end,0.,'flat-exit')
    state = ramp_state
    t = ramp
    for end in config['long_shoulder_exits']:
        state,count3 = advance(t,end,state,lambda v:dmax)
        observed[f'long-{end}'] = snapshots(state,end,dmax,f'long-{end}')
        t = end
    return observed

previous = None
for n in config['reciprocal_angular_resolutions']:
    try:
        sampled = solve(n)
        if previous:
            print('complete six-jet refinement',n,
                  {k:np.linalg.norm(v-previous[k],axis=-1).max(axis=0).tolist() for k,v in sampled.items()},flush=True)
        previous = sampled
    except Exception as exc:
        print('this refinement stopped with',n,repr(exc),flush=True)
        if n==config['reciprocal_angular_resolutions'][-1]:
            raise
