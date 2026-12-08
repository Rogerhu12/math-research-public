"""Interval Riemann sums on one physical octant, with a monotone interval
inverse for the material turning clock. All outward inequalities use Arb."""
from flint import arb,ctx
import bisect,json
ctx.prec=112
A=arb;PI=A.pi();OCT=PI/4;S=A(20)/7
RBOX=A('0 +/- 1')
def hull(x,y):
    return (x+y)/2+(y-x)*RBOX/2
def raw(t,h):
    a=A(3)*(1-h)/10;b=-A(99)*h/200;z=4*(A(3)/10).sqrt()*(1-h)
    st=t.sin();ct=t.cos();s3=(3*t).sin();c3=(3*t).cos()
    W=(-st-3*a*s3,ct-3*a*c3,z*(2*t).cos()+b*(6*t).cos())
    V=(-ct-9*a*c3,-st+9*a*s3,-2*z*(2*t).sin()-6*b*(6*t).sin())
    D=(W[1]*V[2]-W[2]*V[1],W[2]*V[0]-W[0]*V[2],W[0]*V[1]-W[1]*V[0])
    nm=lambda q:sum(x**2 for x in q).sqrt()
    w=nm(W);sigma=nm(D)/(w**2)
    return w,sigma,W[1]/w
def octant(h,n):
    d=OCT/n;lo=[A(0)];w=[];ty=[];kp=A(0)
    for i in range(n):
        t=(A(i)+A(1)/2+RBOX/2)*d
        ws,sp,y=raw(t,h)
        w.append(ws);ty.append(y);lo.append(lo[-1]+sp*d)
        kp=max(kp,(sp/(S*ws)).upper())
    return d,w,ty,lo,kp
def terminal(n):
    d,aw,ay,up,k=octant(A(0),n);_,_,by,tp,_=octant(A(7)/10,n)
    ratio=tp[-1]/up[-1]
    lo=[x.lower() for x in tp];hi=[x.upper() for x in tp]
    assert all(lo[i]<=lo[i+1] and hi[i]<=hi[i+1] for i in range(n))
    # Every monotone inverse over a whole material cell is bracketed by the
    # last definitely smaller prefix and the first definitely larger prefix.
    ans=A(0);maxw=0
    for i in range(n):
        target=hull(up[i],up[i+1])*ratio
        a=max(0,bisect.bisect_left(hi,target.lower())-1)
        b=min(n,bisect.bisect_right(lo,target.upper()))
        assert a<b
        maxw=max(maxw,b-a)
        u=raw(hull(a*d,b*d),A(7)/10)[2]
        ans+=aw[i]*u*d
    chord=2*A(2).sqrt()*S*ans
    a0=A(3)/10;z0=4*a0.sqrt();a=A(9)/100;z=4*a0.sqrt()*(A(3)/10);b=-A(693)/2000
    q0=((1-9*a0)**2+4*z0**2).sqrt();q=((1-9*a)**2+(-2*z+6*b)**2).sqrt()
    kap0=q0/(S*(1+3*a0)**2);G0=(1+kap0*(-2*z0)/q0)**2;G1=(1+ratio*kap0*(-2*z+6*b)/q)**2
    relative_center=(G1-G0)/(G1+G0)
    return dict(endpoint_turn_ratio=str(ratio),negative_gaussian_mass_ratio=str(ratio),
                strict_two_state_center_error_lower=str(relative_center.lower()),octant_cells=n,inverse_max_cell_span=maxw,initial_curvature_max_upper=str(k),
                target_chord=str(chord),material_lower=str((chord-4).lower()/2),
                image_lower=str((chord+2-A(66)/7).lower()/2),
                image_bound_uses='The two marked unit offsets along ez cancel. At each extreme of the axis in the chord direction e, the tangent is perpendicular to e and both unit offsets are present.',
                direct_pass=bool(chord>4+A(6)*66/70 and chord>A(66)/7))
def focal(nt,ns):
    _,_,__,C0,k0=octant(A(0),ns)
    top=A(0);peak=0
    for i in range(nt):
        hh=(A(i)+A(1)/2+RBOX/2)*(A(7)/(10*nt))
        d=OCT/ns;turn=A(0)
        for j in range(ns):
            t=(A(j)+A(1)/2+RBOX/2)*d
            turn+=raw(t,hh)[1]*d
        ratio=(turn/C0[-1]).upper()
        if ratio>top:top=ratio;peak=i
    return dict(time_boxes=nt,octant_cells=ns,active_time_box=peak,ratio_upper=str(top),
                max_curvature_upper=str((top*k0).upper()),minimum_center_focal=str((1/(top*k0)).lower()),
                exceeds_required=bool(top*k0*A(195)/100<1))
def main():
    T=[]
    for n in (4096,16384,65536):
        t=terminal(n);T.append(t)
        if t['direct_pass']:break
    F=[]
    for nt,ns in ((56,256),(112,512),(224,1024)):
        f=focal(nt,ns);F.append(f)
        if f['exceeds_required']:break
    out=dict(terminal=T,focal=F,working_surface_radius='.95',initial_diameter='66/7',
             unresolved='Remote self-contact for all intervening times is independent of the focal inequality.')
    with open('directed-terminal-mark-and-full-phase-focal-enclosures.json','w') as file:json.dump(out,file)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
