"""Price a two-dimensional physical support perturbation of the entire marked rolling sphere."""
from pathlib import Path
import json,sys
from fractions import Fraction
from flint import arb,ctx,fmpq,fmpq_poly
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm

def area_norm(m,avg,der):
    x=fmpq_poly([0,1]);d=1-x*x;q=(4*x-3)**6
    g=(avg*d**(m-1)*(d*q.derivative()-m*x*q)**2+der*d**(m-1)*q*q-2*avg*d**m*q*q)/2
    t=g.integral()
    return t(1)-t(fmpq(3,4))

def bounds(x,theta,j):
    d=(arb(0).union((1-x*x).upper()).sqrt() if not 1-x*x>0 else (1-x*x).sqrt())
    s=theta.sin();c=theta.cos()
    y,z=d*s,d*c
    t=4*x-3;b=t**6;bx=24*t**5;bxx=480*t**4
    if j==0:
        g=y**3;gy=3*y*y;gz=0;gyy=6*y;gyz=0
    else:
        g=y**3*z;gy=3*y*y*z;gz=y**3;gyy=6*y*z;gyz=3*y*y
    F=b*g;vx,vy,vz=bx*g,b*gy,b*gz
    xx,xy,xz,yy,yz=bxx*g,bx*gy,bx*gz,b*gyy,b*gyz
    mu=F-x*vx-y*vy-z*vz
    # Orthonormal sphere frame (d,-x sin theta,-x cos theta),(0,cos theta,-sin theta).
    u=(d,-x*s,-x*c);v=(0,c,-s)
    def bil(a,e):
        return (xx*a[0]*e[0]+yy*a[1]*e[1]+xy*(a[0]*e[1]+a[1]*e[0])
            +xz*(a[0]*e[2]+a[2]*e[0])+yz*(a[1]*e[2]+a[2]*e[1]))
    A=bil(u,u)+mu;B=bil(u,v);C=bil(v,v)+mu
    k=max((abs(A)+abs(B)).upper(),(abs(C)+abs(B)).upper())
    return abs(F).upper(),k

def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text())
    w=json.loads(Path(sys.argv[2]).read_text())['waists'];pg=load_single(sys.argv[3])
    dd=Directed(Boundary(w[pg['waist']],pg).waist)
    O=list(map(ar,pg['core_ball_center_left_frame']))
    tri=[]
    for s in [-dd.l,arb(0),ar('1.9')]:
        g,a=dd.at(s);a+=arb(0,ar('.000021'));tri.append([g[0]-dd.r*a.sin(),g[1]+dd.r*a.cos()])
    C=[sum(v[j] for v in tri)/3 for j in range(2)]
    dc=norm([C[0]-O[0],C[1]-O[2]])
    assert dc<ar('.9')
    # On the old shear side n_x>=.74 would violate the support of even the center point O.
    R=ar('4.42');cut=ar('3.12');n=ar('.74')
    side=-n*cut+(1-n*n).sqrt()*(R*R-cut*cut).sqrt()
    assert side<0 and ar(81)/2**24<ar('.001')
    # Both planted planes have normal x-components 0 and sin(final directrix heading).
    _,end=dd.at(dd.l);plane=max(arb(0),abs(end.sin()).upper())
    assert plane+ar('.32')<ar('.65')
    # Strong graphs: gradient <= 8 h/w max u(1-u^2)^3 <= 8 h/(w sqrt(7)); the tiny sector is already below .005.
    graphgrad=max(ar(8)*ar(h)/(ar(b)*ar(7).sqrt()) for h,b in [('.0024','.16'),('.012','.36')])
    assert graphgrad<ar('.32')
    A=area_norm(3,fmpq(5,8),fmpq(9,8));B=area_norm(4,fmpq(5,64),fmpq(1,2));c=(arb(A)/arb(B)).sqrt()
    assert A>0 and B>0
    phi=[arb(0),arb(0)];hess=[arb(0),arb(0)]
    for i in range(cfg['x_cells']):
        x=arb(3)/4+(arb(i).union(arb(i+1)))/(4*cfg['x_cells'])
        for j in range(cfg['quadrant_cells']):
            t=arb.pi()*arb(j).union(arb(j+1))/(2*cfg['quadrant_cells'])
            # Reflection of y or z only changes each summand by a sign/isometry.
            for m in (0,1):
                a,b=bounds(x,t,m);phi[m]=max(phi[m],a);hess[m]=max(hess[m],b)
    F=(phi[0]**2+(c*phi[1])**2).sqrt();H=(hess[0]**2+(c*hess[1])**2).sqrt()
    alpha=ar(cfg['joint_budget'])/(H+F/5).upper()
    r=ar('.88492556')-alpha*H;D=ar('8.84000242')+2*alpha*F
    assert r>D/10 and min(ar('2.8409948'),ar('2.9173711'))>ar('.3')*D
    # Define the amplitude by a rational from below for reproducible exact input.
    power=int(float(alpha.lower())*2**40)-4;alpha=arb(power)/2**40
    r=ar('.88492556')-alpha*H;D=ar('8.84000242')+2*alpha*F
    # A strictly changing hull support between the two new phases, at n_z=0 where the second donor is zero.
    x=ar('.96');y=(1-x*x).sqrt()
    gap=alpha*(4*x-3)**6*y**3
    result=dict(A=str(A),B=str(B),normalization=str(c),amplitude_numerator=power,amplitude_denominator=2**40,
       function_bound=str(F.upper()),radius_tensor_bound=str(H.upper()),reach=str(r.lower()),diameter=str(D.upper()),
       tube_margin=str((r-D/10).lower()),support_change=str(gap.lower()),area_decrement=str((alpha**2*arb.pi()*arb(A)).upper()),
       shear_separation=str(side.upper()),center_distance=str(dc.upper()),planted_normal_x=str((plane+graphgrad).upper()))
    print(json.dumps(result),flush=True);folder=Path(sys.argv[4]);folder.mkdir(parents=True,exist_ok=True)
    (folder/'directed-changing-supports-on-the-area-matched-sphere.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
