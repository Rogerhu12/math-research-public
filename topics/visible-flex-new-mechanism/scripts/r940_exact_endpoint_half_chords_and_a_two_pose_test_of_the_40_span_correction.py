"""Two exact axis traces and a temporal point test on the
40-interval correction. All material and temporal closures stay in
the original labels. Exact physical amplitudes include the global scale.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,c,q,report,panel,curves,initialize)
from r940_one_coordinate_invariant_metric_center_from_the_full_time_bernstein_inequalities import prices,lower,choose

def trace(j,axis,x):
 z,aff,cub,shift=curves(panel(j),0,j)
 return [q.scale*p[axis][0](x) for p in aff[:2]]

def main():
 initialize(sys.argv[4])
 X,X1=trace(0,0,-one)
 Y,Y1=trace(239,1,one)
 delta=X-Y;span=X-X1
 report('ENDPOINTS',X=str(X),X1=str(X1),Y=str(Y),Y1=str(Y1),gap=str(delta),change=str(span))
 assert delta>A('.8964') and span>A('.0004')
 j=110;x=-A(5)/9;v=A('.27245')
 knots=c.cfg['mesh']
 k=next(i for i in range(len(knots)-1) if knots[i]<v and v<knots[i+1])
 u=(v-knots[k])/(knots[k+1]-knots[k])
 report('POINT',j=j,k=k,x=str(x),v=str(v),u=str(u),step_den=5)
 parts,Q=prices(j,k,x,u,5)
 assert lower(Q,4096)>77
 choose(parts,9,79)
if __name__=='__main__':main()
