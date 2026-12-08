"""Audit retained quadratic fields independently at all original time knots and every midpoint."""
from pathlib import Path
import json
import numpy as np
import geometry as E
from quadratic_physical import Station,check,signed_witness

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    K=np.fromfile(p/'complete-forward-area-shear-material-charts.bin','<f8').reshape(69,81,73,3)
    g=np.fromfile(p/'static-positive-tensor-in-the-forward-area-shear-chart.bin','<f8').reshape(81,73,3)
    base=np.load(p/'complete-shape-first-offset-affinities.npz')
    q=np.load(p/'ambient-quadratic-physical-torus-and-periods.npz')
    knots=q['times'];cs=q['coeff']
    if len(knots)!=16 or knots[0]!=0 or knots[-1]!=1:raise ValueError('incomplete retained physical field')
    full=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6,knots,base['times']]);ts=np.unique(np.r_[full,(full[:-1]+full[1:])/2])
    grids=(E.grid(115,127,.237),E.grid(141,151,.319),E.grid(49,57,.283))
    rows=[];fd=None
    for i,t in enumerate(ts):
        co=np.array([np.interp(t,knots,cs[:,k]) for k in range(23)])
        b=np.array([np.interp(t,base['times'],base['coeff'][:,k]) for k in range(6)])
        st=Station(w,C,t,b,K,g,*grids)
        if i==0:H,A=st.periods(co,False)
        if t==.5:fd=check(st,co,A)
        y=st.state(co,A,False);rows.append([t,*y['H'],y['focal'],y['ball'],y['metric'],y['scale']])
        if t==0:first=y['marks']
        if t==1:motion=[signed_witness(first,y['marks'],sig)['lower']/2.66478 for sig in (1,-1)]
        if i%40==0:print('held positive chart and quadratic shape',i,len(ts),rows[-1],flush=True)
    v=np.array(rows);maxima=v[:,3:6].argmax(0)
    report=dict(times=len(ts),H_ranges=np.ptp(v[:,1:3],axis=0).tolist(),focal_balls_metric=v[:,3:6].max(0).tolist(),
            worst_times=v[maxima,0].tolist(),signed_motion=[float(c) for c in motion],independent_derivative=fd,all_samples=rows)
    (o/'complete-quadratic-torus-held-audit.json').write_text(json.dumps(report,indent=1))
    print('entire retained ambient-quadratic material family', {k:v for k,v in report.items() if k!='all_samples'},flush=True)
if __name__=='__main__':main()
