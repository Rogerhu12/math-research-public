"""Close a convex material-time triangle and separately price three genuine intermediate initial shapes."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import hashlib
import json
import os
import time
import numpy as np
from flint import ctx
import saved_first_chord_spectrum as parent
from localized_focal_scale_repairs import law
import physical_bottleneck as geometric
from exact_product_metric_window import complete_window
import exact_physical_moments as inertia
from recovered_geometric_volume import recover
from first_triangle_rolling import all_signed_marks,rolling_fractions

OUT='all_convex_first_material_chords_and_three_intermediate_physical_initial_shapes.json'

def replace_once(s,a,b):
    if s.count(a)!=1:raise ValueError('different original interval source '+a[:40])
    return s.replace(a,b)

def triangle(Y,ref,w,c,d,rd,eps):
    header=Path('frozen_product_tile.hpp');s=header.read_text()
    raw=Path('joined_metric.cpp');q=raw.read_text()
    modified='#include "static_log_factor.hpp"\n'+s[:s.index('bool pass(')]+Path('first_material_triangle.hpp').read_text()
    a=q.index('void visit(');b=q.index('int main(',a)
    new=q[:a]+'''void visit(int i,int j,Tile t,Count&c){
        if(c.visits>=850000||std::time(nullptr)>=deadline){remaining(i,j,t,c);return;}
        c.visits++;
        if(pass(i,j,t)){c.leaves++;return;}
        if(t.level>=44){remaining(i,j,t,c);return;}
        Tile lo=t,hi=t;lo.level++;hi.level++;
        if(t.x1-t.x0>=t.y1-t.y0){double m=(t.x0+t.x1)/2;lo.x1=m;hi.x0=m;}
        else{double m=(t.y0+t.y1)/2;lo.y1=m;hi.y0=m;}
        visit(i,j,lo,c);visit(i,j,hi,c);
    }
    '''+q[b:]
    a=new.index('        for(int k=0;k<nt-1;k+=24){');b=new.index('        #pragma omp critical(tile_counts)',a)
    new=new[:a]+'        box_power_cache.clear();Tile t{0,1,0,1,0,1,0,0,1};visit(i,j,t,c);\n'+new[b:]
    anchor='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    new=replace_once(new,anchor,anchor+'\n    read_logfactor();')
    raw.write_text(new);header.write_text(modified)
    try:return complete_window(Y,ref,w,c,eps,net_den=d,reference_den=rd)
    finally:header.write_text(s);raw.write_text(q)

def volume_polynomial(first,second,common,den):
    """Integrate and differentiate the cubic volume on the complete triangle."""
    basis=[(i,j) for i in range(4) for j in range(4-i)]
    matrix=[];ledger=[]
    for i,j in basis:
        x,y=F(i,3),F(j,3)
        net=(3-i-j)*first+i*second+j*common
        volume,_,residues=recover(net,3*den,embedded=False)
        matrix.append([x**a*y**b for a,b in basis]+[volume])
        ledger.append(dict(x=str(x),y=str(y),volume=str(volume),residues=residues))
    for k in range(len(basis)):
        pivot=next(i for i in range(k,len(basis)) if matrix[i][k])
        matrix[k],matrix[pivot]=matrix[pivot],matrix[k]
        divisor=matrix[k][k];matrix[k]=[v/divisor for v in matrix[k]]
        for i,row in enumerate(matrix):
            if i!=k:
                factor=row[k];matrix[i]=[v-factor*w for v,w in zip(row,matrix[k])]
    field={power:row[-1] for power,row in zip(basis,matrix)}
    for station in ledger:
        x,y=F(station['x']),F(station['y'])
        if sum(c*x**a*y**b for (a,b),c in field.items())!=F(station['volume']):
            raise ArithmeticError('cubic volume interpolation did not recover a measured station')
    q={(i-1,j):i*c for (i,j),c in field.items() if i}
    def value(x,y):return sum(c*x**i*y**j for (i,j),c in q.items())
    vertices=[(F(0),F(0)),(F(1),F(0)),(F(0),F(1))]
    sites=vertices.copy()
    for (ax,ay),(bx,by) in zip(vertices,vertices[1:]+vertices[:1]):
        c0=value(ax,ay);cm=value((ax+bx)/2,(ay+by)/2);c1=value(bx,by)
        quadratic=2*(c0+c1-2*cm);linear=c1-c0-quadratic
        t=-linear/(2*quadratic) if quadratic else F(-1)
        if 0<t<1:sites.append((ax+t*(bx-ax),ay+t*(by-ay)))
    a,b,c=2*q[2,0],q[1,1],2*q[0,2]
    det=a*c-b*b
    if det:
        x=(b*q[0,1]-c*q[1,0])/det;y=(b*q[1,0]-a*q[0,1])/det
        if x>0 and y>0 and x+y<1:sites.append((x,y))
    lo=min(value(x,y) for x,y in sites);hi=max(value(x,y) for x,y in sites)
    return dict(samples=ledger,coefficients={f'{i},{j}':str(v) for (i,j),v in field.items()},
                scaled_shape_derivative_lower=str(lo),scaled_shape_derivative_upper=str(hi),
                monotone=bool(lo>0 or hi<0),minimum_absolute_derivative=str(max(lo,-hi,F(0))))

def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    rec=json.loads((p/parent.OUT).read_text())
    if (not rec['finished'] or not rec['tests'][0]['whole_435'] or rec['tests'][0]['positive']!=311223
        or rec['tests'][0]['threshold']!='171/512' or not rec['volume_difference_polynomial']['nonzero_on_whole_open_edge']):
        raise ValueError('missing full first chord or different exact volumes')
    with np.load(p/parent.NEW_PARAMS,allow_pickle=False) as a,np.load(p/parent.CHORD,allow_pickle=False) as b:
        K=a['controls'];Y=b['controls'];d=int(a['spatial_denominator'])
        if not np.array_equal(K[1:],Y[1:]) or np.array_equal(K[0],Y[0]) or hashlib.sha256(K.tobytes()).hexdigest()!=rec['donor'] or hashlib.sha256(Y.tobytes()).hexdigest()!=rec['world']:
            raise ValueError('different first material chord')
        for key in ['clock','spatial_denominator','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product']:
            if not np.array_equal(a[key],b[key]):raise ValueError('different fixed material target or clock')
        ref=a['reference_controls'];rd=int(a['reference_spatial_denominator']);pr=a['initial_product']
        f=a['log_metric'];fd=int(a['log_metric_denominator'])
    K=K.astype(np.int64,copy=False);Y=Y.astype(np.int64,copy=False)
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]));eps=F(171,512)
    raw=json.loads((p/law.parent.OUT).read_text())
    initial_report=json.loads((p/'integral_cartesian_shift_updates_at_the_true_peak_times_of_the_certified_conformal_torus.json').read_text())
    cap=F(*initial_report['trials'][2]['endpoint']['D_rational'])
    other=F(*rec['endpoint']['D_rational'])
    if not (cap==F(2586851178169,10**12) and other==F(2586816506157,10**12)):raise ValueError('wrong endpoint geometry')
    out=dict(finished=False,parent=rec['donor'],changed=rec['world'],common_tolerance=str(eps),intermediates=[])
    def save():(o/OUT).write_text(json.dumps(out))
    save()
    if 3*max(int(np.abs(K[0]).max()),int(np.abs(Y[0]).max()),int(np.abs(K[1]).max()))>=2**62:
        raise OverflowError('triangle cubics exceed signed integer coordinates')
    inertia.validate()
    out['similarity_at_first_edge_midpoint']=inertia.compare(K[0]+K[1],Y[0]+K[1],2*d,2*d)
    print('first-edge midpoint exact physical moment comparison',out['similarity_at_first_edge_midpoint'],flush=True);save()
    midmoment=inertia.separation_after_similarity(K[0]+K[1],Y[0]+K[1],2*d,2*d,min(cap,other)/10,out['similarity_at_first_edge_midpoint'])
    out['exact_midpoint_inertia_and_similarity_distances']=midmoment
    print('exact normalized inertia difference and two directed distances to the similarity orbit',
          float(F(midmoment['normalized_second_moment_difference_lower'])),
          [float(F(x)) for x in midmoment['source_world_Hausdorff_lower']],flush=True);save()
    out['physical_volume_cubic']=volume_polynomial(K[0],Y[0],K[1],d)
    print('signed volume derivative over the whole material-time triangle',
          out['physical_volume_cubic']['scaled_shape_derivative_lower'],
          out['physical_volume_cubic']['scaled_shape_derivative_upper'],flush=True);save()
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(x)) for x in f.ravel())+'\n')
    # Only the first three frames are used by the triangle kernel; the rest preserve the shared file layout.
    tmp=K.copy();tmp[0]=K[0];tmp[1]=Y[0];tmp[2]=K[1]
    v,n,left=triangle(tmp,ref,w,c,d,rd,eps)
    out['full_first_triangle']=dict(roots=9797,visits=v,positive=n,unresolved=left,closed=bool(left==0))
    print('all initial interpolations and all times of the first rolling chord',out['full_first_triangle'],flush=True);save()
    del tmp
    cert=law.parent.certified;cover=law.parent.cover;cert.prepare()
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for x in [F(1,2),F(1,4),F(3,4)]:
        u,v=x.numerator,x.denominator
        if max(int(np.abs(K).max()),int(np.abs(Y[0]).max()))*v>=2**53:raise OverflowError('the physical integer net cannot be written in binary64')
        M=v*K;M[0]=(v-u)*K[0]+u*Y[0];den=v*d
        # The common parent cap suffices by convexity and is exactly representable as the same two integer arguments.
        law.DEN=den;cover.DEN=den;cert.DEN=den
        ep=law.endpoints(M,raw,cap)
        volume,_,residues=recover(M[0],den,embedded=False)
        row=dict(lambda_value=str(x),world=hashlib.sha256(M.tobytes()).hexdigest(),endpoint=ep,initial_volume=str(volume),volume_residues=residues)
        out['intermediates'].append(row);save()
        if not ep['valid']:continue
        inherited={k:0 for k in range(1,435)}
        tube=dict(inherited=inherited);row['tube']=tube
        ok=geometric.geometry(cover,M,ep,inherited,[0],stop,tube,save,'intermediate-'+str(u)+'-'+str(v))
        row['complete_rolling']=bool(ok);save()
        print('true intermediate initial shape, full tube, full shared spectrum, absolute volume',
              str(x),bool(ok),left==0,ep['signed'],ep['image'],str(abs(volume)),flush=True)
    good=[z for z in out['intermediates'] if z.get('complete_rolling')]
    if len(good)>1 and len({abs(F(z['initial_volume'])) for z in good})!=len(good):
        print('some certified new initial images have the same absolute enclosed volume',flush=True)
    bounds=out['physical_volume_cubic'];slope=F(bounds['minimum_absolute_derivative'])
    rcommon=min(cap,other)/10
    if left==0 and slope>0:
        # The initial tube has volume 2rA on a torus and fits in a cube of side D+2r.
        # All areas on a certified shared metric window multiply by at most (1+e)/(1-e).
        area=(cap+2*rcommon)**3/(2*rcommon)*(1+eps)/(1-eps)
        lo=F(0);hi=rcommon
        for _ in range(90):
            mid=(lo+hi)/2
            if area*mid*(1+mid/rcommon)<slope:lo=mid
            else:hi=mid
        out['all_embedded_fractions_separation']=dict(common_radius=str(rcommon),area_upper=str(area),
            exact_volume_coefficient=str(slope),hausdorff_coefficient=str(lo),
            law='lower times (1-first_edge_time) times abs(mixture1-mixture2)');save()
    out['marks_on_all_fractions']=all_signed_marks(K[0],Y[0],K[-1],d,raw,cap,other);save()
    out['first_edge_radius_by_shape_fraction']={};save()
    rolling_fractions(K[0],Y[0],K[1],d,cap,other,stop,out['first_edge_radius_by_shape_fraction'],save)
    out['all_fractions_all_435_and_marks']=bool(left==0 and out['marks_on_all_fractions']['complete']
        and out['first_edge_radius_by_shape_fraction']['complete'])
    out['finished']=True;out['complete_new_movies']=[z['lambda_value'] for z in good];save()

if __name__=='__main__':main()
