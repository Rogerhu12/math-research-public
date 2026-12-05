"""Angularly integrated position and velocity of a fine relative Gauss-Codazzi solution on the genuine finite shoulder."""
import argparse
import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import r939_propagate_the_true_new_fejer_waist_second_form_through_the_actual_nonrotational_metric_of_the_finite_native_shoulder as gc
import r939_price_both_endpoint_tangent_planes_on_the_new_bidirectionally_separated_waist_and_its_marked_screw_disks as turns
from flint import arb,ctx


class Harmonic(gc.Fourier):
    def primitive(self,v):
        raw=np.fft.rfft(v,axis=0)
        raw[0]=0
        raw[1:]/=(1j*self.fr[1:]).reshape((-1,)+(1,)*(raw.ndim-1))
        if self.n%2==0:raw[-1]=0
        return np.fft.irfft(raw,n=self.n,axis=0)

    def periodic(self,v,u,k):
        n=self.n;m=len(u)
        assert np.max(abs(np.diff(u)-2*np.pi/m))<3.e-13
        A=np.fft.rfft(v,axis=0)/n
        if n%2==0:A[-1]*=.5
        fac=np.exp(1j*self.fr*(u[0]-self.u[0]))*(1j*self.fr)**k
        C=A*fac.reshape((-1,)+(1,)*(A.ndim-1))
        out=np.zeros((m,)+A.shape[1:],dtype=complex);idx=np.arange(len(A))
        np.add.at(out,idx%m,C);np.add.at(out,(-idx[1:])%m,C[1:].conj())
        return (np.fft.ifft(out,axis=0)*m).real


def row(sh,R,q,Y,delta,F):
    dq,spin,dL=gc.rhs(q,sh,F);W=sh['W'];normal=sh['n'];n=len(normal)
    raw=gc.coefficients(Y,R,q,sh,delta,F)
    A=gc.matvec(R,W[2])-W[2]-delta[2]
    B=gc.matvec(R,W[4]+q[1,:,None]*normal)-W[4]
    # To compute the radial acceleration of the angular primitive, integrate
    # (R-I) X_ssu by parts. No derivative of X of order above two is read.
    oldL,oldM,oldN=sh['II']
    normal_s=-(sh['dual'][:,0]*oldL[:,None]+sh['dual'][:,1]*oldM[:,None])
    extra=gc.matvec(R,np.cross(spin,W[4]+q[1,:,None]*normal)+dq[1,:,None]*normal+q[1,:,None]*normal_s)
    base=gc.matvec(R,W[3])-W[3]
    rest=extra-gc.matvec(F.derivative(R),W[3])
    arc=np.stack((F.primitive(A),F.primitive(B),base+F.primitive(rest)))
    arc+=raw.mean(axis=1,keepdims=True)-arc.mean(axis=1,keepdims=True)
    ft=np.fft.rfft(q,axis=1)/n
    return raw,arc,dict(divisor=min(abs(oldN+q[0])),flux=np.max(abs(A.mean(axis=0))),
                        tangent_error=np.max(np.linalg.norm(F.derivative(raw[0])-A,axis=1)),
                        angular_tail=np.max(abs(ft[:,-max(n//16,2):])),
                        curvature_discriminant_max=float(sh['det'].max()))


def audit(arr,radial,u,trim):
    out=[]
    for name,limit in trim:
        ix=np.flatnonzero(radial<=limit+1.e-14);old,new=arr[:,:,ix]
        d=old[1:3].transpose(1,2,0,3);g=d@d.transpose(0,1,3,2);C=np.linalg.inv(np.linalg.cholesky(g))
        d=new[1:3].transpose(1,2,0,3);g=d@d.transpose(0,1,3,2)
        mu=np.linalg.eigvalsh(C@g@C.transpose(0,1,3,2));D=np.abs(mu-1).max(axis=-1)
        ii,jj=np.unravel_index(D.argmax(),D.shape);res=gc.report(arr[:,:,ix])
        res.update(ring=name,through=float(limit),metric_peak_material=[float(radial[ix[ii]]),float(u[jj])],
                   actual_last_X_bounds=[new[0,-1].min(axis=0).tolist(),new[0,-1].max(axis=0).tolist()])
        out.append(res)
    return out


def actual_route_prices(arr,k,radial,us,wide,limits,cap):
    previous=gc.setup
    U,C=limits
    XX,NN,source=cap
    out=[]
    for idx in (8,12,16,20,23):
        s=wide.grid[idx];i=int(np.argmin(abs(radial-s)))
        assert abs(radial[i]-s)<4.e-13
        W=arr[1,:,i];X=W[0];N=gc.unit(np.cross(W[2],W[1]))
        # Attach each true initial source point to the best of the two original ring-23
        # or waist paths. The old short chord is enclosed in this proposal by 1e-7.
        # These are numerical endpoint tests until the NEW shoulder position is enclosed.
        x0=arr[0,0,i];dst=np.linalg.norm(x0[:,None]-source[None,:],axis=2)+1.e-7
        r=.2979;edges=np.full_like(dst,np.inf);ok=dst<2*r
        edges[ok]=2*r*np.arcsin(dst[ok]/(2*r))
        lim=np.min(edges[:,:,None]+U[None],axis=1)
        cand=turns.select(X,N,XX,NN,lim);best=cand[0]
        out.append(dict(ring=idx,actual_turn_excess=float(best[0]),i=best[1],j=best[2],direction=best[3].tolist(),
                        initial_length_upper_proposal=float(lim[best[1],best[2]])))
    return out


def solve(a,c):
    start=time.perf_counter();ctx.prec=144;curves=gc.setup.curves
    raw=curves.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=curves.v.yaw.receiver.old.ports.world.Wide(raw,2)
    waist=next(k for k in json.loads((a.input/'waist_partial'/'summary.json').read_bytes())['retained'] if k['template']==0 and Fraction(k['phase'])==0)
    curve=gc.setup.Curve(wide,np.array(waist['weights'])/2**28,Fraction(0),21)
    end=float(wide.grid[23]);T=c['shoulder_refinement'];doc=dict(status='computing',layouts=[])
    def save():
        doc['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    u48=np.arange(48)*2*np.pi/48
    rims=[]
    for h in (0,23):rims.append(wide.raw(np.full(48,wide.grid[h]),u48)[0])
    orig=np.r_[rims[0],rims[1]]
    with np.load(a.input/'route_caps'/'registered-initial-upper-bounds.npz') as z:L0=z['waist'][:48]
    with np.load(a.input/'graph_return'/c['graph_return']['paths']['name']) as z:
        cost=z['upper']/int(z['scale']);L1=cost[np.ix_(np.arange(48),np.r_[48+np.arange(48),144+np.arange(48)])]
    fit=T['fit'];q=np.array(fit['q']);z=q[10];cp=gc.setup.cap.sphere(np.full(48,.83),u48+z)
    cap,ncap=gc.setup.disk(cp,q[:10]);cap=np.r_[cap,cap*gc.setup.SIG];ncap=np.r_[ncap,ncap*gc.setup.SIG]
    for N,steps,shift in T['levels']:
        u=2*np.pi*(np.arange(N)+shift)/N;F=Harmonic(u)
        st=np.unique(np.r_[np.linspace(0.,end,steps+1),wide.grid[:24]])
        st=st[np.r_[True,np.diff(st)>2.e-12]]
        def geom(s):return gc.geometric(wide.raw(np.full(N,s),u))
        base=geom(0.);states=[];info=dict(N=N,steps=len(st)-1,rows=[]);doc['layouts'].append(info)
        for t in T['times']:
            w=base['W'];changed=curve.apply(w,t,.018,.82);g=gc.geometric(changed)
            q=np.stack((g['II'][2]-base['II'][2],g['II'][1]-base['II'][1]))
            R=gc.frame(changed)@gc.frame(w).transpose(0,2,1)
            states.append(dict(time=t,q=q,R=R,Y=changed[0],delta=changed-w,raw=[np.zeros_like(w[:3])],arc=[np.zeros_like(w[:3])],
                               min_divisor=float('inf'),max_cfl=0.,flux=0.,tail=0.,raw_tangent=0.))
        store_at=[0.]
        maxK=-1.e12
        for i,dt in enumerate(np.diff(st)):
            mid=geom((st[i]+st[i+1])/2);right=geom(st[i+1])
            for item in (base,mid,right):maxK=max(maxK,float((item['det']/np.linalg.det(item['G'])).max()))
            if maxK>1.e-8:raise ArithmeticError(('Positive native Gaussian curvature in continuation',st[i],maxK))
            keep=i==len(st)-2 or i%4==2 or np.any(abs(wide.grid[:24]-st[i+1])<1.e-12)
            for f in states:
                q,R,Y=f['q'],f['R'],f['Y'];n=base['II'][2]+q[0]
                courant=np.max((abs(base['II'][1]+q[1])+np.sqrt(np.maximum(-base['det'],0.)))/abs(n))*dt*N/(2*np.pi)
                f['max_cfl']=max(f['max_cfl'],float(courant))
                if courant>.64:raise ArithmeticError(('CFL',st[i],f['time'],courant))
                q,R,Y=gc.one(base,mid,right,dt,F,q,R,Y);f.update(q=q,R=R,Y=Y)
                if keep:
                    direct,primitive,metrics=row(right,R,q,Y,f['delta'],F)
                    f['raw'].append(direct);f['arc'].append(primitive)
                    f['min_divisor']=min(f['min_divisor'],float(metrics['divisor']))
                    for key,v in [('flux','flux'),('tail','angular_tail'),('raw_tangent','tangent_error')]:
                        f[key]=max(f[key],float(metrics[v]))
            if keep:store_at.append(st[i+1])
            base=right
        store_at=np.array(store_at);info['maximum_K_sample']=maxK
        for stt in states:
            t=stt['time'];rr=dict(t=t,diagnostics={k:stt[k] for k in ('min_divisor','max_cfl','flux','tail','raw_tangent')},models=[])
            info['rows'].append(rr)
            # All old material fronts enter both the independent mesh and the 48-point distance tests.
            radial=np.unique(np.r_[np.linspace(0.,end,31),wide.grid[:24],.401*store_at[:-1]+.599*store_at[1:]])
            uu=2*np.pi*(np.arange(N//2+13)+.431)/(N//2+13)
            for label in ('raw','arc'):
                C=np.asarray(stt[label]);ar=gc.evaluate(wide,curve,t,F,store_at,C,radial,uu)
                limits=[(j,float(wide.grid[j])) for j in (8,12,16,20,23)]
                o=dict(model=label,cuts=audit(ar,radial,uu,limits));rr['models'].append(o)
                if label=='arc':
                    fp=a.out/f'native-angular-primitive-{N}-{t}.npz'
                    np.savez_compressed(fp,s=store_at,u=u,controls=C,t=t)
                    o['controls']=[fp.name,fp.stat().st_size,hashlib.sha256(fp.read_bytes()).hexdigest()]
                    if t==1:
                        sites=wide.grid[[8,12,16,20,23]];marks=gc.evaluate(wide,curve,t,F,store_at,C,sites,u48)
                        o['terminal_marked_route_prices']=actual_route_prices(marks,0,sites,u48,wide,(np.r_[L0,L1],None),(cap,ncap,orig))
                    if N==T['levels'][-1][0]:
                        fp=a.out/f'true-independent-six-jets-{N}-{t}.npz'
                        np.savez_compressed(fp,s=radial[::2],u=uu,W=ar[1,:,::2])
                        o['held']=[fp.name,fp.stat().st_size,hashlib.sha256(fp.read_bytes()).hexdigest()]
                save()
    doc['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);solve(a,json.loads(a.config.read_bytes()))
