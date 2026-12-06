"""Reduce remaining short ordered chords to one-dimensional actual edge arcs."""
import json
import hashlib
import time
import sys
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx
from r940_prove_the_actual_near_diagonal_edge_defect_by_integrating_the_space_curve_velocity_and_acceleration import AngularJets
from r940_resolve_the_remaining_lower_core_contacts_directly_from_the_chord_and_the_radial_slope import square
from r940_resume_only_the_remaining_lower_edge_self_pairs_using_integrated_radial_divided_differences import coalesce,intersect
from r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones import ar,root,dot,angles,Wide,upper,lower


class Near(AngularJets):
    @lru_cache(maxsize=200000)
    def arc(self,k,d):
        m=1<<d;u=2*self.pi*ar(Q(k,m)).union(ar(Q(k+1,m)))
        P,rho,tr=self.position(u);c,s,c3,s3=tr
        v=[-self.ax*s+3*self.b*s3,self.ay*c+3*self.b*c3]
        vel,acc=self.jets(u)
        ph=root(square(v[0])+square(v[1]))
        if not ph>0:raise Wide("angular arc planar velocity")
        w=[v[1]/ph,-v[0]/ph,arb(0)];y,cc,_,_=self.raised(rho)
        f=[y*P[0]/rho,y*P[1]/rho,-cc]
        co=intersect(dot(w,f),(-ar('.9')).union(ar('.9')))
        si=root(1-square(co))
        t=[(f[k]-co*w[k])/si for k in range(3)]
        a=dot(w,acc);b=dot(t,acc);de=-a*si+b*co
        speed2=sum(square(x) for x in vel)
        interior=(b>=0 and de<=0)
        maxsquared=square(a)+square(b)
        direct=square(speed2)-square(self.S)*maxsquared
        # Interior means that the actual complete cone normal bound also
        # bounds both signs of every normal in the entire normal plane.
        mode='actual-cone-curvature' if interior else ('absolute-space-curvature' if direct>0 else 'endpoint-arcs-needed')
        return mode,acc

    def test(self,key,d):
        i,du,j,dh=key
        xl,xr=angles(i,du);yl,yr=angles(j,dh)
        hl,hr=yl-Q(1,2),yr-Q(1,2)
        if max(abs(hl),abs(hr))>Q(1,20):return None,'not-short'
        xl=xl/4+min(Q(0),hl);xr=xr/4+max(Q(0),hr)
        n=1<<d;lo=int((xl*n).__floor__());hi=int((xr*n).__ceil__())
        normal=self.start_row(i,du)[6];w,t,f,s,c=normal
        # All source normals and the true segment of target accelerations.
        full=True;first=True;last=True
        for k in range(lo,hi):
            try:mode,A=self.arc(k%max(n,1),d)
            except Wide:return None,'wide-arc'
            full=full and mode!='endpoint-arcs-needed'
            aa=dot(w,A);bb=dot(t,A)
            first=first and bb<=0
            last=last and (-aa*s+bb*c)>=0
            if not(full or first or last):return None,'mixed'
        if full:return [lo,hi,d],'short-curve-comparison'
        if first:return [lo,hi,d],'whole-arc-first-endpoint'
        if last:return [lo,hi,d],'whole-arc-last-endpoint'
        return None,'mixed'


def main(c,file,out):
    ctx.prec=c['precision'];obj=Near(c)
    assert (obj.ax+3*obj.b)/root(ar('.19'))<5*obj.S
    assert obj.S<2*obj.R
    payload=Path(file).read_bytes();assert hashlib.sha256(payload).hexdigest()==c['parent_member_sha256']
    old=json.loads(payload);need=Q(old['summary']['remaining_area'])
    def area(rows):return sum((Q(1,1<<(x[1]+x[3])) for x in rows),Q(0))
    parents=coalesce(tuple(r[:4]) for r in old['unresolved']+old['pending'])
    assert area(parents)==need
    start=time.monotonic();rows=[];left=[];new=0
    stack=list(parents);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    while stack and new<c['box_budget'] and time.monotonic()-start<c['seconds']:
        key=stack.pop();i,d,j,e=key;new+=1;good=None;mode='untested'
        for depth in (9,12,15,18):
            good,mode=obj.test(key,depth)
            if good is not None:break
            if mode=='not-short':break
        if good is not None:rows.append([*key,*good,mode]);continue
        if mode=='not-short' or min(d,e)>=c['depth_stop']:left.append([*key,mode]);continue
        if e<=d+1:stack.extend([(i,d,2*j,e+1),(i,d,2*j+1,e+1)])
        else:stack.extend([(2*i,d+1,j,e),(2*i+1,d+1,j,e)])
    a=area(rows);rest=area(left)+area(stack);assert a+rest==need
    result=dict(parents=len(parents),tested=new,accepted=len(rows),unresolved=len(left),pending=len(stack),remaining_area=str(rest),new_area=str(a),complete_four_area=str(4-rest),arc_cache=str(obj.arc.cache_info()),elapsed=time.monotonic()-start)
    (out/'short-arcs.json').write_text(json.dumps(dict(summary=result,accepted=rows,unresolved=left,pending=stack),separators=(',',':'),allow_nan=False))
    print('ACTUAL_CURVE_SHORT_ARCS',json.dumps(result),flush=True)
    print('ACTUAL_SHORT_ARC_MEMBER',hashlib.sha256((out/'short-arcs.json').read_bytes()).hexdigest())


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2],sys.argv[3])
