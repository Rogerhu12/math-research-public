"""Enclose all true convex-spindle outward balls against a moving solid path barrier."""
from flint import arb,ctx
ctx.prec=160

def q(n,d=1000):
    return arb(n)/d

A=q(1120)
R=q(202)
R2=q(225)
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
    hh=(A*A-half*half).upper()
    h=(hh.sqrt()-R2).upper() if hh>0 else arb(0)
    h=max(arb(0),h)
    dx=x-x0
    proj=(dx**2+z**2).sqrt()
    gap=positive(proj-h)
    return (y**2+gap**2).sqrt().lower()

def main():
    # On fixed (a,v) the exact squared distance to a plate disk is concave
    # in b cos(theta), hence the two endpoint branches cover ALL longitudes.
    info=[]
    for vlo,vhi,S in [(0,240,1707),(240,300,1405),(300,1010,1384)]:
        for edge in (False,True):
            leaves=fails=visits=0;worst=arb(3)
            stack=[(q(660),q(1000),q(vlo),q(vhi),0)]
            while stack:
                a,b,c,d,i=stack.pop();visits+=1
                val=price(interval(a,b),interval(c,d),q(S),edge)
                if val>R+R2+q(1,10000):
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
    mark=t0.sin()-q(660)*(t0/q(660)).sin()
    cap=q(660)*q(1030).cos()/(1-q(660)**2*q(1030).sin()**2).sqrt()
    print('REAL_MARK',str(mark.lower()),'tip',str(cap.lower()),'old_marked_chord',str((2*t0.sin()).lower()),flush=True)
    rho=q(204);phi=q(1715)
    upper=2*(phi-t0+rho*(arb.pi()-phi)+(1-rho)*phi.sin())
    print('TRUE_INITIAL_MARKED_PATH_UPPER',str(upper.upper()),'separator_lower','2.24',flush=True)
    assert upper<q(2200)
    assert mark>q(625) and cap>q(220) and all(z['failed']==0 for z in info)

if __name__=='__main__':main()
