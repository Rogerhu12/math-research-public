"""Compare true 3D turns with the proven planar-bearing route, then co-design and refine one complete shell."""
import argparse
import json
from pathlib import Path
import numpy as np
from r935_design_and_refine_the_upright_inner_disk_and_its_entire_closed_annulus import main as fit
from r935_freeze_the_selected_static_rotor_metric_and_refine_the_complete_physical_family import Ledger,save
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import Closed,measure
from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import Rotor,step


class MeasuredShell(Closed):
    def __init__(self,R,g):
        super().__init__(R,g)
        y=np.r_[np.linspace(.035,.955,49)+(g[2]-.5)*.006]
        p0=np.pi-np.arctan(R.a/R.cfg['meridian_radius'])
        labels=[]
        for v in [p0,-p0,np.pi/2,-np.pi/2,0.,np.pi]:
            for shift in [-.13,-.039,0.,.039,.13]:
                bearing=v+shift
                t=step((y-R.cfg['bearing_clock'][0])/(R.cfg['bearing_clock'][1]-R.cfg['bearing_clock'][0]))
                aspect=1+(np.cos(R.cfg['seed_pose'][0])-1)*t
                p=np.arctan2(np.sin(bearing)/aspect,np.cos(bearing))+0*y if R.cfg['route']=='bearing' else np.zeros_like(y)+bearing
                labels.extend(zip(y,p))
        seen={(self.kind[i],round(float(self.x[i]),11),round(float(self.a[i]%(2*np.pi)),11)) for i in range(len(self.x))}
        add=[]
        for u,p in labels:
            key=('bridge',round(float(u),11),round(float(p%(2*np.pi)),11))
            if key not in seen:add.append([u,p]);seen.add(key)
        if add:
            uu,pp=np.asarray(add).T;self.x=np.r_[self.x,uu];self.a=np.r_[self.a,pp]
            self.kind=np.r_[self.kind,np.repeat('bridge',len(uu))];self.mobile=np.isin(self.kind,['bridge','disk'])
        self.u=np.unique(np.r_[self.u,y[::4]])


def execute(cfg,out):
    out.mkdir(parents=True,exist_ok=True);book=Ledger();recs=[];best=None
    for variant in ['bearing','spatial']:
        body={**cfg['body'],'route':variant}
        try:
            R=book.call('real meridional construction, positive handle fit when needed and a common two-variable Hermite table',
                        lambda:Rotor(body))
            seed=R.seed(cfg['seed']);probe=MeasuredShell(R,cfg['screen'])
            obs=book.call('actual first three Gram, curvature, both ordered sphere directions and registered full shell',
                          lambda:measure(probe,seed,None,np.pi*np.asarray(cfg['screen_phases']),cfg)[0])
            y,p=np.meshgrid(np.linspace(.001, .999,57),2*np.pi*(np.arange(117)+.314)/117,indexing='ij')
            def audit():
                X,report=R.table.exact.position(y,p,True)
                d=R.table.eval(y,p)[:,0]-X.reshape(-1,3)
                return {**report,'position_error_on_separate_labels':float(np.max(np.linalg.norm(d,axis=1)))}
            report=book.call('direct spatial quadrature against the single numeric field on independent coordinates',audit)
            if hasattr(R.table.exact,'stats'):report['positive_handles']=R.table.exact.stats
            score=obs['eta']+.76*max(0.,obs['k_tau']-1)+6*max(0.,-obs['all_angle_squared_ball_min'])/(.1*obs['D'])**2
            recs.append(dict(route=variant,measurement=obs,selection_score=score,analytic_and_interpolated=report))
            if not obs['duplicates'] and (best is None or score<best[0]):best=(score,R,body)
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:recs.append(dict(route=variant,error=repr(ex)))
        save(out/'routes.json',dict(routes=recs,scientific_calls=book.counts,exclusive_ns=book.ns))
        print('ROUNDED_ROUTE',variant,[k for k in recs[-1]],{k:recs[-1].get('measurement',{}).get(k) for k in ['eta','k_tau','D','k_at','all_angle_squared_ball_min']},
              str(recs[-1].get('error',''))[:600],flush=True)
    if best is None:raise ValueError('no regular full route was available on the two-dimensional screen')
    _,R,body=best
    inputs={**cfg,'body':body}
    info=dict(analytic_bearing_family=dict(D_upper=5.02,material_lower=1.51,embedded=True,
              meridian_curvature_upper=1/.505,full_reach_certified=False),selected_route=body['route'],
              table_qualification=False,route_account=book.counts,route_exclusive_ns=book.ns)
    print('ROUNDED_SELECTED_ROUTE',body['route'],book.counts,sum(book.ns.values()),flush=True)
    fit(inputs,out,surface=R,sampler=MeasuredShell,seed_info=info,seed_radius=None)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();execute(json.loads(args.config.read_text()),args.output)
