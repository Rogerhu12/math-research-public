"""Full mixed angular boundary values for a quarter-turn gluing of two real polar disks."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,root
from numba import njit
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk,rhs


def arc_table(a,R,peak,k1,k2,neck,blend,nstep):
    B=2*a*(1-a*a)/R;w=np.sqrt(1-2*a*a)
    alpha=-np.arctan((1-3*a*a)/(2*a*w))
    kc=B/((1-a*a)**2*w)
    rows=[]
    def interval(length,k,kfinal):
        nonlocal alpha
        if length<1e-12:raise ValueError('degenerate meridian interval')
        d=length/nstep
        for i in range(nstep):
            z=np.array([i,i+.5,i+1])/nstep
            angle=alpha+length*(k*z+(kfinal-k)*(z**3-.5*z**4))
            curvature=k+(kfinal-k)*(3*z**2-2*z**3)
            rows.append(np.r_[d,angle,curvature])
        alpha+=length*(k+kfinal)/2
    interval(blend,kc,k1)
    interval((peak-blend*k1/2-alpha)/k1,k1,k1)
    interval(blend,k1,0)
    if neck>0:interval(neck,0,0)
    interval(blend,0,-k2)
    interval(alpha/k2,-k2,-k2)
    return np.array(rows)


@njit
def arc_rhs(x,angle,bend,j,modes):
    c=np.cos(angle)
    y=x.copy();y[1]=-np.tan(angle)
    return c*rhs(y,-bend/(x[0]*c**3),j,modes)


@njit
def carry(x,table,j,modes):
    for row in table:
        h=row[0]
        u=arc_rhs(x,row[1],row[4],j,modes)
        v=arc_rhs(x+.5*h*u,row[2],row[5],j,modes)
        w=arc_rhs(x+.5*h*v,row[2],row[5],j,modes)
        z=arc_rhs(x+h*w,row[3],row[6],j,modes)
        x=x+h/6*(u+2*v+2*w+z)
    return x


@njit
def base_rhs(x,a,k):
    c=np.cos(a)
    return np.array([-np.sin(a),c,c*x[3],3*k*x[2]/(x[0]*c*c),np.sqrt(max(0.,-k/(x[0]*c)))])


@njit
def physical(a,R,table):
    B=2*a*(1-a*a)/R;z=np.sqrt(1-2*a*a)
    x=np.array([R,0.,-8*a**3/(3*B),-2*a/z,0.])
    stations=np.zeros((len(table)+1,4))
    kmax=B/((1-a*a)**2*z)
    for i,row in enumerate(table):
        h=row[0];c=np.cos(row[1])
        stations[i]=np.array([x[0],x[1],c,-np.sin(row[1])])
        kmax=max(kmax,c/x[0],abs(row[4]))
        u=base_rhs(x,row[1],row[4]);v=base_rhs(x+h*u/2,row[2],row[5])
        w=base_rhs(x+h*v/2,row[2],row[5]);z1=base_rhs(x+h*w,row[3],row[6])
        x+=h/6*(u+2*v+2*w+z1)
    stations[-1]=np.array([x[0],x[1],1.,0.])
    D=0.
    for f,d,nr,ny in stations:D=max(D,2*np.hypot(f,x[1]-d))
    for i in range(201):
        r=a*i/200;q=r*r;g=np.sqrt(1-2*q)
        D=max(D,2*np.hypot(2*r*(1-q)/B,x[1]+2*(g**3-z**3)/(3*B)))
    rwork=D/10+.012;supp=1e20
    for f,d,nr,ny in stations:
        supp=min(supp,nr*f+.08*ny*(x[1]-d)-rwork*(nr**2+.08*ny**2))
    for i in range(201):
        r=a*i/200;q=r*r;g=np.sqrt(1-2*q)
        nr,ny=2*r*g/(1-q),(1-3*q)/(1-q)
        f,y=2*r*(1-q)/B,x[1]+2*(g**3-z**3)/(3*B)
        supp=min(supp,nr*f+.08*ny*y-rwork*(nr**2+.08*ny**2))
    return np.concatenate((x,np.array([D,kmax,rwork*kmax,supp])))


def terminal(cap,qu,order):
    cs=[np.zeros(len(cap.b.ids))];low=[];hc=[];err=[]
    a=cap.a;R=2*a*(1-a*a)/cap.B;h=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
    for j in range(1,order+1):
        c,k,m,e=cap.particular(j,cs);err.append(float(e))
        nlist=np.arange(2*j,2,-4,dtype=np.int64)
        A=np.zeros((j+1,2*j+1));B=np.zeros_like(A)
        for s in range(1,j+1):
            for l in range(-s,s+1,2):
                A[s,j+l]=np.mean(k[s]*np.cos(2*l*cap.theta))
                B[s,j+l]=-np.mean(m[s]*np.sin(2*l*cap.theta))
        lin=np.array([[cap.hom[n][1],cap.hom[n][2]] for n in nlist]).ravel()
        x=carry(np.r_[R,h,A.ravel(),B.ravel(),lin],qu,j,nlist)
        offset=2+(j%2==0)*A.size
        obj=x[offset:offset+A.size].reshape(A.shape)[j]*(2 if j%2 else -2)
        hs={}
        for i,n in enumerate(nlist):
            H=x[2+2*A.size+2*i+(j%2==0)]
            if abs(H)<1e-10:raise ArithmeticError('zero auxiliary reflection mode')
            value=-obj[j+n//2]/H
            hs[int(n)]=float(value)
            c+=cap.hom[n][0]*value
        cs.append(c);hc.append(hs);low.append(float(obj[j+1]) if j%2 else 0.)
    return low,hc,err


def main():
    p=argparse.ArgumentParser();p.add_argument('cfg');p.add_argument('out',type=Path);args=p.parse_args()
    cfg=json.loads(Path(args.cfg).read_text());args.out.mkdir(exist_ok=True,parents=True)
    R=cfg['R'];records=[]
    def record(name,pars,res,geo,sub,radial):
        rec=dict(label=name,parameters=list(map(float,pars)),loads=res[0],real_polar_heights=res[1],
                 polar_residual=res[2],physical=geo.tolist(),substeps=sub,radial_order=radial)
        records.append(rec);(args.out/'summary.json').write_text(json.dumps(records,indent=2))
        print('NONPLANAR_QUARTER_TURN_DISKS',json.dumps(rec),flush=True)
    tested=[]
    for a,k1,k2 in cfg['specifications']:
        cap=PolarDisk(a,R,cfg['radial_order'],5)
        def get(x,sub):
            return arc_table(a,R,x[0],k1,k2,x[1],cfg['blend'],sub)
        def focusing(x):
            if not (.65<x[0]<1.53 and .04<x[1]<1.8):return np.array([10.,10.])
            g=physical(a,R,get(x,cfg['steps']))
            return np.array([g[2],g[4]-4*np.pi/11])
        ret=root(focusing,[.97,.53],tol=2e-10)
        if not ret.success:continue
        peak,neck=ret.x;qu=get(ret.x,cfg['steps']);geo=physical(a,R,qu)
        res=terminal(cap,qu,5)
        pars=(a,peak,k1,k2,neck)
        record('new_physical_quarter_turn',pars,res,geo,cfg['steps'],cfg['radial_order'])
        tested.append((a,k1,k2,peak,neck,geo[7],geo[8],res[0][2]))
    # Price every viable opposite-cubic pair with a common donor. Alter real
    # meridional bending rates while the first reflection and action stay fixed.
    for i,left in enumerate(tested):
        for right in tested[i+1:]:
            if left[0]!=right[0] or left[-1]*right[-1]>=0 or max(left[5],right[5])>=1:continue
            a=left[0];cap=PolarDisk(a,R,cfg['radial_order'],5)
            def mixed(t):
                return (1-t)*np.array(left[1:5])+t*np.array(right[1:5])
            def equations(u):
                if not (-.15<u[2]<1.15 and .6<u[0]<1.5 and .02<u[1]<2.):return [10.,10.,10.]
                k1,k2,_,_=mixed(u[2]);tab=arc_table(a,R,u[0],k1,k2,u[1],cfg['blend'],cfg['steps'])
                geom=physical(a,R,tab);z=terminal(cap,tab,3)
                return [geom[2],geom[4]-4*np.pi/11,z[0][2]]
            x=mixed(.5);sol=root(equations,[x[2],x[3],.5],tol=2e-9)
            if sol.success:
                peak,neck,t=sol.x;k1,k2,_,_=mixed(t)
                r=cfg['check_radial'];sub=cfg['check_steps'];c=PolarDisk(a,R,r,5)
                q=arc_table(a,R,peak,k1,k2,neck,cfg['blend'],sub)
                record('first_and_third_quarter_turn', [a,peak,k1,k2,neck],terminal(c,q,5),physical(a,R,q),sub,r)
                return


if __name__=='__main__':main()
