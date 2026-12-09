"""Constrain height of the whole rotating reference using tangent majorants to the unit-speed meridian."""
import json
import sys
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.interpolate import BSpline
from r940_choose_the_complete_elliptic_meridian_length_from_the_actual_weak_angular_bending_budget import bounded_reference, physical_frame
from r940_search_complete_realized_references_with_a_delayed_curvature_return_and_the_actual_periodic_elliptic_initial_frame import continuation, prove, certify_geometry, true_target, exact_perimeter, exact_inverse, dej
from r940_construct_a_whole_rotating_reference_for_the_frozen_g_before_bending_the_actual_elliptic_cap import rotate_proof

def height_rows(data,length,reference,mix):
    knots=data['curvature_knots'];n=len(data['radius_controls'])
    basis=BSpline(knots,np.eye(n),5)
    k,c,oldL,_=true_target(reference,reference['radius_controls'],exact_perimeter())
    old=BSpline(knots,np.array([q.mid() for q in c]),5)
    breaks=np.unique(knots)
    cells=np.concatenate([np.linspace(a,b,7)[:-1] for a,b in zip(breaks,breaks[1:])]+[np.array([1.])])
    # Every interval has a constant tangent majorant to sqrt(1-v²).
    cuts=[];bounds=[];acc=np.zeros(n);offset=.48;angles=np.linspace(0,np.pi/2,24)
    point_radius=4.747
    for x,y in zip(cells,cells[1:]):
        dx=length*(y-x);mid=(x+y)/2
        # A small entrance-to-exit perturbation also supplies a genuinely different supporting plane.
        v=np.clip(old(mid,nu=1)/float(oldL)+mix*np.sin(2*np.pi*mid),-.994,.97)
        if x<breaks[-2]-1e-12:
            slope=-v/np.sqrt(1.-v*v);offset+=dx/np.sqrt(1.-v*v)
            acc+=slope*(basis(y)-basis(x))
        # With |C'|<=1, C(mid)+dx/2 bounds C throughout; height is increasing in this branch.
        cuts.append(np.cos(angles)[:,None]*basis(mid)+np.sin(angles)[:,None]*acc)
        bounds.append(point_radius*np.cos(np.pi/92)-np.cos(angles)*dx/2-np.sin(angles)*offset)
    return cuts,bounds

def angular_recheck(data,R):
    result=rotate_proof(data,R);k,c,L,_=true_target(data,data['radius_controls'],R);r=Q(19,20)
    v=[5*(y-x)/((k[i+6]-k[i+1])*L) for i,(x,y) in enumerate(zip(c,c[1:]))]
    sample=[Q(i,5) for i in range(6)]
    inv=exact_inverse([[Q(comb(5,j))*x**j*(1-x)**(5-j) for j in range(6)] for x in sample])
    sample_margin=Q(100)
    for i in range(5,len(k)-6):
        for j in range(5):
            a=k[i]+(k[i+1]-k[i])*j/5;b=k[i]+(k[i+1]-k[i])*(j+1)/5
            xs=[a+(b-a)*x for x in sample]
            C=[dej(k,c,x,i) for x in xs];V=[dej(k[1:-1],v,x,i-1) for x in xs]
            wide=min((sum(t*y for t,y in zip(row,C))/r-1).l for row in inv)
            narrow=min(sum(t*(Q(12,37)*y/r-Q(35,37)*z-1) for t,y,z in zip(row,C,V)).l for row in inv)
            sample_margin=min(sample_margin,max(wide,narrow))
    result['angular_local_best_margin']=float(sample_margin);result['certified_full_angular']=sample_margin>=0
    return result

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    ref=dict(np.load(sys.argv[2]));shoulder=np.load(sys.argv[3]);out=Path(sys.argv[4])
    out.mkdir(exist_ok=True,parents=True);accepted=[];results=[]
    for factor,depth,rise,mix in cfg['options']:
        data,L,change=bounded_reference(ref,factor,depth,rise,
                                      lambda d,l,parent: height_rows(d,l,parent,mix))
        row=dict(length_factor=factor,negative_depth=depth,curvature_rise=rise,tangent_mix=mix,
                 admissible=data is not None,length=L)
        if data is not None:
            shot,hh,st,ang=continuation(shoulder,data,128)
            physical=physical_frame(hh,st);resolved=0.
            for h,w in zip(hh,st):
                q=physical_frame(h[None,:],w[None,:,:])
                if q['max_actual_principal_radius_product']>1.025 or q['max_metric_error']>1e-4:break
                resolved=L*h[0]
            row.update(radius_change=change,resolved_depth=resolved,shot_128=shot,physical_128=physical)
            accepted.append((resolved,data,row))
        results.append(row)
        print('TRUE_COMBINED_HEIGHT_ENTRANCE',json.dumps(row),flush=True)
    accepted.sort(key=lambda a:-a[0])
    if accepted:
        _,data,row=accepted[0]
        row['complete_reference_focal_proof']=prove(data,exact_perimeter(),angular_recheck)
        dest=out/'whole-height-compatible-reference-and-nonround-entrance.npz'
        np.savez_compressed(dest,**data)
        geo=out/'whole-reference-geometry.json'
        sys.argv=[sys.argv[0],str(dest),str(geo)];certify_geometry()
        row['whole_reference_geometry']=json.loads(geo.read_text())
        for n in (256,512):
            shot,hh,st,ang=continuation(shoulder,data,n)
            row['angular_'+str(n)]=shot;row['physical_'+str(n)]=physical_frame(hh,st)
            np.savez_compressed(out/('actual-height-and-length-reference-front-%d.npz'%n),
                                checkpoints=hh,periodic_states=st,material_angle=ang)
        print('SELECTED_REALIZED_HEIGHT_ENTRANCE',json.dumps(row),flush=True)
    (out/'actual-joint-height-and-length-results.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
