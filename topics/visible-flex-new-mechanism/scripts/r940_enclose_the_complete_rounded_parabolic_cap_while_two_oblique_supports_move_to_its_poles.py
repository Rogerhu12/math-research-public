"""Uniform closed area brackets for the two inclined caps that remove the round-pole continuation."""
from flint import arb, ctx
from r940_certify_the_folded_hemisphere_lens_of_the_entire_marked_initial_cap import angle
import r940_certify_the_parabolic_initial_cap_area_at_fixed_diameter_and_marked_distance as old

ctx.prec=128
pi=arb.pi();r=arb(204)/1000;b=1-r;T=arb(12157)/1000
beta=arb(12)/10;u=beta.cos();w=beta.sin();end=arb(38)/100
q=b*angle(arb(1)).cos()


def clip(x,left,right):
    a=max(x.lower(),arb(left).lower())
    z=min(x.upper(),arb(right).upper())
    if z<a:
        # Interval extension of a known quantity at a tangency can miss zero
        # only when even its outward-rounded bounds exclude the true value.
        raise ArithmeticError((x,left,right))
    return a.union(z)


def restricted(x,lower,upper,fn,reverse=False):
    l=max(arb(lower),x.lower());h=min(arb(upper),x.upper())
    if h<l:raise ArithmeticError(('outside supported range',x))
    fl=getattr(l,fn)();fh=getattr(h,fn)()
    return fl.union(fh)


def polar_angle(y,x):
    if x<0:return pi-(y/(-x)).atan()
    if x>0:return (y/x).atan()
    if y>0:return pi/2-(x/y).atan()
    return arb(0).union(pi)


def oldarea(c,n):
    old.C=c
    return old.lower_area(q,n)


def top(c):
    coef=1-2*q*c
    return (2*(b*b-q*q)/(coef+(coef**2+4*c*c*(b*b-q*q)).sqrt())).sqrt()


def threshold(c):
    co=2*(c*b*b-q)/(b+(b*b+4*c*b*b*(c*b*b-q)).sqrt())
    return beta-co.acos()


def isolated_loss(g):
    e=1-g.cos()
    return pi*b*b*e**2+2*pi*r*b*(2*e-g*g.sin())


def overlap(c,g,n):
    h=b*g.cos();rad=b*g.sin();zm=top(c)
    zs=2*(h+q*u)/(w+(w*w+4*c*u*(h+q*u)).sqrt())
    xs=q-c*zs*zs
    Y=restricted(b*b-zs*zs-xs*xs,0,1,'sqrt')
    fac=(1-2*q*c+c*c*(zm*zm+zs*zs)).sqrt()
    a0=restricted(Y/(zm*fac),0,1,'acos')
    # For this small cap the switch is below its tilted section center.
    if not zs<h*w:raise ArithmeticError('unexpected half circle')
    t0=-restricted(Y/rad,0,1,'acos')
    total=4*pi*r*r+4*r*Y*(beta+(2*c*zs).atan())
    for part,(start,stop) in enumerate([(arb(0),a0),(t0,pi/2)]):
        dt=(stop-start)/n
        v=arb(0)
        for j in range(n):
            t=(start+j*dt).union(start+(j+1)*dt)
            sn=t.sin();cs=t.cos()
            if part==0:
                z=zm*sn;zd=zm*cs;f=q-c*z*z
                scale=(1-2*q*c+c*c*(zm*zm+z*z)).sqrt()
                y=zm*cs*scale
                yd=-zm*sn*scale+zm*cs*c*c*z*zd/scale
                fp=-2*c*z;W=(1+fp**2).sqrt()
                speed=((W*zd)**2+yd**2).sqrt()
                angle=restricted((-f+z*fp)/(b*W),-1,1,'acos')
                v+=(b+2*r)*polar_angle(y,f)*zd
                v+=y*(W-2*r*c/W**2)*zd+r*speed*angle
            else:
                f=-h*u+w*rad*sn;y=rad*cs;zd=u*rad*cs
                v+=(b+2*r)*polar_angle(y,f)*zd+y**2+r*rad*g
        total+=4*dt*v
    zmax=h*w+u*rad
    # If the upper crossing is on the negative-x side, the polar tip
    # above it is still completely spherical.
    if beta+g<pi/2:
        total+=4*pi*(b+2*r)*(b-zmax)
    elif not beta+g>pi/2:
        total+=arb(0).union((4*pi*(b+2*r)*(b-zmax)).abs_upper())
    return total


def verify(c,lower):
    old0=oldarea(c,16384);gc=threshold(c)
    # Loss of either isolated cap increases with angle. Before first
    # contact it is exactly the difference of the Steiner polynomials.
    separate=old0-2*arb(0).union(isolated_loss(gc).upper())
    good=lambda x: (x>T+arb(2)/1000) if lower else (x<T-arb(2)/1000)
    if not good(separate):raise ArithmeticError(('separate',c,separate))
    stack=[(arb(0),arb(1),0)];visits=0;ratio=[];depth=0
    while stack:
        lo,hi,k=stack.pop();visits+=1;depth=max(k,depth)
        g=gc+(end-gc)*lo.union(hi)
        if k<5:ok=False
        else:
            price=overlap(c,g,512 if k<9 else 2048)
            ok=good(price)
        if ok:ratio.append(price.lower() if lower else price.upper())
        else:
            if k>28:
                raise ArithmeticError(('unresolved',c,lo,hi,price))
            mid=(lo+hi)/2
            stack.extend([(lo,mid,k+1),(mid,hi,k+1)])
    print('UNIFORM_INCLINED_START',str(c), 'high' if lower else 'low',
          visits,len(ratio),depth,str(min(ratio) if lower else max(ratio)),
          str(separate.lower()),str(separate.upper()),flush=True)


def main():
    for c,lower in [(arb(105)/100,False),(arb(115)/100,True)]:
        verify(c,lower)
    for c in [arb(1095)/1000,arb(114)/100]:
        p=overlap(c,end,8192)
        print('FINAL_INCLINED_START',str(c),str(p.lower()),str(p.upper()),flush=True)
        assert (p<T) if c<arb(11)/10 else (p>T)


if __name__=='__main__':
    main()
