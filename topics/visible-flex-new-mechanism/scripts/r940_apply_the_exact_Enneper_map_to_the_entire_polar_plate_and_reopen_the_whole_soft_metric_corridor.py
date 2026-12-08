"""Develop the entire polar plate into an exact Enneper chart, then vary its true soft exterior."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from broad_profile import H, R, delta, expansion, meridian, BroadCarrier, RoundedReleasedDisk
from complete_green_ranges import solve,integrate
from all_level_pressure import transpose

ALPHA=1/25000
C=ALPHA**2/3
FREQ=((.7,1.3),(1.3,.7),(.7,.7),(1.8,.9),(.9,1.8),(1.4,1.4))


def S(t):
    q=np.clip(t,0.,1.)
    return (q**3*(10-15*q+6*q*q),
            30*q*q*(1-q)**2,
            60*q*(1-q)*(1-2*q))


def full_ambient(W):
    """Ordinary (value, two first, three second) map, applicable in every material chart."""
    W=np.asarray(W)
    z=W[...,0]+1j*W[...,2]
    h=W[...,1]
    v=h[...,0]
    sg=np.sign(v)
    w,d,dd=S((abs(v)-H)/(3-H))
    d*=sg/(3-H)
    dd/=(3-H)**2
    def transform(poly,df,ddf,realpart,parity):
        z0=z[...,0]
        t0=poly(z0)
        first=df(z0)
        second=ddf(z0)
        world=np.stack((w*t0,w*first*z[...,1]+d*h[...,1]*t0,
                           w*first*z[...,2]+d*h[...,2]*t0,
                           *(w*(second*z[...,i]*z[...,j]+first*z[...,k])
                             +d*(h[...,i]*first*z[...,j]+h[...,j]*first*z[...,i]+h[...,k]*t0)
                             +dd*h[...,i]*h[...,j]*t0 for i,j,k in ((1,1,3),(1,2,4),(2,2,5)))),axis=-1)
        return (world.real if realpart else world.conj())*(sg[...,None] if parity else 1.)
    hor=z-C*transform(lambda u:u**3,lambda u:3*u*u,lambda u:6*u,False,False)
    vert=h+ALPHA*transform(lambda u:u*u,lambda u:2*u,lambda u:2.,True,True)
    return np.stack((hor.real,vert,hor.imag),axis=-1)


def exact_axes(waist,L):
    ob=BroadCarrier(waist,L,(.85,-.85))
    x,w=leggauss(64)
    breaks=[0.,delta,1-delta,1.]
    for yl in (H+.04,H+.42*L,H+.42*L+.04):
        breaks.append(brentq(lambda t: meridian(t,L)[1][0]-yl,0,1))
    res=np.array([H,H])
    s=np.array([0.,waist.period/4])
    for a,b in zip(sorted(breaks),sorted(breaks)[1:]):
        tv=(a+b)/2+(b-a)*x/2
        W,_=ob.field(np.tile(s,len(tv)),np.repeat(tv,2))
        T=full_ambient(W)[:,2].reshape(len(tv),2,3)
        res+=(b-a)/2*w@np.linalg.norm(T,axis=2)
    rim,_=ob.field(s,np.ones(2))
    for j in range(2):
        z=complex(rim[j,0,0],rim[j,0,2])
        v=abs(z)*(1+x)/2
        res[j]+=abs(z)/2*(w@(1+3*C*v*v))
    return res


def geometry(seed,waist,L):
    s=seed['s'];na=len(s);tv=seed['t'];yh=seed['wall_y']
    orig=seed['material_s_on_each_ring']
    ob=BroadCarrier(waist,L,(.85,-.85))
    rows=[]
    for t,lab in zip(tv,orig):
        raw,_=ob.field(lab,np.full(na,t))
        rows.append(raw)
    W=np.stack(rows)
    rim=W[-1,: ,0][:,[0,2]]
    caprows=max(30,na//12)
    q=(np.arange(caprows-1,0,-1)/caprows)[:,None,None]*rim
    q=np.vstack((q.reshape(-1,2),np.zeros(2)))
    top=np.zeros((len(q),6,3))
    top[:,0,:]=np.column_stack((q[:,0],np.full(len(q),H+L+R),q[:,1]))
    top[:,1,0]=1;top[:,2,2]=1
    top=full_ambient(top)
    cyl=seed['V'][:len(yh)*na]
    W=full_ambient(W)
    V=np.vstack((cyl,W[:,:,0].reshape(-1,3),top[:,0]))
    return V,seed['F'],W,top


def active_steps(V,L):
    """All soft upper regions share the same C2 ambient formula, vanishing on the complete seat."""
    x,y,z=V.T
    rho=np.linalg.norm(V-np.array([0.,H+L+R,0.]),axis=1)
    mask=S((y-H)/1.1)[0]*S((rho-.4)/.9)[0]
    return np.stack([mask*np.sin(a*x)**2*np.sin(b*z)**2 for a,b in FREQ])


def move_soft_six(W,L,coeff,amplitude):
    """The exact C2 material six jets of the accepted ambient world move."""
    def chain(v,f,fp,fpp):
        a,b=v[...,1],v[...,2]
        return np.stack((f,fp*a,fp*b,fp*v[...,3]+fpp*a*a,fp*v[...,4]+fpp*a*b,fp*v[...,5]+fpp*b*b),axis=-1)
    def multiply(a,b):
        v=a*b[...,0,None]+b*a[...,0,None]
        v[...,0]=a[...,0]*b[...,0]
        v[...,3]+=2*a[...,1]*b[...,1]
        v[...,4]+=a[...,1]*b[...,2]+a[...,2]*b[...,1]
        v[...,5]+=2*a[...,2]*b[...,2]
        return v
    def sp(v,a,b):
        f,fp,fpp=S((v[...,0]-a)/b)
        return chain(v,f,fp/b,fpp/(b*b))
    def sin2(v,k):
        t=k*v[...,0]
        return chain(v,np.sin(t)**2,k*np.sin(2*t),2*k*k*np.cos(2*t))
    x,y,z=W[...,0],W[...,1],W[...,2]
    yr=y.copy();yr[...,0]-=H+L+R
    rr=multiply(x,x)+multiply(yr,yr)+multiply(z,z)
    r=np.sqrt(np.maximum(rr[...,0],0.))
    safe=np.maximum(r,.2)
    rho=chain(rr,r,.5/safe,-.25/safe**3)
    mask=multiply(sp(y,H,1.1),sp(rho,.4,.9))
    profile=sum(c*multiply(sin2(x,a),sin2(z,b)) for c,(a,b) in zip(coeff,FREQ))
    out=W.copy()
    out[...,1]+=amplitude*multiply(mask,profile)
    return out

def evaluate(V,F,na):
    u,g,area,eq=solve(V,F,na)
    levels,left,right,rep=integrate(V,F,u,g,area)
    return u,levels,left,right,dict(rep,**eq)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=Path(sys.argv[2]),Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    waist=RoundedReleasedDisk(root,P,cfg)
    f=lambda a:float(np.diff(exact_axes(waist,a))[0])
    L=brentq(f,2.10,2.32,xtol=1e-13)
    axes=exact_axes(waist,L)
    print('WHOLE_POLAR_PLATE_TRUE_MERIDIANS',json.dumps(dict(root=L,ends=[f(2.10),f(2.32)],lengths=axes.tolist())),flush=True)
    coeff=None
    for j,name in enumerate(cfg['members']):
        with np.load(next(root.rglob(name))) as z:
            na=len(z['s']);V,F,W,top=geometry(z,waist,L)
            u,levels,left,right,rep=evaluate(V,F,na)
            J=rep['exact_PL_positive_price']
            G,adj,load,ch=transpose(V,F,u,levels,left,right,na,J)
            basis=active_steps(V,L)
            work=basis@G[:,1]
            if coeff is None:coeff=-work/max(1e-20,np.sum(abs(work)))
            dy=coeff@basis
            # All soft Cartesian columns have a literal even x,z trace. The mirror feet are fixed.
            gram=top[:,1:3]@top[:,1:3].swapaxes(1,2)
            # Use the true material vertices before the horizontal cubic map.
            planar=z['upper_plane_cartesian_vertices']
            # Old and new L differ: use the undeformed polar derivative to recover exact radius squared.
            # The cubic yz derivatives equal 2 alpha times x,-z. This also verifies that each is in its correct chart.
            q2=(top[:,1,1]**2+top[:,2,1]**2)/(4*ALPHA**2)
            err=np.max(abs(gram-(1+3*C*q2)[:,None,None]**2*np.eye(2)))
            np.savez_compressed(out/f'whole-broadened-Enneper-field-and-adjoint-{j}.npz',
                V=V,F=F,green=u,levels=levels,coarea_left=left,coarea_right=right,actual_shape_load=G,adjoint=adj,
                polar_cartesian_six=top,side_six=W,s=z['s'],registered_s=z['material_s_on_each_ring'],t=z['t'],wall_y=z['wall_y'],
                L=L,axis_lengths=axes,parameter=ALPHA,world_active_coefficients=coeff)
            rep.update(na=na,root=L,axes=axes.tolist(),working_area=rep['area'],whole_plate_gram=float(err),
              support_work=work.tolist(),coeff=coeff.tolist(),slope=float(work@coeff),adjoint_residual=ch['adjoint_residual'],
              physical_D_lower_sample=float(2*np.linalg.norm(V,axis=1).max()))
            print('NEW_ENTIRE_PLATE_AND_FULL_PHYSICAL_GREEN',json.dumps(rep,allow_nan=False),flush=True)
            if err>5.e-12 or abs(ch['reassembled_price']-J)>1e-7 or rep['slope']>=0:
                raise ArithmeticError('world radius/gradient/independent price')
            ep=cfg['world_amplitude']
            vals=[]
            for amp in (ep,-ep):
                Y=V.copy();Y[:,1]+=amp*dy
                st=evaluate(Y,F,na)[-1]
                vals.append(st['exact_PL_positive_price'])
            finaltop=move_soft_six(top,L,coeff,ep)
            finalside=move_soft_six(W,L,coeff,ep)
            measured=np.vstack((finalside[:,:,0].reshape(-1,3),finaltop[:,0]))
            original=V[-len(measured):].copy();original[:,1]+=ep*dy[-len(measured):]
            if abs(measured-original).max()>2e-13:raise ArithmeticError('independent true position in material two-jet map')
            np.savez_compressed(out/f'accepted-whole-physical-sphere-ordinary-jets-{j}.npz',polar_cartesian_six=finaltop,side_six=finalside,
                                coefficients=coeff,amplitude=ep,lower_reflection=np.array([1.,-1.,1.]))
            rep.update(two_actual=vals,actual_difference=(vals[0]-vals[1])/(2*ep))
            (out/f'whole-soft-corridor-physical-price-{j}.json').write_text(json.dumps(rep,indent=2)+'\n')
            print('WHOLE_SOFT_POLAR_AND_SIDE_WORLD_STEP',json.dumps(rep,allow_nan=False),flush=True)
            if vals[0]>=J or abs(rep['slope']-rep['actual_difference'])>.03*max(abs(rep['slope']),1e-8):
                raise ArithmeticError('two actual open-corridor world perturbations')

if __name__=='__main__':
    main()
