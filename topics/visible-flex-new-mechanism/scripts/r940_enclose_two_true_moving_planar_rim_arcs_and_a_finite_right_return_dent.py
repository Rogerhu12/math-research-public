"""Directed geometry for a new rolled world with two large rigidly moving rim arcs."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx

from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import Directed,ar
from r940_evaluate_a_genuinely_nonround_moving_material_rim_and_its_common_straight_side import Boundary,BourStrip,prove
from r940_enclose_the_finite_mixed_bour_finger_on_a_complete_thick_moving_surface import exact_rectangle,transfer
from r940_enclose_all_reach_radii_in_the_four_ball_bridge_test_for_the_cropped_roll import all_radii,nonlocal_chords,small_separations,convex_shadow


def second_graph(d,pg,w):
    ph=d.ph;new=pg['second_dent'];sr=ar(new['center_radius']);angle=ar(new['material_angle'])
    width=ar(new['width']);depth=ar(new['height']);env=ar(new['shadow']);eps=ar(w['half_smoothing'])
    end=-d.l+27*d.w+eps;right=d.l+ar(pg['right_extension'])-ar('.030')
    leftlimit=-d.l+8*d.w-eps
    P=[list(map(ar,p)) for p in pg['material_vertices_ccw']]
    for side,lower,upper in [(pg['left_planar_sides'],-d.l-ar('.805'),leftlimit),
                             (pg['right_planar_sides'],end,right)]:
        for i in side:
            for point in (P[i],P[(i+1)%len(P)]):
                for j in range(512):
                    t=ph*(arb(2*j+1)/1024+arb(0,ar(1)/1024))
                    x=point[0]*t.cos()-point[1]*t.sin()
                    assert x>lower+ar('.001') and x<upper-ar('.001')
    for j in range(512):
        lo=ar(j)/512;hi=ar(j+1)/512
        A=depth*(1-lo*lo)**4;g=8*depth/width*hi*(1-lo*lo)**3
        assert width*hi+d.r*g+(2*d.r*A+(d.r*g)**2).sqrt()<env
    xmin=sr*angle.cos()-env;xmax=sr+env;ym=sr*abs(angle.sin())+env
    assert end<xmin and xmax<right
    T=d.at(d.l)[1];E=[T.cos(),T.sin()];N=[T.sin(),-T.cos()]
    def Y(x):
        G,t=d.at(x)
        # Angle at the origin can be in a smoothing interval.
        t+=arb(0,2*eps)
        return [G[0]-d.r*t.sin(),G[1]+d.r*t.cos()]
    C=Y(ar(0));A=Y(end)
    tri=[Y(-d.l),C,Y(ar('1.9'))];O0=list(map(ar,pg['core_ball_center_left_frame']))
    mid=[sum(p[j] for p in tri)/3 for j in (0,1)]
    assert (mid[0]-O0[0])**2+(mid[1]-O0[2])**2<1
    for i,U in enumerate(tri):
        V=tri[(i+1)%3];dx=V[0]-U[0];dz=V[1]-U[1]
        assert dx*(mid[1]-U[1])-dz*(mid[0]-U[0])>ar('.11')*(dx*dx+dz*dz).sqrt()
    assert ((Y(d.l+ar(pg['right_extension']))[0]-Y(-d.l-ar('.81'))[0])**2+(Y(d.l+ar(pg['right_extension']))[1]-Y(-d.l-ar('.81'))[1])**2)>ar('.106')**2
    v=[C[i]-A[i] for i in range(2)]
    tx=end+sum(q*t for q,t in zip(v,E));ch=-sum(q*t for q,t in zip(v,N))
    h=ar(new['prism_depth'])
    assert ch>h and (xmax-tx)*ch<(right-tx)*(ch-h)
    # The second wedge inequality remains valid even if tx lies left of the planar interval.
    assert (xmin-tx)*ch>(end-tx)*(ch-h) and 2*depth<h
    O=list(map(ar,pg['core_ball_center_left_frame']));S=ar(pg['core_ball_radius'])
    zmin=ar(100)
    for x in [xmin,xmax]:
        Yx=Y(x);G,t=d.at(x)
        zmin=min(zmin,G[1].lower())
        for height in [ar(0),h]:
            assert (Yx[0]-height*N[0]-O[0])**2+ym**2+(Yx[1]-height*N[1]-O[2])**2<(S-ar('.0001'))**2
    assert zmin-depth-ar('.0024')>2*d.r
    g=8*depth/width*(ar(1)/7).sqrt()*(ar(6)/7)**3
    assert 8*depth/width**2<1/d.r
    # Two differently sized circular holes in the unchanged convex hull distinguish both material centers.
    phi_left=arb.pi()-d.ph/2+ar('.01')
    def center_gap(t):
        xl=ar('3.57')*(phi_left+t).cos();yl=ar('3.57')*(phi_left+t).sin()
        xr=sr*(angle+t).cos();yr=sr*(angle+t).sin()
        lcenter,_=d.at(xl);rcenter,_=d.at(xr)
        return ((rcenter[0]-lcenter[0])**2+(rcenter[1]-lcenter[1])**2+(yr-yl)**2).sqrt()
    gaps=[center_gap(ar(0)),center_gap(d.ph)]
    assert gaps[1]-gaps[0]>ar('.055')
    def boundary_distance(s):
        q=[s*angle.cos(),s*angle.sin()];values=[]
        for i,A in enumerate(P):
            B=P[(i+1)%len(P)];e=[b-a for a,b in zip(A,B)]
            values.append((e[0]*(q[1]-A[1])-e[1]*(q[0]-A[0]))/(e[0]**2+e[1]**2).sqrt())
        return min(values)
    assert boundary_distance(sr)>ar('.20') and boundary_distance(sr+width-ar('.01'))<ar('-.14')
    return dict(plane_center_distances=list(map(str,gaps)),right_prism=str(ch),right_shadow=str(env),graph_gradient=str(g),
                opposite_vertical_clearance=str(zmin-depth-ar('.0024')),
                negative_turn_per_diameter=str(2*g.atan()),
                curvature_mass_each=str(2*arb.pi()*(1-1/(1+g*g).sqrt())))


def true_rim(c,pg,v,t):
    m,du,duu=c.material(v)
    base=BourStrip(c,pg,mixed=True).rim(v,t)
    G=c.at(v,t);sp=np.linalg.norm(du,axis=-1)
    out=np.stack((du[...,1],-du[...,0]),axis=-1)/sp[...,None]
    kg0=G['kg']
    a=pg['rolling_dent'];b=pg['second_dent'];tr=c.curve._original(np.array(c.waist['l']))
    ds=[(a,np.pi-c.phase/2+.01,np.array([0.,0.,-1.])),(b,b['material_angle'],np.array([np.sin(tr),0.,-np.cos(tr)]))]
    for d,ang,N in ds:
        center=d['center_radius']*np.array([np.cos(ang),np.sin(ang)]);q=m-center
        mask=np.sum(q*q,axis=-1)<d['width']**2
        if not mask.any():continue
        # Neither material graph overlaps the separate Bour strip.
        q=q[mask];e=du[mask];p=out[mask];dd=duu[mask]
        w=d['width'];h=d['height'];u=1-np.sum(q*q,axis=-1)/w**2
        grad=(-8*h*u**3/w**2)[:,None]*q
        dot=lambda a,b:np.sum(a*b,axis=-1)
        hess=lambda a,b:-8*h*u**3/w**2*dot(a,b)+48*h*u**2/w**4*dot(q,a)*dot(q,b)
        mul=lambda a,v:a[...,None]*v
        xu=G['Fu'][mask]-mul(dot(grad,e),N);xs=G['Fs'][mask]-mul(dot(grad,p),N)
        xuu=G['Fuu'][mask]-mul(hess(e,e)+dot(grad,dd),N)
        xsu=G['Fsu'][mask]-mul(hess(e,p)+kg0[mask]*dot(grad,e),N)
        xss=G['Fss'][mask]-mul(hess(p,p),N)
        C=np.linalg.norm(xu,axis=-1);T=xu/C[:,None]
        n=np.cross(xu,xs);n/=np.linalg.norm(n,axis=-1)[:,None];V=np.cross(n,T)
        gamma=dot(xs,T);B=dot(xs,V)
        k=-dot(n,xuu)/C**2;sm=(-dot(n,xsu)/C-gamma*k)/B
        an=(-dot(n,xss)-gamma**2*k-2*gamma*B*sm)/B**2;kg=-dot(xuu,V)/C**2
        assert np.min(B)>0
        for key,val in dict(X=G['X'][mask]-mul(h*u**4,N),T=T,V=V,N=n,C=C,q=C*kg,
                            kg=kg,k=k,m=sm,n=an,Fs=V,Fu=xu,Fss=-mul(an,n),
                            Fsu=mul(C*kg,T)-mul(C*sm,n),Fuu=xuu).items():
            base[key][mask]=val
    return base


def main():
    ctx.prec=160;wa=json.loads(Path(sys.argv[1]).read_text())['waists']
    pg=json.loads(Path(sys.argv[2]).read_text())['polygons']['two_rigid_arcs'];w=wa[pg['waist']]
    one=dict(pg);del one['bour_side_index'];report=prove(w,one)
    ctx.prec=160;c=Boundary(w,pg);d=Directed(c.waist)
    report['second_graph']=second_graph(d,pg,c.waist)
    # Every witness displaced by at most the right-graph height in either frame.
    painted=[d.mark(pg[k],sg)-2*ar('.012')-2*ar('.0024') for k,sg in [('positive',1),('negative',-1)]]
    assert min(painted)>ar('.3')*ar('8.60');report['both_graph_marks']=list(map(str,painted))
    length,rr=exact_rectangle(c.waist,pg)
    report['whole_mixed_carrier']=transfer(length,ar(pg['core_ball_radius']),'.94','.862')
    lo,_=convex_shadow(pg);hi=ar('4.05');small_separations()
    gg=8*ar('.012')/ar('.36')*(ar(1)/7).sqrt()*(ar(6)/7)**3
    assert gg+ar('.00019')<ar('.064')
    z=ar('1.07');assert (z.sin()/z-ar('.064'))**2>(1+ar('.064'))**2/2
    y=ar('.0120011');E=2*ar('4.112')*ar(2).sqrt()
    assert 2*y+2*ar('.862')*ar('.064')<ar('.14') and 8*y*E+4*y*y<ar('1.13')
    report['all_primary_bridges']=all_radii(d,lo,hi,'.862','2.14','1.13','.14')
    report['all_longitudinal_chords']=nonlocal_chords(d,lo,hi,'2.14','1.749')
    print(json.dumps(report),flush=True)
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);(out/'two-arcs.json').write_text(json.dumps(report))
    for i,t in enumerate([0.,c.phase/2,c.phase]):
        v=np.arange(8192)/8192
        np.savez_compressed(out/('two-rigid-dented-arcs-true-rim-%d.npz'%i),**true_rim(c,pg,v,t))


if __name__=='__main__':main()
