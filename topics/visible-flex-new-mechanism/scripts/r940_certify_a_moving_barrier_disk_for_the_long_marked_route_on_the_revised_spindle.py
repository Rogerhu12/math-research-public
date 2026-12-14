"""Enclose all true convex-spindle outward balls against a moving solid path barrier."""
from flint import arb,ctx
ctx.prec=160

def q(n,d=1000):
    return arb(n)/d

A=q(1700).sin()
R=q(208)
floor=q(3,100)  # strict extra length for the two marked feet
t0=q(1700)
def interval(lo,hi):return arb((lo+hi)/2,(hi-lo)/2)
def positive(x):return max(arb(0),x.lower()) if x.lower()>0 else arb(0)

def price(a,v,extent,azimuth_end):
    H=(1-a*a*v.sin()**2).sqrt()
    b=a*v.cos()+R*H
    theta=extent/a if azimuth_end else arb(0)
    x=b*theta.cos();y=b*theta.sin()
    z=(1+R*a)*v.sin()
    x0=a*(t0/a).cos()
    half=a*(t0/a).sin()
    hh=(A*A-half*half+floor*floor).upper()
    h=(hh.sqrt()-R).upper() if hh>0 else arb(0)
    h=max(arb(0),h)
    dx=x-x0
    proj=(dx**2+z**2).sqrt()
    gap=positive(proj-h)
    return (y**2+gap**2).sqrt().lower()

def main():
    # On fixed (a,v) the exact squared distance to a plate disk is concave
    # in b cos(theta), hence the two endpoint branches cover ALL longitudes.
    info=[]
    for vhi,S in [(1010,1384),(410,1710)]:
        for edge in (False,True):
            leaves=fails=visits=0;worst=arb(3)
            stack=[(q(660),q(1000),q(0),q(vhi),0)]
            while stack:
                a,b,c,d,i=stack.pop();visits+=1
                val=price(interval(a,b),interval(c,d),q(S),edge)
                if val>2*R+q(1):
                    leaves+=1
                    if val<worst:worst=val
                elif i>=25:
                    fails+=1
                    if fails<=2:
                        print('BARRIER_UNRESOLVED',vhi,edge,str(a),str(b),str(c),str(d),str(val),flush=True)
                elif (b-a)*3>d-c:
                    m=(a+b)/2;stack.extend([(a,m,c,d,i+1),(m,b,c,d,i+1)])
                else:
                    m=(c+d)/2;stack.extend([(a,b,c,m,i+1),(a,b,m,d,i+1)])
            info.append(dict(vhi=vhi,endpoint=edge,visits=visits,positive=leaves,failed=fails,min_leaf=str(worst)))
            print('MOVING_BARRIER',info[-1],flush=True)
    mark=A-q(660)*(t0/q(660)).sin()
    cap=q(660)*q(1300).cos()/(1-q(660)**2*q(1300).sin()**2).sqrt()
    print('REAL_MARK',str(mark.lower()),'tip',str(cap.lower()),'old_marked_chord',str((2*A).lower()),flush=True)
    assert mark>q(625) and cap>q(220) and all(z['failed']==0 for z in info)

if __name__=='__main__':main()
