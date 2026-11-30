"""Rigid movement of the entire ungripped cylindrical waist and a clamped return to the fixed disks."""
import numpy as np
from fractions import Fraction as Q
from r935_closed_r937_core_and_two_true_wings import lower_pose_translation
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate


def weight(y,start,end):
    t=np.clip((y-start)/(end-start),0.,1.);h=end-start
    f=1.-t**3*(10.+t*(-15.+6.*t))
    du=-30*t*t*(1-t)**2/h
    duu=-60*t*(1-t)*(1-2*t)/(h*h)
    return f,du,duu


class WaistTranslation:
    def __init__(self,parent,xy,start,end):
        self.parent=parent;self.base=parent.base;self.book=parent.book
        self.own_waist_translation=np.asarray(xy,float)
        self.start=float(start);self.end=float(end)
        if self.own_waist_translation.shape!=(2,) or not np.isfinite(self.own_waist_translation).all() or not 0<start<end<.85:
            raise ValueError('invalid horizontal displacement or waist transition')
    def tag(self):return ['entire ungripped cylinder horizontal translation',self.parent.tag(),
                          self.own_waist_translation.tolist(),self.start,self.end]
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.parent.added_displacement()+float(np.linalg.norm(self.own_waist_translation))
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            orig=self.parent.orbit(y,p,beta)['six']
            six=np.zeros_like(orig);v=np.r_[self.own_waist_translation,0.]
            h,hy,hyy=weight(y,self.start,self.end)
            for i,w in ((0,h),(1,hy),(3,hyy)):six[...,i,:]=w[...,None]*v
            return dict(six=orig+rotate(six,beta))
        return self.book.unit('real whole waist and interior taper on fixed material',[self.tag(),aid(y),aid(p),beta],read)


def check(S,grid,xy,start,end):
    v=np.r_[xy,0.]
    x=S.orbit(grid.y,grid.p,0.)['six']
    T=WaistTranslation(S,xy,start,end).orbit(grid.y,grid.p,0.)['six']
    old=x[:,1:3]@x[:,1:3].swapaxes(1,2)
    now=T[:,1:3]@T[:,1:3].swapaxes(1,2)
    h,hy,hyy=weight(grid.y,start,end)
    e=2*hy*(x[:,1]@v)+(hy*np.linalg.norm(v))**2;f=hy*(x[:,2]@v)
    pred=np.stack([e,f,f,np.zeros_like(e)],axis=1).reshape(-1,2,2)
    return float(np.max(abs(now-old-pred)))

def hard_paths(S):
    xy=lower_pose_translation(S,0.)[:2]
    shift=sum(abs(Q.from_float(float(v))) for v in xy)
    margins=[]
    for i in range(128):
        l=Q(i,40);r=Q(i+1,40);x=r/2
        si=min(Q(1),x-x**3/6+x**5/120)
        upper=Q('.88')**2+(Q('.66')+shift+Q('1.65')*si)**2
        margins.append(Q('1.77')**2+Q('.8')**2*l*l-upper)
    return dict(cumulative_cylinder_shift=xy.tolist(),l1_enclosure=str(shift),
                recomputed_cross_port_squared_margin=str(min(margins)),all_128_ranges_strict=min(margins)>0)
