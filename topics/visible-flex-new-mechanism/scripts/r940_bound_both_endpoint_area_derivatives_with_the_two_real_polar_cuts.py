"""Differentiate all exposed sheets at both endpoints of the two-cut transition."""
from flint import arb,ctx
from r940_certify_the_folded_hemisphere_lens_of_the_entire_marked_initial_cap import Dual, area_rate
from r940_enclose_the_complete_rounded_parabolic_cap_while_two_oblique_supports_move_to_its_poles import b,r,q,beta,u,w,end,pi
ctx.prec=128

def sin(x):return Dual(x.v.sin(),x.v.cos()*x.d)
def cos(x):return Dual(x.v.cos(),-x.v.sin()*x.d)

def polar(y,x):
    if y.v>0 and y.v.lower()>abs(x.v).upper()/2:
        angle=pi/2-(x.v/y.v).atan()
    elif x.v<0:
        angle=pi-(y.v/(-x.v)).atan()
    elif x.v>0:
        angle=(y.v/x.v).atan()
    else:
        raise ArithmeticError(('angular quadrant indeterminate',x.v,y.v))
    return Dual(angle,(x.v*y.d-y.v*x.d)/(x.v**2+y.v**2))

def inclined(c,steps):
    # At gamma=.38 there is a transverse edge intersection for every c
    # in the requested interval, and the planes cover both pole points.
    c=Dual(c,1);bb=Dual(b);rho=Dual(r);qq=Dual(q)
    U=Dual(u);W=Dual(w);H=Dual(b*end.cos());rad=Dual(b*end.sin())
    zs=2*(H+qq*U)/(W+(W*W+4*c*U*(H+qq*U)).sqrt())
    xs=qq-c*zs*zs;Y=(bb*bb-xs*xs-zs*zs).sqrt()
    t0=-(Y/rad).acos()
    val=4*rho*Y*(Dual(beta)+(2*c*zs).atan())+Dual(4*pi*r*r)
    for sec,(a,l) in enumerate([(Dual(0),zs),(t0,Dual(pi/2)-t0)]):
        dt=l/steps
        for j in range(steps):
            fraction=Dual(arb(j).union(arb(j+1))/steps)
            t=fraction*zs if sec==0 else (1-fraction)*t0+fraction*Dual(pi/2)
            if sec==0:
                z=t;x=qq-c*z*z;y=(bb*bb-z*z-x*x).sqrt()
                fp=-2*c*z;ww=(1+fp*fp).sqrt()
                yp=-(z+x*fp)/y
                e=(ww**2+yp**2).sqrt()
                alpha=((-x+z*fp)/(bb*ww)).acos()
                d=(bb+2*rho)*polar(y,x)+y*(ww-2*rho*c/ww**2)+rho*e*alpha
            else:
                x=-H*U+W*rad*sin(t);y=rad*cos(t)
                d=(bb+2*rho)*polar(y,x)*U*rad*cos(t)+y*y+rho*rad*Dual(end)
            if not d.d.is_finite():raise ArithmeticError((sec,j,t.v,dt.v,x.v,y.v,d.d))
            val+=4*dt*d
    return val.d


def main():
    for mode,left,right in [('raw',1095,1150),('inc',1050,1150)]:
        seen=0;price=[]
        stack=[(arb(left)/1000,arb(right)/1000,0)]
        while stack:
            a,z,k=stack.pop();seen+=1
            ok=False
            if k>=5:
                c=a.union(z)
                try:
                    val=inclined(c,512 if k<9 else 2048) if mode=='inc' else area_rate(q,c,768)
                    ok=val>arb(1)/10
                except ArithmeticError:
                    val=arb('nan')
            if ok:price.append(val.lower())
            else:
                if k>=16:raise ArithmeticError((mode,a,z,val))
                mid=(a+z)/2;stack.extend([(a,mid,k+1),(mid,z,k+1)])
        print('TRUE_POLAR_ROOT_SLOPE',mode,seen,len(price),str(min(price)),flush=True)

if __name__=='__main__':main()
