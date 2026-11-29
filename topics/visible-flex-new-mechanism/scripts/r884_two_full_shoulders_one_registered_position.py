"""One marked Cartesian surface with both full transition shoulders, and its old and new columns."""
from fractions import Fraction as Q
import numpy as np
from r884_complete_nonrotational_cone_and_all_six_jets import Oval, evaluate, control


def ends(box):
    from r871_enneper_interval_equations import DEN
    return Q(box.lo,DEN),Q(box.hi,DEN)


def midpoint(box):
    a,b=ends(box)
    return float((a+b)/2)


def shoulder_clock(law, width):
    start=Q(43,100);end=law.length-Q(2,5)
    a,b=law.knots[2:4]
    clock=law.speed
    base=clock.before[2]
    slope=clock.c
    controls=clock.controls[2]
    # In the corrected true source these are all degree elevations of
    # the same shared coefficient with unit weight. Binary interval
    # rounding of each copy need only contain its single common value.
    if len(controls)!=8 or slope.lo<=0 or any(v.lo>slope.lo or v.hi<slope.hi for v in controls):
        raise ValueError("changed R879 affine material controls or shared positive speed")
    if ends(base)[1]>=start-Q(width) or ends(clock.before[3])[0]<=ends(end)[1]+Q(width):
        raise ValueError("cone and both transitions do not fit in the original affine material chart")
    radius=law.cone_R+(-Q(3,4))*law.flat
    return dict(t0=float(a),t1=float(b),s0=midpoint(base),m=midpoint(slope),left=float(start),
                right=midpoint(end),d0=midpoint(radius),width=float(width),
                true_clock=dict(t=[str(a),str(b)],s0=list(map(str,ends(base))),
                     slope=list(map(str,ends(slope))),right=list(map(str,ends(end))),
                     d0=list(map(str,ends(radius)))))


def cutoff(s,left,right,width,m):
    rise=np.clip((s-left+width)/width,0,1)
    fall=np.clip((right+width-s)/width,0,1)
    def smooth(x):
        return (x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x))
    a,ap,app=smooth(rise);b,bp,bpp=smooth(fall)
    h=a*b
    ht=m*(ap*b-a*bp)/width
    htt=m*m*(app*b-2*ap*bp+a*bpp)/width**2
    return h,ht,htt


def weight(jets,weights):
    # jets has six x radial x angular x 3, optionally followed by direction.
    h,dh,ddh=[a.reshape((len(a),)+(1,)*(jets.ndim-2)) for a in weights]
    p,r,a,rr,ra,aa=jets
    return np.stack((h*p,h*r+dh*p,h*a,h*rr+2*dh*r+ddh*p,h*ra+dh*a,h*aa))


class Joined:
    def __init__(self,clock,zcut,port=None,port_direction=None,port_id='analytic-oval-total-degree-12'):
        self.clock=clock
        self.zcut=float(zcut)
        self.port,self.port_direction,self.port_id=port,port_direction,port_id

    def prepare(self,t,phi,amplitude,port=None,port_direction=None):
        if self.port is not None and port is None:
            port_direction=self.port_direction
            port=(self.port.move(port_direction,amplitude) if port_direction is not None else self.port)
        p=self.clock;t=np.asarray(t,float);phi=np.asarray(phi,float)
        s=p['s0']+p['m']*(t-p['t0'])
        lo,hi=p['left']-p['width'],p['right']+p['width']
        mask=(s>lo)&(s<hi)
        if np.any((t[mask]<p['t0'])|(t[mask]>p['t1'])):
            raise ValueError("finite source outside central material interval")
        weights=cutoff(s[mask],p['left'],p['right'],p['width'],p['m'])
        source=Oval(p['d0'],-.75,self.zcut,amplitude) if port is None else port
        d=p['d0']-.75*(s[mask,None]-p['right'])
        f,diag=evaluate(source,d,phi[None,:],p['d0'],-.75)
        if port is None:
            displaced=source.controls(1.e-26)
        elif port_direction is not None:
            displaced=source.move(port_direction,1j*1.e-26)
        else:
            displaced=None
        dF=(np.zeros_like(f) if displaced is None else
            control(source,displaced,1.e-26,diag,d,phi[None,:],p['d0'],-.75))
        # Convert the one actual position from s to t on the one affine material clock.
        chain=np.array([1,p['m'],1,p['m']**2,p['m'],1]).reshape(6,1,1,1)
        return dict(mask=mask,weights=weights,body=f*chain,amplitude_column=dF*chain,diagnostics=diag)

    def material(self,parent,prepared,blend):
        parent=np.asarray(parent)
        ids=prepared['mask'];w=prepared['weights'];cone=prepared['body']
        result=parent.copy()
        bcol=np.zeros_like(parent);acol=np.zeros_like(parent)
        bcol[:,ids]=weight(cone-parent[:,ids],w)
        if blend!=0:
            result[:,ids]=parent[:,ids]+blend*bcol[:,ids]
            # On the plateau use the exact operand to avoid cancellation in F+(cone-F).
            direct=(w[0]==1)&(w[1]==0)&(w[2]==0)
            if blend==1 and np.any(direct):
                result[:,np.flatnonzero(ids)[direct]]=cone[:,direct]
            acol[:,ids]=blend*weight(prepared['amplitude_column'],w)
        return result,acol,bcol

    def parent_columns(self,cols,prepared,blend):
        if not blend:return cols
        result=np.array(cols,copy=True)
        ids=prepared['mask'];w=prepared['weights']
        result[:,ids]=cols[:,ids]-blend*weight(cols[:,ids],w)
        if blend==1:
            direct=(w[0]==1)&(w[1]==0)&(w[2]==0)
            result[:,np.flatnonzero(ids)[direct]]=0
        return result


def material_gram(body,derivatives,m,d):
    """All three Gram errors and every original/new direction on these same marked labels."""
    m=np.asarray(m)[:,None,None];d=np.asarray(d)[:,None,None]
    p=body[1]/m;q=body[2]/d
    dp=derivatives[1]/m[...,None];dq=derivatives[2]/d[...,None]
    e=np.stack((np.sum(p*p,-1)-1,np.sum(p*q,-1),np.sum(q*q,-1)-1),axis=-1)
    g=np.stack((2*np.sum(p[...,None]*dp,-2),np.sum(p[...,None]*dq+q[...,None]*dp,-2),
                2*np.sum(q[...,None]*dq,-2)),axis=-2)
    return e,g
