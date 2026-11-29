#!/usr/bin/env python3
"""All central angles and both full widths of the R815 macroscopic common-pose developments."""
import numpy as np
from r742_tilted_disk_two_jets import J,unary,gather
from r808_balanced_two_caps_and_whole_graph import material,cast
from r808_central_rectifying_frame_and_pose import spline
from r810_preloaded_central_and_full_sewing import initial_jets,profile_jets
from r815_full_phase_finite_axis_and_density_center import A,Half

def take(j,ind):
    return J(*(part[ind] for part in j.parts()))

class Middle:
    def __init__(self,g,cells,pre,angle_hint=None):
        self.g=g;self.o=g.order;self.pre=pre;self.half=Half(g,cells,pre,angle_hint)
    def field(self,s,y):
        s,y=np.broadcast_arrays(np.asarray(s,float),np.asarray(y,float));shape=s.shape;s=s.ravel();y=y.ravel()
        original=initial_jets('center',s,y,self.o,self.pre)
        if not self.g.phase:return original.reshape(shape+(6,3))
        v=J(s,s=1.);u=J(y,a=1.);(x,_),(z,_)=material.section(v,self.o);p,h=profile_jets(x,self.o,self.pre)
        chi=cast(u+h,s.shape);H=self.half;P=4*H.Q;sv=np.mod(s,P)
        side=np.where(sv<=2*H.Q,1.,-1.);upper=np.where(side>0,sv,P-sv);right=upper>=H.Q
        inside=np.flatnonzero(abs(x.v)<=A);outside=np.flatnonzero((x.v < -A))
        if len(outside):
            d=self.g.relative_moved_pose()[1] if self.pre else self.g.d
            original[outside]=original[outside]@self.g.Q.T;original[outside,0]+=d
        if len(inside):
            ii=inside;rabs=H.Q+abs(upper[ii]-H.Q)
            sg=np.where(right[ii],1.,-1.)*side[ii];X=unary(J(rabs,s=sg),*[H.mapq(rabs,j) for j in range(3)])
            C=take(chi,ii);lo=0*X.v;hi=lo+H.S;r=np.clip(X.v,lo,hi)
            for _ in range(8):
                e,de,_=H.eta(r);f=r+C.v*e-X.v;lo=np.where(f<0,r,lo);hi=np.where(f>0,r,hi)
                trial=r-f/(1+C.v*de);r=np.where((trial>=lo)&(trial<=hi),trial,(lo+hi)/2)
            unresolved=abs(r+C.v*H.eta(r)[0]-X.v)>4.e-13
            if np.any(unresolved):
                ix=unresolved;l=lo[ix];h=hi[ix];xx=X.v[ix];yy=C.v[ix]
                for _ in range(54):
                    m=(l+h)/2;left=m+yy*H.eta(m)[0]<xx;l=np.where(left,m,l);h=np.where(left,h,m)
                r[ix]=(l+h)/2
            e,ep,epp=H.eta(r);den=1+C.v*ep;rs=(X.s-C.s*e)/den;ra=(X.a-C.a*e)/den
            def dd(x,z,a,b,ya,yb):return (x-e*z-ep*(ya*b+yb*a)-C.v*epp*a*b)/den
            R=J(r,rs,ra,dd(X.ss,C.ss,rs,rs,C.s,C.s),dd(X.sa,C.sa,rs,ra,C.s,C.a),dd(X.aa,C.aa,ra,ra,C.a,C.a))
            gamma=spline(H.gamma,R);rule=spline(H.ruler,R);placed=gather([a+C*b for a,b in zip(gamma,rule)],len(r))
            left=~right[ii];placed[left]=placed[left]@H.plane.T;placed[left,0]+=self.g.d
            placed[:,:,2]*=side[ii,None];original[ii]=placed
        return original.reshape(shape+(6,3))
