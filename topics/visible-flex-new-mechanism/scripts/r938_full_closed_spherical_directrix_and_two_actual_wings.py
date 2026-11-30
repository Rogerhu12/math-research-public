"""A full conical annulus with its own closed spherical curve and material arclength clock."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import (
    material,EDGE,BUFFER,END,FLAT,RB,ZTOP,radial_root)
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import rotate
from r938_place_the_constant_slope_material_sector_on_a_hard_ball_location import norm,unit,hardcloud,product,window
from r938_match_the_enneper_circumference_and_the_flat_band_tangent_plane import CollarGrid

SL=EDGE+BUFFER+1;SR=SL+1.5;DL,U,_=map(float,material((SL+SR)/2));U=float(U)
RL=float(material(SL)[0])/abs(U);RR=RL-1.5
TWOPI=2*np.pi

def hardends(p):
    r=radial_root(EDGE);c=np.cos(p);s=np.sin(p);rb=RB-FLAT
    return (np.stack((r*c-r**3*np.cos(3*p)/3,r*s+r**3*np.sin(3*p)/3,r*r*np.cos(2*p)),axis=-1),
            np.stack((rb*c,rb*s,np.full_like(p,ZTOP)),axis=-1))

class Directrix:
    def __init__(self,coefficients,panels):
        self.k=np.arange(1,len(coefficients)//2+1,dtype=float)
        self.a,self.b=np.array(coefficients,float).reshape(2,-1)
        x=np.linspace(0.,TWOPI,panels+1)
        def clock(A):
            _,y,yy=self.raw(x,A);v=norm(y);vp=np.sum(y*yy,axis=1)/v
            h=CubicHermiteSpline(x,np.r_[v[:-1],v[0]],np.r_[vp[:-1],vp[0]])
            return h,h.antiderivative()
        rad=float(np.sum(np.hypot(self.a,self.b)))
        lo=.002+rad;hi=np.pi/2-.002-rad
        def residual(z):
            _,F=clock(z);return float(F(TWOPI)-TWOPI*abs(U))
        if lo>=hi or residual(lo)>=0 or residual(hi)<=0:raise ValueError('no bracketed circle circumference')
        self.alpha=brentq(residual,lo,hi,xtol=3e-15)
        self.h,self.H=clock(self.alpha);self.mean=float(self.H(TWOPI)/TWOPI)
        crit=self.h.derivative().roots(extrapolate=False)
        if np.min(self.h(np.r_[x,crit[np.isfinite(crit)]]))<=0:raise ValueError('nonpositive physical clock')
        self.nodes=x;self.phi=self.H(x)/self.mean
    def raw(self,x,first):
        t=x[:,None]*self.k[None,:];cs=np.cos(t);sn=np.sin(t)
        z=first+cs@self.a+sn@self.b
        zp=(-sn)@(self.k*self.a)+cs@(self.k*self.b)
        zpp=(-cs)@(self.k**2*self.a)-sn@(self.k**2*self.b)
        er=np.stack((np.cos(x),np.sin(x),np.zeros_like(x)),axis=-1)
        et=np.stack((-np.sin(x),np.cos(x),np.zeros_like(x)),axis=-1);ez=np.array([0.,0.,1.])
        sz=np.sin(z)[:,None];cz=np.cos(z)[:,None]
        y=sz*er+cz*ez;v=cz*er-sz*ez
        return y,zp[:,None]*v+sz*et,zpp[:,None]*v-zp[:,None]**2*y+2*zp[:,None]*cz*et-sz*er
    def field(self,p):
        angle=np.mod(p,TWOPI);k=np.clip(np.searchsorted(self.phi,angle,side='right')-1,0,len(self.nodes)-2)
        lo=self.nodes[k].copy();hi=self.nodes[k+1].copy()
        for _ in range(48):
            m=(lo+hi)/2;lower=self.H(m)<angle*self.mean
            lo=np.where(lower,m,lo);hi=np.where(lower,hi,m)
        x=(lo+hi)/2;x[angle==0]=0.
        y,t,a=self.raw(x,self.alpha);v=self.h(x);xp=self.mean/v
        xpp=-self.h(x,1)*xp*xp/v
        return y,t*xp[:,None],a*xp[:,None]**2+t*xpp[:,None]
    def orient(self,T,n):
        raw,v,_=self.raw(np.array([0.]),self.alpha);orig=np.stack((raw[0],unit(v[0]),np.cross(raw[0],unit(v[0]))))
        V=np.cross(n,T);target=np.stack((T,np.sign(U)*V,np.cross(T,np.sign(U)*V)))
        return orig.T@target

def allposes(region,steps):
    branches=[z for z in region['branches'] if z['branch']=='outside']
    hard,wall=hardcloud();den=region['scale'];pool=[];seen=0
    # Distinct directions in the ball and on its boundary, with both vertical signs.
    t=[]
    for xx in np.arange(-8,9)/8:
        for yy in np.arange(-8,9)/8:
            tt=1-xx*xx-yy*yy
            if tt>=0:
                for zz in ({np.sqrt(tt),-np.sqrt(tt)}):t.append([xx,yy,zz])
    t=np.array(t);r_angles=np.arange(8)*np.pi/4;A,B=hardends(r_angles)
    for item,(margin,box,tag) in enumerate(branches[0]['examples_satisfying_selected_inequalities'][:4]):
        x,y,z,D=[int(v[0])/den for v in box];tau=.1*D;keep=[]
        hQ=np.vstack((hard[0]-tau*hard[1],wall[0]-tau*wall[1]))
        for beta in (np.pi/4,np.pi/2,np.pi):
            for refl in (-1.,1.):
                W=np.array([refl*x,y,z]);P=rotate(W,-beta)
                target=min(norm(W-Q+tau*N).min() for Q,N in (hard,wall))-.4*D
                if target<=0:continue
                e=unit(np.r_[P[:2],0.]);v=np.cross([0.,0.,1.],e)
                T=t[:,0,None]*e+t[:,1,None]*v+t[:,2,None]*[0.,0.,1.]
                for ds in steps:
                    # The first witness at the original material midpoint has already been excluded for every normal.
                    if item==0 and ds==.325:continue
                    ss=SL+ds;rs=RL-ds;C=P+rs*T
                    rf=norm(C[:,:2]);ch=C[:,2]-ZTOP;rb=RB-FLAT
                    # All true planar opening points must lie in the shell of radii RR±1 about the apex.
                    hi=np.hypot(rf+rb,ch);lo=np.hypot(rf-rb,ch)
                    apgap=np.minimum(RR+1.-hi,lo-(RR-1.))
                    for ia,theta in enumerate(r_angles):
                        ld=norm(P-ds*T-A[ia]);rd=norm(P+(1.5-ds)*T-B[ia])
                        scores=np.minimum.reduce((apgap,1.25-ld,1.-rd))
                        for i in np.argsort(-scores)[:2]:
                            tv=T[i];b0=e-(e@tv)*tv
                            if norm(b0)<1.e-6:b0=v-(v@tv)*tv
                            b0=unit(b0);b1=np.cross(tv,b0)
                            best=None
                            for c in np.arange(24)*TWOPI/24:
                                n=np.cos(c)*b0+np.sin(c)*b1
                                I=P-tau*n;O=P+tau*n
                                # A lower bound for the actual point's clearance needs the whole
                                # moving target later. The hard subsets only rank the starting poses.
                                hardgap=min(norm(W-I)-.4*D,D-2*tau-norm(hQ-I).max(),
                                            norm(hQ-O).min()-2*tau,target)
                                if best is None or hardgap>best[0]:best=(float(hardgap),n)
                            b,n=best;score=min(float(scores[i]),b)
                            keep.append((score,dict(slot=item,source=P.tolist(),target=W.tolist(),
                              phase_radians=float(beta),s0=float(ss),p0=float(theta),T=tv.tolist(),
                              source_normal=n.tolist(),apex=C[i].tolist(),diameter_hint=D,
                              actual_end_chords=[float(ld[i]),float(rd[i])],
                              whole_opening_spherical_shell_margin=float(apgap[i]),
                              sampled_hard_ball_margin=b,initial_score=score)))
    # Keep a diverse set from each real point. All soft failures remain identifiable.
        chosen=[]
        for value,c in sorted(keep,key=lambda v:-v[0]):
            if any(abs(c['s0']-k['s0'])<.10 and norm(np.array(c['T'])-k['T'])<.28 and
                   c['p0']==k['p0'] for k in chosen):continue
            chosen.append(c)
            if len(chosen)==6:break
        pool.extend(chosen);seen+=len(keep)
    return pool,seen

def shape_score(offer,curve,p):
    T=unit(np.asarray(offer['T']));n=unit(np.asarray(offer['source_normal']));M=curve.orient(T,n)
    g,gp,gpp=[v@M for v in curve.field(p-offer['p0'])]
    C=np.array(offer['apex']);A,B=hardends(p);left=C-RL*g;right=C-RR*g
    la=float(np.max(norm(left-A)));lb=float(np.max(norm(right-B)))
    w=np.array(offer['target']);q=C-w;rr=np.clip(g@q,RR,RL)
    empty=float(np.min(norm(C-rr[:,None]*g-w)))
    # Nonzero principal curvature on a spherical cone. The radius normalization is for ranking only.
    kg=np.einsum('ij,ij->i',np.cross(g,gp),gpp)/norm(gp)**3
    curvature=float(np.max(abs(kg))/RR)
    D=offer['diameter_hint']
    score=max(la/1.25-1,lb-1,.3*D-empty,.1*D*curvature-1,-offer['initial_score'])
    return float(score),dict(max_left_chord=la,max_right_chord=lb,minimum_to_generated_rays=empty,
        max_abs_cone_curvature=curvature,max_angular_speed_error=float(np.max(abs(norm(gp)-abs(U)))))

class ConeGrid(CollarGrid):
    def prepare(self,prior,older,q):
        g=prior['chosen']
        self.reset(g,older,g['collar_inner'],g['collar_outer'])
        self.base=self.retain+self.B@q.reshape(-1,3)
        self.base_basis=self.old_basis
    def setcone(self,c,panels):
        h=Directrix(c['shape'],panels);T=unit(np.array(c['T']));N=unit(np.array(c['source_normal']))
        M=h.orient(T,N);p=self.phi-c['p0'];dirs=[x@M for x in h.field(p)];g,gp,gpp=dirs
        # s0 can be anywhere on this exact affine band; the constant-slope ruling
        # is extended only as a spatial reference outside for the two matching windows.
        rs=(RL-(self.s-SL))[:,None,None];C=np.array(c['apex'])
        rep=lambda a:np.broadcast_to(a,self.base.shape[:2]+(3,))
        six=tuple(map(rep,(C-rs*g,g,-rs*gp,0*g,gp,-rs*gpp)))
        center=(SL+SR)/2;half=(SR-SL)/2
        va=window(self.s-center,half,half+c['left_width'])
        vb=window(self.s-center,half,half+c['right_width'])
        v=[np.where(self.s<center,a,b) for a,b in zip(va,vb,strict=True)]
        zz=np.zeros(self.base.shape[:2]);lift=lambda z:np.broadcast_to(z[:,None],zz.shape)
        w=(lift(v[0]),lift(v[1]),zz,lift(v[2]),zz,zz)
        self.retain=self.base+product(w,np.stack(six)-np.moveaxis(self.base,2,0))
        self.B=product((1-w[0],)+tuple(-z for z in w[1:]),np.moveaxis(self.base_basis,-2,0))
        self._added.cache_clear()
        self.anchor=self.active_start+int(np.argmin(abs(self.s-c['s0'])))*self.na
        self.anchor_phi=np.argmin(abs(self.phi-c['p0']))
        if min(abs(self.s-c['s0']))>1.e-10 or min(abs(self.phi-c['p0']))>1.e-10:
            raise ValueError('missing actual material witness on the spatial grid')
