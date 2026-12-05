"""Continuous-time moving center and two compact material labels on the true varying polar disks."""
import numpy as np
import r939_measure_all_five_twice_integrated_center_corrections_on_the_original_material_collars_and_their_actual_initial_tensor as measured

source=measured.source
p,w=source.p,source.w
change=measured.change

def time_weights(t):
    if not 0<=t<=1:raise ValueError('Expected a material time in [0,1]')
    j=min(int(np.floor(4*t)),3);v=4*t-j
    return j,v**3*(10-15*v+6*v*v)

class Family:
    def __init__(self,native,ring,nets,accelerations,settings,amplitude):
        self.nets=nets;self.acc=accelerations;self.cfg=settings;self.amplitude=amplitude;self.r=.2997
        self.wide=p.ExtendedWide(native,ring);self.left=p.ports.Donor(self.wide,False,self.r)
        old=change.geom.restore(nets[0])
        self.left_data=np.stack([old.rad(0.,j)/old.span**j for j in range(3)])@old.coeff
        self.z0=old.z0;self.freq=old.freq
        for n,c in zip(nets,accelerations):
            B=change.geom.restore(n)
            if not np.array_equal(B.t,old.t) or not np.array_equal(B.freq,self.freq) or B.z0!=self.z0:
                raise ValueError('The five genuine physical control nets do not share the angular and graded radial spaces')
            if c.shape!=accelerations[0].shape or not np.isfinite(c).all():raise ValueError('Incompatible acceleration field')
        # The material basis uses fixed normalized x and the registered waist angle at all five times.
        # The same row-sum estimate persists on every interval by convexity in its coefficients.
        self.label_margin=min(change.geom.labels.material(np.array([.5]),np.zeros(1),n['labels'])[1] for n in nets)
        if self.label_margin<=0:raise ValueError('Unordered time node material chart')

    def field(self,t):
        j,v=time_weights(t);r=self.r;b=w.Body(self.wide,t,1.68);b.H+=self.cfg['terminal_rise']*w.previous.parent.smooth(t)
        d=w.previous.donor
        b.cap.cp=d.source.Cap([b.S,b.H,b.q,b.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],d.Identity(),0.,0.,0.);b.sp=w.Spindle(b.S,b.h,b.H,b.q)
        right=p.SpindleCenter(b.sp,r);hi=b.H-b.S*b.h+(b.S*b.h-r)*np.cos(b.q/b.h+.012)
        old=self.nets[j];other=self.nets[j+1];blend=lambda a,b:(1-v)*a+v*b
        C=blend(old['C'],other['C']);lab=blend(old['labels'],other['labels']);act=blend(self.acc[j],self.acc[j+1])
        net=dict(C=C,cut=[self.z0,hi],knots=old['knots'],hard_rows=old['hard_rows'])
        B=change.geom.restore(net)
        u=2*np.pi*np.arange(self.cfg['true_port_angles'])/self.cfg['true_port_angles']
        Z=np.full_like(u,hi);hard=right.section(Z,u)[:3]
        hat=np.fft.rfft(hard,axis=1).real[:,self.freq]/len(u);hat[:,1:]*=2
        M=np.stack([B.rad(x,i)/B.span**i for x in (0.,1.) for i in range(3)])[:,B.idx]
        B.coeff=np.zeros_like(old['hard_rows']);B.coeff[B.idx]=np.linalg.solve(M,np.vstack((self.left_data,hat)))
        B.error=np.max(abs(hat@np.cos(self.freq[:,None]*u)-hard),axis=1)
        br=change.Bridge(B,C,self.left,right,b,r,self.cfg['widths'])
        mom=change.Moments(B,self.cfg['widths']);br.install(mom,self.amplitude*act)
        return br,lab,dict(interval=j,weight=v,actual_pole=float(b.H),actual_h=float(b.h),upper_center_height=hi,
            positive_material_bound=float(self.label_margin),upper_hard_spectral_discrepancies=B.error.tolist(),
            null_projection_roundoff=float(mom.tail))
