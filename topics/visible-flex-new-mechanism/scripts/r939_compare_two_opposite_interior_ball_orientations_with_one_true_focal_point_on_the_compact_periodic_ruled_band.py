"""Use four saved endpoint boxes and one true curvature to test both global orientations."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_bound_the_complete_diameter_change_of_a_moving_periodic_ruled_band_and_test_two_actual_closed_returns as band


def run(cfg,old,out):
    ctx.prec=150
    summary=(old/'summary.json').read_bytes()
    if hashlib.sha256(summary).hexdigest()!=cfg['band_summary_sha']:raise ValueError('wrong endpoint certificate')
    data=json.loads(summary)
    scale=arb(data['endpoints'][0]['scale'][0]).union(arb(data['endpoints'][0]['scale'][1]))
    boxes=np.load(old/'compact-directed-position-boxes.npy')
    par=list(map(band.exact,cfg['compact']))
    width=band.exact(cfg['half_width']);demand=band.exact('0.18')
    def point(station,side):
        i=station
        z=boxes[2*i+(side==1)]
        X=[(arb(int(lo))/cfg['xy_scale']).union(arb(int(hi))/cfg['xy_scale']) for lo,hi in z]
        d,p,h,j=band.directors(par,scale,2*arb.pi()*station/cfg['end_bins'])
        speed=band.norm(p);e=[g/speed for g in p];f=band.cross(d,e)
        r=side*width
        N=[(r*v-u)/(1+r*r).sqrt() for u,v in zip(e,f)]
        return X,N
    count=len(boxes)//2
    theta=np.arange(count)*2*np.pi/count
    D,P,_,_=band.trig(np.asarray(cfg['compact'],float),theta)
    E=P/np.linalg.norm(P,axis=1)[:,None];F=np.cross(D,E)
    rr=np.array([-float(width),float(width)])
    NN=((rr[None,:,None]*F[:,None,:]-E[:,None,:])/np.sqrt(1+rr[None,:,None]**2)).reshape(-1,3)
    XX=(boxes[:,:,0]+boxes[:,:,1])/(2*cfg['xy_scale'])
    rows=[]
    picks=[]
    for sign in (-1,1):
        centers=XX+sign*float(demand)*NN
        best=(-1,None,None)
        for i in range(0,len(XX),32):
            dd=np.sum((centers[i:i+32,None,:]-centers[None,:,:])**2,axis=-1)
            a,b=np.unravel_index(np.argmax(dd),dd.shape)
            best=max(best,(float(dd[a,b]),int(i+a),int(b)))
        _,i,j=best
        picks.append((sign,i//2,2*(i%2)-1,j//2,2*(j%2)-1))
    print('ACTUAL_ARCHIVE_ROW_WITNESSES',picks,flush=True)
    for sign,i,si,j,sj in picks:
        x,n=point(i,si);y,m=point(j,sj)
        D=[a-b for a,b in zip(x,y)];V=[sign*(a-b) for a,b in zip(n,m)]
        c=band.dot(D,V);g=64-band.dot(V,V);d=band.dot(D,D)
        root=(c+(c*c+g*d).sqrt())/g
        clearance=band.norm([a+demand*b for a,b in zip(D,V)])-8*demand
        print('DIRECTED_INTERIOR_TEST',sign,i,si,j,sj,str(root),str(clearance),str(D),str(V),flush=True)
        rows.append(dict(sign=sign,marks=[[i,si],[j,sj]],rolling_radius_lower=str(root.lower()),violation_at_point_18=str(clearance.lower())))
    i=293
    d,p,h,j=band.directors(par,scale,arb.pi()*i/256)
    k=band.dot(band.cross(d,p),h)/band.norm(p)**3
    B=(abs(k)+(k*k+4).sqrt())/2
    cap=1/B
    passes=cap<demand and all(arb(z['rolling_radius_lower'])>demand for z in rows)
    res=dict(both_excluded=bool(passes),orientations=rows,center_mark=[i,0],principal_curvature_lower=str(B.lower()),largest_reach_upper=str(cap.upper()),old_position_boxes=4,new_position_integrals=0)
    (out/'summary.json').write_text(json.dumps(res,indent=2)+'\n')
    print('TWO_ORIENTATIONS_GLOBAL_CLOSURE_EXCLUSION',json.dumps(res),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
