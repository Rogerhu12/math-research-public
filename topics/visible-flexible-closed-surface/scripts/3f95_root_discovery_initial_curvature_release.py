"""Release a weak elliptic patch by changing the actual free initial position.

Only common-metric discovery may install this search proposal. It neither
changes the residual nor masks a point in the nonlinear observer. The actual
initial Gaussian curvature and every physical constraint are recomputed on
each trial. A later frozen metric remains immutable.
"""
import hashlib
from pathlib import Path

import numpy as np


def install(C,sliced):
    parent=C.Contacts
    source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()

    class Contacts(parent):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.release_fixture_done=False

        def add(self,candidate):
            # These are proposals attached to the current nonlinear trial,
            # not permanent restrictions on the next selected initial form.
            for key in list(self.walls):
                if key[0] in ('own-initial-curvature-release','own-initial-retained-principal'):
                    del self.walls[key]
            super().add(candidate)
            refs=[grid.cone_reference(candidate) for grid in self.gs]
            sites={}
            discarded=0
            for key in list(self.walls):
                if key[0]!='own-initial-elliptic-branch':
                    continue
                _,ig,ih,ix,iu,sign,*_=key
                ref=refs[ig]
                # A mask or sign belongs to the actual trial F_0. Previous
                # exchange rows from a different active domain are obsolete.
                if not ref['mask'][ix,iu] or float(ref['sign'][ix,iu])!=sign:
                    del self.walls[key]
                    discarded+=1
                    continue
                sites.setdefault((ig,ix,iu,sign),set()).add(ih)
            selected,checks,observations=[],[],[]
            for (ig,ix,iu,sign),phases in sites.items():
                grid=self.gs[ig]
                at0=(0,ix,iu)
                initial_trial=C.actual_six(grid,candidate,at0)
                initial_values,initial_directions=C.principal(initial_trial)
                signed=sign*initial_values
                weakest=int(np.argmin(signed))
                strongest=1-weakest
                if float(np.min(signed))<=0:
                    continue
                debt=0.
                for ih in phases:
                    values,_=C.principal(C.actual_six(grid,candidate,(ih,ix,iu)))
                    debt=max(debt,-float(np.min(sign*values)))
                # Prefer the smaller true physical curvature change. This
                # choice is heuristic; only the full nonlinear merit accepts.
                if debt<=.003 or float(signed[weakest])>=.6*debt:
                    continue
                current=C.actual_six(grid,self.c,at0)
                current_values,_=C.principal(current)
                if float(np.min(sign*current_values))<=0:
                    continue
                for key in list(self.walls):
                    if (key[0]=='own-initial-elliptic-branch' and key[1]==ig
                            and key[3]==ix and key[4]==iu):
                        del self.walls[key]
                cov,value,pq=C.curvature_covectors(current,initial_directions[:,weakest],sign)
                row=C.coefficient_row(grid,at0,cov)
                margin=1e-5
                key=('own-initial-curvature-release',ig,*at0,sign,
                     *np.round(np.outer(pq,pq).ravel(),10))
                self.walls[key]=row,value+margin
                # Keep the transverse principal direction of the initial
                # surface positive. A successful trial then crosses through
                # a parabolic point into an actual saddle instead of merely
                # relabelling the sign of a definite second form.
                cov2,value2,pq2=C.curvature_covectors(current,initial_directions[:,strongest],-sign)
                row2=C.coefficient_row(grid,at0,cov2)
                floor=.1*float(np.max(sign*current_values))
                key2=('own-initial-retained-principal',ig,*at0,sign,
                      *np.round(np.outer(pq2,pq2).ravel(),10))
                self.walls[key2]=row2,value2+floor
                if not self.release_fixture_done and len(checks)<6:
                    checks.append(self.check(grid,at0,row,
                        lambda six,p=pq,sg=sign:C.curvature_functional(six,p,sg)))
                    checks.append(self.check(grid,at0,row2,
                        lambda six,p=pq2,sg=-sign:C.curvature_functional(six,p,sg)))
                selected.append((ig,ix,iu))
                if len(observations)<6:
                    j,x=grid.labels[ix]
                    observations.append(dict(grid=grid.label,chart=int(j),x=float(x),
                        u=float(grid.u[iu]),initial_weak_principal=float(signed[weakest]),
                        actual_positive_time_debt=debt,initial_saddle_margin=margin,
                        retained_initial_principal_floor=floor))
            if checks:
                self.release_fixture_done=True
            C.R.emit('actual-discovery-initial-curvature-release',
                source=source,selected_material_points=len(selected),
                obsolete_trial_branch_rows_discarded=discarded,
                initial_phase_contact_differentials=checks,selected_examples=observations,
                initial_surface_really_changes=True,nonlinear_mask_unchanged=True,
                no_fixed_metric_changed=True,whole_continuous_proof=False)

    C.Contacts=Contacts
