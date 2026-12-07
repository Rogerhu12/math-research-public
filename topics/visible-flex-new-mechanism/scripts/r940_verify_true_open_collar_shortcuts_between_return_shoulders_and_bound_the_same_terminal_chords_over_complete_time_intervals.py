"""Directed true paths for new return-shoulder witnesses and across-phase chord lower bounds."""
import json,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.sparse import load_npz
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
import r940_verify_the_saved_short_path_across_the_actual_new_crown_with_directed_world_points_and_an_inner_roof_winding_number as old
import r940_certify_the_same_phase_material_and_unmarked_amplitudes_of_the_cropped_closed_rolling_spheres_from_two_real_return_stations as end
g=end.g;q=old.q
def total_l(obj,j,u):
    return sum(obj.lengths[:j])+q(u)*obj.lengths[j]
def station(obj,lf):
    j,u=obj.nearest_label(float(lf));p,t=obj.loc(j,u)
    # The chosen rational label need not equal the wanted absolute arc station.
    # Its true unit-speed arclength difference is an upper spatial error.
    er=abs(total_l(obj,j,u)-q(lf)).upper()
    return [b+(-er).union(er) for b in p]
def nodes(obj,tag,ell,w):
    pts=[];roofxy=[];lab=[]
    for k,(name,s,v) in enumerate(zip(tag,ell,w)):
        lf=F(float(s));vf=F(float(v))
        if name=='hard' or name=='mark' or k in (0,len(tag)-1):
            p=station(obj,lf);y=q(F(3,10)) if name=='hard' else q(vf)
            if k in (0,len(tag)-1):assert abs(float(y)-.30)<1.e-8
            X=[p[0],y,p[1]];label=['fixed',str(lf),str(y)]
        elif name=='roof':
            xy=[lf,vf];roofxy.append(xy);p,n=old.roof([q(z) for z in xy]);X=old.add(p,old.scale(old.R,n));label=['roof',str(lf),str(vf)]
        else:
            j,u=obj.nearest_label(s);c,t=obj.loc(j,u);xz=old.inner(c,t);p,n1=old.roof(xz)
            if name=='wall':
                y=q(vf)
                if not (y>=0 and y<p[1]):raise ArithmeticError(('wall height',k,str(y),str(p[1])))
                X=[c[0],y,c[1]];label=['wall',j,str(u),str(vf)]
            elif name=='fan':
                n0=[t[1],q(0),-t[0]];c0=sum(a*b for a,b in zip(n0,n1));phi=c0.acos();v0=old.scale(1/phi.sin(),old.diff(n1,old.scale(c0,n0)))
                frac=F(round(np.clip(v/old.nominal(phi),0,1)*10**8),10**8);theta=q(frac)*phi
                normal=old.add(old.scale(theta.cos(),n0),old.scale(theta.sin(),v0));X=old.add(p,old.scale(old.R,normal));label=['fan',j,str(u),str(frac)]
            else:raise KeyError(name)
        pts.append(X);lab.append(label)
    costs=[]
    for p,P in zip(pts[:-1],pts[1:]):
        c=old.length2(old.diff(p,P)).sqrt()+2*old.eps
        if not c<2*old.rr:raise ArithmeticError('BLW range')
        costs.append(2*old.rr*(c/(2*old.rr)).asin())
    return pts,roofxy,lab,costs
def xrange_pose(pose,lf):
    A,B,x,z,parts,turns,eta=pose
    LH=2*(g.CUT+g.END)+g.L;PER=LH+2*g.H
    if lf>=LH+g.H:v=PER-lf;sign=-1
    elif lf>=LH:v=lf-LH;sign=1
    else:raise ArithmeticError('new witness is not on return')
    s=q(0)
    for j,((a,b),(h,dx,dz)) in enumerate(zip(parts,turns)):
        if float((s+h).mid())>=float(v):
            m=F(round(np.clip(float(((q(v)-s)/h).mid()),0,1)*10**6),10**6)
            e=abs(q(v)-s-h*q(m)).upper()
            if m==0:d=q(0)
            elif m==1:d=dx
            else:d=end.partial(b-a,a,q(m),h,N=96)
            return sign*(x+d+(-e).union(e))
        s+=h;x+=dx
        if j<2:
            d=(A,B)[j]
            if float((s+d).mid())>=float(v):
                m=F(round(np.clip(float(((q(v)-s)/d).mid()),0,1)*10**6),10**6)
                e=abs(q(v)-s-d*q(m)).upper()
                return sign*(x+d*q(m)*b.cos()+(-e).union(e))
            x+=d*b.cos();s+=d
    raise ArithmeticError('return phase location')
def main(src,out):
    tic=time.perf_counter();ctx.prec=160
    A=load_npz(src/'new-all-circle-augmented-initial-BLW-graph.npz')
    allf=np.load(src/'all-circle-augmented-nodes.npz');u=np.load(src/'all-new-terminal-circles-and-upper-path-costs.npz')
    data=json.loads((src/'all-phase.json').read_text());obj=old.Longitude(F(261125,262144));labs=[];all_roof=[];wits=[]
    for tt in [.4,.5,.6,.76]:
        v=min(data,key=lambda z:abs(z['phase']-tt));assert v['kind']=='upper'
        fixed=[F(float(z)) for z in v['l']]
        if str(tt)+'_indices' in u.files:idx=u[str(tt)+'_indices']
        else:
            targets=allf['upper'][[v['i'],v['j']]];ds,pr=dijkstra(A,indices=targets[0],return_predecessors=True)
            path=[int(targets[1])]
            while path[-1]!=targets[0]:
                path.append(int(pr[path[-1]]))
                if path[-1]<0:raise ArithmeticError('broken retained graph')
            idx=np.array(path[::-1])
        pts,roof,lab,costs=nodes(obj,allf['part'][idx],allf['p1'][idx],allf['p2'][idx])
        all_roof.extend(roof);total=sum(costs)*((q(F(1000001,999999))).sqrt())
        term=old.Longitude(F(str(tt)));a,b=[station(term,l) for l in fixed];endchord=old.length2(old.diff(a,b)).sqrt()
        if not endchord>total:raise ArithmeticError(('strict endpoint margin',tt,str(endchord),str(total)))
        wits.append((fixed,total.upper()))
        output=dict(phase=tt,true_labels=list(map(str,fixed)),nodes=len(idx),path_upper=str((sum(costs)).upper()),common_ppm_upper=str(total.upper()),
             terminal_lower=str(endchord.lower()),gap_lower=str((endchord-total).lower()))
        labs.append(output)
        (out/f'directed-return-path-{tt}.json').write_text(json.dumps(dict(summary=output,source_labels=lab,xyz=[[str(x) for x in p] for p in pts],BLW=list(map(str,costs))))+'\n')
    polygon,cl,wind=old.boundary_cert(obj,sorted(set(map(tuple,all_roof))))
    # The x component alone suffices at many times; allow the clock to vary over
    # each entire parameter interval and use arc-Lipschitz to pay its label error.
    intervals=[];unknown=[];pending=[(F(1,50)+F(74,100)*i/100,F(1,50)+F(74,100)*(i+1)/100,0) for i in range(100)]
    final=F(19,25)
    while pending:
        lo,hi,d=pending.pop()
        pose=g.pose(lo,hi);passed=False
        for j,(labels,budget) in enumerate(wits[::-1]):
            a,b=[xrange_pose(pose,l) for l in labels];lb=abs(a-b).lower()-budget
            if lb>0:
                intervals.append([str(lo),str(hi),3-j,str(lb.lower())]);passed=True;break
        if not passed:
            if d<6:
                m=(lo+hi)/2;pending.extend([(lo,m,d+1),(m,hi,d+1)])
            else:unknown.append([str(lo),str(hi)])
    rec=dict(witnesses=labs,terminal_interval=[str(F(1,50)),str(final)],total_fixed_label_intervals=len(intervals),undecided_intervals=unknown,
        verified_width=str(sum(F(b)-F(a) for a,b,*_ in intervals)),true_roof_winding=wind,roof_polygons=polygon,roof_clearance=cl,
        minimum_interval_margin=str(min(float(arb(r[3]).lower()) for r in intervals)),seconds=time.perf_counter()-tic)
    (out/'all-directed-intervals.json').write_text(json.dumps(intervals)+'\n');(out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('DIRECTED_CROWN_ALL_RETURN_INTERVALS',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
