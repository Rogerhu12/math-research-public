"""Directed spherical area, complementary area and forced nonconvexity for the actual hard spindle disk."""
from flint import arb,ctx
ctx.prec=144
def q(x,y=1000): return arb(x)/y
def iv(x,y):return x.union(y)
a=q(660);r=q(202);R=q(225);s0=q(1700);x0=a*(s0/a).cos();b=a*(s0/a).sin()
h=(q(1120)**2-b**2).sqrt()-R

def main():
    whole=2*arb.pi()*a-2*s0+2*(q(800)*(h-x0)-(a-R))
    assert whole<q(2200)
    lim=q(1706);V=q(1009);positive=arb(0);cells=0
    for j in range(128):
        v0=V*j/128;v1=V*(j+1)/128;v=iv(v0,v1)
        c=q(1383)+q(323)*(-(v1/q(185))**4).exp();G=a*v.sin();H=(1-G**2).sqrt()
        for i in range(224):
            s1=lim*(i+1)/224
            if not ((s1/c)**256+(v1/V)**256<1):continue
            angle=iv(lim*i/224,s1)/a
            nx=H*angle.cos()
            slope=x0*nx+h*(nx**2+G**2).sqrt()
            gap=q(800)*slope+R-a*v.cos()*H-v*G
            if slope>0 and gap>q(20):
                positive+=4*lim/224*(v1.sin()-v0.sin());cells+=1
    integral=lambda v:v/2+(2*v).sin()/4
    a1=a*(q(1706)/a).sin();a2=a*(q(1405)/a).sin()
    assert (q(1360)/a).sin()>(q(1405)/a).sin() and a2>a1
    complementary=4*(a1*integral(q(240))+a2*(integral(q(990))-integral(q(240))))
    hardK=q(5440)*q(990).sin()
    capacity=(q(4960)**2*complementary-4*arb.pi()+hardK)/2
    rho=q(204);phi=q(1735)
    initial=2*(phi-s0+rho*(arb.pi()-phi)+(1-rho)*phi.sin())
    width=1+rho-(1-rho)*phi.cos()
    print('REAL_GLOBAL_CURVATURE_BUDGET',cells,str(positive.lower()),str(whole.upper()),
         str(complementary.lower()),str(capacity.lower()),str(initial.upper()),str(width.lower()),flush=True)
    assert positive>q(120) and complementary>q(14234) / 10 and capacity>q(13400)
if __name__=='__main__':main()
