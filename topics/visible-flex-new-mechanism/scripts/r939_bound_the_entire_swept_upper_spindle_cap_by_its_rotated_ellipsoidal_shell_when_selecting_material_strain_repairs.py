"""Bounds for a complete short subunit spindle cap throughout an ease interval."""
import numpy as np


class SweptCap:
    def __init__(self,cfg,old,count=192,low=0.,high=1.):
        # old is the fixed-direction retained Movie, one layer below the disjoint repairs.
        rb=old.parent;ba=rb.parent;initial=ba.parent;pr=initial.parameters
        op=cfg['single_movie'];self.S=S=op['S'];self.H=op['H'];self.cut=alpha=op['cut']+op['open_pad']
        self.lo=op['lower_hard_ceiling'];h0=op['initial_h'];d_h=pr['h']-h0
        if not 0<min(h0,pr['h'])<=max(h0,pr['h'])<=1 or alpha/min(h0,pr['h'])>=np.pi/2:
            raise ValueError('The short subunit spindle hypotheses fail')
        a,b=rb.controls[:,rb.nphys:];s=np.linspace(low,high,count+1)
        self.h=h0+s*d_h;self.low_h=min(h0,pr['h']);self.high_h=max(h0,pr['h'])
        sup=np.maximum(a,0)+np.maximum(b,0)+np.max(rb.time.c)
        self.d_lift=(abs(pr['lift'])+max(abs(ba.spline.derivative().c))
                     +rb.masses@(np.exp(sup)*(abs(a)+4*abs(b)+max(abs(rb.time.derivative().c)))))
        self.lift=s*pr['lift']+ba.spline(s)+(np.exp(s[:,None]*a+4*(s*(1-s))[:,None]*b+rb.time(s)[:,None])-1)@rb.masses
        yaw=initial.motion.cap.yaw+s*pr['yaw'];self.co=np.cos(yaw);self.si=np.sin(yaw)
        self.dyaw=abs(pr['yaw']);self.dh=abs(d_h)
        self.bdg=self.H+self.lift
        self.centerZ=self.bdg-S*self.h
        hmin=min(pr['h'],h0)
        self.floor=self.bdg-S*self.h*(1-np.cos(alpha/self.h))
        self.half=(high-low)/(2*count)
        # Bound E(v|h^2)-sin(v) by its rationalized integral, including negative v by absolute value.
        gap=(1-hmin*hmin)*(.5*alpha-.25*np.sin(2*alpha))/(2*np.cos(alpha))
        self.second=(1+gap*(2*np.sin(alpha)+gap))**.5

    def clearance(self,C):
        # Each witness is a lower bound on distance from the center to every disk point.
        # The maximum may use a different separating test at each time node.
        C=np.asarray(C);xy=np.linalg.norm(C[:2]);S=self.S;h=self.h
        A=self.co*C[0]+self.si*C[1];B=-self.si*C[0]+self.co*C[1]
        ell=np.sqrt((h*A)**2+B*B+(C[2]-self.centerZ)**2)
        sh=S*h;half=self.half
        # h times the first spatial component and two true unit components form a contraction.
        rate=xy*(self.dh+self.dyaw)+self.d_lift+S*self.dh
        e1=sh-ell-half*(S*self.dh+rate)
        e2=ell-self.second*sh-half*(rate+self.second*S*self.dh)
        d3=np.hypot(xy,C[2]-self.bdg)-S*self.cut-half*self.d_lift
        f=self.floor-C[2]-half*(self.d_lift+S*self.dh*(2+self.cut/min(h)))
        bound=np.maximum.reduce([e1,e2,d3,f,np.full_like(f,xy-S*self.cut)])
        return min(C[2]-self.lo,float(np.min(bound)))-2e-9
    def disk_gap(self,C,R):
        # At every time node include the full spatial motion to its adjacent half step.
        # Follow the same spherical (v,w), independently of the marked disk's constant phase.
        C=np.asarray(C);S=self.S;h=self.h;alpha=self.cut
        vbound=S*self.high_h*alpha*np.sin(alpha)**2/np.sqrt(1-self.high_h**2*np.sin(alpha)**2)
        hbound=np.hypot(vbound,S*(1+np.sqrt(1+(alpha/self.low_h)**2)))
        vel=self.d_lift+S*alpha*self.dyaw+hbound*self.dh
        box=R+self.half*vel+2e-8
        xf=abs(self.co*C[0]+self.si*C[1]);yf=abs(-self.si*C[0]+self.co*C[1])
        xl=np.maximum(0.,xf-box)/S;xh=(xf+box)/S
        # |E(v)|<=|v| and |E(v)|>=sin|v| on this subunit open disk.
        vmin=np.minimum(alpha,xl);cmax=np.cos(vmin)
        cmin=np.sqrt(np.maximum(0.,1-np.minimum(np.sin(alpha),xh)**2))
        yl=np.maximum(0.,yf-box);yh=yf+box
        ycap=S*h*cmax*np.sin(np.arccos(np.minimum(1.,np.cos(alpha)/cmax))/h)
        zmin=self.centerZ+np.sqrt(np.maximum(0.,(S*h*cmin)**2-np.minimum(yh,S*h*cmin)**2))
        zmax=self.centerZ+np.sqrt(np.maximum(0.,(S*h*cmax)**2-np.minimum(yl,S*h*cmax)**2))
        horizontal=np.hypot(xf,yf)
        margins=np.maximum.reduce((S*(xl-alpha),yl-ycap,zmin-C[2]-box,C[2]-box-zmax,
                    self.floor-C[2]-box,np.hypot(horizontal,C[2]-self.bdg)-S*alpha-box))
        return min(float(np.min(margins)),C[2]-R-self.lo)-2e-9
