"""Outward interval check for the complete exponential waist at d equal to its curvature prefactor."""
from flint import arb, ctx
ctx.prec=110
N=4096
L=arb(15343981)/10000000
beta=arb(19)/10
pi=arb.pi()
a=[(-beta*(pi*i/N).cos()).exp() for i in range(N+1)]
# Lower/upper sums of increasing functions from the minimum to the maximum.
left=sum(a[:-1],arb(0));right=sum(a[1:],arb(0))
dl=pi*N/(2*L*right);dh=pi*N/(2*L*left)
mass=[arb(0)]
for value in a[1:]:
    mass.append(mass[-1]+dh*L/N*(1+value**2).sqrt())
mass_lower=dl*L/N*sum([(1+v*v).sqrt() for v in a[:-1]],arb(0))
assert 2*mass_lower>arb(11)/5
wmin=2*a[0].atan();wmax=2*a[-1].atan()
i=0;distance=arb(0);floors=[]
for j in range(11):
    v0,v1=arb(j)/20,arb(j+1)/20
    while i<N and mass[i+1]<v0:
        i+=1
    # At least one of the two d'Alembert feet is v0 from a waist minimum.
    lo=(wmin+2*a[i].atan())/2-v1*v1/2
    floors.append(lo)
    assert lo>arb(294)/1000
    distance+=(lo/2).sin()/(20*dh)
assert distance>arb(313)/1000
curv=dh/(arb(294)/2000).tan()
assert curv<arb(326)/100 and dh*(wmax/2).tan()<arb(322)/100
u=arb(3)/10;K=arb(326)/100;k0=arb(322)/100
delta=(1-(K*u).cos())/K
assert k0*delta<1 and K*u+(k0*delta).asin()<arb(145)/100
print('EXACT_CONSTANT_K_EXPONENTIAL_BELT',dl.lower(),dh.upper(),
      'mass period lower',float((2*mass_lower).lower()),
      'angular lower',float(min(x.lower() for x in floors)),
      'intrinsic half-width lower',float(distance.lower()),
      'curvature upper',float(curv.upper()),
      'graph-angle upper',float((K*u+(k0*delta).asin()).upper()))
