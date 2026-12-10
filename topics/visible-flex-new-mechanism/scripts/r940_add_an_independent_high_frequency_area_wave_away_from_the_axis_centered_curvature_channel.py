"""Change the two free flanks without touching the centered tip input or the swept circle."""
from pathlib import Path
from math import comb
import hashlib
import json
import sys
import numpy as np
from r940_place_the_strong_curvature_wave_about_the_same_polar_axis_as_the_four_retained_single_seat_marks import Source, Q, TAU, up_jet, complement, prod, evaluate, band

class Flank(Source):
    def __init__(self,base,secondary,amp,rb):
        super().__init__(*base[:4])
        self.secondary=secondary;self.amp=amp;self.rb=rb
    def __call__(self,n,nu,par,cfg):
        rho,X,T,V,N,arc,P,meta=super().__call__(n,nu,par,cfg)
        alpha=TAU*np.arange(n)/n;q=4*np.arange(n)//n
        si=np.sin(alpha);co=np.cos(alpha);v=np.arctan2(abs(si),abs(co));sg=np.where(q%2==0,1.,-1.)
        low=up_jet(v,.29,.065,sg)
        high=complement(up_jet(v,Q-.265,.06,sg))
        win=prod(low,high);nu2=float(self.secondary)
        phase=np.array([.2,1.16,-.44,2.37])[q]
        if self.rb:
            # A parallel offset changes the bare waist and its true intrinsic arclength together.
            rho+=self.rb;X+=self.rb*N;arc+=self.rb*alpha;P+=TAU*self.rb
            meta['major_radius']+=self.rb;meta['minor_radius']+=self.rb
            meta['tip_reference_radius']+=self.rb;meta['weak_radius']+=self.rb
            meta['sweep']+=Q*self.rb;meta['protected_arc']+=2*self.width[1]*self.rb
        d=np.arange(4)[:,None];osc=nu2**(d-3)*np.sin(nu2*alpha+phase+d*np.pi/2)
        G,F,Fp,Fpp=self.amp*prod(win,osc)
        rho+=F+Fpp;X+=F[:,None]*N+Fp[:,None]*T;arc+=G+Fp
        meta.update(minrho=float(min(rho)),maxrho=float(max(rho)),flank_frequency=self.secondary,flank_amplitude=self.amp)
        return rho,X,T,V,N,arc,P,meta

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    base=cfg['actual_centered_seed'];nu=base[4];local=dict(cfg,d=base[5],pedestal=base[6])
    best=None;allrows=[]
    for nu2,amp,rb in cfg['flanks']:
        source=Flank(base,nu2,amp,rb)
        n=2**int(np.ceil(np.log2(cfg['points_per_wave']*nu2)))
        rows,states=band.run(n,nu,None,local,seed_builder=source)
        for row,st in zip(rows,states):
            sup,pt,axis=evaluate(st,row,cfg,[[0,0]])
            pk=row['peak'];geom=min(1-pk[0],2.947-pk[1],pk[3])
            room=min(sup['worst_ball'],sup['least_ball_S'])
            passers=[v for v in axis if v['G']>=3 and v['F']>=2 and v['area']>0 and v['clearance']>0 and v['horizontal_support']>0]
            gap=max((min(v['min_G'],v['min_F']) for v in passers),default=0.)
            key=(min(0,geom),bool(passers and room>0),bool(passers),min(0,room),min(.008,gap),room)
            rec=dict(source=[nu2,amp,rb],phase=row['phase'],geom=geom,area_room=room,best_center=pt,poles=axis,peak=pk)
            allrows.append(rec)
            if best is None or key>best[0]:best=key,rec
        del states
        print('completed new flank',nu2,amp,rb,len(rows),flush=True)
    if best is None:raise ValueError('no surviving complete two-frequency band')
    _,chosen=best;nu2,amp,rb=chosen['source']
    n=2**int(np.ceil(np.log2(nu2*cfg['independent_points_per_wave'])))
    rows,states=band.run(n,nu,None,local,[chosen['phase']],seed_builder=Flank(base,nu2,amp,rb))
    row,st=rows[0],states[0];sup,pt,axis=evaluate(st,row,cfg,cfg['offsets'])
    if not np.all(np.isfinite(st['state'])):raise ValueError('nonfinite physical ring')
    f=out/'actual-complete-two-frequency-shoulder-and-its-axis-centered-single-seat-waist.npz'
    np.savez_compressed(f,**st,waist_parameters=json.dumps(dict(base=base,flank=chosen['source'])))
    ans=dict(trials=allrows,chosen=chosen,fine=row,support=sup,selected_pole=pt,centered_poles=axis,member=hashlib.sha256(f.read_bytes()).hexdigest())
    (out/'all-actual-area-and-shared-pole-prices-for-the-free-flanks.json').write_text(json.dumps(ans))
    print(json.dumps({k:v for k,v in ans.items() if k!='trials'}),flush=True)
if __name__=='__main__':main()
