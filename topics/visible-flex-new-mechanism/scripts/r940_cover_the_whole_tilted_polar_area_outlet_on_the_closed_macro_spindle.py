"""Prove all offset-layer and path exclusions for a tilted polar cap on the moving true spindle."""
from functools import lru_cache
from flint import arb,ctx
from r940_certify_the_full_two_parameter_family_of_long_and_short_spindle_receivers import height,N
ctx.prec=144

def q(n,d=1000):
    return arb(n)/d

def segment(x,y):
    return (arb(x)/N).union(arb(y)/N)

@lru_cache(maxsize=10000)
def phase(i,j):
    a=q(660)+q(340)*segment(i,j)
    v=q(1030)
    G=a*v.sin()
    d=a*v.cos()/(1-G**2).sqrt()
    O=arb(height(j,N)[0]).union(height(i,N)[1])-d*G
    xa=a*(q(1700)/a).cos()
    b=a*(q(1700)/a).sin()
    h=(q(1120)**2-b**2).sqrt()-q(225)
    theta=(q(410)/(d+q(205))).asin()
    clip=(a-q(204))*(q(1735)/a).cos()
    return a,G,d,O,xa,b,h,theta,clip

def test(bounds):
    i,j,k,l,m,n=bounds
    a,G,d,O,xa,b,h,theta,clip=phase(i,j)
    delta=q(190)
    u=theta*segment(k,l)
    c=-1+2*segment(m,n)
    nx=u.cos()*delta.sin()+c*u.sin()*delta.cos()
    nz=u.cos()*delta.cos()-c*u.sin()*delta.sin()
    ny2=u.sin()**2*(1-c**2)
    D=d+q(202)
    dx=D*nx-xa;z=O+D*nz
    gap=(dx**2+z**2).sqrt()-h
    dx0=d*nx-xa;z0=O+d*nz
    # The first and last test place the entire cone in the original true cap
    # and retain its inward .204 center under every convex cut.
    values=[G.acos()-delta-theta,(d-q(204))*nx-clip,
            gap, D**2*ny2+gap**2-q(430)**2,
            dx*nx+z*nz,dx0*nx+z0*nz,
            dx0**2+z0**2+b*b-q(1120)**2]
    return all(z>0 for z in values),[float(z.lower()) for z in values]

def main():
    stack=[([0,N,0,N,0,N],0)]
    worst=[1.e6]*7
    visits=leaves=depth=0
    while stack:
        box,level=stack.pop()
        visits+=1
        ok,b=test(box)
        if ok:
            leaves+=1
            worst=[min(x,y) for x,y in zip(worst,b)]
            depth=max(depth,level)
            continue
        if level>=50:
            raise RuntimeError((box,b))
        # The dependence on the spindle parameter is the stiffest near a=1.
        weights=(3.,1.,1.5)
        dim=max(range(3),key=lambda i:weights[i]*(box[2*i+1]-box[2*i]))
        k=2*dim;mid=(box[k]+box[k+1])//2
        left=box[:];right=box[:];left[k+1]=mid;right[k]=mid
        stack.extend(((left,level+1),(right,level+1)))
    print('TRUE_TILTED_INSULATED_POLAR_CAP',visits,leaves,depth,worst,flush=True)

if __name__=='__main__':
    main()
