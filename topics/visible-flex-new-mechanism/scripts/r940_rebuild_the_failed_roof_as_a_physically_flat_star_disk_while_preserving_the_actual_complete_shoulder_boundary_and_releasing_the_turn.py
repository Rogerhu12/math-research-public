"""Rebuild the failed upper roof and its physical transition from the saved full positive-cap proposal."""
from pathlib import Path
import itertools,json,time
import numpy as np
from scipy.interpolate import BPoly,CubicSpline
import r940_close_the_new_broader_2048_shoulder_by_one_regular_pole_position_and_one_free_radial_metric as previous
OUT="physically-flat-star-roof-on-the-returned-complete-2048-shoulder-cap"
A=1.65

def smooth(x):
    u=np.clip(x,0,1);mask=(x>0)&(x<1)
    return previous.step(u),np.where(mask,30*u**2*(1-u)**2,0),np.where(mask,60*u*(1-u)*(1-2*u),0)
def phase(x,lo,hi):
    t,d,dd=smooth((x-lo)/(hi-lo))
    return t,d/(hi-lo),dd/(hi-lo)**2
def derivs(spline,s):
    return np.stack([spline(s,nu=j) for j in range(3)],axis=1)
def load_previous():
    [f]=list(Path('first-cap').rglob(previous.OUT+'.npz'))
    with np.load(f) as bank:
        s=bank['radial_nodes'];rad=bank['position_radial_twojets']
    return s,rad
class FlatRoof:
    def __init__(self,nodes,rad,settings):
        self.parent=BPoly.from_derivatives(nodes,rad)
        self.F=rad[0,0];self.A=A
        turn,relative,height,short,lb,cscale,rounding=settings
        self.turn=turn;self.relative=relative;self.short=short;self.lb=lb
        self.total=A+short+lb;self.ri=.19*lb;self.lp=self.total-self.ri-A
        self.u=2*np.pi*np.arange(len(self.F))/len(self.F)
        E,D,dd=[self.parent(A,nu=k) for k in range(3)]
        self.tip=(E[:,1].max()+E[:,1].min())/2+height
        self.dh=self.tip-E[:,1];self.E=E[:,[0,2]];self.D=D[:,[0,2]]
        self.bend_end=E;self.turn_shift=relative*np.mean(self.dh)
        # Move vertical positions through the actual turn. Curvature and rolling are recomputed.
        # Include the stored boundary derivative residuals for the newly horizontal seam.
        self.edge_fix=BPoly.from_derivatives([0.,A],[[np.zeros(len(E))]*3,
            [np.zeros(len(E)),-D[:,1],-dd[:,1]]])
        self.planar_acc=dd[:,[0,2]]
        self.lateral=rounding*(.68*self.F[:,[0,2]]-self.E);self.E=self.E+self.lateral
        e0=np.exp(-short/(2*lb))*(self.E+short*self.D/2)
        alpha=np.unwrap(np.arctan2(e0[:,1],e0[:,0]))
        self.min_angle_step=float(np.min(np.diff(np.r_[alpha,alpha[0]+2*np.pi])))
        if self.min_angle_step<=0:raise ValueError("outer trace has no single positively marked polar chart")
        self.beta=alpha-self.u
        self.alpha0=alpha[0]
        radius=np.linalg.norm(e0,axis=1);self.c=cscale*radius.min();self.inner_speed=self.c/lb
        self.radius=CubicSpline(np.r_[alpha,alpha[0]+2*np.pi],np.r_[radius,radius[0]],bc_type="periodic")
    def bend(self,s):
        rad=derivs(self.parent,s);x=s/A
        v,d,dd=phase(x,0,self.turn);d/=A;dd/=A*A
        # The zero-end-jet bump can change the intermediate physical turn without touching either end.
        b=64*x**3*(1-x)**3
        bp=192*x**2*(1-x)**2*(1-2*x)/A
        bpp=384*x*(1-x)*(1-5*x+5*x*x)/(A*A)
        for j,h in enumerate((v,d,dd)):
            rad[:,j,:,0]+=h[:,None]*self.lateral[:,0];rad[:,j,:,2]+=h[:,None]*self.lateral[:,1]
            rad[:,j,:,1]+=h[:,None]*self.dh+self.edge_fix(s,nu=j)+(b,bp,bpp)[j][:,None]*self.turn_shift
        return rad
    def short_strip(self,x):
        t=x/self.short;v,p,pp=smooth(t)
        K=self.short*previous.step_int(t)
        f=np.exp(-K/self.lb);f1=-f*v/self.lb;f2=f*((v/self.lb)**2-p/(self.short*self.lb))
        I=x-K;Ip=1-v;Ipp=-p/self.short
        E=self.E[None]+I[:,None,None]*self.D[None]
        # The nominal horizontal second derivative of the old turn vanishes.
        # Retain its entire floating representation by a compact polynomial at the origin.
        j=x**2*(1-t)**3/2
        j1=x*(1-t)**3-1.5*x*x*(1-t)**2/self.short
        j2=(1-t)**3-6*t*(1-t)**2+3*t*t*(1-t)
        X=f[:,None,None]*E+j[:,None,None]*self.planar_acc
        Xs=f1[:,None,None]*E+(f*Ip)[:,None,None]*self.D+j1[:,None,None]*self.planar_acc
        Xss=f2[:,None,None]*E+(2*f1*Ip+f*Ipp)[:,None,None]*self.D+j2[:,None,None]*self.planar_acc
        return X,Xs,Xss
    def interior(self,s):
        t=(self.total-s)/self.lb;h,ht,htt=phase(t,.55,.92)
        q=t+.5*(1-t)**2*h;q1=-(1-(1-t)*h+.5*(1-t)**2*ht)/self.lb
        q2=(h-2*(1-t)*ht+.5*(1-t)**2*htt)/self.lb**2
        w,wp,wpp=phase(q,.20,.86);blend=q*w;bp=w+q*wp;bpp=2*wp+q*wpp
        alpha=self.u+w[:,None]*self.beta;ap=(wp*q1)[:,None]*self.beta
        app=(wpp*q1*q1+wp*q2)[:,None]*self.beta
        angles=(alpha-self.alpha0)%(2*np.pi)+self.alpha0
        R=self.radius(angles);Rp=self.radius(angles,1)*ap
        Rpp=self.radius(angles,2)*ap*ap+self.radius(angles,1)*app
        r=self.c*q[:,None]+(R-self.c)*blend[:,None]
        rp=self.c*q1[:,None]+Rp*blend[:,None]+(R-self.c)*(bp*q1)[:,None]
        rpp=self.c*q2[:,None]+Rpp*blend[:,None]+2*Rp*(bp*q1)[:,None]+(R-self.c)*(bpp*q1*q1+bp*q2)[:,None]
        e=np.stack((np.cos(alpha),np.sin(alpha)),axis=-1);v=np.stack((-np.sin(alpha),np.cos(alpha)),axis=-1)
        return r[:,:,None]*e,rp[:,:,None]*e+(r*ap)[:,:,None]*v,(rpp-r*ap*ap)[:,:,None]*e+(2*rp*ap+r*app)[:,:,None]*v
    def radial(self,s):
        s=np.asarray(s);raw=np.zeros((len(s),3,len(self.F),3))
        bend=s<=A;short=(s>A)&(s<=A+self.short);other=~(bend|short)
        if np.any(bend):raw[bend]=self.bend(s[bend])
        for m,func,offset in ((short,self.short_strip,A),(other,self.interior,0.)):
            if not np.any(m):continue
            a=np.stack(func(s[m]-offset),axis=1);raw[m,:,:,0]=a[:,:,:,0];raw[m,:,:,2]=a[:,:,:,1];raw[m,0,:,1]=self.tip
        return raw
    def depths(self,n):
        return np.unique(np.r_[np.linspace(0,A,n+1),np.linspace(A,A+self.short,5),
                       np.linspace(A+self.short,self.total-self.ri,n+1),self.total-self.ri/2])

def fixed_metric(s,total,g,speed):
    #(previous.target) uses unit pole speed; use the pole's true material length here.
    v=np.asarray([previous.optimize_ring(i) for i in g]);y=v[:,:2].copy();y[-1]=np.log(speed)
    C=3.563707776334819;Cp=3.502386102505648/20*np.sin(.6*1.1);Cpp=3.502386102505648/20*np.cos(.6*1.1)*.6
    y[0]=[0.,np.log(C/total)];d0=np.array([0,Cp/C+1/total]);dd0=np.array([0,Cpp/C-(Cp/C)**2+1/total**2])
    cs=CubicSpline(s,y,bc_type=((1,d0),(1,np.zeros(2))))
    Y=cs(s,1);YY=cs(s,2);Y[0]=d0;YY[0]=dd0;Y[-1]=YY[-1]=0
    return BPoly.from_derivatives(s,np.stack((y,Y,YY),axis=1)),float(v[:,2].max())

def main():
    started=time.perf_counter();nodes,raw=load_previous();F,S,ell=previous.load_front()
    attempts=[];fails=[]
    for args in itertools.product((.65,.85,1.),(-.4,0.,.4),(-.22,-.09,0.,.10,.22),(.045,.13),(1.7,2.5),(.72,),(0.,.35,.75,1.)):
        try:d=FlatRoof(nodes,raw[:,:,::16],args)
        except ValueError as e:fails.append(str(e));continue
        s=d.depths(20);w=previous.six(d.radial(s));g=previous.geom(w,d.total-s)
        if g is None:continue
        G,N,K,area=g;fc=float(previous.R*np.max(abs(K)));points=2*float(np.max(np.linalg.norm(w[:,:,0],axis=-1)))
        im=np.unravel_index(np.argmax(abs(K)),K.shape)
        score=10*max(0.,fc-.99)+3*max(0.,points-10.1)+.035*np.max(np.log(G[:,:,0,0].max(1)/G[:,:,0,0].min(1)))
        attempts.append(dict(settings=args,cost=float(score),focal=fc,D=points,worst=[float(s[im[0]]),int(im[1])]))
    if not attempts:raise ArithmeticError(("no polar-chart cap accepted",len(fails),fails[:3]))
    attempts.sort(key=lambda v:v["cost"])
    final=[]
    for a in attempts[:6]:
        d=FlatRoof(nodes,raw[:,:,::4],a["settings"]);s=d.depths(30);w=previous.six(d.radial(s))
        G,N,K,area=previous.geom(w,d.total-s);metric,log=fixed_metric(s,d.total,G,d.inner_speed)
        sb=d.depths(13);wb=previous.six(d.radial(sb));pp,nn=previous.folded_samples(d,sb,wb,S,64)
        balls,feet=previous.all_normal_pairs(pp,nn);focal=previous.R*float(np.max(abs(K)));D=2*float(np.linalg.norm(pp,axis=1).max())
        value=15*max(0.,max(focal,*balls)-.99)+3*max(0.,D-10.1)+.12*log
        final.append(dict(settings=a["settings"],true_sample_focal=focal,balls=balls,feet=feet,D=D,log=log,cost=value))
    selected=min(final,key=lambda a:a["cost"]);d=FlatRoof(nodes,raw,selected["settings"])
    s=np.unique(np.r_[d.depths(73),d.total]);rad=d.radial(s);curve=BPoly.from_derivatives(s,rad)
    ends=s[:-1];w=previous.six(derivs(curve,ends));G,N,K,area=previous.geom(w,d.total-ends)
    metric,angular_minimax=fixed_metric(ends,d.total,G,d.inner_speed);mid=(s[1:]+s[:-1])/2
    wm=previous.six(derivs(curve,mid));g,n,k,ar=previous.geom(wm,d.total-mid)
    h=metric(np.minimum(mid,ends[-1]));h[mid>=ends[-1]]=np.log(d.inner_speed)
    L=np.exp(-h);logs=np.log(np.linalg.eigvalsh(L[:,None,:,None]*g*L[:,None,None,:]))
    err=np.max(abs(w[0]-F[:,[0,2,1,5,4,3]]),axis=(0,2))
    im=np.unravel_index(np.argmax(abs(k)),k.shape);imax=np.unravel_index(np.argmax(abs(logs)),logs.shape)
    summary=dict(complete=True,previous_run=48289270579,source_run=48285914252,accepted_physical_seed=True,
        candidate_count=len(attempts),chart_failures=len(fails),finalists=final,selected=selected,full_free_radial_ring_peak=angular_minimax,
        independent_full_comparison_log=float(abs(logs).max()),full_focal=float(previous.R*max(np.max(abs(k)),np.max(abs(K)))),
        focal_depth_angle=[float(mid[im[0]]),2*np.pi*im[1]/2048],metric_depth_angle=[float(mid[imax[0]]),2*np.pi*imax[1]/2048],
        hard_edge_six_errors=err.tolist(),physical_rank_lower_sampled=float(min(ar.min(),area.min())),
        minimum_outer_polar_angle_increment=d.min_angle_step,handed_flat_pole_speed=d.inner_speed,
        flat_bend_to_roof=A,flat_radius_in_material=d.ri,wall_seconds=time.perf_counter()-started)
    np.savez_compressed(OUT+".npz",radial_nodes=s,position_radial_twojets=rad,common_metric_nodes=metric.x,common_log_metric_bernstein=metric.c,
        material_angle=np.arange(2048)*2*np.pi/2048,pole_height=d.tip,full_material_width=d.total,flat_radius=d.ri,flat_speed=d.inner_speed,seed_settings=selected["settings"])
    Path(OUT+".json").write_text(json.dumps(summary,separators=(",",":"),allow_nan=False))
    print("COMPLETE PHYSICALLY FLAT ROOF AND RELEASED TURN",json.dumps(summary,allow_nan=False),flush=True)
if __name__=="__main__":main()
