"""Enclose registered material tangents of the compact periodic disk charts before changing the true physical world."""
from fractions import Fraction as R
from pathlib import Path
import json
import numpy as np
import certified_changed_label_positions as marks
import attained_both_positive_material_layers as chart
import combined_positive_material_clock as combined
from compact_metric_identity_patches import DEN as PATCH_DEN
from registered_world_tangents import moved_basis,actual_packet
import actual_registered_physical_step as step
from certified_changed_label_positions import time_span,scalar_jet,derivative_bounds,round_near,sqrt_bounds,cert
from handed_physical_world_with_harmonic_loads import restore
from bound_actual_positive_clock_and_physical_world import CHART_TYPE,CHART_DATA,CHART_MEM

def true_tangent_interval(K,world_times,den,layers,patches,chart_times,chart_den,t,q,v):
    unit=2**112
    q=list(map(lambda z:R(float(z)),q));v=list(map(R,v));sx=R(0);sv=R(0)
    for p in patches:
        center=[R(float(z)) for z in p['q']];radius=R(float(p['radius']));tau=R(float(p['time_radius']))
        temporal=1-((R(float(t))-R(float(p['time'])))/tau)**2
        if temporal<=0:continue
        w=temporal**4;delta=[a-b for a,b in zip(q,center)];delta=[z-round(z) for z in delta]
        P=[[R(int(z),PATCH_DEN) for z in row] for row in p['matrix']]
        # Infinity-norm bounds for the whole C3 torus map, including both sides of its support boundary.
        m=max(sum(abs(z) for z in row) for row in P)
        L=1+17*w*m;H=256*w*m/radius
        b=1-sum(z*z for z in delta)/radius**2
        newq=q.copy();newv=v.copy()
        if b>0:
            dv=sum(x*y for x,y in zip(delta,v))
            for i,row in enumerate(P):
                md=sum(x*y for x,y in zip(row,delta));mv=sum(x*y for x,y in zip(row,v))
                newq[i]=q[i]+w*b**4*md
                newv[i]=v[i]+w*(b**4*mv-8*b**3*dv*md/radius**2)
        qr=[round_near(z,unit) for z in newq];vr=[round_near(z,unit) for z in newv]
        sv=L*sv+H*sx*max(map(abs,v))+max(x[1] for x in vr)
        sx=L*sx+max(x[1] for x in qr)
        q=[x[0]%1 for x in qr];v=[x[0] for x in vr]
    j,w=time_span(t,chart_times)
    for c in layers:
        for dim in range(2):
            a,b=c[j,dim],c[j+1,dim]
            jet=(1-w)*scalar_jet(q,a,chart_den)+w*scalar_jet(q,b,chart_den)
            lip,hess=(1-w)*derivative_bounds(a,chart_den)+w*derivative_bounds(b,chart_den)
            y,er=round_near(v[dim]+sum(d*z for d,z in zip(jet[1:],v)),unit)
            x,ex=round_near(q[dim]+jet[0],unit)
            sv=(1+lip)*sv+hess*sx*max(map(abs,v))+er
            sx=(1+lip)*sx+ex
            q[dim]=x%1;v[dim]=y
    i,u=time_span(t,world_times)
    def vector(c):
        du=cert.marks.exact_at(c,q,1,0);dv=cert.marks.exact_at(c,q,0,1)
        return [(v[0]*x+v[1]*y)/den for x,y in zip(du,dv)]
    cert.marks.N,cert.marks.M=K.shape[1:3]
    v0,v1=vector(K[i]),vector(K[i+1])
    z=[(1-u)*a+u*b for a,b in zip(v0,v1)]
    L,H=(1-u)*derivative_bounds(K[i],den)+u*derivative_bounds(K[i+1],den)
    return z,L*sv+H*sx*max(map(abs,v))



def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    step.core.ctx.prec=180
    bound=restore(p);K,tk,den,*_=bound
    step.physical.restore=lambda _:bound
    D=json.loads((p/CHART_DATA).read_text())
    if CHART_TYPE!='patches' or not D['finished'] or not D['patches']:raise ValueError('missing returned disk map')
    E=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    nodes=np.asarray(E['nodes'])
    with np.load(p/CHART_MEM,allow_pickle=False) as z:layers=list(z['layers'].copy())
    if any(np.any(a[0]) or min(chart.diagonal_bound(a))<=0 for a in layers) or not all(combined.valid(a,E['guards']) for a in D['patches']):
        raise ValueError('historical map is not positive or moves a protected mark')
    clock=combined.Clock(layers,D['patches'])
    point=chart.parent.points;q=np.unique(np.vstack([point(k,v) for k,v in (((67,71),.341),((61,67),.784),
                          ((47,53),.213),((43,47),.513),((29,31),.773))]),axis=0)
    T0=chart.parent.geom.Basis(q,*chart.SH,1).jets(K[0].astype(float)/den)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    results=[]
    for t in np.unique([1.,*[a['max_time'] for a in D['steps'] if 'max_time' in a]]):
        T=actual_packet(K,tk,t,moved_basis(q,t,clock,nodes),den)[:,1:3]
        Z=W@T;ev,ax=np.linalg.eigh(Z@Z.swapaxes(1,2))
        for side,ii in enumerate([np.argmin(ev[:,0]),np.argmax(ev[:,1])]):
            vec=ax[ii,:,side]@W[ii];vec/=np.linalg.norm(vec)
            seq=[R(int(x),2**30) for x in np.rint(vec*2**30)]
            y,err=true_tangent_interval(K,tk,den,layers,clock.patches,nodes,chart.DEN,t,q[ii],seq)
            first,e0=true_tangent_interval(K,tk,den,[],[],nodes,chart.DEN,0.,q[ii],seq)
            if e0!=0:raise ArithmeticError('unexpected error in the initial material tangent')
            den0=sum(x*x for x in first);l,h=sqrt_bounds(sum(x*x for x in y));bot=max(R(0),l-err)**2/den0;top=(h+err)**2/den0
            own=max(R(0),1-top) if side==0 else max(R(0),bot-1)
            free=own/(2-own if side==0 else 2+own);unit=10**12
            results.append(dict(t=float(t),q=q[ii].tolist(),side=side,direction=[int(x*2**30) for x in seq],
                           own=int(own*unit),free=int(free*unit),denominator=unit,tangent_error=float(err)))
    (out/'directed_registered_tangents_after_the_actual_compact_disk_changes.json').write_text(json.dumps(results))
    print('directed registered tangents after the actual compact disk changes',results,flush=True)
    step.main()


if __name__=='__main__':main()
