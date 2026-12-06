"""A finite comparison of materially registered hard motions on a new inclined closed pipe."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
import closed as old


def spin(points,yaw):
    c,s=math.cos(yaw),math.sin(yaw)
    out=points.copy()
    out[...,0]=c*points[...,0]+s*points[...,1]
    out[...,1]=-s*points[...,0]+c*points[...,1]
    return out


class Sphere:
    def __init__(self,k,setup):
        self.cfg=k;self.collar=setup
        self.full=old.Turn(0.,math.pi)
        self.nose=old.Turn(0.,math.pi/2)
        self.nscale=k['nose'];self.rad=self.nscale*self.nose.curve(1.)[1]
        self.flare=old.Turn(math.atan(setup['q']),math.pi/2)
        self.r1=self.rad+k['flare']*self.flare.curve(1.)[0]
        self.r0=self.r1*math.exp(.25)
        self.zv=k['flare']*self.flare.curve(1.)[1]+self.r0*setup['normalized_height']
        self.turns={v:old.Turn(0.,v) for v in set(k['initial_angles']+k['terminal_angles'])}
        self.u=np.arange(32)*2*np.pi/32
        self.cn=np.cos(self.u);self.sn=np.sin(self.u)
        self.fixed=[]
        for t in np.linspace(0,1,11):
            A,B=self.full.curve(t);radius=k['shell_radius']+k['outer_roll']*A
            self.fixed.extend(np.c_[k['shell_offset']+radius*self.cn,radius*self.sn,
                                    np.full(len(self.u),-k['outer_roll']*B)])
        self.fixed=np.array(self.fixed)
        self.anchor=np.c_[self.r0*self.cn,self.r0*self.sn,0*self.cn]

    def hardware(self,beta,L,Lh,phase,yaw):
        k=self.cfg;turn=self.turns[beta];A,B=turn.curve(1.);Rc=k['bend']
        T=np.array([math.sin(beta),0.,math.cos(beta)])
        n=np.array([math.cos(beta),0.,-math.sin(beta)])
        c=np.array([Rc*B,0.,self.zv+L+Rc*A])
        t=np.r_[0.,.20,.40,.60,.80,1.];NA,NB=self.nose.curve(t)
        axial=np.r_[0.,Lh+self.nscale*NA];r=np.r_[self.rad,self.rad-self.nscale*NB]
        cn=np.cos(self.u+phase);sn=np.sin(self.u+phase)
        X=c+axial[:,None,None]*T+r[:,None,None]*(cn[None,:,None]*n+sn[None,:,None]*[0.,1.,0.])
        return spin(X,yaw),np.r_[0.,Lh+self.nscale*self.nose.length*t]

    def upper_D(self,beta,L,Lh):
        k=self.cfg;Rc=k['bend'];rn=self.nscale;rf=k['flare'];ro=k['outer_roll'];a=self.rad
        turn=self.turns[beta];t=np.linspace(0.,1.,97)
        rows=[]
        def add(x,z,ax,ay,az,err):
            rows.append(np.column_stack(np.broadcast_arrays(x,z,ax,ay,az,err)))
        A,B=self.full.curve(t);R=k['shell_radius']+ro*A
        add(k['shell_offset'],-ro*B,R,R,0.,ro*self.full.length/192)
        for z in (0.,self.r0*self.collar['normalized_height']):add(0.,z,self.r0,self.r0,0.,0.)
        A,B=self.flare.curve(t);R=self.r1-rf*A
        add(0.,self.r0*self.collar['normalized_height']+rf*B,R,R,0.,rf*self.flare.length/192)
        add(0.,self.zv+L,a,a,0.,0.)
        A,B=turn.curve(t);co,si,_=np.array([turn.at(float(i)) for i in t]).T
        add(Rc*B,self.zv+L+Rc*A,a*co,a,-a*si,(Rc+a)*turn.length/192)
        ct,st=math.cos(beta),math.sin(beta);x=Rc*B[-1];z=self.zv+L+Rc*A[-1]
        A,B=self.nose.curve(t);ax=Lh+rn*A;R=a-rn*B
        add(x+st*ax,z+ct*ax,R*ct,R,-R*st,rn*self.nose.length/192)
        ph,th=np.meshgrid(np.linspace(0,np.pi,37),np.linspace(0,np.pi,45))
        dx=(np.sin(th)*np.cos(ph)).ravel();dy=(np.sin(th)*np.sin(ph)).ravel();dz=np.cos(th).ravel()
        xx,zz,ax,ay,az,err=(v[:,None] for v in np.vstack(rows).T)
        c=xx*dx+zz*dz;rr=np.hypot(ax*dx+az*dz,ay*dy)
        return float(np.max(np.max(c+rr+err,axis=0)+np.max(-c+rr+err,axis=0))
                     /np.cos(np.pi/72+np.pi/88)+2e-5)

    def angular_moment(self,b0,L,Lh,upper,r_req):
        # This budget requires the exact reference metric. Keep it apart
        # from the finite 1ppm chord comparison. The static shell gives
        # D0>=2(b+R_o), hence r_req=(b+R_o)/5 is universally necessary.
        k=self.cfg;a=self.rad;Rc=k['bend'];j=a/Rc;r1=self.r1
        d=math.sqrt(self.r0**2-r1*r1)
        E=self.collar['q']*math.sqrt(d*(d-r1*math.atan(d/r1)))
        alpha=math.atan(self.collar['q']);Rf=k['flare'];Sf=Rf*self.flare.length
        def price(t):
            co,si,dtheta=self.flare.at(t);az=r1-Rf*self.flare.curve(t)[0]
            K=-si*dtheta/(Sf*az)
            w1=max(0.,1/r_req**2-si**2/az**2)
            return Sf*min(math.sqrt(2*w1),(1/r_req-r_req*K)/math.sqrt(2))
        key=round(r_req,12)
        if not hasattr(self,'moment_price'):self.moment_price={}
        if key not in self.moment_price:
            self.moment_price[key]=quad(price,0,1,points=[.024,.976],epsabs=1e-10)[0]
        F=self.moment_price[key];delta=math.sqrt(max(0.,a*a/r_req**2-1))
        eb=a*(math.sqrt(2)*E/r1+F)+math.sqrt(2)*delta*L
        rad_cent=E+Sf+L
        c=np.mean(upper[0],axis=0);A=2*np.mean(upper[0]*self.cn[:,None],axis=0)
        B=2*np.mean(upper[0]*self.sn[:,None],axis=0)
        bndA=max(0.,np.linalg.norm(A+j*c-np.array([a,0.,0.]))-j*rad_cent)
        bndB=np.linalg.norm(B-np.array([0.,a,0.]))
        lhs=math.hypot(bndA/math.sqrt(2),bndB/math.sqrt(2+j*j/8))
        rhs=Rc*self.turns[b0].length*delta+a*(self.turns[b0].length-b0)/math.sqrt(2)+eb/math.sqrt(2)
        return float(lhs-rhs)

    def tube(self,b0,b1,L,L1,Lh):
        # For every intermediate beta, monotone turn with k<=1/Rc gives
        # z_bend-zv >= L+(Rc-a-1)*sin(theta)
        #                 -Rc*(Lturn-beta)*max(0,-cos(beta)).
        k=self.cfg;Rc=k['bend'];a=self.rad;rf=k['flare']
        raw=[]
        for u in np.linspace(0,1,17)[:-1]:
            v=u+1/16;ba=b0+u*(b1-b0);bb=b0+v*(b1-b0)
            low=min(ba,bb);hi=max(ba,bb);smin=min(math.sin(low),math.sin(hi))
            cmin=min(0.,math.cos(hi));cabs=max(abs(math.cos(low)),abs(math.cos(hi)))
            Lmin=min(L+u*(L1-L),L+v*(L1-L));loss=Rc*hi*.024/(1-.024)*(-cmin)
            zfloor=Lmin-loss
            ts=np.arange(49)/48
            NA,NB=self.nose.curve(ts)
            ds=np.r_[0.,Lh+self.nscale*NA];rs=np.r_[a,a-self.nscale*NB]
            z=Lmin-loss+(Rc-rs)*smin+ds*cmin-1
            x=Rc*(1-math.cos(low))+ds*smin-rs*cabs-1
            # Normalize z to the upper end of the true flare. For points
            # radially outside it one still checks the height of the shell.
            z_shell=z+self.zv-1
            above=np.maximum(z,np.minimum(x-(self.r0+1),z_shell))
            # The straight interval has fixed radius and a non-increasing
            # z bound. Ignore x assistance there to cover its entire length.
            straight=Lmin-loss+(Rc-a)*smin+Lh*cmin-1
            raw.append(min(zfloor,straight,float(np.min(above[1:]))-self.nscale*self.nose.length/96))
        return float(min(raw))


def collar(gamma=.125,layers=12):
    # Geometry only. A positive integral on the earlier omitted portion is
    # at most 4*gamma*ell^3; the true collar is defined by all dyadic layers.
    hs=0
    for j in range(layers,-1,-1):
        ell=.125/2**j
        def f(v):
            return gamma*ell**3*math.exp(-ell*(1+v))*old.slope_value(ell,v,True,128.)[0]
        hs+=quad(f,0,1,points=[.375,.5,.875],epsabs=1e-18)[0]
    return dict(q=gamma/16,normalized_height=hs,remaining=4*gamma*(.125/2**layers)**3)


def marked(X,Y):
    # Every retained set of weights gives a lower bound modulo all O(3).
    n=len(X);w=np.ones(n)/n;best=0.;bestw=None
    def read(w):
        mx=w@X;my=w@Y;xx=X-mx;yy=Y-my
        u,s,v=np.linalg.svd((w[:,None]*xx).T@yy)
        resid=np.sum(((xx@u)@v-yy)**2,axis=1)
        return math.sqrt(max(0.,float(w@resid))),resid
    for i in range(30):
        val,dist=read(w)
        if val>best:best=val;bestw=w.copy()
        j=np.argmax(dist)
        if math.sqrt(dist[j])-val<.002:break
        step=min(.45,3/(i+4));w*=1-step;w[j]+=step
    return best,bestw


def scan(cfg,out):
    out.mkdir(exist_ok=True,parents=True);body=Sphere(cfg,collar())
    a=body.rad;r0=body.r0;Rc=cfg['bend'];Rf=cfg['flare'];ph=body.u
    if min(cfg['shell_radius']-cfg['shell_offset']-r0,Rc-a-1,a-1,Rf-1)<0:raise ValueError('hard margin')
    angle=np.abs(np.angle(np.exp(1j*(ph[:,None]-ph[None,:]))))
    anchor=body.anchor
    records=[];passing=[]
    for i,b0 in enumerate(cfg['initial_angles']):
        turn=body.turns[b0]
        for L in cfg['lengths']:
            for Lh in cfg['horizontal']:
                Du=body.upper_D(b0,L,Lh)
                if Du>=10:
                    records.append(dict(b0=b0,L=L,Lh=Lh,Dupper=Du,size=True));continue
                init,extra=body.hardware(b0,L,Lh,0.,0.)
                path=(r0-body.r1)*math.hypot(1.,body.collar['q'])+Rf*body.flare.length+L+Rc*turn.length-a*b0*np.cos(ph)
                U=extra[None,:,None]+path[None,None,:]+a*angle[:,None,:]
                fixed=body.fixed[::4];p0=init[:,::4,:].reshape(-1,3)
                X=np.vstack([fixed,p0]);cross0=np.linalg.norm(fixed[:,None,:]-p0[None,:,:],axis=-1)
                best={};vals=[];audit=[];n=0;surv=0
                for b1 in cfg['terminal_angles']:
                    for dy in cfg['length_changes']:
                        L1=L+dy
                        if L1<.025:continue
                        tg=body.tube(b0,b1,L,L1,Lh)
                        if tg<=0:continue
                        for yaw in cfg['yaws']:
                            for phase in cfg['phases']:
                                p1,_=body.hardware(b1,L1,Lh,phase,yaw);n+=1
                                cheap=np.linalg.norm(p1-anchor[None,:,:],axis=-1)-(1.00000101*U[0]-1.00000101*a*angle[0])
                                if cheap.max()>0:continue
                                p=p1[:,::4].reshape(-1,3)
                                cross=np.linalg.norm(fixed[:,None,:]-p[None,:,:],axis=-1)
                                dh=float((cross.max()-Du)/2)
                                dmat=float(np.max(abs(cross-cross0))/2)
                                if dh<=.002 or dmat<.19*Du:continue
                                gap=float(np.max(np.linalg.norm(p1[None,:,:,:]-anchor[:,None,None,:],axis=-1)-1.00000101*U))
                                if gap>0:continue
                                surv+=1
                                y=dict(b0=b0,L=L,Lh=Lh,b1=b1,L1=L1,yaw=yaw,phase=phase,Du=Du,
                                       raw_marked=dmat,haus=dh,path_excess=gap,tube_height=tg)
                                vals.append((dmat,y));audit.append(y)
                if vals:
                    for score,y in sorted(vals,key=lambda p:-p[0])[:25]:
                        p,_=body.hardware(y['b1'],y['L1'],Lh,y['phase'],y['yaw'])
                        mp,w=marked(X,np.vstack([fixed,p[:,::4,:].reshape(-1,3)]))
                        y['full_moment_excess_necessary_radius']=body.angular_moment(b0,L,Lh,p,(cfg['shell_radius']+cfg['outer_roll'])/5)
                        y['full_moment_excess_unit_radius']=body.angular_moment(b0,L,Lh,p,1.)
                        y['marked']=max(score,mp);y['net']=min(y['marked']-.3*Du,y['haus'],-y['path_excess'],y['tube_height'])
                        if not best or y['net']>best['net']:best=y.copy()
                        if y['net']>1e-5:
                            tag=len(passing);passing.append(y.copy())
                            np.savez_compressed(out/f'accepted-pose-{tag}.npz',X0=X,X1=np.vstack([fixed,p[:,::4,:].reshape(-1,3)]),
                                                weights=w,initial_upper=init,final_upper=p,entry=anchor,paths=U)
                rec=dict(b0=b0,L=L,Lh=Lh,Dupper=Du,poses=n,small_checks=surv,best=best)
                records.append(rec);print('NEW_TRUE_INCLINED_HARDWARE',json.dumps(rec),flush=True)
                (out/'hardware.json').write_text(json.dumps(dict(accepted=passing,records=records,collar=body.collar),indent=1)+'\n')
    (out/'hardware.json').write_text(json.dumps(dict(accepted=passing,records=records,collar=body.collar),indent=1)+'\n')
    print('SUMMARY',len(passing),len(records),max((x['net'] for x in passing),default=None),flush=True)


def previous(path):
    summaries=[]
    for p in sorted(path.rglob('geometry-*.json')):
        data=json.loads(p.read_text());q=[]
        for length,rows in data['screens'].items():
            for row in rows:
                if row and 'best_mark_room' in row:q.append(dict(horizontal=float(length),**row))
        summaries.append(dict(file=p.name,accepted=sum(map(len,data['accepted'].values())),
                              nearest=sorted(q,key=lambda r:-r['best_mark_room'])[:8]))
    for p in path.rglob('continuation.json'):
        rows=json.loads(p.read_text())
        summaries.append(dict(file=p.name,root_count=sum(len(r['roots']) for r in rows),
                              actual=sum('actual_pole_velocity' in z for r in rows for z in r['roots'])))
    print('PRIOR_ARCHIVED_FILTER',json.dumps(summaries),flush=True)
    return summaries


if __name__=='__main__':
    dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True,parents=True)
    if len(sys.argv)>3:
        (dst/'original-exclusive-read.json').write_text(json.dumps(previous(Path(sys.argv[3])),indent=1)+'\n')
    scan(json.loads(Path(sys.argv[1]).read_text()),dst)

