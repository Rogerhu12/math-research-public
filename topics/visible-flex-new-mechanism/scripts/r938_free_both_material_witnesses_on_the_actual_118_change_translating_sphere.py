"""The original whole sphere with every labelled extremum mobile in space."""
import numpy as np
from r938_covariant_cartesian_two_jets_from_the_actual_145_change_translating_sphere import WholeGauss
from r938_material_geodesic_rows_and_nonplanar_directions_on_the_full_sleeve import (
    chart,constant,exponential,square,prod,tip_labels)

class FourMobile(WholeGauss):
    def __init__(self,size,hot,centers,newcenters,peaks,times,independent=False):
        super().__init__(size,hot,centers,newcenters,times,independent)
        self.n118=self.nvar
        u,y,h=np.moveaxis(self.material,-1,0)
        columns=[]
        for center in peaks:
            x0,y0,h0=chart([center])[0,0]
            v=(u-constant(x0))/.075
            w=(y-constant(y0))/.047
            z=(h-constant(h0))/.047
            bell=exponential(-square(v)-square(w)-square(z))
            for term in (v,w,z,square(v),prod(v,w),prod(v,z),square(w),prod(w,z),square(z)):
                columns.append(prod(bell,term))
        # All old controls are retained in their original order.
        tips=[]
        for x0,y0,h0 in tip_labels()[:2]:
            tips.append(exponential(-square((u-constant(x0))/.20)
                                      -square((y-constant(y0))/.12)-square((h-constant(h0))/.12)))
        tips=np.stack(tips,axis=2)
        cardinal=tips@np.linalg.inv(tips[self.ids[:2],0])
        columns.extend((cardinal[:,:,0],cardinal[:,:,1]))
        self.extra=np.concatenate((self.extra,np.stack(columns,axis=2)),axis=2)
        self.nvar=self.old_n+self.extra.shape[2]

    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        row=dict(row)
        row['mobile_material_witness_displacements']=row.pop('fixed_material_witness_displacements')
        row['image_lower_before_position_transfer']=(row['D']-.600)/2.
        if self.phase>=.99999999:
            row['merit']-=4.*max(0.,.603-row['selected_mobile_diameter_chord'])
            row['merit']+=12.*max(0.,.1802-row['genuine_material_pair_lower'])+4.*max(0.,.603-row['D'])
        return row,packet
