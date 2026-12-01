"""Directed checks on a finite three-chart complement of an actual 216-piece waist."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

B=load('3f95_r262_d2_planar_band_normal_graph')
P,G=B.P,B.G
C=load('3f95_short_waist_native_complement_gram')
I,rat=P.I,P.rat
axis=Q(69,80)
tube=Q(3833,10000)
cap=1/tube
diameter=10*tube
anchor=Q(101,100)

def packed(row):
    k=row.shape[-1]-1
    c=np.zeros((3,2*k+1,3))
    c[:,:k+1,0]=row[0];c[:,:k+1,2]=row[2];c[:,k+1:,1]=row[1,:,1:]
    return I(c)

def read(o):
    h=json.loads((o.patch/'identity.json').read_text())
    raw=(o.patch/'pva.f64le').read_bytes()
    front,vs,b,mat=P.packet(o.band,o.expected_band)
    if (h['schema']!='R395-216-closed-complement-v1' or h['target']!=P.TARGET
        or h['root_prefix']!=front['sha256'] or hashlib.sha256(raw).hexdigest()!=h['sha256']
        or h['sha256']!=o.expected or h['width']!=41 or h['curved']!=64 or h['flat']!=48
        or h['seam_factors']!=['25 sqrt(2)/4','625/8','-400/391']):
        raise ValueError('finite closed surface identity')
    x=[[Q(v) for v in a] for a in h['knots']]
    if (list(map(len,x))!=[65,49,65] or [v[-1] for v in x]!=[1,1,vs[0]]
        or any(v[0]!=0 or any(t>=u for t,u in zip(v,v[1:])) for v in x)):
        raise ValueError('incomplete complementary domain')
    array=np.frombuffer(raw,'<f8').reshape(sum(map(len,x)),3,3,41)
    if not np.isfinite(array).all():raise ValueError('nonfinite field')
    rows=[array[:65],array[65:114],array[114:]]
    if not np.array_equal(rows[2][-1],b[0]):raise ValueError('altered actual band cut')
    y=[[packed(z) for z in a] for a in rows]
    # The mathematical entity is the literal coefficients with the three
    # stated exact-radius corrections. The common flat jet defines both sides.
    for j,idx,end in ((0,-1,0),(2,0,-1)):
        peg=y[1][end];f=[I(1),rat(Q(25,4))*I(2).sqrt(),rat(Q(625,8))]
        y[j][idx]=I(np.stack([(peg[i]*f[i]).l for i in range(3)]),np.stack([(peg[i]*f[i]).h for i in range(3)]))
    a=y[0][0];lo=a.l.copy();hi=a.h.copy()
    order=np.r_[0,np.arange(1,41),np.arange(1,41)]
    odd=order%2==1
    lo[0,~odd]=hi[0,~odd]=0;lo[1,odd]=hi[1,odd]=0
    v=rat(Q(-400,391))*a[1]
    lo[2,~odd]=v.l[~odd];hi[2,~odd]=v.h[~odd]
    y[0][0]=I(lo,hi)
    return x,y,mat

def sym(r):
    return I(-np.asarray(r.h),r.h)

def norm(x):
    return sum((z.square() for z in x),I(0))

def dots(x,y):
    return sum((z*w for z,w in zip(x,y)),I(0))

def marker_bounds(X):
    # In the plane f=q^g(1-q)^6. Hessian eigenvalues are
    # (2a/r0^2)f' and (2a/r0^2)(f'+2qf'').
    amp=Q(1,10**7);r0=Q(3,1000);r=Q(1013,1000)
    f1=Q(4,3)+6*Q(5**5,6**6)
    f2=Q(20,9)+38*Q(5**5,6**6)+60*Q(16,729)
    grad=2*amp*f1/r0
    hess=2*amp*f2/r0**2
    dr=Q(3,25)
    caps=[amp,dr*grad,r*grad,dr**2*hess,dr*(r*hess+grad),r*r*hess+r*grad]
    return [[x[0],x[1],x[2]+sym(rat(z))] for x,z in zip(X,caps)]

def tightened_wall(v,u,acc,n,E,F,GG,forms):
    # The constant tangential subtractions may vary between interval cells.
    # On the actual surface their dot products with the actual unit normal vanish.
    mid=lambda x:(x.l+x.h)/2
    vv=np.stack([mid(x) for x in v]);uu=np.stack([mid(x) for x in u])
    e=(vv*vv).sum(axis=0);f=(vv*uu).sum(axis=0);g=(uu*uu).sum(axis=0);det=e*g-f*f
    fixed=[]
    for a,original in zip(acc,forms):
        aa=np.stack([mid(x) for x in a]);av=(aa*vv).sum(axis=0);au=(aa*uu).sum(axis=0)
        p=np.divide(g*av-f*au,det,out=np.zeros_like(det),where=det>1e-24)
        q=np.divide(e*au-f*av,det,out=np.zeros_like(det),where=det>1e-24)
        p=I(p);q=I(q);new=dots(n,[x-p*y-q*z for x,y,z in zip(a,v,u)])
        lo=np.maximum(new.l,original.l);hi=np.minimum(new.h,original.h)
        if np.any(lo>hi):raise ArithmeticError('inconsistent normal projections')
        fixed.append(I(lo,hi))
    L,M,N=fixed
    lower=np.full_like(E.l,np.inf)
    for sig in (-1,1):
        aa=rat(cap)*E+sig*L;bb=rat(cap)*F+sig*M;cc=rat(cap)*GG+sig*N
        direct=np.minimum(aa.l,(aa*cc-bb.square()).l)
        theta=.5*np.arctan2(2*mid(bb),mid(aa)-mid(cc))
        c=I(np.cos(theta));s=I(np.sin(theta));cs=c*s;c2=c.square();s2=s.square()
        if np.any((c2+s2).l<=0):raise ArithmeticError('singular test directions')
        x=c2*aa+2*cs*bb+s2*cc;y=s2*aa-2*cs*bb+c2*cc
        off=cs*(cc-aa)+(c2-s2)*bb
        det2=x*y-off.square()
        rotated=np.minimum(np.maximum(x.l,y.l),det2.l)
        lower=np.minimum(lower,np.maximum(direct,rotated))
    return lower

def geom(table,t,mark,tight=False):
    X=[list(G.at(a,t)) for a in table]
    if mark:X=marker_bounds(X)
    p,v,u,a,b,c=X
    w=P.cross(v,u);nn=norm(w)
    if float(np.min(nn.l))<=0:return None
    root=nn.sqrt();n=[-x/root for x in w]
    E,F,GG=norm(v),dots(v,u),norm(u)
    L,M,N=[dots(n,z) for z in (a,b,c)]
    tests=[]
    for sign in (-1,1):
        e=rat(cap)*E+sign*L;f=rat(cap)*F+sign*M;g=rat(cap)*GG+sign*N
        tests.append(np.minimum(e.l,(e*g-f.square()).l))
    wall=np.minimum(*tests);miss=wall<=0
    if tight and np.any(miss):
        part=lambda a:[q[miss] for q in a]
        refined=tightened_wall(part(v),part(u),[part(z) for z in (a,b,c)],part(n),
                               E[miss],F[miss],GG[miss],part((L,M,N)))
        wall[miss]=np.maximum(wall[miss],refined)
    kmin=float(np.min(wall))
    radius=norm(p[:2]).sqrt()
    # Complement cannot contribute a preimage of the positive equatorial ray.
    # Both the upper and the lower reflected material charts are included.
    z_or_inside=np.maximum(np.maximum(p[2].l,-p[2].h),(rat(axis)-radius).l)
    center=dots(p,n);dot=dots(p[:2],n[:2]);n2=norm(n[:2])
    base=center-rat(axis)*dot/radius
    rlo=radius-rat(tube)
    if rlo.l.min()<=0:return None
    J=p[0]*n[1]-p[1]*n[0]
    money=rat(axis)*J.square()/(rlo*rlo*rlo)
    neg=base-rat(tube)
    pos=base-rat(tube)*I(np.maximum(0.,money.h-1)+1e-14*(1+money.h))
    good=np.minimum(neg.l,pos.l)
    # C'(s)=1-axis*J^2/rho(s)^3 <= 1 gives C(s)>=base-r for
    # negative s. On positive s use the derivative bound, and the actual
    # closed-offset intervals whenever this simple estimate loses its sign.
    active=good<=0
    if np.any(active):
        pending=np.asarray(neg.l)[active].copy()
        for j in range(32):
            sl=G.S.box(tube*j/32,tube*(j+1)/32)
            rho=norm([p[i][active]+sl*n[i][active] for i in (0,1)]).sqrt()
            if rho.l.min()<=0:pending[:]=-np.inf;break
            test=center[active]+sl-rat(axis)*(dot[active]+sl*n2[active])/rho
            pending=np.minimum(pending,test.l)
        good[active]=np.maximum(good[active],pending)
    lo=float(good.min())
    return [kmin,lo,float(radius.l.min()),float((2*norm(p).sqrt()).h.max()),
            float(z_or_inside.min()),float(np.min(np.maximum(n[2].l,-n[2].h))) if mark else 1.]

def marked_chord(xs,ys):
    t=Q(1,12)
    axis_t=xs[1];rows=ys[1]
    i=next(i for i,(l,r) in enumerate(zip(axis_t,axis_t[1:])) if l<=t<=r)
    l,r=axis_t[i:i+2]
    c=G.at(G.hermite(l,r,rows[i],rows[i+1]),rat((t-l)/(r-l)))
    half=rat(Q(1,2));root3=I(3).sqrt()*half
    cos=[I(1),root3,half,I(0),-half,-root3,I(-1),-root3,-half,I(0),half,root3]
    sin=[cos[(3-i)%12] for i in range(12)]
    def point(index,upper,h):
        a=(index+(6 if upper else 0)-h)%12
        x=sum((c[k,0]*cos[(k*a)%12] for k in range(41)),I(0))
        z=sum((c[k,2]*cos[(k*a)%12] for k in range(41)),I(0))
        y=sum((c[40+k,1]*sin[(k*a)%12] for k in range(1,41)),I(0))
        return [-x,-y,-z] if upper else [x,y,z]
    # All four marks vanish at their own centers. The final common world rotation
    # preserves these chord lengths. Three centers are on J1, one on J4.
    sites=[(0,True),(4,True),(8,True),(0,False)]
    sep=[]
    for i in range(4):
        for j in range(i):
            ends=[]
            for h in (0,3):
                a,b=point(*sites[i],h),point(*sites[j],h)
                ends.append(norm([u-v for u,v in zip(a,b)]).sqrt())
            d=ends[0]-ends[1]
            sep.append([max(0.,float(d.l),-float(d.h)),j,i])
    return max(sep)

def main(o):
    if o.angles<256 or o.angles%2 or o.split<1 or o.depth<0:raise ValueError('bad grid')
    xs,ys,material=read(o)
    bank=B.AngularBoxes(o.angles,40)
    normalizer=1-(G.N.M.E.PI*80/o.angles).square()/2
    if normalizer.l<=0:raise ValueError('angular coverage')
    goal=rat(o.goal);target=C.S.F.Bound();paid=Q();pending=[];count=0;worst=[np.inf,np.inf,np.inf,0,np.inf,np.inf,0]
    chord=marked_chord(xs,ys)
    if not chord[0]>0 or not material>diameter/20:
        raise ValueError('material or identifiable marker chord margin')
    expected_width=sum(row[-1]-row[0] for row in xs)
    identity=[o.expected,o.expected_band,str(tube),str(diameter),str(o.goal),G.digest(__file__)]
    restart=None
    if o.resume is not None:
        saved=json.loads(o.resume.read_text())
        if saved['identity']!=identity or Q(saved['total'])!=expected_width or not saved['pending']:
            raise ValueError('frontier identity or source differs')
        paid=Q(saved['paid'])
        worst=saved['extrema']
        if not 0<=paid<expected_width or len(worst)!=7 or (paid and not np.isfinite(worst).all()):
            raise ValueError('prior paid mass or extrema')
        restart={}
        for j,i,l,r,*_ in saved['pending']:
            if j not in (3,4,5) or not 0<=i<len(xs[j-3])-1:raise ValueError('unknown native interval')
            l,r=Q(l),Q(r)
            if not xs[j-3][i]<=l<r<=xs[j-3][i+1]:raise ValueError('old leaf outside native piece')
            restart.setdefault((j,i),[]).append((l,r))
        for pieces in restart.values():
            pieces.sort()
            if any(a[1]>b[0] for a,b in zip(pieces,pieces[1:])):raise ValueError('overlapping leaves')
        if paid+sum((r-l for pieces in restart.values() for l,r in pieces),Q())!=expected_width:
            raise ValueError('prior mass is incomplete')
    def cert(l,r,j,i,geom_data,grams,left,width,depth):
        nonlocal paid,count
        count+=1
        mid=(l+r)/2;t=rat((mid-left)/width);box=G.S.box((l-left)/width,(r-left)/width)
        marked=j==4 and l<Q(13,120) and r>Q(7,120)
        vals=geom(geom_data,box,marked)
        er,gr,de,dg=C.metric(target,j,l,r);em,gm,*_=C.metric(target,j,mid,mid)
        e,g,ed,gd,ec,gc=[I(z.l,z.h) for z in (er,gr,de,dg,em,gm)]
        w=G.S.box(l-mid,r-mid)
        E,F,GG,dE,dF,dG=grams
        ee=(G.at(E,t)-ec+w*(G.at(dE,box)-ed))/e
        gg=(G.at(GG,t)-gc+w*(G.at(dG,box)-gd))/g
        ff=(G.at(F,t)+w*G.at(dF,box))/(e*g).sqrt()
        op=float((((ee+gg).square().sqrt()+((ee-gg).square()+4*ff.square()).sqrt())/(2*normalizer)).h.max())
        if marked:
            grad=rat(Q(2,10**7)/Q(3,1000)*(Q(4,3)+6*Q(5**5,6**6)))
            op=float((I(op)+2*(1+I(op)).sqrt()*grad).h)
        if (vals is not None and np.isfinite(vals+[op]).all() and vals[0]>0 and vals[1]>0 and vals[2]>tube
            and vals[3]<float(rat(diameter).l) and vals[4]>0 and vals[5]>0 and op<float(goal.l)):
            paid+=r-l
            for k,val in enumerate(vals+[op]):worst[k]=(max if k in (3,6) else min)(worst[k],val)
        elif depth:
            cert(l,mid,j,i,geom_data,grams,left,width,depth-1)
            cert(mid,r,j,i,geom_data,grams,left,width,depth-1)
        else:pending.append([j,i,str(l),str(r),vals,op])
    for z,j in enumerate((3,4,5)):
        axis_t=xs[z];arr=ys[z]
        boundaries=({1-C.S.d} if j==3 else {Q(1,6),Q(7,120),Q(13,120)} if j==4
                    else {C.S.d}|{v for a,b,*_ in target.pieces for v in (a,b)})
        for i,(left,right) in enumerate(zip(axis_t,axis_t[1:])):
            if restart is not None and (j,i) not in restart:continue
            H=G.hermite(left,right,arr[i],arr[i+1]);width=right-left
            radial=lambda p:[(h+1)*v/rat(width) for h,v in enumerate(p[1:])]
            V=radial(H)
            polys=[(H,0),(V,0),(H,1),(radial(V),0),(V,1),(H,2)]
            geom_data=[[bank.eval(a,d) for a in poly] for poly,d in polys]
            v=[bank.nodes.eval(a,0) for a in V];u=[bank.nodes.eval(a,1) for a in H]
            vals=[G.product(v,v),G.product(v,u),G.product(u,u)]
            grams=vals+list(map(radial,vals))
            pieces=[(left,right)] if restart is None else restart[j,i]
            for a,b in pieces:
                sub=sorted({a+(b-a)*h/o.split for h in range(o.split+1)}|{v for v in boundaries if a<v<b})
                for l,r in zip(sub,sub[1:]):cert(l,r,j,i,geom_data,grams,left,width,o.depth)
    total=sum(a[-1]-a[0] for a in xs)
    if paid+sum((Q(h)-Q(l) for _,_,l,h,*_ in pending),Q())!=total:raise ArithmeticError('domain partition')
    report={'field':o.expected,'band':o.expected_band,'paid':str(paid),'total':str(total),'tests':count,
      'r':str(tube),'axis':str(axis),'diameter_budget':str(diameter),'goal':str(o.goal),'extrema':worst,'pending':pending,
      'material_lower':str(material),'marked_chord':chord,'identity':identity,
      'parent_receipt':G.digest(o.resume) if o.resume is not None else None,'source':G.digest(__file__)}
    o.out.write_text(json.dumps(report)+'\n')
    print(json.dumps({k:(len(v) if k=='pending' else v) for k,v in report.items()}),flush=True)
    if pending:raise SystemExit(1)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('patch',type=Path);p.add_argument('band',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--expected-band',required=True)
    p.add_argument('--angles',type=int,default=4096);p.add_argument('--split',type=int,default=8)
    p.add_argument('--depth',type=int,default=2);p.add_argument('--goal',type=Q,default=Q(3,25))
    p.add_argument('--resume',type=Path)
    main(p.parse_args())
