"""Directed signed quarter rotation, joint spatial frame/chord, and diameter on the unchanged hard axes."""
from fractions import Fraction as F
from math import factorial
import numpy as np
from flint import arb
import r938_bound_every_middle_radius_of_the_two_unchanged_spindle_mirrors_by_its_endpoint_moments_and_spin as data
from r938_shoot_the_possible_curvatures_and_match_the_two_hard_end_moments_of_the_spindle_meridians import expand

ar=data.ar
P=data.poly
fr=data.frame


def unit(x):
    norm=fr.norm(x)
    if not norm>0:raise ValueError('Singular proposed direction')
    return [v/norm for v in x]


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def linear(a,b,k):
    return [x+k*y for x,y in zip(a,b,strict=True)]


def transform(x,F):
    return [fr.dot(y,x) for y in zip(*F,strict=True)]


def operator(M):
    """Lower bound from an actual unit direction; orthogonal Gershgorin upper bound."""
    N=np.asarray([[float(t.mid()) for t in row] for row in M])
    U,sv,V=np.linalg.svd(N,full_matrices=False)
    w=unit([ar(F.from_float(float(x))) for x in V[0]])
    lower=fr.norm([fr.dot(row,w) for row in M]).lower()
    u=unit([ar(F.from_float(float(x))) for x in U[:,0]])
    v=[ar(F.from_float(float(x))) for x in U[:,1]]
    v=unit(linear(v,u,-fr.dot(v,u)))
    rotated=[transform(q,M) for q in (u,v,cross(u,v))]
    G=[[fr.dot(a,b) for a in rotated] for b in rotated]
    upper=max((row[j]+sum(abs(v) for k,v in enumerate(row) if j!=k)).upper() for j,row in enumerate(G)).sqrt().upper()
    return lower,upper


def sinc_remainder(x):
    # (1-sin x/x)/x^2, including zero, by the real Taylor remainder.
    if abs(x).upper()>6:raise ValueError('Outside the configured entire scalar expansion')
    y=x*x;z=ar(0);n=15
    for j in reversed(range(n)):
        z=ar(F((-1)**j,factorial(2*j+3)))+y*z
    err=abs(x).upper()**(2*n)/ar(factorial(2*n+3))
    return z+(-err).union(err)


def joint(p,v,K,g,B,sign):
    # sign=0 uses |shape(e)|<=B, including all negative/zero curvature points.
    alpha=arb.pi()/2;h=alpha/2
    c=ar(0) if not sign else sign*(B+K/B)/2
    b=p*(B if not sign else (B-K/B)/2)
    om=[ar(0),-p*c,-v];eta=fr.norm(om);x=h*eta;x2=x*x
    r=sinc_remainder(x);S=1-x2*r;hS=h*S
    sHalf=1-(x/2)**2*sinc_remainder(x/2)
    hcosc=h*h*sHalf*sHalf/2
    Y=[ar(0),-v,p*c];k=[h*h*r*t for t in Y]
    rho=h*((1+S)*r).sqrt()
    if not rho>0:raise ValueError('The centered spatial covariance lost positivity')
    T0,T1=g['tangents'];N0,N1=g['normals']
    F0=[[ar(0),ar(1),ar(0)],T0,N0];F1=[[-ar(1),ar(0),ar(0)],T1,N1]
    def rot(y,sg):
        z=cross(om,y)
        return linear(linear(y,z,sg*hS),cross(om,z),hcosc)
    A=[]
    for j in range(3):
        u=[ar(int(i==j)) for i in range(3)]
        A.append(linear(transform(rot(u,-1),F1),transform(rot(u,1),F0),-1))
    e1=[ar(1),ar(0),ar(0)]
    jp=linear([hS*t for t in e1],Y,hcosc)
    jm=linear([-hS*t for t in e1],Y,hcosc)
    pred=linear(transform(jp,F0),transform(jm,F1),-1);C=linear(g['D'],pred,-p)
    t=linear(C,transform(k,A),p)
    M=[list(a) for a in zip(*A,[a/(p*rho) for a in t],strict=True)]
    low,high=operator(M)
    # Principal logarithm is unnecessary. The lifted endpoints are known on the retained waist.
    q=g['quat'];qdot=q[0]*(1-x2*(sHalf*sHalf/2))+hS*(q[2]*om[1]+q[3]*om[2])
    def gap(z):
        lo=max(ar(-1),min(ar(1),z.lower()));hi=max(ar(-1),min(ar(1),z.upper()))
        return (h*b-hi.acos()).union(h*b-lo.acos())
    bound=alpha*b
    return dict(coupled=(bound-high).union(bound-low),signed=gap(qdot),unsigned=gap(abs(qdot)))


def make_state(points,theta):
    si,co=([getattr(v,f)() for v in theta] for f in ('sin','cos'));zero=ar(0)
    d=(theta[1]-theta[0])/2;m=(theta[1]+theta[0])/2;rt=ar(2).sqrt()
    return dict(D=[-points[0][0],points[1][0],points[1][1]-points[0][1]],
        tangents=[[si[0],zero,co[0]],[zero,si[1],co[1]]],
        normals=[[co[0],zero,-si[0]],[zero,co[1],-si[1]]],
        quat=[v/rt for v in (d.cos(),d.sin(),m.cos(),-m.sin())])


def enclosures(raw,ref,n):
    import json
    old=json.loads(str(raw['rational_radius_definition']));knots,b,c,w,_=expand(raw,old)
    if knots!=list(map(F,ref['physical_knots'])) or c!=[list(map(F,v)) for v in ref['curvature_carriers']] or w!=list(map(F,ref['weight'])):raise ValueError('New radius and unchanged registered mirrors have incompatible knots')
    a=list(map(F,ref['a']));p,v=F(ref['p0']),F(ref['v0'])
    D=json.loads(str(raw['data']));T=[P.fraction(q['angle']) for q in D['ports'][0]]
    X=[[ar(P.fraction(v)) for v in q['position']] for q in D['ports'][0]]
    # The incoming concrete reflection frames use the no-full-turn continuation
    # from the convex planar waist with X_s vertical in the positive direction.
    if max(map(abs,T))>=F(1,2) or not 2*P.fraction(raw['height'])>F(12,5):
        raise ValueError('The two registered incoming angle lifts or pole positions changed')
    H=ar(P.fraction(raw['height']));diamlo=(2*H).lower();axis_radius_hi=ar(0)
    cells=[];shape=[]
    for j,h in enumerate(y-x for x,y in zip(knots[:-1],knots[1:],strict=True)):
        if min(w[j:j+2])<0 or any(v[j]*v[j+1]<0 for v in c) or min(min(row[j:j+2]) for row in b)<=0:
            raise ValueError('Unisolated mirror sign change or nonpositive rate multiplier')
        rate=[P.product(P.product(w[j:j+2],z[j:j+2]),u[j:j+2]) for z,u in zip(c,b,strict=True)]
        acc=P.product(P.product(w[j:j+2],c[0][j:j+2]),P.product(c[1][j:j+2],a[j:j+2]))
        V=P.integral(acc,v,h);A=P.integral(V,p,h);v,p=V[-1],A[-1]
        for i in (0,1):
            pb=P.product(A,b[i][j:j+2]);ac=P.product(a[j:j+2],c[1-i][j:j+2])
            ac=P.product(ac,[F(1)]*(len(pb)-len(ac)+1))
            shape.extend((z,abs(t)) for z,t in zip(pb,ac,strict=True))
            shape.extend((F(1),abs(t)) for t in rate[i])
        sg=-1 if all(u[j]+u[j+1]<0 for u in c) else 1 if all(u[j]+u[j+1]>0 for u in c) else 0
        for k,(pad,vel,ab,f0,f1) in enumerate(zip(*[data.divide(q,n) for q in (A,V,acc,*rate)],strict=True)):
            if min(pad)<=0:raise ValueError('The physical radius is nonpositive')
            boxT=[];boxX=[];ptT=[];ptX=[];dh=h/(2*n)
            for i,f in enumerate((f0,f1)):
                theta=P.integral(f,T[i],2*dh);T[i]=theta[-1]
                l,r=P.split(theta);g,t=P.split(f);q=data.advance(X[i],l,g,dh);X[i]=data.advance(q,r,t,dh)
                ptT.append(ar(l[-1]));ptX.append(q);boxT.append(fr.bounds(theta))
                wq=[a+(-ar(dh)).union(ar(dh)) for a in q];boxX.append(wq)
                diamlo=max(diamlo,(2*fr.norm(q)).lower());axis_radius_hi=max(axis_radius_hi,fr.norm(wq).upper())
            vals=[(fr.bounds(q) for q in (pad,vel,ab)),(ar(P.split(q)[0][-1]) for q in (pad,vel,ab))]
            box,point=[tuple(group) for group in vals]
            # Use the exact coefficient signs, not the numerical width of a zero-end interval.
            active=min(ab)<0
            cells.append((j,k,knots[j]+(2*k+1)*dh,box,point,make_state(boxX,boxT),make_state(ptX,ptT),sg,active))
    if p!=F(ref['p1']) or v!=F(ref['v1']):raise ValueError('Exact radius endpoint closure changed')
    return cells,diamlo,axis_radius_hi,shape


def inspect(cells,shape,B):
    Bq=B;B=ar(B);worst={};bad={}
    def rec(key,number,j,k):
        lower=number.lower()
        if key not in worst or lower<worst[key][0]:worst[key]=(lower,j,k)
    for j,k,s,box,point,bg,pg,sg,active in cells:
        p,v,acc=box;K=-acc/p
        if active and not sg:raise ArithmeticError('A positive curvature possibility lies between opposite turns')
        # The indefinite estimate is valid everywhere, including any exact parabolic point.
        # Keeping its optional signed/unsigned spin check uses the same actual endpoint frame.
        for sig in ([0,sg] if active else [0]):
            fields=joint(p,v,K,bg,B,sig)
            for name,g in fields.items():rec(('positive_' if sig else 'general_')+name,g,j,k)
        p0,v0,a0=point;K0=-a0/p0
        for sig in ([0,sg] if K0>0 and sg else [0]):
            r=joint(p0,v0,K0,pg,B,sig)
            for name,num in r.items():
                excess=(-num).lower()
                key=('positive_' if sig else 'general_')+name
                if excess>0 and (key not in bad or excess>bad[key][0]):
                    bad[key]=(excess,dict(station=str(s),span=j,subcell=k,test=key,p=str(p0),
                        p_s=str(v0),p_ss=str(a0),K=str(K0),normal_sign=sig,defect_lower=str(excess),
                        Qdiff=list(map(str,pg['D'])),quaternion=list(map(str,pg['quat'])),
                        tangents=[list(map(str,t)) for t in pg['tangents']],normals=[list(map(str,t)) for t in pg['normals']]))
    axis=min(Bq*p-w for p,w in shape)
    return dict(exact_axis_margin_at_budget=str(axis),exact_axis_shapes_strict=axis>0,
        whole={key:dict(lower=str(z[0]),value=float(z[0]),span=z[1],subcell=z[2]) for key,z in worst.items()},
        all_signed_joint_frame_and_chord_rows_strict=axis>0 and all(z[0]>0 for z in worst.values()),
        physical_exclusions={key:v[1] for key,v in bad.items()})

def retained_donors(H):
    # Bounds established for this actual shoulder, disk and outward wide rim.
    # The translations use the same H as the two frozen mirror curves.
    f=F;s=f('0.24');split=f('.0175');R=ar(f('2.56'))/arb.pi()
    q0=ar(3).sqrt()*ar(split)/(4*R*R)
    qbound=(ar(f('.46'))+q0)/2  # symmetric cutoff <=1/2 up to its midpoint
    nsmall=ar(f('.823')*f('13.91'))*qbound*qbound
    offset=ar(f('1.114'))+nsmall*ar(s*split-split*split/2)+ar(f('2.43')*(s-split)**2/2)
    shoulder_sq=offset*offset+ar(s*s)
    core_length=ar(f('.22524'));kmax=ar(f('3.68'));S=ar(f('.35'))
    drop=(core_length*kmax).cos()/(2*S*S*kmax)
    # |X|^2-H^2 <= s^2(1-2H*drop+drop^2*s^2), with X_z>0.
    disk_factor=1-2*H*drop+drop**2*core_length**2
    def ruled_sq(t):return (ar(f('.226'))+ar(f('.856'))*t)**2+(H-ar(f('.065'))-ar(f('.532'))*t)**2
    smax=ar(f('.427'));delta=ar(f(1,1<<38))
    taper_sq=(ar(f('.2254'))+delta)**2+(H-ar(f('.065'))+delta)**2
    if not (nsmall<ar(f('.64')) and shoulder_sq<H**2 and H>core_length and disk_factor<0
        and taper_sq<H**2 and ar(f('.34')/f('.798'))<smax and H-ar(f('.077'))-ar(f('.648'))*smax>0
        and ruled_sq(ar(0))<H**2 and ruled_sq(smax)<H**2):
        raise ValueError('These retained-donor ball comparisons have insufficient strict slack')
    return dict(shoulder_radius_upper=str(shoulder_sq.sqrt().upper()),disk_squared_radius_minus_H_squared_over_s_squared_upper=str(disk_factor.upper()),
        taper_radius_upper=str(taper_sq.sqrt().upper()),ruled_radius_upper=str(max(ruled_sq(ar(0)).upper(),ruled_sq(smax).upper()).sqrt().upper()))


def main():
    import argparse,hashlib,json,time,traceback
    from pathlib import Path
    from flint import ctx
    ap=argparse.ArgumentParser()
    for name in ('config','parent','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',new_optimizations=0,new_cap_or_shoulder_solves=0,layers=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        files={}
        for item in cfg['files']:
            p=args.parent/item['name']
            with p.open('rb') as fp:
                if p.stat().st_size!=item['bytes'] or hashlib.file_digest(fp,'sha256').hexdigest()!=item['sha256']:
                    raise ValueError('A paid material or endpoint object changed')
            files[p.name]=p
        ctx.prec=cfg['operator']['precision']
        with np.load(files['new-material-radius-on-the-same-closed-spindle-mirrors.npz'],allow_pickle=False) as z:
            raw={k:z[k].copy() for k in z.files}
        ref=json.loads(files['new-physical-length-radius-on-fixed-curves.json'].read_bytes())
        H=P.fraction(raw['height']);doc['pole_height_exact']=str(H);doc['retained_donors']=retained_donors(ar(H))
        if len(ref['a'])!=103:raise ValueError('Unexpected radius coefficient count')
        save()
        for n in cfg['operator']['subdivisions']:
            if n<2:raise ValueError('Subdivisions must contain at least two equal cells')
            cells,diamlo,axis_hi,shape=enclosures(raw,ref,n)
            contained=bool(axis_hi<ar(H));low=max(2*H,data.down(diamlo));B=F(10)/low
            item=dict(subdivisions=n,whole_cells=len(cells),shape_control_rows=len(shape),axis_radius_upper=str(axis_hi),
                hard_diameter_lower=str(low),hard_diameter_upper=str(2*H) if contained else str(max((2*ar(H)).upper(),(2*axis_hi).upper())),
                hard_diameter_exact=str(2*H) if contained else None,curvature_budget=str(B))
            item['frame_tests']=inspect(cells,shape,B);doc['layers'].append(item);save()
            print('REGISTERED_HARD_FRAME',json.dumps(item,allow_nan=False),flush=True)
        doc['status']='completed';save()
    except Exception as exc:
        doc.update(status='failed',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
