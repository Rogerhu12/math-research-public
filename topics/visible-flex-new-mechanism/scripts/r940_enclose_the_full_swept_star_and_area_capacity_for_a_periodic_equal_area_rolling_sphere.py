"""Check the actual swept-domain joins and the area capacity for a global periodic material rotation."""
from pathlib import Path
import json,sys
from flint import arb,ctx
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm

def main():
    ctx.prec=192
    cfg=json.loads(Path(sys.argv[1]).read_text())
    data=json.loads(Path(sys.argv[2]).read_text())['waists'];pg=load_single(sys.argv[3]);w=data[pg['waist']]
    d=Directed(Boundary(w,pg).waist);P=[list(map(ar,x)) for x in pg['material_vertices_ccw']]
    def slack(x,y):
        bounds=[]
        for a,b in zip(P,P[1:]+P[:1]):
            e=[b[j]-a[j] for j in range(2)];bounds.append(((e[0]*(y-a[1])-e[1]*(x-a[0]))/norm(e)).lower())
        return min(bounds)
    records=[]
    for r,angle0,angle1 in [(ar('3.68'),arb.pi()-ar('.924'),arb.pi()+ar('.064')),
                           (ar('3.72'),ar('-.43')-(ar('.36')/ar('3.68')).asin(),ar('-.43')+(ar('.36')/ar('3.68')).asin())]:
        h=arb(1000)
        for j in range(cfg['angular_intervals']):
            u=(arb(j)/cfg['angular_intervals']).union(arb(j+1)/cfg['angular_intervals'])
            theta=angle0+u*(angle1-angle0);h=min(h,slack(r*theta.cos(),r*theta.sin()))
        assert h>ar('.005')
        records.append(str(h.lower()))
    # At each direction intersecting the second disk its near intersection has radius <=3.68.
    assert max(norm(v).upper() for v in P)<ar('4.11') and ar('3.68')+ar('.36')<ar('4.32')
    O=list(map(ar,pg['core_ball_center_left_frame']));tri=[]
    for s in [-d.l,ar(0),ar('1.9')]:
        z,a=d.at(s);a+=arb(0,ar('.000021'));x=z[0]-d.r*a.sin();z=z[1]+d.r*a.cos()
        assert (x-O[0])**2+(z-O[2])**2+9 < (ar('3.52')-ar('.001'))**2
        assert ar('.24')+4*(x+ar('2.795'))>ar('3.001')
        tri.append([x,z])
    g=lambda a,b:[a[j]-b[j] for j in range(2)]
    edges=[g(v,u) for v,u in zip(tri,tri[1:]+tri[:1])]
    per=sum(norm(e) for e in edges);a,b=g(tri[1],tri[0]),g(tri[2],tri[0])
    twice=a[0]*b[1]-a[1]*b[0];assert twice>0
    pi=arb.pi();H=ar(6);rr=ar('.90')
    # The six tip ordinates +/-3 are inside the actual clipped kernel. Surface area is monotone under convex inclusion.
    lower=twice+H*per+2*rr*(pi*H+pi*per/2)+4*pi*rr**2
    area=(1-ar(81)/2**24)**2*lower
    assert area>77 and area>pi*ar('4.4')**2
    result=dict(polygon_slack=records,capacity=str(area.lower()),radius=str((area/pi).sqrt().lower()))
    print(json.dumps(result),flush=True);Path(sys.argv[4]).mkdir(parents=True,exist_ok=True)
    (Path(sys.argv[4])/'directed-periodic-area-extension.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
