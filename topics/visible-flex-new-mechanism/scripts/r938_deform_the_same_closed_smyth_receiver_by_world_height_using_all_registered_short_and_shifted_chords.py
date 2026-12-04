"""Deform one released closed image with a common fixed metric and fixed material coordinates."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial.distance import cdist

from r938_release_the_southern_flat_circle_and_the_first_northern_turn_of_the_registered_smyth_annulus import (
    Extended, FixedClock, RigidCap, controls, prepare, restore)
from r938_fit_the_complete_two_turn_world_and_both_invertible_material_coordinates_on_the_fitted_smyth_annulus import (
    PER, clean, directed_pairs, dot, layout, mag, sparse, spectral_geometry, with_hard)

class Restored:
    def __init__(self):
        raw=np.load('restored-fine.npz')
        prior=np.load('whole-world-controls-and-coordinate-definition.npz')
        released=np.load('released-south-and-northern-turn-definition.npz')
        pos,par,_=restore('physical-longitude-8-1-1-definition.npz','two-ended-spatial-turn-8-registered-definition.npz')
        world=Extended(pos,par,prior,float(released['inner_radius']))
        world.pose=released['pose']
        self.world=world;self.labels=FixedClock(world,prior,raw);self.raw=raw
        allc=released['coefficients'][-1]
        self.spatial=allc[:32]
        self.ct,self.cw,self.cr=np.split(allc[32:],[self.labels.n,self.labels.n*2])
        assert np.all(self.cr==0)
        self.norm=released['angular_hard_normals']
        nx=raw['cloud_X'];nn=raw['cloud_N'];nn=nn/mag(nn)[:,None]
        self.hard=world.hard(sparse(nx,nn,920),25,103)
        self.hard_z=[float(nx[:,2].min()),float(np.max(self.hard[0][len(sparse(nx,nn,920)[0]):,2]))]

    def tensor(self,q,u):
        world=self.world
        row=prepare(world,q,u,world.unposed(q,u),self.norm,False)
        for a,field in zip(self.spatial,controls(q,u,world,self.norm)):
            if a!=0:row['jets']+=a*field
        t,w,tx,tu,wt,wu,A,P=self.labels.clock(row['x'],row['u'],self.ct,self.cw,self.cr)
        assert min(tx.min(),wu.min())>.15
        row.update(t=t,w=w,tx=tx,tu=tu,wt=wt,wu=wu,A=A,P=P)
        return row

    def inverse(self,T,W):
        label=self.labels
        lo=W-PER;hi=W+PER
        for _ in range(44):
            u=(lo+hi)/2
            a=label.old.clock(np.clip(label.end*T,0,1),u,np.zeros(label.old.n),label.cw,label.cr)[1]
            b=label.wave(T,u,self.cw)[0]
            left=a+b<W
            lo=np.where(left,u,lo);hi=np.where(left,hi,u)
        u=(lo+hi)/2
        lo=np.zeros_like(u);hi=np.ones_like(u)
        for _ in range(43):
            q=(lo+hi)/2;x=q*label.end
            a=label.old.wave(np.minimum(x,1.),u,label.ct)[0]
            b=label.wave(q,u,self.ct)[0]
            left=q+a/label.end+b<T
            lo=np.where(left,q,lo);hi=np.where(left,hi,q)
        q=np.where(T==0,0.,np.where(T==1,1.,(lo+hi)/2))
        actual=label.clock(q,u,self.ct,self.cw,self.cr)
        err=[np.max(abs(actual[0]-T)),np.max(abs(actual[1]-W))]
        if max(err)>1e-9:raise ValueError(('material inversion residual',err))
        return q,u,err

    def material_points(self,T,W):
        q,u,err=self.inverse(T,W)
        result=[]
        # Direct diagonal reads of the original finite map; no fitted interpolant for scored chords.
        for j in range(0,len(q),15):
            qr=q[j:j+15];ur=u[j:j+15];n=len(qr)
            d=self.tensor(qr,ur)['jets'][0].reshape(n,n,3)
            result.append(d[np.arange(n),np.arange(n)])
        return np.vstack(result),err

def coefficient_basis(lo,hi,m):
    # Two outer triples fixed at zero make the deformation C2 at both physical heights.
    t=np.r_[np.full(4,lo),np.linspace(lo,hi,m+4)[1:-1],np.full(4,hi)]
    num=len(t)-4
    return BSpline(t,np.eye(num)[:,3:-3],3,extrapolate=False)

class HeightMap:
    def __init__(self,cfg,native):
        self.lo,self.hi=cfg['height_limits']
        assert native.hard_z[0]>self.hi and native.hard_z[1]<self.lo
        self.basis=coefficient_basis(self.lo,self.hi,cfg['height_controls'])
        self.dim=self.basis.c.shape[1]
        # Per control: a general horizontal 2x2 matrix, then two translations.
        self.num=6*self.dim

    def columns(self,X):
        z=X[...,2]
        return tuple(np.nan_to_num(self.basis(z,j)) for j in range(3))

    def displacements(self,p,coeff):
        a=np.einsum('...i,ic->...c',self.columns(p)[0],coeff.reshape(self.dim,6))
        return planar(a,p,True)

    def position(self,p,coeff):
        return p+self.displacements(p,coeff)

    def geometry(self,jets,coeff,columns=None):
        X,Xq,Xu,Xqq,Xqu,Xuu=jets
        zq,zu=Xq[:,2:3],Xu[:,2:3]
        D,Dz,Dzz=self.columns(X) if columns is None else columns
        E,Ez,Ezz=[B@coeff.reshape(self.dim,6) for B in (D,Dz,Dzz)]
        Yz=planar(Ez,X,True)
        def first(V):return V+planar(E,V,False)+Yz*V[:,2:3]
        def second(V,W,VW):
            return (first(VW)+planar(Ez,V,False)*W[:,2:3]+planar(Ez,W,False)*V[:,2:3]
                    +planar(Ezz,X,True)*V[:,2:3]*W[:,2:3])
        return np.asarray([X+planar(E,X,True),first(Xq),first(Xu),
                           second(Xq,Xq,Xqq),second(Xq,Xu,Xqu),second(Xu,Xu,Xuu)])

def planar(a,X,translate):
    x,y=X[...,0],X[...,1]
    return np.stack((a[...,0]*x+a[...,1]*y+translate*a[...,4],
                     a[...,2]*x+a[...,3]*y+translate*a[...,5],np.zeros_like(x)),axis=-1)

class Orbits:
    def __init__(self,shape,nu,nr,offset):
        self.nu=nu
        w=PER*(np.arange(nu)+offset)/nu
        t=np.unique(np.r_[0.,1.,np.linspace(0.,1.,nr),.003,.017,.045,.088,.137,.162,.198,.239,.272,.32,.74,.93])
        T,W=np.meshgrid(t,w,indexing='ij')
        y,res=shape.material_points(T.ravel(),W.ravel())
        rings=[*y.reshape(len(t),nu,3)]
        names=[('annulus',float(v)) for v in t]
        world=shape.world
        sr=np.linspace(0,world.inner,4,endpoint=False)
        rings.extend(list(world.lower_jets(sr[:,None],w[None,:])[0]))
        names.extend(('south',float(v)) for v in sr)
        rings.append(np.tile([0.,0.,1.06],(nu,1)));names.append(('north_pole',0.))
        self.rings=np.asarray(rings);self.points=self.rings.reshape(-1,3)
        self.names=names;self.w=w;self.inverse_error=res;self.shifts=[nu//4,-nu//4,nu//2,nu//8]
        self.ids=np.arange(len(self.points)).reshape(-1,nu)

    def select(self,trans,coeff,r,limit):
        y=trans.position(self.points,coeff);z=y.reshape(self.rings.shape)
        counts=[];best=[];K=1.000002
        for sh in self.shifts:
            mate=np.roll(self.ids,-sh,axis=1).ravel()
            v=y[mate];candidates=[]
            for i in range(0,len(y),80):
                sl=slice(i,i+80);aa=cdist(y[sl],y)
                bb=cdist(v[sl],v)
                f=2*r*np.sin(np.minimum(np.pi/2,bb/(2*K*r)))-aa
                rows=np.arange(len(f));f[rows,rows+i]=-np.inf
                loc=np.argmax(f,axis=1)
                candidates.extend((float(d),i+h,int(j),int(mate[i+h]),int(mate[j])) for h,(d,j) in enumerate(zip(f[rows,loc],loc)))
            order=sorted(candidates,reverse=True)
            picked=[]
            for rec in order:
                _,i,j,c,d=rec
                if any((mag(y[i]-y[a])+mag(y[j]-y[b])<.12 or mag(y[j]-y[a])+mag(y[i]-y[b])<.12)
                       for _,a,b,_,_ in picked):continue
                picked.append(rec)
                if len(picked)>=limit:break
            top=order[0]
            counts.append(dict(shift=sh/self.nu,peak=top[0],
                sites=[(self.names[a//self.nu],float(self.w[a%self.nu])) for a in top[1:]],
                world=y[np.asarray(top[1:])].tolist(),
                short=float(mag(y[top[1]]-y[top[2]])),long=float(mag(y[top[3]]-y[top[4]]))))
            best.extend(row[1:] for row in picked)
        return np.asarray(best,int),counts

    def evaluate(self,trans,co,ids,r):
        points=trans.position(self.points[ids],co)
        a=mag(points[:,1]-points[:,0]);b=mag(points[:,3]-points[:,2])
        return 2*r*np.sin(np.minimum(np.pi/2,b/(2*r*1.000002)))-a

def field_read(data,jet):
    X,V,U=jet[:3];N,K,area=spectral_geometry(jet)
    ut=-data['wt']/data['wu'];uw=1/data['wu']
    vr=(1-data['tu']*ut)/data['tx'];vu=-data['tu']*uw/data['tx']
    a=(vr[:,None]*V+ut[:,None]*U)/data['A'][:,None]
    b=(vu[:,None]*V+uw[:,None]*U)/data['P'][:,None]
    E,F,G=dot(a,a)-1,dot(a,b),dot(b,b)-1
    return N,K,area,E,F,G

class Objective:
    def __init__(self,transform,hard,cfg):
        self.map=transform;self.hard=hard;self.cfg=cfg
        self.limit=cfg['radius'];self.co=np.zeros(transform.num)
        self.weights=np.asarray(cfg['weights'])

    def prepare(self,data):
        data['height_basis']=self.map.columns(data['jets'][0])

    def geom(self,data,c):
        return self.map.geometry(data['jets'],c,data['height_basis'])

    def active(self,data,orbits,c):
        jets=self.geom(data,c);N,*_=field_read(data,jets)
        ball=directed_pairs(jets[0],N,self.hard,self.limit,43)
        ids,report=orbits.select(self.map,c,self.cfg['chord_radius'],14)
        return ball,ids,report

    def read(self,data,orb,active,c):
        ball,ids,_=active
        jet=self.geom(data,c);N,K,area,E,F,G=field_read(data,jet)
        th=np.arange(8)*np.pi/8;cs,ss=np.cos(th),np.sin(th)
        gram=E[:,None]*cs**2+2*F[:,None]*cs*ss+G[:,None]*ss**2
        X=np.vstack((jet[0],self.hard[0]));normal=np.vstack((N,self.hard[1]))
        i,j,sg=ball.T;d=X[j]-X[i]
        ratios=2*self.limit*sg*dot(d,normal[i])/np.maximum(dot(d,d),1e-9)
        chord=orb.evaluate(self.map,c,ids,self.cfg['chord_radius'])
        return [gram.ravel(),K.ravel()*self.limit,ratios,chord]

    def cost(self,y):
        v=np.array([np.max(abs(y[0])),max(0,np.max(abs(y[1]))-1),max(0,np.max(y[2])-1),max(0,np.max(y[3]))])
        return np.dot(self.weights,v),v.tolist()

    def step(self,work,guard,ow,og):
        c=self.co;A=self.active(work,ow,c);G=self.active(guard,og,c)
        f=self.read(work,ow,A,c);n=len(c)
        J=[np.empty((len(y),n)) for y in f]
        for k in range(n):
            d=c.copy();d[k]+=1e-5
            g=self.read(work,ow,A,d)
            for mat,orig,new in zip(J,f,g):mat[:,k]=(new-orig)/1e-5
        matrix=[];target=[]
        for i,(mat,b) in enumerate(zip(J,f)):
            for sign in ([-1,1] if i<2 else [1]):
                row=np.pad(sign*mat,((0,0),(0,4)));row[:,n+i]=-1
                matrix.append(row);target.append(float(i in (1,2))-sign*b)
        limits=np.tile([.225,.225,.225,.225,.100,.100],self.map.dim)
        trust=np.tile([.040,.035,.035,.040,.019,.019],self.map.dim)
        bounds=list(zip(np.maximum(-trust,-limits-c),np.minimum(trust,limits-c)))+[(0,None)]*4
        ans=linprog(np.r_[np.zeros(n),self.weights],A_ub=np.vstack(matrix),b_ub=np.concatenate(target),bounds=bounds,method='highs')
        if not ans.success:return dict(accepted=0,reason=ans.message)
        initial,stats=self.cost(self.read(guard,og,G,c));best=[]
        for amp in [1.,.60,.32,.15,.065]:
            new=c+amp*ans.x[:n]
            value,ob=self.cost(self.read(guard,og,G,new))
            if value<initial-3e-6:best.append((value,amp,ob))
        if not best:return dict(accepted=0,old=stats,initial=initial)
        val,amp,ob=min(best);self.co=c+amp*ans.x[:n]
        return dict(accepted=amp,old=stats,new=ob,cost=val,initial=initial)

def main():
    beg=time.perf_counter_ns();cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2])
    obj=Restored();trans=HeightMap(cfg,obj);r=cfg['radius']
    hard,w=obj.hard,obj.world
    opt=Objective(trans,sparse(*hard,680),cfg)
    rec=dict(old_LP=0,old_poses=0,old_arclength_transports=0,hard_z=obj.hard_z,steps=[],held=[],
             height_knots=trans.basis.t.tolist(),basis_dimension=trans.dim,metric_and_registration_unchanged=True)
    def save():
        rec['elapsed_ns']=time.perf_counter_ns()-beg
        f=out/'summary.tmp';f.write_text(json.dumps(rec,indent=2,default=clean)+'\n');f.replace(out/'summary.json')
    save()
    def radial(n,a):
        oldturn=np.r_[.001,.002,.0032,.004,.007,.013,.028,.053,.140,.183,.192,.204,.218]/w.end
        return np.unique(np.r_[0.,1.,(np.arange(n)+a)/n,oldturn,.146,.158,.1625,.169,.196,.26,.751,.921,.925,.938,.968])
    work=obj.tensor(radial(32,.37),PER*(np.arange(58)+.13)/58)
    guard=obj.tensor(radial(43,.64),PER*(np.arange(87)+.51)/87)
    opt.prepare(work);opt.prepare(guard)
    # The work and guard material grids have independent radial levels and angular phases.
    ow=Orbits(obj,48,18,.0);og=Orbits(obj,64,27,.37)
    rec['material_inverse_error']=[ow.inverse_error,og.inverse_error];save()
    coeff=[('initial',opt.co.copy())]
    for i in range(cfg['steps']):
        row=opt.step(work,guard,ow,og);row['step']=i
        print('AMBIENT_CHORD_STEP',json.dumps(row,default=clean),flush=True);rec['steps'].append(row);save()
        if not row['accepted']:break
    if np.any(opt.co):coeff.append(('physical',opt.co.copy()))
    np.savez_compressed(out/'height-dependent-horizontal-map.npz',knots=trans.basis.t,names=np.asarray([n for n,a in coeff]),
        coefficient=np.asarray([a for n,a in coeff]),matrix_and_translation_at_every_active_spline=True)
    # Every horizontal matrix is convex-combined from the stored controls and identity.
    for nr,nu,off,mo,mr in cfg['held']:
        q=radial(nr,off);u=layout(nu,off+1.)
        data=obj.tensor(q,u);opt.prepare(data)
        new=Orbits(obj,mo,mr,off)
        for name,c in coeff:
            jets=opt.geom(data,c);N,K,area,E,F,G=field_read(data,jets)
            err=(abs(E+G)+np.hypot(E-G,2*F))/2
            dims=data['dims'];geo=dict(X=jets[0].reshape(*dims,3),N=N.reshape(*dims,3))
            signed=with_hard(geo,hard,r);r0=signed['D_lower']/10
            _,peak=new.select(trans,c,r0,1)
            j=int(np.argmax(err));k=int(np.unravel_index(np.argmax(abs(K)),K.shape)[0])
            row=dict(name=name,layout=dims,material_sites=len(new.points),inverse_error=new.inverse_error,
              actual_gram=float(np.max(err)),at_gram=[data['x'][j],data['u'][j]],components=[np.max(abs(z)) for z in [E,F,G]],
              maximum_curvature=float(np.max(abs(K))),at_curvature=[data['x'][k],data['u'][k]],
              signed_world=signed,necessary_radius=r0,curvature_required_product=np.max(abs(K))*r0,
              orbit_chord=peak,maximum_saturated_chord_gap=max(o['peak'] for o in peak))
            print('AMBIENT_CHORD_HELD',json.dumps(row,default=clean),flush=True)
            rec['held'].append(row);save()
            if name==coeff[-1][0]:
                np.savez_compressed(out/('ambient-chord-held-'+str(nu)+'.npz'),q=q,u=u,X=geo['X'],N=geo['N'],
                    t=data['t'],w=data['w'],A=data['A'],P=data['P'],principal=K,relative_gram=err.reshape(dims))
    rec['complete']=True;save()
    print('AMBIENT_CHORD_TOTAL',json.dumps(dict(steps=len(rec['steps']),held=len(rec['held']),elapsed_ns=rec['elapsed_ns'])),flush=True)

if __name__=='__main__':
    main()
