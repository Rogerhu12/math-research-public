"""One outward position evaluation at each real support of the two rigid components of the 33-change state."""
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,up,stack,total,linear,negative_exponential
from r938_whole_position_boxes_for_the_registered_47_change_strong_sphere import Position,mild
from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root
from r938_bernstein_quadrature_transfer_for_all_partial_strong_spines import F,strip_boxes

class SignedDiskPosition(Position):
    def __init__(self,q,labels,disks,errors,version):
        self.disks=mild.chart(disks)[:,0]
        count=4*len(disks)
        self.disk_coeff=q[-3-count:-3]
        kept=np.concatenate((q[:-3-count],q[-3:]))
        super().__init__(kept,labels)
        self.mode=version;self.spine_errors=errors;self.anchor_pad=np.zeros(3)
        if version!='native':
            pos=len(kept)-3-2*len(labels)-16
            pad=Box(np.zeros(3))
            for pair,xyz in self.anchors.items():
                p=np.array([pair[0]*mild.L/2,pair[1]*mild.W,0.])
                bb=np.stack([p,p],axis=-1)[None]
                true=self.evaluate(bb,True)[0]
                diff=(true-Box(xyz)).abs()
                weights=abs(kept[pos+1:pos+4])
                pad=pad+linear(diff,weights)/mild.R
                pos+=4
            self.anchor_pad=pad.hi
    def axial_boxes(self,u):
        a=super().axial_boxes(u)
        if self.mode=='native':return a
        key=self.mode
        def bound(v):
            f=float(v)
            return up(f) if F(f)<v else f
        extent=[bound(self.spine_errors[k][key]) for k in ('mild','long','axial')]
        angle=[bound(self.spine_errors[k]['director']) for k in ('mild','long')]
        e=np.repeat(np.array(extent+angle),2)
        return a+Box(-e,e)
    def evaluate(self,bounds,reference=False):
        a=super().evaluate(bounds,reference)
        if reference:return a
        u,y,h=[Box(bounds[:,j,0],bounds[:,j,1]) for j in range(3)]
        for i,(x0,y0,h0) in enumerate(self.disks):
            x=(u-x0)/.085;b=(y-y0)/.058;c=(h-h0)/.060
            s=negative_exponential(.5*(x.sq()+b.sq()+c.sq()))
            a=a+linear(stack([s,s*x,s*b,s*c]),self.disk_coeff[4*i:4*i+4])
        return a+Box(-self.anchor_pad,self.anchor_pad)

def support_points(model,labels):
    bounds=strip_boxes(labels)
    old=model.evaluate(bounds,True);new=model.evaluate(bounds)
    def compact(x):
        if np.any(x.lo>x.hi) or not np.isfinite(x.lo).all() or not np.isfinite(x.hi).all():raise ArithmeticError('invalid spatial enclosure')
        mid=(x.lo+x.hi)/2
        rad=(x-Box(mid)).abs()
        norm=root(total(rad.sq(),axis=1).clip(0.,np.inf))
        return mid,float(np.max(norm.hi))
    x,e0=compact(old);y,e1=compact(new)
    return x,y,e0,e1,dict(material_bounds=bounds.tolist(),initial_boxes=[old.lo.tolist(),old.hi.tolist()],
                          terminal_boxes=[new.lo.tolist(),new.hi.tolist()],initial_radius=e0,terminal_radius=e1)
