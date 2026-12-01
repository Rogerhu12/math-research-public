"""Enclose the actual projected position and its derivatives on every complementary chart."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import numpy as np

s=importlib.util.spec_from_file_location('original',Path(__file__).with_name('3f95_short_waist_d2_prefix_finite_cover.py'))
old=importlib.util.module_from_spec(s);s.loader.exec_module(old)
G,B,C,I,rat,tube,axis,diameter=old.G,old.B,old.C,old.I,old.rat,old.tube,old.axis,old.diameter
parent='f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d'

def read_graph(o):
    manifest=o.patch/'graph.json'
    tag=G.digest(manifest);m=json.loads(manifest.read_text())
    if (tag!=o.expected_entity or m['schema']!='R395-physical-cooriented-graph-v1'
        or (m.get('released_height') is None and m['parent'] not in (parent,'736d84bf8cd9d4679b2e3e9ed3578bb2f7092cc30c7fd5e282f2e4b5de34009f',
                               '2aec58b4b9396700e2b197b8b6dcb8cee49ee435533c1430e243745feeb626cf',
                               'fb1bba80dd27c668bad96d59d4ce2bdbd656a9efa2e314c1fc9578a660cc2c20'))
        or m['underlying_table']!=o.expected or m['retained']!=o.expected_band
        or m['configuration']!=['3/125','27/50','11/20','299/250','21/20']
        or m['phase_over_pi']!=['0','1/2'] or m['position_increment']!=G.digest(o.patch/'delta.f64le')
        or m['graph_source']!=G.digest(Path(__file__).with_name('3f95_short_waist_d2_cooriented_graph.cjs'))):
        raise ValueError('graph entity, position controls, or exact configuration changed')
    x,y,material=old.read(o)
    if 'released_height' in m:
        file=o.patch/'post_height.f64le'
        if m['released_height']!=G.digest(file) or len(m['parent'])!=64:
            raise ValueError('height field or physical parent identity changed')
        height=np.fromfile(file,dtype='<f8').reshape(179,3,41)
        free=m.get('inner_rim')=='reflection-native-2jet-v1'
        if not np.isfinite(height).all() or np.any(height[-1]) or (not free and np.any(height[0])):
            raise ValueError('height correction changes a clamped end')
        z=[height[:65],height[65:114],height[114:]]
        hs=[]
        for chart in z:
            cells=[]
            for row in chart:
                a=np.zeros((3,81,1));a[:,:41,0]=row;cells.append(I(a))
            hs.append(cells)
        if free:
            edge=hs[0][0];lo=edge.l.copy();hi=edge.h.copy()
            freq=np.r_[0,np.arange(1,41),np.arange(1,41)]
            even=(freq%2==0);odd=~even
            lo[0,even]=hi[0,even]=0.;lo[1,odd]=hi[1,odd]=0.
            exact=rat(Q(-400,391))*edge[1]
            lo[2,even]=exact.l[even];hi[2,even]=exact.h[even]
            hs[0][0]=I(lo,hi)
        factors=[I(1),rat(Q(25,4))*I(2).sqrt(),rat(Q(625,8))]
        for j,index,other in ((0,-1,0),(2,0,-1)):
            flat=hs[1][other];a=[flat[k]*factors[k] for k in range(3)]
            hs[j][index]=I(np.stack([p.l for p in a]),np.stack([p.h for p in a]))
        y=[[I(np.concatenate([p.l,z.l],axis=-1),np.concatenate([p.h,z.h],axis=-1))
            for p,z in zip(chart,heightchart)] for chart,heightchart in zip(y,hs)]
    return x,y,material,tag

def angular_nodes(bank,a,d):
    if d<2:return bank.eval(a,d)
    if d!=2:raise ValueError('unexpected angular derivative')
    freq=np.r_[0,np.arange(1,41),np.arange(1,41)][:,None]
    return bank.eval(a*I(-freq**2),0)

def graph_jets(tables,t,j,l,r):
    full=[list(G.at(poly,t)) for poly in tables]
    X=[row[:3] for row in full]
    mapped=graph_components(X,j,l,r)
    if len(full[0])==4:
        for out,row in zip(mapped,full):out[2]=out[2]+row[3]
    return mapped

def graph_components(X,j,l,r):
    if j==4:
        w,wt,wtt=I(1),I(0),I(0)
        F,Ft,Ftt=I(0),I(0),I(0)
    else:
        vl,vr=(1-r,1-l) if j==3 else (l,r)
        dv=-1 if j==3 else 1
        b=Q(11,20) if j==3 else Q(27,50);d=Q(9,200)
        if vl>=b:return X
        if vr>b or vl<d<vr:raise ArithmeticError('window or meridian breakpoint missed')
        v=G.S.box(vl,vr);a=v/rat(b);am=1-a
        # Forward and backward forms have the same mathematical value.
        w=(am*am*am)*(1+3*a+6*a.square())
        wt=-30*a.square()*am.square()*dv/rat(b)
        wtt=-60*a*am*(1-2*a)/rat(b*b)
        if vr<=d:
            z=v/rat(d);z2=z.square()
            F=rat(d*d)*z2*z2*z*(1-z+2*z2/7)
            Ft=rat(d)*z2*z2*(5-6*z+2*z2)*dv
            Ftt=z2*z*(20-30*z+12*z2)
        else:
            F=v.square()-rat(d)*v+rat(2*d*d/7)
            Ft=(2*v-rat(d))*dv
            Ftt=I(2)
    p,v,u,a,b,c=X
    def xy(x,y):return old.dots(x[:2],y[:2])
    k=rat(Q(3,125))
    # J3,J4,J5 are the lower charts, all with the same graph sign.
    target=[-rat(Q(299,250))+rat(Q(5,4))*F-k/2*(xy(p,p)-rat(Q(21,20)**2)),
            rat(Q(5,4))*Ft-k*xy(p,v),-k*xy(p,u),
            rat(Q(5,4))*Ftt-k*(xy(v,v)+xy(p,a)),
            -k*(xy(v,u)+xy(p,b)),-k*(xy(u,u)+xy(p,c))]
    if j==4:return [[row[0],row[1],z] for row,z in zip(X,target)]
    diff=[z-row[2] for row,z in zip(X,target)]
    dz=[w*diff[0],w*diff[1]+wt*diff[0],w*diff[2],
        w*diff[3]+2*wt*diff[1]+wtt*diff[0],w*diff[4]+wt*diff[2],w*diff[5]]
    return [[row[0],row[1],row[2]+z] for row,z in zip(X,dz)]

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
        z=-(rat(Q(299,250))+rat(Q(3,250))*(x.square()+y.square()-rat(Q(21,20)**2)))
        if c.l.shape[-1]==4:
            z=z+sum((c[k,3]*cos[(k*a)%12] for k in range(41)),I(0))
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
                ends.append(old.norm([u-v for u,v in zip(a,b)]).sqrt())
            d=ends[0]-ends[1]
            sep.append([max(0.,float(d.l),-float(d.h)),j,i])
    return max(sep)

def main(o):
    if o.angles<256 or o.angles%2 or o.split<1 or o.depth<0:raise ValueError('bad grid')
    xs,ys,material,tag=read_graph(o)
    tight='released_height' in json.loads((o.patch/'graph.json').read_text())
    bank=B.AngularBoxes(o.angles,40)
    normalizer=1-(G.N.M.E.PI*160/o.angles).square()/2
    if normalizer.l<=0:raise ValueError('angular coverage')
    goal=rat(o.goal);target=C.S.F.Bound();paid=Q();pending=[];count=0;worst=[np.inf,np.inf,np.inf,0,np.inf,np.inf,0]
    chord=marked_chord(xs,ys)
    if not chord[0]>0 or not material>diameter/20:
        raise ValueError('material or identifiable marker chord margin')
    expected_width=sum(row[-1]-row[0] for row in xs)
    identity=[tag,o.expected,o.expected_band,str(tube),str(diameter),str(o.goal),G.digest(__file__)]
    if tight:identity+=['normal-and-rotated-wall-v1',G.digest(old.__file__)]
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
        cell=graph_jets(geom_data,box,j,l,r)
        vals=old.geom([[q] for q in cell],I(0),marked,tight=tight)
        er,gr,de,dg=C.metric(target,j,l,r);em,gm,*_=C.metric(target,j,mid,mid)
        e,g,ed,gd,ec,gc=[I(z.l,z.h) for z in (er,gr,de,dg,em,gm)]
        w=G.S.box(l-mid,r-mid)
        _,V,U,A,BV,CU=graph_jets(grams,box,j,l,r)
        _,Vc,Uc,*_=graph_jets(grams,t,j,mid,mid)
        ee=(old.norm(Vc)-ec+w*(2*old.dots(V,A)-ed))/e
        gg=(old.norm(Uc)-gc+w*(2*old.dots(U,BV)-gd))/g
        ff=(old.dots(Vc,Uc)+w*(old.dots(A,U)+old.dots(V,BV)))/(e*g).sqrt()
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
        if j==3:boundaries.add(1-Q(11,20))
        if j==5:boundaries.add(Q(27,50))
        for i,(left,right) in enumerate(zip(axis_t,axis_t[1:])):
            if restart is not None and (j,i) not in restart:continue
            H=G.hermite(left,right,arr[i],arr[i+1]);width=right-left
            radial=lambda p:[(h+1)*v/rat(width) for h,v in enumerate(p[1:])]
            V=radial(H)
            polys=[(H,0),(V,0),(H,1),(radial(V),0),(V,1),(H,2)]
            geom_data=[[bank.eval(a,d) for a in poly] for poly,d in polys]
            grams=[[angular_nodes(bank.nodes,a,d) for a in poly] for poly,d in polys]
            pieces=[(left,right)] if restart is None else restart[j,i]
            for a,b in pieces:
                sub=sorted({a+(b-a)*h/o.split for h in range(o.split+1)}|{v for v in boundaries if a<v<b})
                for l,r in zip(sub,sub[1:]):cert(l,r,j,i,geom_data,grams,left,width,o.depth)
    total=sum(a[-1]-a[0] for a in xs)
    if paid+sum((Q(h)-Q(l) for _,_,l,h,*_ in pending),Q())!=total:raise ArithmeticError('domain partition')
    report={'entity':tag,'field':o.expected,'band':o.expected_band,'paid':str(paid),'total':str(total),'tests':count,
      'r':str(tube),'axis':str(axis),'diameter_budget':str(diameter),'goal':str(o.goal),'extrema':worst,'pending':pending,
      'material_lower':str(material),'marked_chord':chord,'identity':identity,
      'parent_receipt':G.digest(o.resume) if o.resume is not None else None,'source':G.digest(__file__)}
    o.out.write_text(json.dumps(report)+'\n')
    print(json.dumps({k:(len(v) if k=='pending' else v) for k,v in report.items()}),flush=True)
    if pending:raise SystemExit(1)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('patch',type=Path);p.add_argument('band',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected-entity',required=True);p.add_argument('--expected',required=True);p.add_argument('--expected-band',required=True)
    p.add_argument('--angles',type=int,default=4096);p.add_argument('--split',type=int,default=8)
    p.add_argument('--depth',type=int,default=2);p.add_argument('--goal',type=Q,default=Q(3,25))
    p.add_argument('--resume',type=Path)
    main(p.parse_args())
