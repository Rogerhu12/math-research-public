"""Use only directed principal rays, true lower supports, and closed-set rolling radii."""
import json,sys
from pathlib import Path
from flint import arb
import radial
rat=radial.num;one=arb(1);zero=arb(0)
cases=[['1.2402592404322312','2.5151701053012676','4.615744093951264','2.0060486146134133'],
       ['1.25','2.5198036025709607','4.6029509614521595','2.006083777284908']]
def hull(q):
    return arb(float(q[0])).union(arb(float(q[1])))
def norm(v):return sum(x*x for x in v).sqrt()
def dist(X,Y):return norm([a-b for a,b in zip(X,Y)])
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def span():
    rs=rat('1.002');tau=rat('.0003');tot=zero
    for i in range(512):
        t=(arb(i)/512).union(arb(i+1)/512);z=tau/rs*(t**3-t**4/2)
        tot+=tau*(z.sin()+z.cos())/512
    return tot+rs*((tau/(2*rs)).cos()-(tau/(2*rs)).sin())
def lid_support_error():
    # All used bottom markers lie in the real bottom disk of the convex footprint.
    return rat('.035')
def main(directory,out):
    file=next(directory.rglob('d025-c040-directed-range.json'))
    full=json.loads(file.read_text());short=radial.integrate(rat('.4'),rat('.25'),rat(cases[0][0]),8000)
    g=span();e=rat('.001');ce=lid_support_error();out.mkdir(exist_ok=True,parents=True)
    for index,raw in enumerate([short,full]):
        s,l,H,a=map(rat,cases[index]);ell=a+rat('.004')
        x,y,xx,yy,ax,ay=map(hull,[raw[k] for k in ['radial_x','radial_y','z_x','z_y','angle_x','angle_y']])
        hx=-l*xx;hy=-l*yy;hxrad=l*x;hyrad=l*y
        D=hx-hy;assert D>0 and hxrad>0 and hyrad>0
        p=hxrad.min(hyrad);c0=(D*D-p*p)/(D*D+p*p)
        def alt(c):
            root=zero if c==-1 else (1-c*c).sqrt()
            return (H+g)*(1-c)+hx-c*hy+(ell+g)*root
        lower=D.min(alt(-one)/2).min(alt(c0)/2)
        # True bottom points at radius ell, and the endpoint at the high +y support.
        X=[hxrad,zero,H+hx];N=[ax.sin(),zero,ax.cos()]
        Y=[-ell,zero,-2*g-e];M=[zero,zero,-one]
        d=[x-y for x,y in zip(X,Y)];n=[x-y for x,y in zip(N,M)]
        dd=dot(d,d);bb=dot(d,n);m=dot(n,n)
        necessary=dd/((bb*bb+(64-m)*dd).sqrt()+bb)
        X1=[zero,-hxrad,H+hx];N1=[zero,-ax.sin(),ax.cos()]
        Y1=[zero,ell+ce,-2*g-e]
        def diameter(radius):
            return dist([v-radius*n for v,n in zip(X1,N1)],[v-radius*n for v,n in zip(Y1,M)])+2*radius
        vals=dict(axis_height_swap=radial.limits(D),comparison_threshold=radial.limits(c0),
                  lower_minus_amp=radial.limits(alt(-one)/2-D),threshold_minus_amp=radial.limits(alt(c0)/2-D),
                  all_rigid_marked_lower=radial.limits(lower),necessary_r=radial.limits(necessary),
                  terminal_diameter_necessary=radial.limits(diameter(necessary.lower())),
                  terminal_diameter_at_unit_reach=radial.limits(diameter(one)),
                  initial_chord=radial.limits(dist(X,Y)),initial_high_xyz=[radial.limits(z) for z in X],
                  initial_low_xyz=[radial.limits(z) for z in [zero,hyrad,H+hy]])
        (out/f'case-{index}.json').write_text(json.dumps(vals,separators=(',',':')))
        print('TRUE_POSITIVE_RING_POLE_AND_MARKS',index,json.dumps(vals,separators=(',',':')),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
