"""Develop actual wide-square Goursat solutions on the smaller saddle's full material disk."""
import json
import pathlib
import subprocess
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
import previous_development as prior


def analytical(r,u,H):
    r,u=np.broadcast_arrays(r,u)
    e=np.exp(1j*u);g=np.exp(-3j*u);l=1+r*r
    def xyz(z,h):
        return np.stack([z.real,z.imag,h],axis=-1)
    f=xyz(r*e-r**3*g/3,H+r*r*np.cos(2*u))
    a=xyz(e-r*r*g,2*r*np.cos(2*u))/l[...,None]
    b=xyz(1j*(e+r*r*g),-2*r*np.sin(2*u))/l[...,None]
    return f,np.stack([a,b,np.cross(a,b)],axis=-1)


class PhysicalChart(prior.LabelChart):
    def physical(self,x,y):
        a,b=x.copy(),y.copy()
        for i in range(30):
            v=self.values(a,b)
            dx=x-v[:,0];dy=y-v[:,1]
            err=np.max(np.hypot(dx,dy))
            if err<1e-12:
                break
            A,B,P,Q=v[:,2:].T
            factor=1-A*B
            da=(dx+B*dy)/(factor*P);db=(A*dx+dy)/(factor*Q)
            scale=np.maximum(1.,np.hypot(da,db)/.09)
            a+=da/scale;b+=db/scale
        if err>=1e-12:
            raise ArithmeticError(('actual inverse',i,err))
        return v,np.stack([a,b],axis=-1)


def matrix(chart,r,u):
    c,s=np.cos(u+np.pi/4),np.sin(u+np.pi/4)
    z,labels=chart.physical(r*c,r*s);A,B,P,Q=z[:,2:].T
    lam=1+r*r
    base=2/lam**2
    fac=base/(1-A*B)
    # Build the difference directly; every component is exactly zero on the full square.
    l=2*A*fac;m=2*A*B*fac;n=2*B*fac
    ds=l*c*c+2*m*c*s+n*s*s
    dt=(n-l)*s*c+m*(c*c-s*s)
    du=l*s*s-2*m*c*s+n*c*c
    ss=2*base*c*s+ds;su=base*(c*c-s*s)+dt;uu=-2*base*s*c+du
    return ds,dt,ss,su,uu,z,labels


def world(chart,c,nr,nu):
    cut,outer,H=c['square'],c['outer'],c['height']
    u=np.arange(nu)*2*np.pi/nu;p=np.linspace(cut,outer,nr+1)
    Q=np.tile(np.eye(3),(nu,1,1));delta=np.zeros((nu,3))
    fields={k:[] for k in ('six','principal_components','labels','ABPQ','source_difference','normals')}
    for i,r in enumerate(p):
        lam=1+r*r;radius=r*lam;rp=(1+3*r*r)/lam
        base,frame=analytical(r,u,H);_,_,ss,su,uu,data,labels=matrix(chart,r,u)
        E=Q@frame;e,t,n=np.moveaxis(E,-1,0)
        Y=np.stack([base+delta,e,radius*t,ss[:,None]*n,
                    rp*t+radius*su[:,None]*n,-radius*rp*e+radius*radius*uu[:,None]*n])
        for k,v in [('six',Y),('principal_components',np.stack([ss,su,uu],axis=-1)),
                    ('labels',labels),('ABPQ',data[:,2:]),('source_difference',delta.copy()),('normals',n)]:
            fields[k].append(v)
        if i==nr:break
        h=p[i+1]-r;rm=r+h/2;lm=1+rm*rm
        _,old_mid=analytical(rm,u,H)
        ds,dt,*_=matrix(chart,rm,u)
        bodyvec=np.stack([dt,-ds,np.zeros_like(dt)],axis=-1)
        dw=(old_mid@bodyvec[:,:,None])[:,:,0]*(lm*h)
        half=Q@Rotation.from_rotvec(dw/2).as_matrix()
        delta+=h*lm*((half-np.eye(3))@old_mid[:,:,0,None])[:,:,0]
        Q=Q@Rotation.from_rotvec(dw).as_matrix()
    result={k:np.stack(v) for k,v in fields.items()};result.update(radius=p,u=u)
    return result


def read(out,c):
    r=out['radius'];u=out['u'];y=out['six'];n=out['normals']
    old,E=analytical(r[:,None],u[None,:],c['height'])
    off=np.linalg.norm(y[:,0]-old,axis=-1);dn=np.linalg.norm(n-E[:,:,:,2],axis=-1)
    square=(r[:,None]*np.maximum(abs(np.cos(u+np.pi/4)),abs(np.sin(u+np.pi/4)))[None,:]<=c['square'])
    A,B,P,Q=np.moveaxis(out['ABPQ'],-1,0)
    ss,su,uu=np.moveaxis(out['principal_components'],-1,0)
    mean=(ss+uu)/2
    J=(1-A*B)*P*Q
    k=np.abs(mean)+np.hypot((ss-uu)/2,su)
    freq=np.fft.fftfreq(len(u),1/len(u))
    true_du=np.fft.ifft(np.fft.fft(y[:,0],axis=1)*1j*freq[None,:,None],axis=1).real
    rmin=0.4699;ap=.9416;gmin=.47005;side=.0004
    pairs=[]
    for zsrc,zdst,ball in ((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)):
        src=y[:,0]+zsrc*rmin*n
        radial=np.linalg.norm(src[:,:,:2],axis=-1)
        z=src[:,:,2]
        upper_dist=np.hypot(np.maximum(0,ap-radial),np.maximum(0,z-zdst*rmin))
        bottom_dist=np.maximum(0,z+2*gmin+side+zdst*rmin)
        pairs.append(float(np.minimum(upper_dist,bottom_dist).min()-ball*rmin))
    # Finite separated-point comparisons do not certify the continuous tube.
    inner=np.linspace(0,c['square'],21)
    oi,ei=analytical(inner[:,None],u[None,::4],c['height'])
    X=np.r_[oi.reshape(-1,3),y[::4,0,::4].reshape(-1,3)]
    N=np.r_[ei[:,:,:,2].reshape(-1,3),n[::4,::4].reshape(-1,3)]
    tree=cKDTree(X)
    ordinary=[float(tree.query(X+sg*rmin*N)[0].min()-rmin) for sg in (-1,1)]
    minus=cKDTree(X-rmin*N);opposed=float(minus.query(X+rmin*N)[0].min()-2*rmin)
    marks=np.arange(0,len(u),len(u)//4)
    return dict(released_radial_width=float(r[-1]-r[0]),max_world_position_change=float(off.max()),
                max_world_normal_change=float(dn.max()),max_rim_mean=float(abs(mean[-1]).max()),
                unchanged_full_square_max=float(off[square].max()),
                unchanged_four_terminal_marks=float(off[-1,marks].max()),
                minimum_characteristic_jacobian=float(J.min()),max_abs_A=float(abs(A).max()),
                max_abs_B=float(abs(B).max()),shell_curvature=float(k.max()),
                max_angular_development_error=float(np.linalg.norm(true_du-y[:,2],axis=-1).max()),
                all_phase_lower_envelopes=pairs,finite_self_balls=ordinary,finite_opposed=opposed)


def main(cfgfile,folder):
    c=json.loads(pathlib.Path(cfgfile).read_text())
    d=pathlib.Path(folder);d.mkdir(exist_ok=True,parents=True)
    prior.Q=c['square'];prior.WIDTH=c['outer']-c['square']
    reports={}
    for index,strength in enumerate(c['strengths']):
        past=None
        reports[str(strength)]=rows=[]
        for level,nr,nu in c['levels']:
            pref=d/f'wide-{index}-{level}'
            try:
                for sx in [-1,1]:
                    for sy in [-1,1]:
                        subprocess.run(['./wide_goursat',str(pref)+f'-{sx}-{sy}',str(prior.Q),
                                       str(prior.WIDTH),str(strength),str(level),str(sx),str(sy),
                                       str(c['trace_rise']),str(c['label_cover'])],check=True)
                chart=PhysicalChart(pref,level)
                field=world(chart,c,nr,nu);report=read(field,c)
                if past is not None:
                    old=past['six'];yy=field['six']
                    if (len(yy)-1)%(len(old)-1)==0 and yy.shape[2]%old.shape[2]==0:
                        sr=(len(yy)-1)//(len(old)-1);sa=yy.shape[2]//old.shape[2]
                        report['six_refinement_difference']=np.linalg.norm(yy[::sr,:,::sa]-old,axis=-1).max(axis=(0,2)).tolist()
                np.savez_compressed(str(pref)+'-physical.npz',**field)
                report.update(level=level,radial=nr,angles=nu)
                rows.append(report);past=field
                print('WIDE_TRUE_SQUARE',strength,json.dumps(report,allow_nan=False),flush=True)
            except (ValueError,ArithmeticError,RuntimeError,subprocess.CalledProcessError,IndexError) as e:
                rows.append(dict(level=level,stopped=str(e)))
                print('WIDE_TRUE_SQUARE_STOP',strength,level,str(e),flush=True)
                break
            finally:
                (d/'summary.json').write_text(json.dumps(reports,allow_nan=False))
    if not any(len(rows)==len(c['levels']) and 'stopped' not in rows[-1] for rows in reports.values()):
        raise ArithmeticError('no regular fixed-input complete disk recovered')


if __name__=='__main__':main(*sys.argv[1:])
