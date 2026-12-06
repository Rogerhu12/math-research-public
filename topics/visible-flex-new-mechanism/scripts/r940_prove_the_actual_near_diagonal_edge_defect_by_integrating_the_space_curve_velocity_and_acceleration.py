"""Recover the remaining lower-edge boxes and retain the positive metric
denominator even over a broad scalar interval. A wide first quadrature
attempt does not discard independently verified finer interval sums."""
import collections
import hashlib
import json
import sys
import time
from pathlib import Path
from fractions import Fraction as Q
from flint import arb,ctx
from r940_resolve_the_remaining_lower_core_contacts_directly_from_the_chord_and_the_radial_slope import LowerOnly,square
from r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones import lower,dot
from r940_resume_only_the_remaining_lower_edge_self_pairs_using_integrated_radial_divided_differences import intersect,coalesce
from r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones import ar,root,Wide,step,finite


class Stable(LowerOnly):
    def raised(self,rho):
        rr=intersect(rho,ar('.14').union(ar('1.6')))
        y0,dp=self.sine(rr);st,ds=step((rr-self.start)/self.width)
        y=intersect(y0+self.height*st,arb(0).union(ar('.9')))
        cc2=intersect(1-square(y),ar('.1899').union(ar('1.001')))
        cc=intersect(root(cc2),ar('.435').union(ar('1.001')))
        # Endpoint products of correlated positive factors are valid and
        # cannot spuriously divide by zero when a scalar segment is wide.
        den=(cc.lower()*cc2.lower()).union(cc.upper()*cc2.upper())
        assert den>ar('.08')
        p=y/cc;pp=(dp+self.height*ds/self.width)/den
        if not finite(p) or not finite(pp):raise ArithmeticError('lost positive slope denominator')
        return y,cc,p,pp


class ScalarHeight(Stable):
    def raw_height(self,key):
        i,d,j,e=key
        u,p,rho,v,rp,fp,fr,tr=self.start_row(i,d);h,_=self.differences(j,e)
        q,r2,_=self.position(u+h)
        w=[b-a for a,b in zip(p,q)]
        # These two genuine scalar heights use the monotone physical
        # integral; its retained endpoint enclosure is sufficient away
        # from the diagonal. Near equal radii use the simultaneous
        # Lipschitz interval of the exact same difference.
        y,cc,slope,bend=self.raised(rho.union(r2))
        dr=r2-rho
        dz=intersect(self.floor_z(r2)-self.floor_z(rho),slope*dr)
        w.append(dz)
        g=sum(square(x) for x in w)-2*self.S*self.proj(w,fr)
        if not finite(g):raise Wide("direct true height nonfinite")
        return lower(g),"monotone-true-height"


class AngularJets(ScalarHeight):
    def jets(self,angle):
        P,r,tr=self.position(angle);c,s,c3,s3=tr
        v=[-self.ax*s+3*self.b*s3,self.ay*c+3*self.b*c3]
        a=[-self.ax*c+9*self.b*c3,-self.ay*s-9*self.b*s3]
        rp=dot(P,v)/r
        rpp=(square(v[0])+square(v[1])+dot(P,a)-square(rp))/r
        _,_,fp,fpp=self.raised(r)
        return v+[fp*rp],a+[fpp*square(rp)+fp*rpp]

    def angular(self,key,n):
        i,d,j,e=key;u,p,r,v,rp,fp,fr,tr=self.start_row(i,d)
        h,_=self.differences(j,e)
        s1=[arb(0) for k in range(3)];s2=s1.copy()
        for k in range(n):
            x=(u+h*ar(Q(k,n))).union(u+h*ar(Q(k+1,n)))
            vel,acc=self.jets(x);w=ar(Q(2*n-2*k-1,2*n*n))
            s1=[v+a/n for v,a in zip(s1,vel)]
            s2=[v+w*a for v,a in zip(s2,acc)]
        w,t,f,s,c=fr
        b=dot(s2,t);de=-dot(s2,w)*s+b*c
        # If the maximizing direction is an endpoint it has already been
        # proved globally empty, including both full limiting face normals.
        if b<=0 or de>=0:return 1.0,'existing-global-endpoint-ball'
        val=sum(square(x) for x in s1)-2*self.S*self.proj(s2,fr)
        return lower(val),'integrated-angular-jets'


def main(cfg,source,out):
    buf=Path(source).read_bytes();assert hashlib.sha256(buf).hexdigest()==cfg['parent_member_sha256']
    old=json.loads(buf);ctx.prec=cfg['precision'];obj=AngularJets(cfg)
    assert (obj.a-ar('.14'))/obj.T0<ar('.9')
    assert (obj.a-ar('.55'))/obj.T0+obj.height<ar('.9')
    need=Q(old['summary']['remaining_area']);orig=old['unresolved']+old['pending']
    cells=coalesce(tuple(row[:4]) for row in orig)
    def area(rows):return sum((Q(1,1<<(r[1]+r[3])) for r in rows),Q(0))
    assert area(cells)==need
    todo=collections.deque(cells);accepted=[];unresolved=[];tested=0
    why=collections.Counter();nevals=collections.Counter()
    out=Path(out);out.mkdir(parents=True,exist_ok=True);start=time.monotonic()
    probes=[];witness=None
    order=sorted(cells,key=lambda key:(key[1]+key[3],key))
    for key in order[::max(1,len(order)//256)][:256]:
        try:
            i,d,j,e=key;ref=(i*4096+2048,d+12,j*4096+2048,e+12)
            data=obj.point(*key)
            jets=[obj.angular(ref,1)[0],obj.angular(ref,8)[0],obj.angular(ref,32)[0]]
            probes.append([*key,*jets,*data])
            if data[1]<0:witness=probes[-1];break
        except Wide:pass
    print('PARENT_POINT_EXTREMA',len(probes),sorted(probes,key=lambda x:x[-1])[:6],flush=True)
    def checkpoint():
        paid=area(accepted);left=area(todo)+area(unresolved);assert paid+left==need
        result=dict(original_cells=len(orig),coalesced=len(cells),tested=tested,accepted=len(accepted),
           unresolved=len(unresolved),pending=len(todo),remaining_area=str(left),new_area=str(paid),complete_four_area=str(4-left),
           negative_witness=witness,wide=dict(why),evaluations=dict(nevals),unresolved_modes=dict(collections.Counter(r[-1] for r in unresolved)),
           minimum_certified_reported_gap=min((row[4] for row in accepted),default=None),elapsed=time.monotonic()-start)
        (out/'angular-integral.json').write_text(json.dumps(dict(summary=result,accepted=accepted,unresolved=unresolved,pending=list(todo),saved_point_diagnostics=probes),separators=(',',':'),allow_nan=False))
        print('POSITIVE_DENOMINATOR',json.dumps(result),flush=True)
    while todo and witness is None and tested<cfg['box_budget'] and time.monotonic()-start<cfg['seconds']:
        key=todo.popleft();i,d,j,e=key;tested+=1;gap=None;mode='unresolved'
        for n in (1,4,16,48):
            try:
                nevals[n]+=1;g,m=obj.angular(key,n)
                if gap is None or g>gap:gap=g;mode=m
                if g>0:break
            except Wide as exc:
                why[str(exc)]+=1
                if gap is None:mode=str(exc)
                continue
        if gap is not None and gap>0:accepted.append([*key,gap,mode])
        elif min(d,e)>=cfg['depth_stop']:
            unresolved.append([*key,gap,mode])
            if len(unresolved)<400:
                try:
                    lo,hi=obj.point(*key)
                    if hi<0:witness=[*key,lo,hi]
                except Wide:pass
        elif e<=d+1:todo.extend([(i,d,2*j,e+1),(i,d,2*j+1,e+1)])
        else:todo.extend([(2*i,d+1,j,e),(2*i+1,d+1,j,e)])
        if tested%20000==0:checkpoint()
    checkpoint()
    print('FINAL_EDGE_MEMBER_SHA',hashlib.sha256((out/'angular-integral.json').read_bytes()).hexdigest())


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2],sys.argv[3])
