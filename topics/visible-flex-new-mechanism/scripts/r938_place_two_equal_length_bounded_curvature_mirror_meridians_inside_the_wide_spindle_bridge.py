"""A common-length pair of actual mirror meridians for the .55 receiver and a whole-position axis fit."""
import numpy as np


def velocity(a):
    return np.array([np.sin(a),np.cos(a)])


def turn(a,b,k):
    """Displacement, positive length of a constant-curvature arc, with angle measured from vertical."""
    signed=k*np.sign(b-a)
    if signed==0: return np.zeros(2),0.
    return np.array([np.cos(a)-np.cos(b),np.sin(b)-np.sin(a)])/signed,(b-a)/signed


class Curve:
    def __init__(self,start,end,first,last,L,K,maximum):
        self.start=start;self.L=L;self.K=K
        if min(first[1],last[1])<=0:raise ValueError('Axis tangent points down at a hard end')
        a,b=[np.arctan2(v[0],v[1]) for v in (first,last)]
        path=[a,b] if maximum is None else [a,np.arcsin(maximum),b]
        mn,mx=min(path),max(path);ds=0.;delta=np.zeros(2)
        for r,q in zip(path[:-1],path[1:],strict=True):
            v,s=turn(r,q,K);delta+=v;ds+=s
        R=end-start-delta;self.free=L-ds
        if self.free<=0:raise ValueError('No remaining physical length after the turning arcs')
        pivot=np.arctan2(R[0],R[1])
        if not mn<pivot<mx:raise ValueError('The remaining signed displacement has left the angular sector')
        waits=np.array([mn,mx,pivot])
        A=np.vstack((np.stack([velocity(i) for i in waits],axis=1),np.ones(3)))
        duration=np.linalg.solve(A,np.r_[R,self.free])
        if duration.min()<-3.e-12:raise ValueError('A negative straight segment would be required')
        self.angles=waits;self.durations=duration;self.pieces=[];seen=set();s=0.;position=start.copy()
        def wait(i):
            nonlocal position,s
            if i in seen:return
            seen.add(i);z=max(0.,duration[i])
            if z:
                self.pieces.append((s,s+z,position.copy(),waits[i],0.));position+=z*velocity(waits[i]);s+=z
        for begin,finish in zip(path[:-1],path[1:],strict=True):
            sign=np.sign(finish-begin);mid=sorted({float(j) for j in waits if min(begin,finish)<=j<=max(begin,finish)},reverse=sign<0)
            old=begin
            for dest in [*mid,finish]:
                if dest!=old:
                    shift,length=turn(old,dest,K)
                    self.pieces.append((s,s+length,position.copy(),old,sign*K));position+=shift;s+=length
                for i,theta in enumerate(waits):
                    if abs(dest-theta)<2.e-13:wait(i)
                old=dest
        self.closure=float(np.linalg.norm(position-end));self.length_error=float(s-L)
        if self.closure>1.e-11 or abs(self.length_error)>1.e-11:raise ValueError('Physical mirror construction failed to close')
        self.end=end

    def points(self,t):
        ans=[];dirn=[]
        for s in t:
            a,b,X,q,k=next((z for z in self.pieces if s<=z[1]+1.e-12),self.pieces[-1])
            dt=max(0.,min(s-a,b-a));w=q+k*dt
            d=turn(q,w,self.K)[0] if k else dt*velocity(q)
            ans.append(X+d);dirn.append(velocity(w))
        return np.asarray(ans),np.asarray(dirn)

    def record(self):
        allowed=[np.array([w[3],w[3]+w[4]*(w[1]-w[0])]) for w in self.pieces]
        return dict(L=self.L,K=self.K,wait_angles=self.angles.tolist(),straight_lengths=self.durations.tolist(),
                    min_upward_speed=float(np.cos(allowed).min()),closure=self.closure,length_error=self.length_error)


def on_axes(W):
    blocks=[]
    for j in range(2):
        blocks.extend((W[0,:,j][:,[j,2]],W[1,:,j][:,[j,2]]))
    return np.concatenate(blocks,axis=1)


def prepare(template,opts):
    x=np.linspace(0,1,opts['axis_stations']);u=np.array([0.,np.pi/2])
    _,left,right=template.middle.traces(u)
    targets=[];curves=[]
    for j in range(2):
        ids=[j,2];a,b=left[0,0,j,ids],right[0,0,j,ids]
        ta,tb=left[1,0,j,ids],right[1,0,j,ids]
        curve=Curve(a,b,ta,tb,template.L,opts['axis_curvature'],None if j==0 else opts['short_turn'])
        X,T=curve.points(x*template.L);targets.extend((X,T));curves.append(curve.record())
    desired=np.concatenate(targets,axis=1);w=np.tile([1.,1.,opts['axis_tangent_weight'],opts['axis_tangent_weight']],2)
    corr=template.boundary_correction(u);z=template.zero.copy();I=np.eye(len(z))
    def residual(y):
        v,_=template.evaluate(x,u,y,corr)
        return ((on_axes(v)-desired)*w).ravel()
    history=[];trials=[z.copy()]
    for _ in range(opts['axis_iterations']):
        v=residual(z);J=np.stack([(on_axes(template.variation(x,u,z,ii))*w).ravel() for ii in I[:-1]],axis=1)
        regular=opts['axis_regularization']*np.eye(len(z)-1)
        dx=np.linalg.lstsq(np.vstack((J,regular)),np.r_[-v,np.zeros(len(z)-1)],rcond=1.e-10)[0]
        scale=min(1.,opts['axis_control_step']/max(np.max(abs(dx)),1.e-14))
        y=z.copy();before=np.linalg.norm(v);score=before
        for f in (1.,.5,.25,.125):
            p=z.copy();p[:-1]+=f*scale*dx
            try:d=np.linalg.norm(residual(p))
            except (ArithmeticError,ValueError):continue
            if d<score:y=p;score=d
        history.append(dict(before=float(before),after=float(score),uniform_residual=float(abs(residual(y)).max())))
        if score>=before:break
        z=y;trials.append(z.copy())
    return trials,dict(curves=curves,history=history,target_grid=x.tolist(),target_positions_and_tangents=desired.tolist())
