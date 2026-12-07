"""Certify a second ellipsoid section filled by individual interior sites of the same initial mounted saddle."""
import json
import sys
from pathlib import Path
import separator as s
from separator import g, rat, arb, sq, dot, n2, v, sc, un
out=Path('second');out.mkdir(exist_ok=True)
DATA={"scale":100000000,"n":[86655570,22296324,44650713],"h_fraction":10144485,"centers":[[-20464899,14159151,55017486],[-23132640,16815380,65350812],[-35818354,27536238,105276296],[-44265296,22019067,137640482],[-52358385,12178634,174865475],[-68741096,-5873755,205383264],[-74118772,-38216304,241194407],[-72533871,-80669681,259317606],[-65369346,-124570722,267335079],[-48070616,-167511062,266145392],[-47999622,-212308632,253451958],[-39013832,-250681936,226325178],[-32193528,-260223420,204442356],[-21067362,-272562378,180192378],[-4467302,-276383913,149128497],[19376271,-267752390,113602920],[43323460,-245395529,82302377],[62155180,-205658264,59423616],[69146245,-168474990,28198439],[68834400,-126810582,7998535],[74582058,-95317223,3968497],[79415654,-67442664,9880462],[70396750,-50007111,22831778],[44165451,-48102991,33331686],[56073681,-40657223,30802676],[70061432,-26760888,27047496],[69171647,-22070975,28772656],[68943774,-18476338,30619312],[33690123,-18111098,47912213],[25382530,-13299413,49821427],[3836033,-4696537,52466255],[-4818490,-241724633,135305292],[-19485803,-268993507,190640855],[-35147375,-239507297,189452640],[-21462045,-208498526,156624276],[-40429047,-197057590,234593247],[16309456,-228466588,98518437],[-39492295,-136206786,240058712],[-53129129,-70126833,216393415],[44921841,-161927164,66398209],[49026742,-106086067,42194817],[322732,-200236650,113858977],[-29305681,-156565408,205162076],[-44689454,-34187982,180515521],[-25701780,-18262897,93878705],[-37295967,-23337593,136479771],[-37524871,-106814454,211341938],[-14773482,-148609506,149115875],[15704852,-155369708,95143423],[31345791,-78989955,61271208],[-4317453,-53100367,81122520],[-35967650,-72837215,174645573],[19685692,-110416721,83191236],[-18565467,-63468850,116720547],[-19935647,-94329992,145890518]]}
def vec(points):
    return tuple(rat(x,DATA['scale']) for x in points)
centers=list(map(vec,DATA['centers']))
n=un(vec(DATA['n']));fraction=rat(DATA['h_fraction'],DATA['scale'])
P=g.xyz((10000000,10000000,-1400000,-1400000,-1300000,-1300000))[0]
tau=rat(28,100);wn=sc(v(sc(s.D,((1-tau)*s.ang).sin()),s.W,(tau*s.ang).sin()),1/s.ang.sin())
Q=v(s.C,wn,s.a);delta=v(Q,P,-1);d=n2(delta).sqrt();e=sc(delta,1/d)
ax=rat(3659,2000);b2=ax*ax-d*d/4;ca=dot(n,e);z=b2+sq(d*ca/2)
h=d*ca*fraction/2;mid=sc(v(P,Q),rat(1,2))
O=v(mid,v(sc(n,b2),e,d*d*ca/4),h/z)
ex=un(v(e,n,-ca));ey=g.cross(n,ex) if hasattr(g,'cross') else (n[1]*ex[2]-n[2]*ex[1],n[2]*ex[0]-n[0]*ex[2],n[0]*ex[1]-n[1]*ex[0])
fac=(1-sq(h)/z).sqrt();sx=ax*(b2/z).sqrt()*fac;sy=b2.sqrt()*fac
diam=rat(4819,1000);R=s.rw
def split(bounds,i):
    m=(bounds[i]+bounds[i+1])//2
    if m==bounds[i]:raise ArithmeticError(('exhausted',bounds,i))
    for j in (0,1):
        z=bounds.copy();z[i+j]=m;yield z
def cover():
    assert abs(fraction)<1 and abs(ca)>rat(1,100)
    todo=[[0,1000000,0,1000000]];count=0
    while todo:
        b=todo.pop();count+=1;r=g.interval(*b[:2]);th=g.interval(*b[2:])*2*arb.pi()
        X=v(v(O,ex,r*sx*th.cos()),ey,r*sy*th.sin())
        xx=[float(t.mid()) for t in X]
        k=min(range(len(centers)),key=lambda i:sum((x-a/DATA['scale'])**2 for x,a in zip(xx,DATA['centers'][i])))
        if n2(v(X,centers[k],-1))<sq(R-rat(1,10000)):continue
        i=0 if b[1]-b[0]>(b[3]-b[2])*max(1,6*b[1]/1000000) else 2
        todo.extend(split(b,i))
    return dict(chart='whole elliptical section',boxes=count,center_count=len(centers),filled_radius_margin='0.0001')
def price(k):
    domain=[-1350000,840000,-50000,50000] if k=='lower' else [0,1000000,0,0] if k=='arc' else [0,1000000,-3000,3000]
    todo=[domain];count=0
    while todo:
        b=todo.pop();count+=1;x,nx=s.material(k,g.interval(*b[:2]),g.interval(*b[2:]))
        A=v(x,nx,-R);B=v(x,nx,R)
        if all(n2(v(B,p,-1))>sq(2*R+rat(1,10000)) and n2(v(A,p,-1))<sq(diam-2*R) for p in centers):continue
        i=0 if b[1]-b[0]>=b[3]-b[2] else 2;todo.extend(split(b,i))
    return dict(chart=k,boxes=count)
def check_fixed():
    for p in centers:
        b=v(p,s.O,-1);z=dot(b,s.normal);rad=n2(v(b,s.normal,-z)).sqrt()
        assert sq(z)+sq(rad+s.radius)<sq(diam-2*R)
        assert all(n2(v(p,q,-1))<sq(diam-2*R) for q in centers)
    pm=g.xyz((100000,100000,-1350000,-1350000,-1350000,-1350000))[0]
    assert (n2(v(s.Q,pm,-1)).sqrt()-s.d)/2>rat(3,10)*diam
    return dict(inward_hull_diameter='4.819',old_separator='entire closed disk',new_sites=len(centers),price='pairwise and all hard sites')
def time():
    todo=[[100000,10000000]];ct=0;worst=rat(0)
    while todo:
        b=todo.pop();ct+=1;x=g.xyz((*b,-1400000,-1400000,-1300000,-1300000))[0];d2=n2(v(x,Q,-1))
        if d2*sq(rat(1000002,1000000))<sq(2*ax-rat(1,5000)):
            worst=max(worst,d2.upper());continue
        todo.extend(split(b,0))
    return dict(phase_boxes=ct,all_terminal_chords_upper=str(worst.sqrt()),required_initial_distance='3.659')
if __name__=='__main__':
    k=sys.argv[1];result=cover() if k=='cover' else check_fixed() if k=='fixed' else time() if k=='time' else price(k)
    print(json.dumps(result));(out/'result.json').write_text(json.dumps(result,indent=2))
