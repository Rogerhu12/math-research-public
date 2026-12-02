"""Bound the physical position, graph and Hessian of the actual freely selected polynomial core on its complete fixed disk."""
from fractions import Fraction as Q
from macro_axis_port import make,add,sc,der,mul,norm,K,R,R0,END
from fixed_cuff_modes import square_root_up
from rotational_core import lower,upper

def bound(doc,meta):
    par={int(k):Q(v) for k,v in doc['parameters'].items()};lam=Q(doc['lambda_ratio'])
    X,check=make(par,doc['order'],lam);assert check==doc
    shift=Q(meta['inner_height_shift']);x={(1,0):Q(1)};y={(0,1):Q(1)}
    disp=[add(X[j],sc(t,-1)) for j,t in enumerate((x,y))];r=END
    eta=sum(norm(der(p,i),r) for p in disp for i in (0,1))
    pos=sum(norm(p,r) for p in disp);z0=norm(X[2],r);zd=sum(norm(der(X[2],i),r) for i in (0,1))
    hb=[sum(norm(der(der(p,i),j),r) for p in X) for i,j in ((0,0),(0,1),(1,1))]
    H=max(hb[0],hb[2])+hb[1]
    assert eta<1 and shift>1
    def shape(eta,pos,z0,zd,H,r):
        s=zd/(1-eta);nz=1/square_root_up(1+s*s)
        return [H/(1-eta)**2,(shift-z0-(r+pos)*s)*nz,square_root_up((r+pos)**2+(shift+z0)**2),nz,eta]
    macro=shape(eta,pos,z0,zd,H,r)
    ss={(2,0):Q(1),(0,2):Q(1)}
    orig=[add(x,{(3,0):K*K*(1-lam*lam)/6}),add(y,{(0,3):K*K*(1-1/lam**2)/6}),
          add({(2,0):-K*lam/2,(0,2):-K/(2*lam)},sc(mul(ss,ss),K/(6*R**2)),sc(mul(mul(ss,ss),ss),-K/(30*R**4)))]
    d=Q(15,48);e=Q(15,36);d0=d1=d2=Q(0)
    for p,q in zip(X,orig):
        for (i,j),v in add(p,sc(q,-1)).items():
            n=i+j;v=abs(v);assert n>=4
            d0+=v*R0**n;d1+=v*(n+d)*R0**(n-1);d2+=v*(n*(n-1)+2*n*d+e+d)*R0**(n-2)
    a=K*K*(1/lam**2-lam**2)/6;beta=K/8
    # Original R228/R230 deep rotational graph has |w|<=3.015 r, Hessian<=3.015.
    # Translate its value so the selected polynomial at r0 has the exact macro translation.
    eta=a*(3+d)*R0**2+d1;pos=a*R0**3+d0
    zd=(Q(603,200)+beta*(2+d))*R0+d1
    z0=norm(X[2],R0)+zd*2*R0
    H=Q(603,200)+beta*(2+5*d+e)+a*(6+7*d+e)*R0+d2
    deep=shape(eta,pos,z0,zd,H,R0)
    return dict(macro_curvature=upper(macro[0]),deep_curvature=upper(deep[0]),support=lower(min(macro[1],deep[1])),
        radius=upper(max(macro[2],deep[2])),normal_z=lower(min(macro[3],deep[3])),horizontal_gradient=upper(max(macro[4],deep[4])),translation=str(shift))
