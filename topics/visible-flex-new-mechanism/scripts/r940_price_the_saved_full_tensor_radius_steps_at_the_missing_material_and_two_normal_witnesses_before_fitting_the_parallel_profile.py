"""Evaluate the saved radius and material trials that share the active harmonic value."""
import json
import numpy as np
from flint import arb

import equal_area_full_parallel_family as profile


class Current(profile.Current):
    def __init__(self,p):
        super().__init__(p)
        receipt=json.loads((p/profile.NAME).read_text())
        if receipt['selected']!=0 or self.gain!=0.:
            raise ArithmeticError('unexpected retained radius or chart')
        missing=[k for k in receipt['global_indices'] if k not in receipt['indices']]
        if not missing:
            raise ArithmeticError('no new trial to evaluate')
        ids=[0,*missing]
        a=self.a
        times=np.unique(np.r_[a.ts,self.clock,(np.arange(93)+.697)/93])
        sites=profile.unique_rows(np.vstack((a.qh,a.g['BG'].x[::6],profile.points((53,59),.575))))
        gains=[receipt['gains'][i] for i in ids]
        peak,where=self.parent.evaluate(a,times,sites,self.clock,self.bank,gains)
        eligible=[j for j in range(1,len(ids)) if peak[j,:2].max()<peak[0,:2].max() and peak[j,2]<1.]
        geometry=[]
        if eligible:
            auxiliary=profile.unique_rows(np.vstack((profile.points((43,47),.581),a.g['BG'].x[::5],where.reshape(-1,3)[:,1:])))
            geometry,_=self.parent.evaluate(a,times,auxiliary,self.clock,self.bank,[gains[j] for j in eligible],all_feet=True)
        good=[j for j,v in zip(eligible,geometry) if v[2:].max()<1.]
        budget=arb(receipt['terminal_budget']).upper()
        good=[j for j in good if self.img-arb(gains[j])*budget>0]
        index=min(good,key=lambda j:peak[j,:2].max()) if good else 0
        self.gain=gains[index]
        self.img=(self.img-arb(self.gain)*budget).lower()
        self.hot=where[index].copy()
        self.pickup=dict(parent=profile.ID,indices=ids,gains=gains,sides=peak.tolist(),sites=where.tolist(),
                         tested=[ids[j] for j in eligible],geometry=np.asarray(geometry).tolist(),
                         selected_original_index=ids[index],chosen_gain=self.gain,grid=[len(times),len(sites)])
        print('actual saved full radius trials with independent geometric witnesses',self.pickup,flush=True)


if __name__=='__main__':
    profile.main(Current)
