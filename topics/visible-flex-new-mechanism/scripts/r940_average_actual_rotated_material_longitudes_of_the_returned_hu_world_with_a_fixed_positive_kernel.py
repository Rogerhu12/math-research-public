"""Apply positive spatial averages to the real metric-and-curvature Hu cap and reprice the induced first form."""
import json
import sys
from pathlib import Path

import numpy as np
import r940_glue_the_same_physical_hu_material_disks_by_interpolating_their_full_tangent_metrics_and_shape_operators as slow

disks=slow.disks


def recover(parent,make):
    fit=json.loads(next(parent.rglob('continuous-hu-patch-poses-and-transition-coefficients-of-the-new-initial-metric.json')).read_text())
    actual=json.loads(next(parent.rglob('slow-logarithmic-full-gram-and-shape-operator-transitions-of-the-actual-hu-cap.json')).read_text())
    rows=[v for v in actual['independent'] if v['log_length'] is not None]
    best=min(rows,key=lambda v:(max(x['gram'] for x in v['sections']),max(x['focal'] for x in v['sections'])))
    tags=actual['patches'];rad=actual['tube'];physical,old,knots,_=disks.chord.restore_saved(parent,make)
    def world(n,nu,r,times):
        data=physical(n,nu,r,times,rad);r=data[0.][1].radii
        clock=disks.phase_jet(*map(np.asarray,actual['material_clock']),r)
        z={t:disks.complete(v[1],t,old,clock) for t,v in data.items()}
        del data
        _,template=disks.install({1.:z[1.]},r,nu,tags,fit['template_cap'])
        for t,y in z.items():
            new=slow.pose.new_world(y,template,fit,actual['previous_gain'],t)
            z[t]=y+actual['previous_strength']*(new-y)
        del template
        last=z[1.]
        return {t:slow.install(y,last,r,nu,tags,best['log_length'],actual['cap'])[0] for t,y in z.items()},r
    return world,tags,knots,best


def smoothstep(x):
    u=np.clip(x,0.,1.)
    return np.stack((u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2,60*u*(1-u)*(1-2*u)))


def transition(r,lo,hi):
    h=hi-lo;w=smoothstep((r-lo)/h);w[1]/=h;w[2]/=h*h
    return w


def weight(r,inner,outer):
    rise=transition(r,.010,inner);fall=transition(r,outer,1.048)
    fall[0]=1.-fall[0];fall[1:]*=-1
    return np.stack((rise[0]*fall[0],rise[1]*fall[0]+rise[0]*fall[1],
                     rise[2]*fall[0]+2*rise[1]*fall[1]+rise[0]*fall[2]))


def difference(z,rr,nu,width,turn):
    if nu%64:raise ValueError('the exact common angular shifts must be present')
    a=z.reshape(6,len(rr),nu,3);res=np.zeros_like(a)
    # Finite, positive Fourier multiplier. Each summand is an actual registered position.
    nodes=np.arange(-width,width+1);weights=(1.+np.cos(np.pi*nodes/(width+1)));weights/=weights.sum()
    for j,w in zip(nodes,weights):
        beta=-2*np.pi*j*turn/64;co=np.cos(beta);ss=np.sin(beta)
        rot=np.array([[co,-ss,0.],[ss,co,0.],[0.,0.,1.]])
        res+=w*(np.roll(a,-int(j)*(nu//64),axis=2)@rot.T)
    return res-a


def combine(z,d,rr,nu,w,amp):
    x=z.reshape(6,len(rr),nu,3);a,b,c=(w*amp)[:,:,None,None]
    y=x+d*a
    y[1]+=d[0]*b;y[3]+=2*d[1]*b+d[0]*c;y[4]+=d[2]*b
    return y.reshape(6,-1,3)


def peaks(rows):
    return {k:max(s[k] for s in rows) for k in ('gram','focal','ordinary','opposite','rim','forced','maxnorm')}


def run(c,parent,make,geom,saved):
    world,tags,knots,restored=recover(parent,make);r=c['tube'];flag=c['flag'];center=np.array([v[0] for v in tags])
    critical=[max(restored['sections'],key=lambda a:a[x])['t'] for x in ('gram','focal','ordinary','opposite','forced')]
    times=np.unique(np.r_[0.,.25,.5,.75,1.,critical]);ranges=np.array(c['Plate'].SPANS).ravel()
    path=c['out']/'positive-averages-of-the-attained-moving-hu-longitudes-and-their-own-initial-metrics.json'
    report=dict(parent=restored['log_length'],patches=tags,construction=[],independent=[]);dest=path.with_suffix('.partial')
    def save():
        dest.write_text(json.dumps(report,separators=(',',':')));dest.replace(path)
    def evaluate(z,x,nu,choice,filled=None):
        width,turn,amp,inner,outer=choice;w=weight(x,inner,outer)
        d={t:difference(y,x,nu,width,turn) for t,y in z.items()} if filled is None and width else filled
        ref=z[0.] if not width else combine(z[0.],d[0.],x,nu,w,amp)
        rows=[]
        for t,y in z.items():
            final=y if not width else combine(y,d[t],x,nu,w,amp)
            row=disks.measures(final,ref,x,nu,r,flag,t==1.);row['t']=float(t);rows.append(row)
        return rows
    xx=np.unique(np.r_[saved,center,ranges,np.linspace(.002,1.057,57)])
    z,x=world(121,64,xx,times)
    base=[0,1.,0.,.22,.85]
    for width,turn in ((0,1.),(3,1.),(7,1.),(12,1.),(12,0.),(19,1.),(19,.55)):
        d={t:difference(y,x,64,width,turn) for t,y in z.items()} if width else None
        cs=[base] if not width else [[width,turn,amp,inner,outer] for amp,inner,outer in ((.35,.22,.85),(.78,.22,.85),(1.,.22,.85),(.85,.13,.92))]
        for choice in cs:
            rows=evaluate(z,x,64,choice,d);report['construction'].append(dict(parameters=choice,sections=rows));save()
            print('POSITIVE WHOLE HU LONGITUDE FIELD',choice,peaks(rows),rows[-1]['signed'],flush=True)
    del z,d
    suits=[u for u in report['construction'] if u['parameters'][0]]
    constraints=['gram','focal','ordinary','forced']
    chosen=[base]
    for key in constraints:
        row=min(suits,key=lambda u:max(v[key] for v in u['sections']));chosen.append(row['parameters'])
    chosen.append(max(suits,key=lambda u:u['sections'][-1]['signed'][0])['parameters'])
    chosen=list(dict.fromkeys(map(tuple,chosen)))
    tt=np.unique(np.r_[times,knots,.45*knots[:-1]+.55*knots[1:]])
    xx=np.unique(np.r_[saved,center,ranges,np.linspace(.00113,1.059,97),np.concatenate([a[0]+a[2]*np.array([-.43,.17,.38]) for a in tags])])
    z,x=world(201,192,xx,tt)
    for choice in chosen:
        rows=evaluate(z,x,192,choice);report['independent'].append(dict(parameters=choice,sections=rows));save()
        print('INDEPENDENT POSITIVE HU PHYSICAL LONGITUDE FILTER',choice,peaks(rows),rows[0]['positive_area'],rows[-1]['signed'],flush=True)


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,p,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)
