"""Enclose one actual negative support foot of the 79-ppm initial sphere.

The two signed tests use the same certified physical scale as the original
position verifier. The angular end phi=pi/2 and a midpoint of meridian cell
61 are exact material labels; no extremum or numerical differentiation is used.
"""
import json
import sys
from pathlib import Path
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as data
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import A,one,zero,c,q,panel,curves
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import jets


def midpoint(coeff):
    row=[p(one) for p in coeff]
    while len(row)>1:
        row=[(x+y)/2 for x,y in zip(row,row[1:])]
    return row[0]


def main():
    data.initialize(sys.argv[4])
    j,k=239,61
    grid=c.cfg['mesh']
    X=curves(panel(j),k,j)[1][0]
    onejet=jets(X,k)
    p,U,V=[list(q.scale*midpoint(x) for x in onejet[j:j+3]) for j in (0,3,6)]
    N=[V[(i+1)%3]*U[(i+2)%3]-V[(i+2)%3]*U[(i+1)%3] for i in range(3)]
    length=sum(v*v for v in N).sqrt()
    assert length>0
    N=[v/length for v in N]
    H=sum(x*y for x,y in zip(p,N))
    assert H< A('-.16')
    assert H>A('-.18')
    assert N[2]<A('-.95') and p[2]>A('.29')
    result=dict(j=j,k=k,v=str((grid[k]+grid[k+1])/2),x=[str(v) for v in p],
                normal=[str(v) for v in N],support=str(H),shifted=str(H-A('.70')*N[2]))
    print('NEGATIVE_SUPPORT',json.dumps(result),flush=True)
    Path('negative-support.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
