"""Read finite amplitudes on the existing true spatial direction and certify its endpoint transfer."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r939_change_all_spindle_frames_by_one_rotated_integrable_cartesian_field_so_that_the_full_metric_difference_is_exactly_affine as design

prev=design.prev;cap=design.cap;tr=design.tr


def av(f):
    q=F(f)
    return arb(q.numerator)/q.denominator


def pair(g,J):
    ps,pu=J[1:3]
    E=np.einsum('ij,ij->i',ps,ps);F0=np.einsum('ij,ij->i',ps,pu);G=np.einsum('ij,ij->i',pu,pu)
    det=E*G-F0**2
    n=np.cross(ps,pu)/np.sqrt(det)[:,None]
    e,f,h=np.einsum('kij,ij->ki',J[3:],n)
    trace=(G*e-2*F0*f+E*h)/det
    prod=(e*h-f**2)/det
    curve=.5*(abs(trace)+np.sqrt(np.maximum(0,trace**2-4*prod)))
    eg,fg,gg=g[:,0,0],g[:,0,1],g[:,1,1];dg=eg*gg-fg**2
    trace=(gg*E-2*fg*F0+eg*G)/dg
    eig=(abs(trace-2)+np.sqrt(np.maximum(0,trace**2-4*det/dg)))/2
    return eig,curve


def movie(z0,z1,it,h):return z0['world'][it]+h*(z1['world'][it]-z0['world'][it])


def screen(z0,z1,h):
    im=np.flatnonzero(z0['times']==.5)[0];P=cap.tangent(movie(z0,z1,im,h));g=tr(P)@P
    er=(-1.,0,0);kk=(-1.,0,0)
    for it in range(len(z0['times'])):
        e,k=pair(g,movie(z0,z1,it,h))
        i=int(np.argmax(e));j=int(np.argmax(k))
        er=max(er,(float(e[i]),it,i));kk=max(kk,(float(k[j]),it,j))
    def note(p):
        v,it,i=p
        return dict(value=v,time=float(z0['times'][it]),si=float(z0['s'][i]),ui=float(z0['u'][i]),time_index=it,space_index=i)
    return dict(metric=note(er),curvature=note(kk))


def actual(z0,z1,h):
    z={k:v for k,v in z0.items() if k not in ('world','reference')}
    z['world']=z0['world']+h*(z1['world']-z0['world'])
    P=cap.tangent(z['world'][np.flatnonzero(z['times']==.5)[0]])
    z['reference']=tr(P)@P
    return z


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048)
    pairs=[(prev.loadz(f'parent/final-six-{i}.npz'),prev.loadz(f'proposed/final-six-{i}.npz')) for i in range(4)]
    for a,b in pairs:
        assert all(np.array_equal(a[k],b[k]) for k in ('times','s','u','poles','pole_normals'))
    report=dict(source_world=47503768811,direction_world=47506765323,full_screens=[],contact_checks=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
    save();cand=[]
    for m in cfg['multipliers']:
        h=m/32
        row=[screen(z0,z1,h) for z0,z1 in pairs]
        peak=max(d['metric']['value'] for d in row);curve=max(d['curvature']['value'] for d in row)
        report['full_screens'].append(dict(m=m,peak=peak,maximum_curvature=curve,locators=row));save()
        if m and peak<.1233956107 and curve<=cfg['curvature_limit']:cand.append((peak,m))
        print('SPINDLE_CONTACT_LINE_SCREEN',m,peak,curve,flush=True)
    keep=0;r=cfg['target_reach'];final_metrics={}
    for peak,m in sorted(cand):
        ck=[];recovered={}
        for j in [3,2,1,0]:
            z0,z1=pairs[j]
            z=actual(z0,z1,m/32)
            b=prev.prev.field.Block(z,cfg,1)
            d=b.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
            opp=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),r))
            ck.append([j,float(max(d['balls'])),opp]);d['opposed']=opp;recovered[j]=d
            if max(ck[-1][1:])>0:break
        report['contact_checks'].append(dict(m=m,results=ck));save()
        print('SPINDLE_CONTACT_LINE_BALLS',m,ck,flush=True)
        if len(ck)==4 and max(v for k in ck for v in k[1:])<=0:
            keep=m;final_metrics=recovered;break
    report['accepted_m_over_32']=keep;h=keep/32
    for j,(z0,z1) in enumerate(pairs):
        z=actual(z0,z1,h);b=prev.prev.field.Block(z,cfg,1)
        if j in final_metrics:d=final_metrics[j]
        else:
            d=b.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
            d['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),r))
        report['final'].append(d);np.savez_compressed(out/f'final-six-{j}.npz',**z);save()
        print('SPINDLE_CONTACT_LINE_FULL',j,json.dumps(d),flush=True)
    ctx.prec=144
    with np.load('proposed/accepted-common-field.npz') as z:
        c=z['controls'];q=z['clock']
    f=F(keep,32)
    mags=[av(f)*sum(av(F.from_float(float(v)))**2 for v in row).sqrt() for row in c]
    scale=max(int(np.ceil(float(v.upper())*1e10))+2 for v in mags)
    d=F(scale,10**10);assert all(v<av(d) for v in mags)
    D0=F('7.146892515')+2*d;D1=F('8.231663265')-2*d;delta=F('2.288903162')
    report['strict_endpoint']=dict(maximum_spatial_displacement=str(av(d)),D0_upper=str(av(D0)),D1_lower=str(av(D1)),
            unmarked_lower=str(av((D1-D0)/2)),material_lower=str(av(delta)),r_minus_tenth_D0=str(av(F('.716')-D0/10)),
            material_margin=str(av(delta-F('.3')*D0)))
    np.savez_compressed(out/'selected-common-field.npz',parent_controls=c,amplitude_numerator=keep,denominator=32,clock=q)
    save();print('SPINDLE_CONTACT_LINE_ENDPOINT',json.dumps(report['strict_endpoint']),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
