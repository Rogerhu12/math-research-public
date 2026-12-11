"""Certified one-mark area comparison for both phases of a complete sphere and its free exterior supports."""
import json
import sys
from pathlib import Path
from flint import arb,ctx
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]

def mul(t,v):
    return [t*x for x in v]

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def sub(a,b):
    return [x-y for x,y in zip(a,b)]

def insert(v,y):
    return [v[0],y,v[1]]

def main():
    ctx.prec=192
    cfg=json.loads(Path(sys.argv[1]).read_text());ws=json.loads(Path(sys.argv[2]).read_text())['waists'];pg=load_single(sys.argv[3])
    out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True)
    d=Directed(Boundary(ws[pg['waist']],pg).waist);rr=ar('.9');S=ar('3.52');nu=ar('.00006')
    O=list(map(ar,pg['core_ball_center_left_frame']));Oh=[O[0],O[2]];k=ar('.9995')
    p=list(map(ar,cfg['mark']));R=ar(cfg['radius']);phi=d.ph
    verts=[list(map(ar,z)) for z in pg['material_vertices_ccw']]
    for a,b in zip(verts,verts[1:]+verts[:1]):
        e=sub(b,a);v=sub(p,a);assert e[0]*v[1]-e[1]*v[0]>0
    def direct(x):
        g,t=d.at(x);t+=arb(0,ar('.000021'))
        return g,t,[t.sin(),-t.cos()],[t.cos(),t.sin()]
    V=[]
    for s in [-d.l,arb(0),ar('1.9')]:
        g,t,n,T=direct(s);V.append(sub(g,mul(rr,n)))
    C=[sum(v[i] for v in V)/3 for i in range(2)];P=insert(direct(p[0])[0],p[1])
    A=ar('.99978');B=ar('1.00022')
    shear=ar(81)/2**24;front=ar('.0000000013391');northern=ar('.000161539')
    dg=3/ar('.05')+6/ar('.04');hg=55/ar('.05')**2+220/ar('.04')**2+2*3/ar('.05')*6/ar('.04')+6/ar('.04')+dg+1
    rate=ar('.000000000090475')*hg/rr
    assert (1-shear)*(1-front)*(1-rate)*(1-northern)>A and (1+shear)*(1+front)*(1+rate)*(1+northern)<B
    ss=p[0]*phi.cos()-p[1]*phi.sin();yy=p[0]*phi.sin()+p[1]*phi.cos()
    # Exposed flat terminal disk of radius 1.31 around this actual material point.
    size=ar('1.31');assert R/B<size and ss+size< -d.l+8*d.w-ar('.00001')
    assert ss-size>ar('-6.6879') and d.k[:8]==[0]*8
    for s in [ss-size,ss+size]:
        for y in [yy-size,yy+size]:
            g,t,n,T=direct(s);V=sub(g,mul(rr,n))
            assert norm(sub(insert(V,y),O))<S-ar('.003')
            assert ar('.24')+4*(V[0]+ar('2.795'))-abs(y)>ar('.02')
            assert g[0]>ar('-2.45')
    hp=ar('.004')
    ef=[phi.sin(),phi.cos()]
    for rad,ang,w in [(ar('3.57'),arb.pi()-ar('.42'),ar('.18')),(ar('3.68'),ar('-.43'),ar('.38'))]:
        m=[rad*ang.cos(),rad*ang.sin()]
        assert norm(sub(p,m))>size+w
        assert p[1]-ar('1.309')>m[1]+w
    tsource=ar('-.28')*phi.cos()-ar('2.47')*phi.sin()
    assert tsource-ss-size>ar('.0625')
    # Disjoint old and new signed supports at the flat terminal disk, including all pointwise annular slopes.
    assert abs(yy)+size<ar('3') and ar('.000000002')+2*shear/(1-shear)<ar('.25')
    s0,s1,j0,j1=map(ar,cfg['rectangle']);ns,nj=cfg['cells']
    assert s0> -d.l+8*d.w+ar('.00002') and s1< -d.l+17*d.w-ar('.00002')
    assert all(d.k[i].contains(k) for i in range(8,17))
    ds=(s1-s0)/ns;dj=(j1-j0)/nj;disc=arb(0);mass=arb(0);count=0;chmax=arb(0)
    for i in range(ns):
        s=s0+ds*(2*i+1)/2
        G,t,_,_=direct(s);G=[v+arb(0,ds/2) for v in G];t+=arb(0,k*ds/2)
        n,T=[t.sin(),-t.cos()],[t.cos(),t.sin()];h=sub(G,mul(rr,n));rel=sub(h,C)
        n1=mul(k,T);vs=mul(1-rr*k,T);den=dot(rel,n)
        assert den>0
        u=insert(mul(1/den,n),arb(0))
        du=insert(sub(mul(1/den,n1),mul(dot(rel,n1)/den**2,n)),arb(0))
        for j in range(nj):
            z=j0+dj*(2*j+1)/2+arb(0,dj/2)
            q=z**3*(10-15*z+6*z*z);qp=30*z*z*(1-z)**2
            smooth=z**4*(ar('2.5')-3*z+z*z)
            sp=-2*nu*smooth;a=sp+2*nu*z-nu
            a1=2*nu*(1-q);b1=-2*nu*q
            ih=add(C,mul(1+a,rel));dx=sub(ih,Oh)
            iy=(S*S+2*S*sp-dot(dx,dx)).sqrt()
            assert iy>0 and ar('.24')+4*(ih[0]+ar('2.795'))-iy>nu*ar(10),(i,j,str(iy),list(map(str,dx)),list(map(str,C)),list(map(str,ih)))
            I=insert(ih,iy);vv=mul(1/S,sub(I,O))
            ix=mul(1+a,vs);iz=mul(a1,rel)
            Is=insert(ix,-dot(dx,ix)/iy);Iz=insert(iz,(S*b1-dot(dx,iz))/iy)
            g=add(mul(q,u),mul(1-q,vv));gs=add(mul(q,du),mul((1-q)/S,Is));gz=add(mul(qp,sub(u,vv)),mul((1-q)/S,Iz))
            ng=norm(g);assert ng>0
            mu=(abs(dot(g,cross(gs,gz)))/ng**3).lower()
            if mu<0:mu=arb(0)
            weight=mu*ds*dj;mass+=weight
            X=add(I,mul(rr/ng,g));c=norm(sub(X,P)).upper();chmax=max(chmax,c)
            if c<2*rr:
                L=(2*rr*(c/(2*rr)).asin()).upper()
                if L<R:
                    disc+=weight*(R-L)**2/2;count+=1
    eps=ar(cfg['test_epsilon']);K=((1+eps)/(1-eps)).sqrt()
    assert K*R<ar('1.309') and K*R/A<arb.pi()*rr
    lower=(arb.pi()*R**2*(A/B)**2/K**2).lower()
    upper=(B**2*(arb.pi()*(K*R/A)**2-disc)).upper()
    assert lower>upper
    report=dict(positive_patch_mass=str(mass.lower()),curvature_ball_deficit=str(disc.lower()),cells=ns*nj,priced=count,
        terminal_lower_transport=str(lower),initial_ball_upper=str(upper),strict_difference=str((lower-upper).lower()),
        tested_common_metric_error=str(eps),maximum_patch_chord=str(chmax),parent_support_length_factor=[str(A),str(B)])
    (out/'directed-complete-one-mark-ball.json').write_text(json.dumps(report,indent=2));print('ONE MARK',json.dumps(report),flush=True)

if __name__=='__main__':main()
