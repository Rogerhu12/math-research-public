"""Develop an actual controlled meridian from the certified spherical waist to a horizontal collar."""
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, cKDTree
from scipy.stats import qmc


TUBE=.45
WAIST=1.30
DIAM=4.50


class FixedDisk:
    def __init__(self,pos,normal):
        self.rows={}
        for i in (-1,0,1):
            c=pos+i*TUBE*normal
            rz=np.stack((np.linalg.norm(c[...,:2],axis=-1),c[...,2]),axis=-1).reshape(-1,2)
            hull=rz[ConvexHull(rz).vertices].copy()
            hull[:,0]*=-1
            self.rows[i]=(cKDTree(rz),rz,hull)


class Shoulder:
    def __init__(self,sign,A,rbase,count,disk):
        self.disk=disk
        self.t=t=np.linspace(0,1,count)
        self.sign=sign
        th=sign*np.pi/2
        angle=th*t*t*(3-2*t)+A*t*(1-t)**2
        derivative=6*th*t*(1-t)+A*(1-t)*(1-3*t)
        base=rbase*np.hypot(derivative,.04)
        base+=(WAIST*A-base[0])*(1-t)**2+.07*t
        assert WAIST*A>rbase*np.hypot(A,.04)
        basis=np.stack([7*math.comb(6,j)*t**j*(1-t)**(6-j) for j in range(1,7)],axis=1)
        self.angle=angle
        self.derivative=derivative
        self.speed=np.column_stack((base,basis))
        tangent=np.stack((-np.sin(angle),np.cos(angle)),axis=1)
        v=cumulative_simpson(tangent[:,:,None]*self.speed[:,None,:],x=t,axis=0,initial=0.)
        v[:,0,0]+=WAIST
        self.normal=np.vstack((np.column_stack((np.cos(angle),np.sin(angle))),[0,sign]))
        self.v=np.concatenate((v,v[-1:]),axis=0)
        self.v[-1,0,0]-=sign*.04

    def points(self,h):
        return np.einsum('ink,k->in',self.v,np.r_[1.,h])

    def scores(self,h,jac=False):
        x=self.points(h)
        jacx=self.v[:,:,1:]
        vals=[];jacs=[]
        def add(v,d,directed=True):
            vals.append(np.asarray(v).reshape(-1))
            if jac:
                jacs.append(np.einsum('ni,nik->nk',d,jacx) if directed else d)
        add(x[:,0]-TUBE*abs(self.normal[:,0]),np.broadcast_to([1.,0.],x.shape))
        for i,j,k in ((0,-1,1),(0,1,1),(-1,0,1),(1,0,1),(-1,1,2),(1,-1,2)):
            y=x+i*TUBE*self.normal
            tree,src,_=self.disk.rows[j]
            d,k0=tree.query(y)
            add(d-k*TUBE,(y-src[k0])/np.maximum(d,1.e-14)[:,None])
        for i in (-1,0):
            y=x+i*TUBE*self.normal
            d=np.linalg.norm(y,axis=1)
            add(DIAM-WAIST+i*TUBE-d,-y/np.maximum(d,1.e-14)[:,None])
            for j in (-1,0):
                far=self.disk.rows[j][2]
                i0=np.argmax(np.sum((y[:,None,:]-far)**2,axis=2),axis=1)
                delta=y-far[i0]
                dis=np.linalg.norm(delta,axis=1)
                add(DIAM+(i+j)*TUBE-dis,-delta/np.maximum(dis,1.e-14)[:,None])
                y2=x+j*TUBE*self.normal
                z=y[:,None,:]-y2[None,:,:]
                z[:,:,0]=y[:,0,None]+y2[None,:,0]
                # At each first meridian station use the farthest second station.
                j0=np.argmax(np.sum(z*z,axis=2),axis=1)
                zz=z[np.arange(len(x)),j0]
                dist=np.linalg.norm(zz,axis=1)
                if jac:
                    unit=-zz/np.maximum(dist,1e-14)[:,None]
                    jj=np.einsum('ni,nik->nk',unit,jacx)
                    unit[:,1]*=-1
                    jj+=np.einsum('ni,nik->nk',unit,jacx[j0])
                else:jj=None
                add(DIAM+(i+j)*TUBE-dist,jj,False)
        return np.concatenate(vals),np.vstack(jacs) if jac else None

    def optimize(self,h,n):
        score=float(np.min(self.scores(h)[0]))
        for _ in range(n):
            vals,j=self.scores(h,True);key=vals<score+.38
            res=linprog([0]*6+[-1],A_ub=np.column_stack((-j[key],np.ones(key.sum()))),
                        b_ub=vals[key],bounds=[(-min(x,.40),min(2.2-x,.4)) for x in h]+[(None,None)],
                        method='highs')
            if not res.success:break
            trial=[]
            for frac in (1,.5,.25,.125,.0625,.03125):
                hh=np.clip(h+frac*res.x[:6],0,2.2)
                trial.append((float(self.scores(hh)[0].min()),hh))
            best=max(trial,key=lambda a:a[0])
            if best[0]<=score+2e-7:break
            score,h=best
        return score,h


def main(cfg,out):
    paid=np.load(cfg['paid'])
    pos=paid['data'][0];normal=paid['normal']
    disk=FixedDisk(pos[::4,::4],normal[::4,::4])
    htab=qmc.Sobol(6,scramble=True,seed=300721).random_base2(5)**3*1.2
    results=[]
    for sg in (-1,1):
        for a in cfg['A']:
            for rb in cfg['base']:
                s=Shoulder(sg,a,rb,33,disk)
                trials=[(float(s.scores(h)[0].min()),h) for h in np.vstack((np.zeros(6),htab))]
                trials.sort(key=lambda r:-r[0])
                opt=[s.optimize(h,10) for _,h in trials[:2]]
                val,weight=max(opt,key=lambda r:r[0])
                results.append((val,sg,a,rb,weight))
    results.sort(key=lambda r:-r[0])
    selected=results[:cfg['kept']]
    for sg in (-1,1):
        v=next(a for a in results if a[1]==sg)
        if not any(a is v for a in selected):selected.append(v)
    answers=[]
    coarse=FixedDisk(pos[::2,::2],normal[::2,::2])
    fine=FixedDisk(pos,normal)
    for rank,(_,sg,a,rb,h) in enumerate(selected):
        s=Shoulder(sg,a,rb,97,coarse)
        val,h=s.optimize(h,15)
        held=Shoulder(sg,a,rb,385,fine);points=held.points(h)
        vals,_=held.scores(h)
        speed=held.speed@np.r_[1.,h]
        km=held.derivative/speed
        kt=held.normal[:-1,0]/points[:-1,0]
        row=dict(order=rank,sign=sg,angle_slope=a,rbase=rb,controls=h.tolist(),
                 working=val,held=float(vals.min()),minimum_radius=float(points[:,0].min()),
                 meridional_max=float(abs(km).max()),angular_max=float(abs(kt).max()),
                 horizontal_terminal=points[-1].tolist())
        print('TRUE_MERIDIAN',json.dumps(row),flush=True);answers.append(row)
        np.savez_compressed(out/f'controlled-shoulder-{rank}.npz',points=points,normal=held.normal,
                            angle=held.angle,speed=speed,meridian_curvature=km,angular_curvature=kt,
                            all_constraints=vals)
        (out/'continuation.json').write_text(json.dumps(answers,indent=2))


if __name__=='__main__':
    config=json.loads(Path(sys.argv[1]).read_text())
    folder=Path(sys.argv[2]);folder.mkdir(parents=True,exist_ok=True)
    main(config,folder)
