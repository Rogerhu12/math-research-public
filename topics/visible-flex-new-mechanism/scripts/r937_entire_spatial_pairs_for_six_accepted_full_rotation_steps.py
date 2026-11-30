"""Continuous mixed-pair and held witness bounds for the actual six accepted wide-join controls."""
import argparse,hashlib,io,json,zipfile
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import hull,interval,wave
from r937_terminal_strip_as_six_physical_boundary_values import EndCap,CUT,rate
from r937_repair_the_actual_bvp_contact_and_curvature import read_current
from r937_continue_real_contact_and_fold_with_time_eliminated import recover
from r937_prove_the_actual_held_waist_motion_against_every_opposite_material_point import prove
from r937_entire_spatial_displacement_and_mixed_reach_for_actual_accepted_shape import (
    T,END,START,SPAN,W,ONE,ZERO,sub,cut,unit,mul,add,times,radial_polys,controls,gap)


def exact(x):return Q.from_float(float(x))


def cap_bound(cap):
    # Upper bound the actual published finite Hermite primitive at every radius in its support.
    # Its individual coefficients are the real binary numbers of this finite reconstruction.
    x=tuple(map(exact,cap.shift.x))
    if x[0]!=W or x[-1]!=2*W:raise ValueError('different canonical strip endpoints')
    peak=Q(0)
    for i,(lo,hi) in enumerate(zip(x[:-1],x[1:],strict=True)):
        h=hi-lo;c=list(map(exact,cap.shift.c[:,i]));c[-1]-=exact(cap.origin)
        peak=max(peak,sum(abs(v)*h**j for j,v in enumerate(c[::-1])))
    peak=max(peak,abs(exact(cap.edge))+W*abs(exact(cap.edge1))+W**2*abs(exact(cap.edge2))/2)
    # There is a globally C² reconstruction with these same registered finite jet data.
    # Integrate the exact cubic Hermite speed, whose endpoints are the actual binary
    # nodal value/derivative inputs to EndCap. This also encloses SciPy's piecewise
    # rounded derivatives independently; continuity of individually rounded coefficients
    # is not required for the C² assertion about the nodal reconstruction.
    vals,ders=rate(cap.w)
    vals[0]=0.;ders[0]=0.
    nodal=tuple(map(exact,vals));slopes=tuple(map(exact,ders))
    position=Q(0);nodal_peak=Q(0);speed_bound=Q(0)
    for i,(lo,hi) in enumerate(zip(x[:-1],x[1:],strict=True)):
        h=hi-lo
        v=(nodal[i],nodal[i]+h*slopes[i]/3,nodal[i+1]-h*slopes[i+1]/3,nodal[i+1])
        primitive=[position]
        for vi in v:primitive.append(primitive[-1]+h*vi/4)
        position=primitive[-1]
        nodal_peak=max(nodal_peak,*map(abs,primitive));speed_bound=max(speed_bound,*map(abs,v))
    nodal_peak=max(nodal_peak,abs(position)+W*abs(nodal[-1])+W**2*abs(slopes[-1])/2)
    speed_bound=max(speed_bound,abs(nodal[-1])+W*abs(slopes[-1]))
    peak=max(peak,nodal_peak)
    # For w<=3a, c=(2-w)^(1/3)>=1, z'<=-1+w/3 and f>=1-2w^3.
    # Thus r'>=.02 f^3(1-w/3)>.019, and |Z'|<=.06 w^2.  With v=-Z'/r',
    # |H-top|<=.02 w^3+.105 v^2/2, including the clipped-septic height blend.
    w=3*W
    rw=Q(1,50)*(1-2*w**3)**3*(1-w/3)
    if rw<=Q(19,1000):raise ArithmeticError('missing meridional derivative lower bound')
    v=Q(6,100)*w*w/rw;height=Q(2,100)*w**3+Q(105,1000)*v*v/2
    # On this whole high band the exact fold of the horizontal plane is an isometry;
    # a radial input change costs at most its length, and a separate vertical change
    # costs at most |delta H|. The physical blend takes values in [0,1].
    return peak+height,dict(finite_radius_surplus_bound=str(peak),vertical_displacement_bound=str(height),
                            canonical_nodal_surplus_bound=str(nodal_peak),canonical_nodal_speed_bound=str(speed_bound),
                            canonical_nodal_end_primitive=str(position),number_of_true_hermite_intervals=len(x)-1)


def six(path,knots,modes):
    v=path.read_bytes()
    if len(v)!=101805 or hashlib.sha256(v).hexdigest()!='4a13b239943f119929fded62190999b2538d017fc75c8f2d985489cee6edde4c':
        raise ValueError('different official full-rotation contact artifact')
    with zipfile.ZipFile(io.BytesIO(v)) as f:
        allnames=f.namelist();summ=[p for p in allnames if p.rsplit('/',1)[-1]=='summary.json']
        depth=min(p.count('/') for p in summ);path,=[p for p in summ if p.count('/')==depth]
        s=f.read(path)
        if hashlib.sha256(s).hexdigest()!='fba8ca1276e59153e0afec7ab19f5ab630292953889434a2c62897a7c4f4c056':
            raise ValueError('different natural swept endpoint')
        z=json.loads(s);branch='wide_physical_join_to_exact_2a_data';r=z['branches'][branch]
        if z['error'] or not z['complete'] or not r['complete'] or sum(t['chosen'] is not None for t in r['steps'])!=6:
            raise ValueError('missing chosen physical updates')
        file,=[n for n in allnames if n.endswith(branch+'/final-swept-physical.npz')]
        raw=f.read(file)
        with np.load(io.BytesIO(raw),allow_pickle=False) as b:
            if not np.array_equal(knots,b['radial_knots']) or not np.array_equal(modes,b['angular_modes']):
                raise ValueError('different returned complete spline parameters')
            return b['q'],hashlib.sha256(raw).hexdigest()


def build(a,b,entries,qextra,knots,modes,join_start,join_end):
    radial,bs=radial_polys(a,b,knots)
    gate=sub(ONE,cut(unit((a,b-a),join_start,join_end)))
    # Add Fourier coefficients of the physical modes *before* bounding any cell;
    # this retains shape cancellations between the source and the accepted correction.
    old=defaultdict(lambda:ZERO);extra=defaultdict(lambda:ZERO)
    for key,j,k,q in entries:
        r=radial(key)
        if r!=ZERO:old[j,k]=add(old[j,k],times(r,q))
    for i,row in enumerate(qextra):
        z=bs(i+3,3)
        if z==ZERO:continue
        for j,qq in zip(modes,row,strict=True):
            for k,c in enumerate(qq):
                if c:extra[j,k]=add(extra[j,k],times(z,c))
    keys=sorted(set(old)|set(extra))
    scale=Q(7,100)/Q.from_float(.07)
    result={}
    for key in keys:
        z,w=old[key],extra[key]
        z=mul(z,gate)
        p=add(z,w);p2=add(times(z,scale),w)
        c=controls(p,len(p)-1)+controls(p2,len(p2)-1)
        result[key]=hull(min(c),max(c))
    return result


def table(st,q,rawknots,modes,nr,na,join_start,join_end,cap_debit):
    knots=tuple(Q.from_float(float(x)) for x in rawknots);modes=tuple(map(int,modes))
    shape=[list(map(tuple,st['labels'])),list(map(Q.from_float,map(float,st['q'])))]
    if any(shape[1][:3]):raise ValueError('true geometric ports have changed')
    inside=set([START,T,END,START+SPAN*W,START+2*SPAN*W,END-(END-T)*W,END-2*(END-T)*W,Q(3,5)])
    inside.update([join_start,join_end,END-3*(END-T)*W])
    inside.update(x for x in knots if START<x<END)
    entries=[]
    for z,c in zip(shape[0][3:],shape[1][3:],strict=True):
        if z[0]=='world':_,i,j,k=z;key=('world',i)
        elif z[0]=='local':
            _,reg,n,i,j,k=z;key=('local',reg,n,i)
            l,r=(START,T) if reg=='bridge' else (T,END)
            inside.update(l+(r-l)*Q(h,n) for h in (i-1,i+1) if 0<=h<=n)
        else:raise ValueError('unrecognized actual spatial mode')
        if c:entries.append((key,j,k,c))
    degree=len(knots)-4-6
    if q.shape!=(degree*len(modes),3):raise ValueError('different live B-spline basis')
    zz=[[[Q.from_float(float(h)) for h in row] for row in rad] for rad in q.reshape(degree,len(modes),3)]
    cuts=sorted(inside);cells=[];largest=Q(0);smallest=None
    for lo,hi in zip(cuts[:-1],cuts[1:],strict=True):
        for ir in range(nr):
            a=lo+(hi-lo)*Q(ir,nr);b=lo+(hi-lo)*Q(ir+1,nr)
            spins=build(a,b,entries,zz,knots,modes,join_start,join_end)
            for ia in range(na):
                p=Q(ia,na);v=Q(ia+1,na);delta=[interval(0) for _ in range(3)]
                for (j,k),co in spins.items():
                    trig=interval(1) if j==0 else wave(p,v,abs(j))[int(j<0)]
                    delta[k]+=co*trig
                xy=(delta[0].sq()+delta[1].sq()).sqrt().hi;dz=max(-delta[2].lo,delta[2].hi)
                debit=cap_debit if a>=T else Q(0)
                d=(interval(xy).sq()+interval(dz).sq()).sqrt().hi+debit;sep=gap(a,b,xy+debit,dz+debit)
                largest=max(largest,d);smallest=sep if smallest is None else min(smallest,sep)
                cells.append(dict(cell=list(map(str,(a,b,p,v))),displacement_upper=str(d),
                                  corrected_core_to_entire_static_squared_lower=str(sep)))
    # The moving and stationary marked caps and the straight waist are unchanged, and
    # the complete stationary-to-wing graphs have the Hessian bound proved in R937.
    D=Q(2919,1000)+2*(largest+Q(1,65536));tau=3*D/100
    held=Q(894,1000)-largest-Q(1,65536)
    # The opposite static cap has even greater vertical separation for wings. The
    # stationary-to-unchanged waist cases are covered by .26 versus 1.175.
    return dict(cells=cells,complete_radial_angular_cover=True,canonical=True,
                actual_shape_displacement_upper=str(largest),whole_motion_diameter_upper=str(D),
                global_required_radius_upper=str(tau),mixed_squared_distance_lower=str(smallest),
                full_mixed_both_signs_both_orders_all_times=bool(smallest>(2*tau)**2 and Q(86,10)*tau<1 and 2*tau<Q(9,10)),
                held_lower=str(held),original_move_gate=bool(held>3*D/10),
                entire_moving_to_moving_verified=False,whole_shell_metric_verified=False)


def main():
    a=argparse.ArgumentParser();a.add_argument('original',type=Path);a.add_argument('parent',type=Path)
    a.add_argument('selected',type=Path);a.add_argument('output',type=Path);a=a.parse_args()
    a.output.mkdir(parents=True,exist_ok=True);st,_=read_current(a.original);_,knots,modes,_,_=recover(a.parent)
    extra,ident=six(a.selected,knots,modes);bound,surplus=cap_bound(EndCap(24))
    # The unclamped R937 basis has its canonical true rational edges. The new gate uses
    # the actual registered binary join constants and its actual clamped shape knots.
    s=table(st,extra,knots,modes,2,48,exact(.785),exact(CUT),bound)
    rows=s.pop('cells');slabs={}
    for v in rows:
        a0,b0,p0,p1=map(Q,v['cell']);v0=Q(v['displacement_upper'])
        slabs[a0,b0]=max(slabs.get((a0,b0),Q(0)),v0)
    h=prove(s,[(a0,b0,d) for (a0,b0),d in sorted(slabs.items())],4)
    D=Q(h['whole_motion_diameter_upper']);tau=3*D/100
    mixed=(Q(s['mixed_squared_distance_lower'])>(2*tau)**2 and Q(86,10)*tau<1 and 2*tau<Q(9,10))
    s.update(source_run='46329390440',branch='wide_physical_join_to_exact_2a_data',accepted_updates=6,
             actual_spline_bytes_sha256=ident,terminal_reconstruction=surplus,
             whole_motion_diameter_upper=str(D),global_required_radius_upper=str(tau),
             full_mixed_both_signs_both_orders_all_times=mixed,held_lower=h['held_lower'],
             original_move_gate=h['entire_held_displacement_proved'],grip_diameter_gate=h['entire_grip_diameter_proved'],
             held_ratio_lower=h['ratio_lower'],held_excess=h['held_minus_point30_diameter_lower'],
             embeddedness_and_all_moving_to_moving_unverified=True)
    h['parent_run']='46329390440';h['accepted_contact_run']='46329390440'
    h['complete_mixed_ball_proof_from_parent']=mixed
    for name,data in [('spatial-cells',rows),('complete-held-bands',h)]:
        p=a.output/(name+'.json');p.write_text(json.dumps(data,separators=(',',':'))+'\n')
        s[name+'_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
    s['cell_count']=len(rows);msg=json.dumps(s,separators=(',',':'))
    (a.output/'summary.json').write_text(msg+'\n');print(msg)


if __name__=='__main__':main()
