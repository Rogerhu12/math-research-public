"""Find embedded comparison sections that can themselves be initial images.

The input large-amplitude world has its five material-clock layers. At
each candidate reference knot the geometric threshold is recomputed with
that knot's own diameter. A negative contact or a remaining interval is
kept separate from a complete positive static certificate.
"""
from pathlib import Path
import os,subprocess
import numpy as np
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from one_embedded_registered_section_as_reference import reference,layer,det_bound,bounds,error,SZ,Q
from complete_geometric_coverage_of_the_frozen_metric_world import actual
from section_chord_integrable_bending_branch import sharp
from joint_true_area_material_torus import area_and_gradient
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from actual_between_site_two_contacts import dlower
from eight_actual_world_and_one_full_tensor import Stage,TARGET
from joint_after_post_parallel import compiled
from certify_complete_areas_and_material_motion import moments,gauss10
from certify_dynamic_full_step import strings,NET,MAIN
from forward_bounds import I
from constant_area_parallel_repair import report

def cover(program,Q0,dn,dd,i,o):
    path=Path('static_section_'+str(i));(path/'world').mkdir(parents=True,exist_ok=True)
    b=path/'world'/'world-time-spline-sites.bin';b.write_bytes((np.stack((Q0,Q0)).astype('<f8')/DEN).tobytes())
    (path/'chosen-full-step-slabs.txt').write_text('0 4294967296\n')
    try:subprocess.run([str(program),str(dn),str(dd)],cwd=path,check=True)
    finally:b.unlink(missing_ok=True)
    c=np.loadtxt(path/'world'/'continuous-new-full-step-slab-counts.txt',ndmin=2,dtype=np.int64)[0]
    for name in ('remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt'):
        (o/('static_'+str(i)+'_'+name)).write_bytes((path/'world'/name).read_bytes())
    return c.tolist()
def main():
    ctx.prec=175;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
    f,K0,K,j=actual(read);c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    u=read('new_time_dependent_positive_material_clocks_of_the_frozen_embedded_metric_world.npz')
    ts=f['time'];ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator'])
    BA=Basis(points((79,87),.164),*SH,1);Astar=area_and_gradient(K0[0]/DEN,BA);gs=gauss10()
    work=np.unique(np.r_[ts[::9],np.linspace(0,1,35),u['nodes'][::3],1.]);held=np.unique(np.r_[ts[::5],(np.arange(80)+.67)/80,0.,1.])
    q=points((31,37),.21);qh=points((47,53),.631)
    def grams(times,qs):
        ans=[]
        for t in times:
            L=[mix(u['nodes'],t,cc)/int(u['denominator']) for cc in u['layers']]
            ans.append(reference(K,f,t,kt,mc,qs,L,Astar,BA)[0])
        return np.array(ans)
    G=grams(work,q);GH=grams(held,qh);A0=moments(I(K0[0]/DEN),gs,2);n0,d0=direct_diameter(K0[0])
    ids=np.unique(np.r_[np.arange(0,len(ts),13),[1,2,3,5,8,11,len(ts)-1]]);arr=[]
    for i in ids:
        h0=reference(K0,f,ts[i],kt,mc,q,[],Astar,BA)[0];v=bounds(G,h0);arr.append([int(i),error(v)])
    ranked=sorted(arr,key=lambda a:a[1]);order=[0]+[i for i,_ in ranked if i and ts[i]!=float(g['section'])]
    cpp=Path('static_own.cpp');cpp.write_text(''.join(strings())+NET+MAIN)
    program=Path('static_own').resolve();subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off',str(cpp),'-o',str(program)],check=True)
    fun=compiled();qq=points((65,79),.441);B=Basis(qq,*SH,2)
    statuses=[];good=[];geo_cache={}
    for i in order:
        X=K0[i];dn,dd=direct_diameter(X);A=moments(I(X/DEN),gs,1) if i else A0
        su=(A0[1]/A[0]).sqrt().upper() if i else arb(1)
        transfer=(arb(int(dn))*int(d0)*su<=arb(int(n0))*int(dd))
        result=dict(knot=int(i),time=float(ts[i]),D=[int(dn),int(dd)],physical_D_bound=str((su*dn/dd).upper()),inherited=bool(transfer))
        positive=bool(transfer)
        if not transfer:
            low,_=dlower(X);ww=B.jets(X/DEN);gg=ww[:,1:3]@ww[:,1:3].swapaxes(-1,-2)
            st=Stage(ww,None,qq,qq,gg,np.zeros((*TARGET,3)),dn/(10*dd),fun)
            witness=sharp(X,st,qq,low);result['lower_ratios']=witness
            if not any(arb(v)>1 for v in witness):
                counts=cover(program,X,dn,dd,i,o);result['counts']=counts;positive=counts[5]==0 and counts[-1]==0
        result['positive']=positive;statuses.append(result)
        print('complete initial-thickness test of an actual candidate reference',result,flush=True)
        if positive:
            if not good or all(abs(ts[i]-ts[v])>.05 for v in good):good.append(i)
        if len(good)>=4:break
    trials=[];Ls=[]
    for i in good:
        tau=float(ts[i]);layers=[];history=[]
        for it in range(9):
            H,dH=reference(K0,f,tau,kt,mc,q,layers,Astar,BA);before=error(bounds(G,H))
            ctrl,estimate,_=layer(G,H,dH,q);best=before;choice=None
            for k in (256,128,64,32,16,8,4):
                v=np.rint(Q*k*ctrl/256).astype(np.int64);m=v/Q;signs=det_bound(m)
                if min(signs)<=.7:continue
                Hp=reference(K0,f,tau,kt,mc,q,[m,*layers],Astar,BA)[0];cost=error(bounds(G,Hp))
                if cost<best-1.e-8:choice=(m,k,signs);best=cost
            if choice is None:break
            layers.insert(0,choice[0]);history.append([before,best,choice[1],*choice[2]])
        H=reference(K0,f,tau,kt,mc,qh,layers,Astar,BA)[0];e=bounds(GH,H)
        trials.append(dict(knot=int(i),time=tau,range=e.tolist(),metric=error(e),steps=history))
        Ls.append(np.rint(Q*np.asarray(layers).reshape(-1,*SZ,2)).astype(np.int64))
        print('physical comparison metric also admissible as its own initial reference',trials[-1],flush=True)
    best=int(np.argmin([v['metric'] for v in trials]))
    np.savez_compressed(o/'one_true_torus_section_certified_at_its_own_initial_diameter_and_fitted_to_all_registered_world_times.npz',knot=good[best],time=ts[good[best]],
        layers=Ls[best],denominator=Q,trial=ranked,fit_times=work,held_times=held)
    report(o,'initial_image_admissibility_of_the_unscaled_reference_sections_and_one_common_registered_metric.json',
           dict(selected=best,original_target_not_a_thick_initial=150,status=statuses,fits=trials))
if __name__=='__main__':main()
