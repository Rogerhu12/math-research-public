"""Certified hard-collar upper envelope over every material longitude and all later phases."""
import json,sys,time
from pathlib import Path
from fractions import Fraction as F
from flint import arb,ctx
from r940_enclose_the_last_thirteen_time_boxes_of_the_return_witness_and_certify_one_jointly_short_vector_placement_on_every_frozen_edge import Longitude,RangedLongitude,q,length2,diff
from r940_verify_the_saved_short_path_across_the_actual_new_crown_with_directed_world_points_and_an_inner_roof_winding_number import LC,L,H
INIT=F(261125,262144);MIDDLE=(2*LC+L)/2;END=2*LC+L+H
def jet(curve,s):
    j,u=curve.nearest_label(float(s));x,t=curve.loc(j,u)
    er=abs(sum(curve.lengths[:j])+q(u)*curve.lengths[j]-q(s)).upper()
    box=(-er).union(er)
    return [b+box for b in x],[b+box for b in t]
def normup(vec):return sum(abs(x).upper()**2 for x in vec).sqrt().upper()
def single(sl,sh,shift,floor,zero,c0):
    body=RangedLongitude(q(sl).union(q(sh)));stack=[(MIDDLE+(END-MIDDLE)*i/12,MIDDLE+(END-MIDDLE)*(i+1)/12,0) for i in range(12)]
    cells=0;worst=arb(0)
    while stack:
        lo,hi,dep=stack.pop();s=(lo+hi)/2;w=q((hi-lo)/2)
        if s not in c0:c0[s]=jet(zero,s)
        x0,t0=c0[s];x,t=jet(body,s)
        d=diff(x,x0);d[1]-=q(shift);v=diff(t,t0);dn=normup(d);vn=normup(v)
        # Both unit-speed curves have |acceleration|<=1. The sum of two Taylor
        # remainders is at most w^2. Keep the signed first-order cross term.
        upper=length2(d).upper()+2*abs(sum(a*b for a,b in zip(d,v))).upper()*w+2*dn*w*w+(vn*w+w*w)**2
        if upper<q(floor)**2:
            worst=max(worst,upper);cells+=1;continue
        if dn>=q(floor) or dep>=14:return False,cells,s,str(dn)
        m=(lo+hi)/2;stack.extend([(lo,m,dep+1),(m,hi,dep+1)])
    return True,cells,None,str(worst.sqrt().upper())
def upper_case(t0,tmax,shift,D,out,name):
    body=Longitude(INIT);c0={};cells=[];open_windows=[];steps=0;tic=time.perf_counter()
    # Shrink time boxes near the crossing. Large later-phase windows are split only
    # when the interval image and its unit-speed Taylor envelope require it.
    cuts=sorted(set([t0,tmax]+[F(s) for s in ('.8171','.8172','.8174','.818','.819','.82095','.821','.8211','.82125','.8215','.822','.824','.828','.835','.85','.88','.92','.96','.98','.99') if t0<F(s)<tmax]))
    pend=[(i,j,0) for i,j in zip(cuts,cuts[1:])][::-1]
    while pend:
        a,b,dep=pend.pop();ok,n,s,up=single(a,b,shift,3*D/10,body,c0);steps+=1
        if not ok and (steps<4 or (dep>17 and steps%201==0)):print('MATERIAL_TIME_PROBE',name,str(a),str(b),str(s),up,flush=True)
        if ok:cells.append([str(a),str(b),n,up])
        elif dep>=22 or time.perf_counter()-tic>140:
            open_windows.append([str(a),str(b),str(s),up])
            if time.perf_counter()-tic>140:
                open_windows.extend([[str(x),str(y),'unvisited',''] for x,y,_ in pend]);break
        else:
            m=(a+b)/2;pend.extend([(m,b,dep+1),(a,m,dep+1)])
        if steps%100==0:print('HARD_UPPER_PROGRESS',name,steps,len(cells),len(pend),float(b),flush=True)
    (out/(name+'-all-lambda-material-boxes.json')).write_text(json.dumps(dict(covered=cells,open=open_windows,shift=str(shift),t0=str(t0),Dlower=str(D)))+'\n')
    return dict(t0=str(t0),end=str(tmax),time_cells=len(cells),full_material_checks=sum(r[2] for r in cells),open=len(open_windows),
        covered_width=str(sum(F(r[1])-F(r[0]) for r in cells)),unresolved_width=str(sum(F(r[1])-F(r[0]) for r in open_windows)),
        maximum_over_certified_regions=max((float(arb(r[3]).upper()) for r in cells),default=None),required=float(3*D/10),seconds=time.perf_counter()-tic)
def lower_case(t,s,R):
    a=jet(Longitude(INIT),s)[0];b=jet(Longitude(t),s)[0]
    ans=abs(b[0]-a[0]).lower();D=2*(q(R)+q(F(499,500)))+q(F(4,10**18))
    return dict(phase=str(t),material_arclength=str(s),marked_lower=str(ans),threshold=str(3*D/10),margin=str((ans-3*D/10).lower()))
def main(out):
    ctx.prec=148;l1=F(8513972738542715,562949953421312);l2=F(2155319649440587,70368744177664)
    low=[]
    print('HARD_LATE_LOWER',json.dumps(low),flush=True)
    # Dlower uses either true pole pair. The reduced S has the identical strictly
    # interior pole foot. Its full reach and intermediate surface construction are separate.
    u=[];old=upper_case(F('.825'),F('.83'),F('.18'),F('9.977999999999'),out,'initial-S3991');u.append(old)
    print('HARD_OLD_UPPER',json.dumps(old),flush=True)
    new=upper_case(F('.83'),INIT,F('.185'),F('9.835999999999'),out,'candidate-S3920');u.append(new)
    rep=dict(lower=low,upper=u,scope='Upper bounds only the fixed cylindrical material collar, via one explicit ambient translation. The unconstrained cap may produce other marked displacements.')
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n');print('HARD_LATE_RANGE_RETURN',json.dumps(rep),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
