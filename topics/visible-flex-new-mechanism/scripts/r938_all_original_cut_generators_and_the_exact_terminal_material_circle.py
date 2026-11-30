"""Reconstruct original cut generators and use the exact inverse only for the two proven TC identities."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import brentq
from r859_material_two_jets_with_variations import Jet
from r879_registered_full_arclength_material import TC
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION,RING_START,RING_END,LEFT,RIGHT_START,TOTAL
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import KNOTS
from r931_registered_alternating_bridge_and_two_remaining_shoulders import Candidate as OriginalCandidate


def registered_cuts(port):
    clock=port.clock;outer=getattr(port.world,'outer',None)
    original=list(OriginalCandidate.cuts(port))
    if clock.prefix[-2]!=TOTAL or clock.knots[-2]!=TC or any(min(c)<=0 for c in clock.controls):
        raise ValueError('different material or nonpositive material inverse')
    def compute():
        marks=[];comparisons=[];legacy=[]
        def arc(s,origin,terminal=False):
            x=float(s)
            raw=brentq(lambda t:float(clock.at(Jet(t)).value)-x,0.,1.,xtol=5.e-15)
            legacy.append(float(raw))
            if terminal:
                if x!=float(TOTAL):raise ValueError('different declared terminal arclength')
                t=float(TC);comparisons.append(dict(origin=origin,exact_arc=str(TOTAL),exact_material=str(TC),
                    old_binary=float(raw).hex(),registered_binary=t.hex(),same_exact_label=True))
            else:t=float(raw)
            marks.append((t,origin))
        for j,s in enumerate(np.linspace(float(clock.left),float(clock.right),port.world.cells+1)):
            arc(s,['R895-uniform-central',j])
        if port.world.method=='outgoing':
            start=float(clock.right);end=float(clock.prefix[-2]);te=float(clock.knots[-2])
            for frac in (.25,.5,.75):
                arc(start+(end-start)*frac,['R895-outgoing-quarter-arclength',frac])
            direct=[te,te+(1-te)/4,te+(1-te)/2,te+3*(1-te)/4]
            for j,t in enumerate(direct):
                marks.append((t,['R895-direct-positive-clock-material',j]));legacy.append(t)
            comparisons.append(dict(origin=['R895-direct-positive-clock-material',0],exact_arc=str(TOTAL),
                exact_material=str(TC),old_binary=te.hex(),registered_binary=te.hex(),same_exact_label=True))
        special=[EXTENSION,EXTENSION+Q(11,200),Q(1,10),Q(7,10),
                 RING_START-Q(1,20),RING_START,(RING_START+RING_END)/2,RING_END,RING_END+Q(1,20)]
        for i,s in enumerate(special):arc(s,['R917-hard-and-tilted-circles',i,str(s)])
        if port.world.method=='outgoing':
            if outer.right!=float(TOTAL) or outer.edges[-1]!=outer.right:raise ValueError('different finite terminal cell')
            for i,s in enumerate(outer.edges):arc(s,['R917-generated-finite-turn-edge',i],i==len(outer.edges)-1)
        for i,s in enumerate(list(KNOTS)+port.transition_open_cuts()):
            arc(s,['R931-true-collar-and-match',i,str(s)])
        if {float(t).hex() for t in original}!={v.hex() for v in legacy}:
            raise ArithmeticError('source-labelled reconstruction differs from the actual original R931 cut set')
        values=sorted({t for t,unused in marks})
        return dict(material=values,original_material_hex=[float(v).hex() for v in original],source_labels=[[v.hex(),o] for v,o in marks],terminal_same_circle=comparisons,
                    discarded_based_on_world_position_or_distance=0)
    rec=port.world.book.unit('R938_all_original_generators_and_analytic_TC_inverse',
                    [port.port_id,clock.record,port.world.cells,[] if outer is None else [float(v).hex() for v in outer.edges],list(map(float,original))],compute)
    port.cut_provenance=rec
    return rec['material']


if __name__=='__main__':raise SystemExit('Use the registered full-shell input with a real physical clock.')
