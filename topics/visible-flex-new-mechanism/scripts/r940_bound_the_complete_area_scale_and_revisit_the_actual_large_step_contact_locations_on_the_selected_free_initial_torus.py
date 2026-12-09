"""Full raw area bounds plus off-grid actual contacts on the selected film.

The 64/256 and larger failed trials contribute material locations to the
search. Only the genuinely selected 16/256 world is certified here.
"""
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from verify_changed_exact_area_prefix import rebuilt
from integrated_area_bernstein_movie import enclose
from certify_complete_areas_and_material_motion import moments,gauss10
from actual_between_site_two_contacts import foc,pair,directed,dlower
from direct_positive_harmonic_torus import DEN,direct_diameter
from forward_bounds import I
from constant_area_parallel_repair import report
def ab(x):
    q=F(float(x));return arb(q.numerator)/q.denominator
def known(f,v,b,a,h):
    K=f['world']+v['world_increment'];K[:int(b['prefix'])+1]=rebuilt(f,v,b,int(a['initial_world']))
    K+=(int(h['world_parent'])*a['increment']+128)//256
    step=int(h['steps'][int(h['selected'])])
    return K+(step*h['increments']+128)//256,step
def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=np.load(p/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    h=np.load(p/'free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    K,sel=known(f,v,b,a,h);tn=f['time'];A0=moments(I(K[0]/DEN),gauss10(),2)
    D0=direct_diameter(K[0]);dlim,where=dlower(K[0]);table,lo,up=enclose(K,A0,o)
    np.savez_compressed(o/'complete_raw_area_and_scale_of_the_selected_free_initial_world.npz',time=tn,area=table,
        initial_bounds=np.array(list(map(str,A0))),lower=lo,upper=up,denominator=2**32,D=D0)
    def scale(j,h):
        x=ab(h);q=((1-x)**2,2*x*(1-x),x*x)
        L=sum(t*ab(z) for t,z in zip(q,table[j,1::2]));U=sum(t*ab(z) for t,z in zip(q,table[j,2::2]))
        return (A0[0]/U).sqrt().lower(),(A0[1]/L).sqrt().upper()
    ids=h['checks'];sel_idx=int(h['selected']);fs=h['feet'];vs=h['prices'];rows=[]
    for k in (0,1):
        starts=[]
        for state in [sel_idx,*[j for j,s in enumerate(h['steps']) if s in (64,128,256)]]:
            local=[]
            for i in np.argsort(-vs[state,:,2+k]):
                t=ids[i];point=fs[state,i,4:6] if k==0 else fs[state,i,6:10]
                if any(abs(x[0]-t)<.009 and np.linalg.norm((x[1]-point+.5)%1.-.5)<.06 for x in local):continue
                if k==1 and np.linalg.norm((point[:2]-point[2:]+.5)%1.-.5)<.0002:continue
                local.append((float(t),point.copy()))
                if len(local)==(27 if state==sel_idx else 14):break
            starts.extend(local)
        fun=foc if k==0 else pair;seen=set();out=[]
        for t,q in starts:
            jj=int(np.clip(np.searchsorted(tn,t,side='right')-1,0,len(tn)-2))
            for j in range(max(0,jj-1),min(len(tn)-1,jj+2)):
                key=(j,*np.rint(q*350).astype(int))
                if key in seen:continue
                seen.add(key);u=np.clip((t-tn[j])/(tn[j+1]-tn[j]),0.,1.);u=u*u*(3-2*u)
                x=np.r_[u,q]
                def obj(z):
                    t=z[0];a=(1-t)**2*table[j,1]+2*t*(1-t)*table[j,3]+t**2*table[j,5]
                    return -fun(K,j,z)*np.sqrt(a/float(A0[1]))
                rr=minimize(obj,x,method='L-BFGS-B',bounds=[(0.,1.)]+list(zip(q-.048,q+.048)),
                    options={'maxiter':40,'gtol':1e-7,'ftol':3e-12})
                if k==1 and np.linalg.norm((rr.x[1:3]-rr.x[3:5]+.5)%1.-.5)<.00017:continue
                out.append((-float(rr.fun),j,rr.x.copy()))
        kk=[];hashes=set()
        for v,j,z in sorted(out,key=lambda row:-row[0]):
            tag=(j,*np.rint(z[1:]*800).astype(int))
            if tag in hashes:continue
            hashes.add(tag);val,loc=directed(K,j,z,k);sl,su=scale(j,loc[1]);mn=(dlim*val/(10*su)).lower()
            kk.append(dict(kind=k,location=loc,directed_ratio=str(mn),scale=[str(sl),str(su)]))
            if len(kk)>=20:break
        if not kk:raise ArithmeticError('empty true contact search')
        kk.sort(key=lambda row:-float(arb(row['directed_ratio']).mid()))
        print('true selected free initial normalized torus off-grid contacts',k,sel,kk[0],len(out),flush=True)
        rows.extend(kk)
    report(o,'actual_free_initial_surface_and_off_grid_normal_contacts_at_retained_failed_trial_sites.json',
           dict(step=sel,initial_diameter_upper=list(map(int,D0)),initial_lower=str(dlim),initial_witness=where,
                actual_area_anchor=list(map(str,A0)),ordered=rows,
                excluded=any(arb(r['directed_ratio'])>1 for r in rows)))
if __name__=='__main__':main()
