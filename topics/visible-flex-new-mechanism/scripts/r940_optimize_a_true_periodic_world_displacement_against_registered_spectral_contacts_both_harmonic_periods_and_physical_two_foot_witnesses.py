"""Return actual integer spline-world trials from 429 physical directions per time with common spectral, harmonic and focal acceptance."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from large_periodic_world_loads import Projector,Values,NPTS,ND,QUANT
from full_spline_active_program import temporal_support,signed,audit,solve
from selected_embedded_reference import load_world,material
from after_positive_chart_physics import hot_sites
from off_knot_physical_rows import preserved
from next_anisotropic_torus import price
from affine_conformal_rows import mix,Basis,SH,DEN,points,Periods
from real_quadratic_world_trial import sample_H,period_record,val
from spatial_quadratic_world import class_directions
from constant_area_parallel_repair import report

def ticks(ts,nodes,D,gain):
    a=np.stack([np.interp(ts,nodes,col) for col in D.T],axis=1)
    return np.rint(gain*QUANT*a).astype(np.int64).reshape(len(ts),NPTS,3)

def main():
    ctx.prec=188;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous');proj=Projector()
    K,ts,g,prior_times=load_world();g['material_map']=lambda q,t:material(q,t,g)
    z=np.load(p/'positive_anchored_material_layers_on_the_actual_returned_torus.npz')
    hot=hot_sites(K,ts,g)
    if len(hot):
        q=np.vstack((g['BG'].x,hot[:,1:]));_,idx=np.unique(np.rint(q*1e8).astype(np.int64),axis=0,return_index=True)
        g['BG']=Basis(q[np.sort(idx)],*SH,2)
    hotspots=z['held'][np.unique(np.r_[np.argsort(-z['after'][:,0])[:6],np.argsort(-z['after'][:,1])[:6]])]
    nodes=np.unique(np.r_[ts[::12],ts[[0,1,2,3,139,140,141,168,-1]],ts[[np.argmin(abs(ts-t)) for t in hotspots]]])
    active=np.unique(np.r_[nodes,hotspots,hot[::4,0],(np.arange(17)+.713)/17])
    H=sample_H(K,ts,active,g['BH'],g['hgrid'])
    t0=float(g['frozen']['section']);T=g['BH'].jets(mix(g['f']['time'],t0,g['source'])/DEN)[:,1:3]
    target=Periods(T.reshape(*g['hgrid'],2,3)).H;vs=class_directions(H,target)
    checks=[audit(mix(ts,t,K),t,g,proj,vs,j+373) for j,t in enumerate((0.,float(ts[140])))]
    rows=[];ends=[]
    for t in active:
        P=mix(ts,t,K);st=Values(P,t,g,proj)
        ev,er,_=st.spectral();gv,gr,_,_=st.geometric();hv,hr=st.periods(vs)
        if t==0:dv,dr,_=st.diam()
        else:dv=np.array([0.]);dr=np.zeros((1,ND))
        rows.append((temporal_support(ts,t,nodes),(ev,gv,dv,hv),(er,gr,dr,hr)))
        if t==0 or t==1:ends.append(st)
    D,solver=solve(rows,signed(ends,proj),len(nodes),.006)
    times=np.unique(np.r_[active,hot[:,0],prior_times,(np.arange(67)+.391)/67])
    ht=np.unique(np.r_[active,ts[::4],ts[[0,140,-1]]]);hg=(33,39);B=Basis(points(hg),*SH,1)
    hbase=period_record(sample_H(K,ts,ht,B,hg),ht,ts)
    pr,_=price(K,ts,times,g,());wk,_=price(K,ts,active,g,())
    base=val(pr,hbase,1.);rec=dict(nodes=nodes,active=active,held=times,period_times=ht,direction=D,baseline=pr,
                                     denominator=QUANT,coarse_shape=[11,13])
    trials=[];choices=[]
    # The large physical space is used before the special conformal map. These
    # are separate rounded complete movies, including the formerly fixed first time.
    for gain in (1.,.5,.25,.125,.0625,.03125):
        c=ticks(ts,nodes,D,gain);Y=proj.world(K,c)
        ww,_=price(Y,ts,active,g,());hh=sample_H(Y,ts,ht,B,hg);ho=period_record(hh,ht,ts)
        v=val(ww,ho,ww[0,4]/wk[0,4]);j=len(trials)
        trials.append(dict(gain=gain,work=v,period_pair=ho[2:]));rec['H_'+str(j)]=hh
        choices.append((v[0]+1.2*v[2]+.6*v[3]+120*max(0.,v[1]-.99965),j))
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    selected=None;final=g['proof']
    for score,j in sorted(choices):
        a=trials[j];v=a['work']
        if v[0]>base[0]+.002 or v[1]>1.004 or v[2]>=base[2] or v[3]>=base[3]:continue
        c=ticks(ts,nodes,D,a['gain']);Y=proj.world(K,c);pp,_=price(Y,ts,times,g,())
        end=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,g['proof'])
        diam=float(arb(end['initial_physical_diameter']).upper());s=[float(arb(x['lower']).lower()) for x in end['signed']]
        vv=val(pp,period_record(rec['H_'+str(j)],ht,ts),diam/g['D'])
        a.update(held=vv,D=diam,signs=s,image=end['image_motion'])
        if vv[0]<base[0]-1e-6 and vv[1]<1 and vv[2]<base[2]-1e-6 and vv[3]<base[3]-1e-6 and min(s)>.3 and arb(end['image_motion'])>0:
            rec.update(selected_ticks=c,selected_prices=pp);selected=j;final=end;break
    np.savez_compressed(o/'integrable_coarse_physical_control_updates_of_the_registered_quadratic_torus.npz',**rec)
    report(o,'actual_full_spatial_torus_response_and_finite_geometry_guarded_spectral_steps.json',
        dict(baseline=base,comparison='h16',layers=g['selected_layers'],derivative_tests=checks,solver=solver,trials=trials,selected=selected,
             accepted=selected is not None,physical_endpoint_proof=final,material_held=len(times)))
    print('real periodic torus world acceptance',base,trials,selected,flush=True)
if __name__=='__main__':main()
