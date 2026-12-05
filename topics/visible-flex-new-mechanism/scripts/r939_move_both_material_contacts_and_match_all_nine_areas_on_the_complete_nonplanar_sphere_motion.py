"""Differentiate nonlocal ordered balls of a moving sphere and all nine complete areas in the actual shape solve."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r939_solve_the_mean_free_center_velocities_of_the_nonplanar_material_latitudes_and_integrate_the_actual_enclosed_volumes as m

f=m.f;b=f.b
TAU=2*np.pi


class Scan:
    def __init__(self,z,t,p,s,u,spatial_grid):
        self.z=z;self.t=t;self.p=p;self.s=s;self.u=u
        self.st=f.Station(s,u,p)
        grid=np.unique(np.r_[spatial_grid,s,m.edges(p),-b.POLE,b.POLE]);self.grid=grid
        F,_=f.poses(z,t,grid,p,.020);self.R=F[:,:3,:3];self.C=F[:,:3,3]
        self.inds=np.searchsorted(grid,s);ii=self.inds
        self.v,self.w=m.velocity(z,t,grid,p)
        self.world_speed=(self.R@self.v[...,None])[...,0]
        self.Q,self.T,self.U=self.st.read(z,t,True)[1][:3]
        self.raw=np.cross(self.U,self.T);self.dens=np.linalg.norm(self.raw,axis=-1)
        self.N=self.raw/self.dens[...,None]
        self.X=self.points(self.Q)
        self.nn=(self.R[ii]@self.N.transpose(0,2,1)).transpose(0,2,1).reshape(-1,3)
        self.nn=np.vstack([self.nn,-self.R[0,:,2],self.R[-1,:,2]])
        self.all_s=np.r_[np.repeat(s,len(u)),-b.POLE,b.POLE]
        self.all_u=np.r_[np.tile(u,len(s)),0.,0.]
        self.rr=b.shape(self.all_s)[1]

    def points(self,q):
        R=self.R[self.inds];C=self.C[self.inds]
        X=(R@q.transpose(0,2,1)).transpose(0,2,1)+C[:,None]
        return np.vstack([X.reshape(-1,3),self.C[0],self.C[-1]])

    def contacts(self,r,limit):
        res=[]
        tree=cKDTree(self.X)
        for sign in [-1,1]:
            centers=self.X+sign*r*self.nn
            lists=tree.query_ball_point(centers,r+.105)
            cand=[]
            for i,row in enumerate(lists):
                js=np.array(row,dtype=int)
                if not len(js):continue
                ds=abs(self.all_s[js]-self.all_s[i])
                du=2*np.minimum(self.rr[js],self.rr[i])*abs(np.sin((self.all_u[js]-self.all_u[i])/2))
                ok=(ds**2+du**2>.66**2)&(js!=i)
                js=js[ok]
                if len(js):
                    dd=np.linalg.norm(self.X[js]-centers[i],axis=1)
                    jj=np.argmin(dd);cand.append((float(r-dd[jj]),sign,i,int(js[jj])))
            cand.sort(reverse=True);keep=[]
            for item in cand:
                i=item[2];j=item[3]
                if any(np.linalg.norm(self.X[i]-self.X[a])<.22 and np.linalg.norm(self.X[j]-self.X[h])<.28
                       for _,_,a,h in keep):continue
                keep.append(item)
                if len(keep)>=limit:break
            res+=keep
        return res

    def linear(self,indices,rad):
        z=self.z;t=self.t;p=self.p;g=self.grid;ir=self.inds;nr=len(self.s);nu=len(self.u)
        n=len(z);nc=len(indices)
        sig=np.array([i[0] for i in indices]);I=np.array([i[1] for i in indices],dtype=int);J=np.array([i[2] for i in indices],dtype=int)
        if nc:
            D=self.X[J]-self.X[I]-sig[:,None]*rad*self.nn[I]
            ds=np.linalg.norm(D,axis=1);normal=D/np.maximum(ds[:,None],1e-11)
            loss=rad-ds;chord=np.linalg.norm(self.X[J]-self.X[I],axis=1)
        else:
            loss=np.empty(0);chord=np.empty(0)
        cols=np.empty((nc,n));areas=np.empty(n);iz=np.searchsorted(g,0.)
        rot=self.R[ir];Cidx=self.C[ir]
        def prefix(a):
            v=cumulative_trapezoid(a,g,axis=0,initial=0.)
            return v-v[iz]
        qr=self.X[:-2].reshape(nr,nu,3)-Cidx[:,None]
        weights=np.empty(nr);edges=np.r_[-b.POLE,.5*(self.s[:-1]+self.s[1:]),b.POLE]
        weights[:]=np.diff(edges)
        for j in range(n):
            h=3e-6;zz=z.copy();zz[j]+=h
            vv,ww=m.velocity(zz,t,g,p)
            dv=(self.R@((vv-self.v)/h)[...,None])[...,0];dw=(self.R@((ww-self.w)/h)[...,None])[...,0]
            eta=prefix(dw);dC=prefix(dv+np.cross(eta,self.world_speed))
            if j<m.BASE:
                q,T,U=self.st.read(zz,t,True)[1][:3]
                dQ=(q-self.Q)/h;dT=(T-self.T)/h;dU=(U-self.U)/h
            else:
                dQ=np.zeros_like(self.Q);dU=np.zeros_like(self.U);dT=((vv-self.v)/h)[ir,None]
            de=np.cross(dU,self.T)+np.cross(self.U,dT)
            ar=np.sum(self.N*de,axis=-1)
            areas[j]=TAU*np.dot(weights,np.mean(ar,axis=1))
            if not nc:continue
            dN=(de-self.N*ar[...,None])/self.dens[...,None]
            DX=(rot@dQ.transpose(0,2,1)).transpose(0,2,1)+dC[ir,None]+np.cross(eta[ir,None],qr)
            DN=(rot@dN.transpose(0,2,1)).transpose(0,2,1)+np.cross(eta[ir,None],self.nn[:-2].reshape(nr,nu,3))
            DX=np.vstack([DX.reshape(-1,3),dC[0],dC[-1]])
            DN=np.vstack([DN.reshape(-1,3),np.cross(eta[0],self.nn[-2]),np.cross(eta[-1],self.nn[-1])])
            cols[:,j]=-np.sum(normal*(DX[J]-DX[I]-sig[:,None]*rad*DN[I]),axis=-1)
        a=TAU*weights@np.mean(self.dens,axis=1)
        return cols,loss,chord,a,areas


def finer_areas(z,p,ts):
    ed=m.edges(p);xx,ww=np.polynomial.legendre.leggauss(6)
    mid=(ed[1:]+ed[:-1])/2;h=np.diff(ed)/2;s=(mid[:,None]+h[:,None]*xx).ravel()
    w=(h[:,None]*ww).ravel();station=f.Station(s,TAU*np.arange(49)/49,p)
    return np.array([TAU*np.dot(w,np.linalg.norm(np.cross(*(station.read(z,t,True)[1][1:3])),
                            axis=-1).mean(axis=1)) for t in ts])


def linworlds(z,probe,p,ts,d0,j):
    rad=(d0+.045)/10
    raw=f.layout(43,34,.191+.043*j,p)
    s=raw.s;u=raw.u
    sp=np.linspace(-b.POLE,b.POLE,265)
    BB=[];loss=[];ch=[];AA=[];ars=[];records=[]
    for t in ts:
        world=Scan(z,t,p,s,u,sp);plus=Scan(probe,t,p,s,u,sp)
        old=world.contacts(rad,13);pred=plus.contacts(rad,16)
        labels=sorted({(s,i,j) for v,s,i,j in old+pred})
        B,l,h,area,G=world.linear(labels,rad)
        BB.append(B);loss.append(l);ch.append(h);AA.append(G);ars.append(area)
        records.append(dict(t=float(t),pairs=len(labels),
                            initial=max([v[0] for v in old],default=-1.),
                            probe=max([v[0] for v in pred],default=-1.),ids=labels))
    return np.vstack(BB),np.concatenate(loss),np.concatenate(ch),np.stack(AA),records


def directions(z,W,ts,prev,probe,it):
    alltimes=np.linspace(0,1,9);B,l,ch,GA,rec=linworlds(z,probe,W.p,alltimes,prev['D0'],it)
    ar=finer_areas(z,W.p,alltimes);unit=ar.mean();ar=(ar-ar[0])/unit;GA=(GA-GA[0])/unit
    K=np.stack([W.read(z,t) for t in ts]);G,ev,Gv=b.comparison(K)
    er=abs(ev-1).ravel();oo=np.argsort(er);ix=np.unique(np.r_[oo[-1200:],oo[::max(1,len(er)//620)]])
    tt,ii,qq=np.unravel_index(ix,ev.shape);g=Gv[tt,ii,:,qq];v=ev[tt,ii,qq]
    n=len(z);D=np.empty((len(ix),n));sg=np.sign(v-1)
    for j in range(n):
        h=2e-6;zz=z.copy();zz[j]+=h;k=np.stack([W.read(zz,t) for t in ts])
        d=k[tt,ii]-K[tt,ii]-v[:,None,None]*((k[0,ii]+k[-1,ii])/2-G[ii])
        D[:,j]=sg*np.einsum('ni,nij,nj->n',g,d,g)/h
    mak=prev['marked'];sign=mak['sign'];s0,d0=m.chordgrad(z,0.,W.p,mak['labels']);s1,d1=m.chordgrad(z,1.,W.p,mak['labels'])
    grad=sign*(d1-d0)/2;pos=sign*(s1-s0)/2
    size=2*n+3;rows=[];rhs=[]
    def put(A,c,j=-1,weight=0):
        a=np.zeros((len(c),size));a[:,:n]=A
        if j>=0:a[:,j]=weight
        rows.append(a);rhs.extend(c)
    put(D,-er[ix],2*n,-1.)
    # Keep a physical separation in the nonlocal region, scaled to zero for short chords.
    put(B,-l-.005*np.minimum(ch**2,1.0),2*n+1,-1.)
    put(GA,-ar,2*n+2,-1.);put(-GA,ar,2*n+2,-1.)
    put(-grad[None,:],np.array([pos-.30*prev['D0']-.013]))
    ep=np.zeros((2*n,size));ep[:n,:n]=np.eye(n);ep[:n,n:2*n]=-np.eye(n)
    ep[n:,:n]=-np.eye(n);ep[n:,n:2*n]=-np.eye(n);rows.append(ep);rhs.extend(np.zeros(2*n))
    bd=[(-.029,.029) if j<m.BASE else (-.030,.030) for j in range(n)]
    output=[]
    for wb,wa in [(5.,.95),(14.,2.8)]:
        obj=np.r_[np.zeros(n),np.full(n,.0024),1.,wb,wa]
        q=linprog(obj,A_ub=np.vstack(rows),b_ub=np.array(rhs),bounds=bd+[(0,None)]*n+[(0,None)]*3,method='highs')
        if not q.success:raise RuntimeError(q.message)
        output.append((q.x[:n],q.x[-3:].tolist()))
    return output,rec,ar.tolist()


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);wide=f.wide;wide.setup(cfg['front'])
    f.pr=m.velocity;f.initial_bound=m.initial_bound
    p=b.Phase(cfg['width'],np.pi);ts=np.linspace(0.,1.,9);_,cx,_=b.base_budget()
    z=np.load('previous/recover.npz')['control'];old=json.load(open('previous/summary.json'))
    # Only use the archived rejected direction as a locator for *new* normal contact labels.
    probe=z+.18*np.array(old['steps'][-1]['joint'])
    W=f.layout(*cfg['guard'],.361,p);prev=m.evaluate(z,W,ts,cx,.023)
    def area(q):return float(np.ptp(q)/np.mean(q))
    prev['area_span']=area(finer_areas(z,p,ts))
    def score(q):return q['error']+4*max(0.,max(q['balls']))+.22*q['area_span']
    def cut(q):return {k:v for k,v in q.items() if k not in ('frames','pole_chords')}
    result=dict(initial=prev,steps=[])
    def save():
        (out/'summary.json').write_text(json.dumps(result,indent=2,default=lambda x:x.item())+'\n')
        np.savez_compressed(out/'recover.npz',control=z,body_times=ts)
    save();print('CONTACT_AREA_INITIAL',json.dumps(cut(prev)),flush=True)
    for it in range(cfg['stages']):
        work=f.layout(*cfg['work'],.169+.093*it,p)
        dirs,contacts,areas=directions(z,work,ts[::2],prev,probe,it)
        trials=[];pick=None;best=score(prev)
        for j,(d,_) in enumerate(dirs):
            for amp in [1.,.58,.32,.17,.08,.035]:
                q=z+amp*d;o=m.evaluate(q,W,ts,cx,.023);o['area_span']=area(finer_areas(q,p,ts))
                penetration=max(o['balls']);admissible=bool(penetration<=max(2e-6,max(prev['balls'])-.00005)
                    and o['curv']*o['D0']*.1<.997 and o['marked']['value']>.3*o['D0']+.004
                    and (o['hausdorff']>.006 or o['volume_difference']>.016))
                trials.append([j,amp,score(o),o['error'],o['area_span'],penetration,o['curv'],
                               o['D0'],o['marked']['value'],o['volume_difference'],admissible])
                if admissible and score(o)<best-3e-7:best=score(o);pick=q,o,j,amp
        jstar=0 if pick is None else pick[2]
        probe=z+.27*dirs[jstar][0]
        if pick is not None:z,prev=pick[:2]
        result['steps'].append(dict(it=it,contacts=contacts,source_area=areas,all_trials=trials,accepted=None if pick is None else pick[2:],
                                   controls=z.tolist(),directions=[a.tolist() for a,v in dirs],linear=[v for a,v in dirs]))
        save();print('CONTACT_AREA_STEP',json.dumps(dict(it=it,pairs=sum(q['pairs'] for q in contacts),
             worst_probe=max(q['probe'] for q in contacts),linear=[v for a,v in dirs],trials=trials,accepted=None if pick is None else pick[2:]),
               default=lambda x:x.item()),flush=True)
    result['held']=[m.evaluate(z,f.layout(*l,phase,p),ts,cx,ds,True,v)
               for l,phase,ds,v in zip(cfg['held'],[.331,.517],[.014,.009],[12,16])]
    result['all_areas']=finer_areas(z,p,ts).tolist();save()
    print('CONTACT_AREA_HELD',json.dumps([cut(q) for q in result['held']],default=lambda x:x.item()),flush=True)
    print('CONTACT_ALL_AREAS',json.dumps(result['all_areas']),flush=True)

if __name__=='__main__':main()
