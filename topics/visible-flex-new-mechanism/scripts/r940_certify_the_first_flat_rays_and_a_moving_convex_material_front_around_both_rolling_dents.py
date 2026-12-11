"""Enclose the two actual first-flat radii and the entire new rotating front for a closed nonstationary shell."""
from pathlib import Path
import json,sys
from flint import arb,ctx
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm
def main():
    ctx.prec=160
    cfg=json.loads(Path(sys.argv[1]).read_text());ws=json.loads(Path(sys.argv[2]).read_text())['waists']
    pg=load_single(sys.argv[3]);d=Directed(Boundary(ws[pg['waist']],pg).waist);O=list(map(ar,pg['core_ball_center_left_frame']))
    R=ar('3.52');S=ar('.90');nu=ar('.00006');pi=arb.pi()
    def core(s,y):
        g,a=d.at(s);a+=arb(0,ar('.000021'))
        return [g[0]-S*a.sin(),y,g[1]+S*a.cos()]
    def costs(s,y):
        v=core(s,y)
        return norm([a-b for a,b in zip(v,O)]),(ar('.24')+4*(v[0]+ar('2.795'))-abs(y))/ar(17).sqrt()
    xy=core(arb(0),arb(0));h=(R*R-2*R*nu-(xy[0]-O[0])**2-(xy[2]-O[2])**2).sqrt()
    xmin=arb(100)
    for j in range(256):
        s=-ar('4.14')+ar('8.28')*(j+arb(1)/2)/256;v=core(s,arb(0))
        xmin=min(xmin,(v[0]-ar('4.14')/256-S).lower())
    assert xmin>ar('-2.40')
    assert h>ar('3.30') and h<ar('3.40') and costs(arb(0),h)[1]>1
    # Straight inside before the first sphere cut; a positive sphere weight adds I/S to the Hessian.
    theta=pi/2-ar('.86');ob=arb(0);og=arb(100)
    for j in range(512):
        ds=ar('4.30')/512;s=ds*(arb(j)+arb(1)/2);r,g=costs(s*theta.cos(),s*theta.sin())
        ob=max(ob,(r+ds/2).upper());og=min(og,(g-ds/2).lower())
    assert ob<3 and og>1
    V=[[ar(x)*ar('1.0001') for x in v] for v in cfg['convex_vertices']]
    P=[[ar(x) for x in v] for v in pg['material_vertices_ccw']];normals=[];levels=[]
    for a,b in zip(V,V[1:]+V[:1]):
        e=[b[i]-a[i] for i in range(2)];L=norm(e);n=[e[1]/L,-e[0]/L];c=sum(z*v for z,v in zip(n,a))
        assert all(sum(z*x for z,x in zip(n,v))<=c+ar('1e-20') for v in V)
        assert all(sum(z*x for z,x in zip(n,v))<c for v in P)
        for rad,phase,shadow in [(ar('3.57'),pi-d.ph/2+ar('.01'),ar('.18')),(ar('3.68'),ar('-.43'),ar('.38'))]:
            assert rad*(n[0]*phase.cos()+n[1]*phase.sin())+shadow<c
        normals.append(n);levels.append(c)
    hin=min(x.lower() for x in levels);hout=max(norm(x).upper() for x in V)
    soft=ar('.0001')*arb(len(V)).log()+ar('.00001')*hout**2
    assert soft<ar('.00055') and hin>2 and hout<ar('4.12')
    skin=ar('.0014')*hout/hin
    top=arb(0);bottom=arb(99);accepted=0;maxlevel=0
    for a,b in zip(V,V[1:]+V[:1]):
        e=[b[i]-a[i] for i in range(2)];length=norm(e)
        stack=[(0,0,0,0)]
        while stack:
            m,j,n,k=stack.pop();q=(arb(j)+arb(1)/2)/2**m;ph=d.ph*(arb(k)+arb(1)/2)/2**n
            v=[a[i]+q*e[i] for i in range(2)]
            x=v[0]*ph.cos()-v[1]*ph.sin();y=v[0]*ph.sin()+v[1]*ph.cos()
            rad,gate=costs(x,y);l=length/2**(m+1);t=hout*d.ph/2**(n+1)
            err=l+t+skin;upper=(rad+err).upper();lower=(gate-err).lower()
            if upper<ar('3.5185') and lower>ar('.08'):
                top=max(top,upper);bottom=min(bottom,lower);accepted+=1;maxlevel=max(maxlevel,m,n)
            elif max(m,n)>19:raise AssertionError((m,n,str(upper),str(lower)))
            elif l>t:stack.extend([(m+1,2*j,n,k),(m+1,2*j+1,n,k)])
            else:stack.extend([(m,j,n+1,2*k),(m,j,n+1,2*k+1)])
    # Derivative budget for the compactly supported ambient tubular extension of the new front.
    # p(v)=(4v(1-v))^8 on (0,1); bounds via 8*4 and 56*16+8*8.
    alpha=arb(1)/2**45;width=ar('.0007')
    gm=ar('1.001');hm=ar('10000.001')
    df=32*gm/width;ddf=960*gm**2/width**2+32*hm/width
    eta=ar('.02');kk=ar(1);kp=ar('200000');T=1/(1-eta)
    # Tube coordinates q=(s,y), v is signed normal distance, N=N(s).
    Hs=2*T**2+eta*kp*T**3;Hn=(kp+1)*T**2+Hs
    DV=alpha*(df*T+8/eta+T)
    D2V=alpha*(ddf*T**2+df*Hs+2*df*T*(8/eta+T)+64/eta**2+8*T/eta+16*T/eta+Hn)
    rt=(1-DV)**2/((1+DV)/ar('.88492556')+D2V);D=ar('8.84000242')+2*alpha
    assert rt>D/10+ar('.0004')
    # A separate nonnegative calibrator is one on x in [.82,.84], angular sine in [.75,1].
    # Spherical area of x in [.82,.84], theta in [pi/3,2pi/3] exceeds .02.
    area=ar('.02')*pi/3;L=2*ar('.90')*area
    # The annulus area excess/loss is bounded by area times the pointwise deviation of its density.
    area_eps=ar(60)*(alpha+(alpha*df)**2/(1-alpha))
    coeff=area_eps*2/L
    # g=S((nx-.75)/.05)*S((ny^2-.0225)/.04); beta(6,6) has |S'|<3, |S''|<55.
    dg=3/ar('.05')+6/ar('.04');hg=55/ar('.05')**2+220/ar('.04')**2+2*(3/ar('.05'))*(6/ar('.04'))+6/ar('.04')+dg+1
    assert area>ar('.02') and L>ar('.036') and coeff<ar('.000000001')
    assert coeff*4*pi*(1+dg**2/2)<L/2
    r=rt-coeff*hg;D+=2*coeff
    assert r>D/10+ar('.00035')
    result=dict(vertical=str(h),oblique_core_upper=str(ob),oblique_gate_lower=str(og),front_vertices=len(V),
        inradius=str(hin),outer=str(hout),protected_soft_level=str(soft.upper()),additional_material_margin=str(skin.upper()),
        upper_core_radius=str(top),lower_gate=str(bottom),accepted=accepted,max_level=maxlevel,amplitude=str(alpha),ambient_lip=str(DV.upper()),
        ambient_hessian=str(D2V.upper()),area_error=str(area_eps.upper()),area_coefficient_upper=str(coeff.upper()),
        new_reach=str(r.lower()),new_D0=str(D.upper()),new_tube_margin=str((r-D/10).lower()))
    folder=Path(sys.argv[4]);folder.mkdir(parents=True,exist_ok=True)
    print(json.dumps(result),flush=True);(folder/'true-exposed-moving-first-front-and-flat-ray.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
