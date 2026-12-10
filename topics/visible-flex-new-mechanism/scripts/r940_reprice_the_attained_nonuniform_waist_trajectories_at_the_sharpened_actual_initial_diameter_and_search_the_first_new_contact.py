"""Use saved physical directions and the sharpened diameter; recompute actual candidate contacts at the new admissible radius."""
from pathlib import Path
import json
import sys
import numpy as np
from r940_change_the_true_macro_waist_support_velocity_without_moving_its_four_axis_marks_and_continue_the_complete_clamped_cap import Attained,Sites,Locations,NewGuard,mesh,rare,price,report,scan
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import support_modes,time_profile,check_support_origin,raw,cap_slice
R=.206213

def possible(I,o):
    if 'independent' not in o:return -1,0
    f=R/(I.S.world.D/10);last=-1
    rows=o['independent']['rows'];n=len(rows)
    for j,v in enumerate(rows):
        t=I.end+o['dt']*j/(n-1)
        k=max([max(v['focal'])]+[p[0] for p in o['tracked'] if p[1]<=t+1e-15])
        if f*k>=1 or min(v['support'])<=0:break
        last=j
    return last,I.end+o['macro_rate']*o['dt']*min(n-1,max(0,last+1))/(n-1)
def explore(G,c,seed,lo,hi):
    val,t,y,u=seed;t=float(np.clip(t,lo,hi));val=-1
    for k in range(6):
        s=.52**k
        yy=np.unique(np.clip(np.r_[y+s*.011*np.arange(-1,2),np.floor(y*512)/512,np.ceil(y*512)/512],0.,1-5e-7))
        uu=(u+s*.062*np.arange(-1,2))%(2*np.pi)
        yy,uu=np.meshgrid(yy,uu,indexing='ij');x=Sites(G.I,yy.ravel(),uu.ravel(),G.outer,G.carry)
        for tt in np.unique(np.clip(t+s*(hi-lo)*.6*np.arange(-1,2),lo,hi)):
            Z=x.value(tt-G.I.end,c);_,_,f=price(np.stack((x.left,Z)),R)
            i=f[-1].argmax()
            if f[-1,i]>val:val,t,y,u=float(f[-1,i]),float(tt),float(yy.ravel()[i]),float(uu.ravel()[i])
    return [val,t,y,u]
def check(I,o,c):
    y=np.array([.0935,.211,.527,.63]);u=np.array([.41,1.811,3.131,5.72]);obj=I.S.patch(y,u)
    z=raw(obj.sites.w,obj.left);q=time_profile(y,I.S.window[0],o['outer'],I.end,I.end+.0007)
    return check_support_origin(I.S.p,z,u,q,I.end,I.end,np.zeros(6),c,o['macro_rate'],.00031)

def main(root,aux,out):
    out.mkdir(exist_ok=True);I=Attained(root,aux)
    diam=report(aux,'directed-initial-diameter-and-two-measured-focal-thresholds.json')
    if diam['physical_initial_upper']>=10*R:raise ArithmeticError('new radius lacks its true initial diameter')
    saved=report(aux,'actual-moving-support-cap-parameters.json')
    ranking=sorted(((possible(I,o),j) for j,o in enumerate(saved) if o['macro_rate']>0),reverse=True)
    results=[];selected=None;cuts=[]
    for (count,upper),j in ranking:
        if count<0:continue
        if selected is not None and upper<selected[0]-1e-12:continue
        o=saved[j];I.macro_rate=o['macro_rate'];c=np.array(o['coeff']);dt=o['dt']
        sanity=check(I,o,c)
        spots=o['tracked']+o['independent']['hot']+I.hot+cuts
        y,u=mesh(I,61,91,.519,sorted(spots,reverse=True)[:16])
        G=Locations(I,y,u,o['outer'],o['carry']);G.rad=R
        guard=NewGuard(I,c,o['outer'],o['carry'])
        times=np.unique(np.r_[I.end+np.linspace(0,dt,31),[p[1] for p in o['tracked'] if I.end<p[1]<I.end+dt],I.end+dt*count/22])
        last=-1;details=[];hot=[];allpeak=0.;initial=None
        for k,t in enumerate(times):
            row,e,f,X=G.scan(t-I.end,c,True)
            i=int(f.argmax());seed=[float(f[i]),float(t),float(y[i]),float(u[i])]
            qs=[seed] if k==0 else [seed,hot[-1]]
            hits=[explore(G,c,point,times[max(0,k-1)],t) for point in qs]
            hot.append(seed);cuts.extend(hits)
            focus=max([max(row['focal'])]+[x[0] for x in hits])
            ordinary=max(x[0] for x in row['held_ordinary_and_opposite']);opp=min(x[1] for x in row['held_ordinary_and_opposite'])
            if ordinary>=1.000003:
                # The inherited integrator returns the original working-radius ratio, linear in radius.
                if initial is None:initial=scan(guard,0.,G.left,y,u,guard.seam(0.),True)
                now=scan(guard,float(t),X,y,u,guard.seam(t),True)
                ordinary=max(initial['stable'],now['stable'])*R/(I.S.world.D/10)
            details.append(dict(t=float(t),peak=row['peak'],focal=focus,ordinary=ordinary,opposite=opp,support=min(row['support']),hits=hits))
            if focus>=1 or ordinary>=1.000003 or opp<.999997 or min(row['support'])<=0:break
            last=k;allpeak=max(allpeak,row['peak'])
        end=None if last<0 else float(times[last]);macro=None if last<0 else float(I.end+I.macro_rate*(end-I.end))
        results.append(dict(candidate=j,end=end,macro=macro,peak=allpeak,rows=details,origin_six_error=sanity))
        if last>0 and (selected is None or (macro,-allpeak)>(selected[0],-selected[1])):
            selected=(macro,allpeak,j,end)
            off=(end-I.end)*c
            (out/'attained-nonuniform-physical-waist-at-the-true-diameter.json').write_text(json.dumps(dict(
                start=I.end,end=end,axis_coordinate=macro,support_offset=off.tolist(),source=o,radius=R,checks=details)))
        print('SHARP-WORKING-RADIUS ACTUAL SUPPORT RETURN',j,end,macro,allpeak,details[-1],sanity,flush=True)
    (out/'all-actual-support-trajectories-at-the-certified-initial-radius.json').write_text(json.dumps(dict(selected=selected,rows=results,radius=R)))
    print('SELECTED SHARP-RADIUS MACRO AND MOVIE TIME',selected,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
