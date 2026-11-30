"""Carry old physical partners to real material labels and fit the actual circumference response."""
import numpy as np
from scipy.interpolate import BSpline
from r935_positive_saved_latitude_arclength_and_fixed_metric_circumferences import ranges,transform
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import metric_tensor
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest


class Clocked:
    def __init__(self,raw,clock):
        self.raw=raw;self.clock=clock;self.cache={}
    def __getattr__(self,name):return getattr(self.raw,name)
    def field(self,kind,y,p,q,columns=False):
        if kind!='bridge':return self.raw.field(kind,y,p,q,columns)
        y,p=np.broadcast_arrays(y,p);y=y.ravel();p=p.ravel();key=(y.shape,y.tobytes(),p.tobytes())
        if key not in self.cache:
            if len(self.cache)>400:self.cache.clear()
            self.cache[key]=self.clock.inverse(y,p)
        D=self.cache[key];value=self.raw.field(kind,y,D[:,0],q,columns)
        if columns:return transform(value[0],D),transform(value[1],D)
        return transform(value,D)


class LengthColumn:
    def __init__(self,parent,control,knots,gain,centre):
        self.parent=parent;self.q=control;self.gain=BSpline(knots,gain,3);self.centre=BSpline(knots,centre,3)
    def six(self,y,v):
        y,v=np.broadcast_arrays(y,v);y=y.ravel();v=v.ravel();e=self.parent.cfg['open_fraction']
        out=np.zeros((len(y),6,3));ii=np.flatnonzero((y>e)&(y<1-e))
        if not len(ii):return out
        x=y[ii];S=self.parent.field('bridge',x,v[ii],self.q);C=self.centre
        X=S[:,0]-C(x);Xy=S[:,1]-C(x,1);Xp=S[:,2];Xyy=S[:,3]-C(x,2)
        g,gy,gyy=(self.gain(x,j)[:,None] for j in range(3))
        out[ii]=np.stack((g*X,g*Xy+gy*X,g*Xp,g*Xyy+2*gy*Xy+gyy*X,
                          g*S[:,4]+gy*Xp,g*S[:,5]),axis=1)
        return out


def length_columns(P,q,reference,cfg):
    n=cfg['length_rows'];e=P.cfg['open_fraction'];knots=ranges(n,e,1-e)
    y=np.array([np.mean(knots[i+1:i+4]) for i in range(n)])
    p=2*np.pi*(np.arange(cfg['length_angles'])+.317)/cfg['length_angles'];L=[];C=[]
    for yy in y:
        S=P.field('bridge',np.full(len(p),yy),p,q);speed=np.linalg.norm(S[:,2],axis=1)
        L.append(speed.mean());C.append(np.average(S[:,0],axis=0,weights=speed))
    C=np.asarray(C);L=np.asarray(L);D=np.sqrt(P.frozen(y,reference)[:,1,1]);desired=D/L-1
    # The reference and hard ports are fixed. A clipped desired factor is only a proposal field.
    z=np.clip(desired,-cfg['length_shrink'],cfg['length_expand']);z[:3]=0.;z[-3:]=0.
    cols=[];rec=[]
    for mid,width in cfg['length_windows']:
        mask=np.maximum(0.,1-((y-mid)/width)**2)**3
        values=z*mask;cols.append(LengthColumn(P,q,knots,values,C));rec.append(values.tolist())
    return cols,dict(radial=y.tolist(),fixed_radius=D.tolist(),measured_mean_speed=L.tolist(),
        requested_fraction=desired.tolist(),centroid_controls=C.tolist(),radial_gain_controls=rec)


def alignment_screens(P,q,reference,clock,grids,phases):
    S=Clocked(P,clock);out=[]
    for ny,na,off in grids:
        y=np.r_[P.cfg['open_fraction'],(np.arange(ny)+off)/(ny+1),1-P.cfg['open_fraction']]
        p=2*np.pi*(np.arange(na)+off)/na;worst=[-1.];sums=0.;count=0;components=np.zeros(3)
        for beta in phases:
            w,V,T,_,_,_=metric_tensor(S,y,p-beta,q,reference,False)
            ev=abs(w-1);ix,jx=np.unravel_index(np.argmax(ev),ev.shape)
            if ev[ix,jx]>worst[0]:worst=[float(ev[ix,jx]),float(y[ix//len(p)]),float(p[ix%len(p)]),float(beta),int(jx)]
            error=T@T.swapaxes(1,2)-np.eye(2)
            components=np.maximum(components,np.max(abs(error[:,[0,0,1],[0,1,1]]),axis=0))
            sums+=np.sum(error*error);count+=len(w)
        out.append(dict(eta=worst[0],worst=worst,rms=float(np.sqrt(sums/count)),orthogonalised_component_peaks=components.tolist()))
    return out


def physical_grid(shell,clock,parent_result):
    # Transport physical phase-zero specimens to their actual new material labels.
    k=np.flatnonzero(shell.kind=='bridge');shell.a[k]=clock.forward(shell.x[k],shell.a[k])[:,0]
    def mapped(loc,t):
        kind,x,p=loc
        if kind=='bridge':p=t+float(clock.forward(np.array([x]),np.array([p-t]))[0,0])
        if kind in ('disk','bridge','shell'):p=p%(2*np.pi)
        return [kind,float(x),float(p)]
    def register(loc):
        kind,x,p=loc
        delta=shell.a-p
        if kind in ('disk','bridge','shell'):delta=(delta+np.pi)%(2*np.pi)-np.pi
        same=np.flatnonzero((shell.kind==kind)&(abs(shell.x-x)<1e-10)&(abs(delta)<1e-10))
        if len(same):return int(same[0])
        i=len(shell.x);shell.kind=np.r_[shell.kind,np.repeat(kind,1)]
        shell.x=np.r_[shell.x,x];shell.a=np.r_[shell.a,p];return i
    source=parent_result['k_at']
    tracked_curvature=register(mapped(source,0.))
    tracked_ball=[register(mapped(t,0.)) for t in parent_result['ball_pair'][:2]]
    anchored=[]
    for old in parent_result['shared_chord']['witnesses'][:4]:
        times=[old['short_phase'],old['long_phase']]
        for phase in times:
            labels=[mapped(t,phase) for t in old['locations']]
            ids=[register(t) for t in labels]
            if ids[0]!=ids[1]:anchored.append(dict(ids=ids,labels=labels,anchor_phase=phase,old=old,times=times))
    shell.mobile=np.isin(shell.kind,['disk','bridge'])
    return dict(registered_curvature_location=shell.location(tracked_curvature),
                registered_ball_locations=[shell.location(i) for i in tracked_ball],
                old_curvature_location=source,old_ball=parent_result['ball_pair'],same_material=anchored)


def paired(shell,q,D,location,eta,der):
    tau=.1*D;gamma=np.sqrt((1+eta)/(1-eta));result=[];rows=[];dD=None
    if der:
        P=shell.evaluate(q)[:,0];ds,i,j=farthest(P);_,J=shell.evaluate(q,ids=[i,j],der=True)
        dD=(P[i]-P[j])@(J[0,0]-J[1,0])/np.sqrt(ds)
    for x in location['same_material']:
        l=[];grad=[]
        for t in x['times']:
            Y=shell.evaluate(q,t,x['ids'],der)
            if der:V,J=Y
            else:V=Y
            d=V[0,0]-V[1,0];h=float(np.linalg.norm(d));l.append(h)
            if der:grad.append(d@(J[0,0]-J[1,0])/h if h>1e-13 else np.zeros(len(q)))
        a=int(np.argmin(l));b=1-a;alpha=min(l[b]/(2*tau*gamma),np.pi/2);n=2*tau*np.sin(alpha)
        d=(n-l[a])/tau
        result.append(dict(material=x['labels'],original_raw_material=x['old']['locations'],new_label_anchored_at=x['anchor_phase'],
                           short=l[a],long=l[b],required_short=n,short_phase=x['times'][a],long_phase=x['times'][b],normalized_deficit=d))
        if der:
            c=np.cos(alpha) if alpha<np.pi/2 else 0.
            row=((c/gamma)*grad[b]-grad[a]+(2*(np.sin(alpha)-alpha*c)-d)*.1*dD)/tau
            rows.append(('chord',float(d),row))
    return result,rows
