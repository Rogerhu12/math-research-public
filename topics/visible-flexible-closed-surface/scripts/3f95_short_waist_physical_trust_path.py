"""Follow physical Newton trust paths and preserve the best independently checked common-metric field.

A temporary trial may exchange part of its peak error for lower global strain.  Only a state
beating the original four peak readings and passing the sampled physical gates is saved as a successor.
"""
import argparse,json,importlib.util
from pathlib import Path
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj


L=module('3f95_short_waist_low_band_positions');N=L.N


def true_residual(path,a,dynamic,nu):
    base,lin,quad=path
    e,f,g=base+a*(lin+a*quad)
    if dynamic:
        h=1+2*e.reshape(-1,nu).mean(axis=1).repeat(nu)
        k=1+2*g.reshape(-1,nu).mean(axis=1).repeat(nu)
        if min(h.min(),k.min())<=0:raise ArithmeticError('singular metric')
        e=((1+2*e)/h-1)/2;g=((1+2*g)/k-1)/2;f=f/np.sqrt(h*k)
    return np.sqrt(e*e+f*f+g*g),np.abs(e+g)+np.hypot(e-g,np.sqrt(2)*f)


def main():
    p=argparse.ArgumentParser();p.add_argument('warm',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--reference',type=Path);p.add_argument('--rad',type=int,default=74);p.add_argument('--angles',type=int,default=174)
    p.add_argument('--steps',type=int,default=24);p.add_argument('--active',type=int);p.add_argument('--free-amplitude',action='store_true')
    o=p.parse_args();f=np.load(o.warm);S=N.Eq.space(N.A,N.A.O.Outer(),int(f['spans']),f['ks'],int(f['equator_multiplicity']) if 'equator_multiplicity' in f else 1)
    if o.angles<=2*max(S.ks):raise ValueError('target sampling must exactly capture the mean')
    c=N.Eq.load(o.warm,S);oldc=c.copy();ref=N.Eq.load(o.reference,S) if o.reference else None
    gset=[L.J2.replace(N.A.Grid(S,o.rad+d,o.angles+n,b)) for d,n,b in [(0,0,.27),(9,12,.73),(18,30,.04),(4,24,0.)]]
    def obs(x):
        for g in gset:N.D.install(g,x if ref is None else ref)
        return [g.evaluate(x,True) for g in gset]
    initial=[a[0] for a in obs(c)];parent_pk=max(a['peak'] for a in initial)
    nr=o.active or len(S.ks);B=L.Directions(S,nr)
    if o.free_amplitude:B.constraint[:]=0.
    def assemble(g,rows,weight):
        if ref is None:
            H,b,cost=B.linear(g,c,None,weight)
        else:H,b=B.equations(g,rows,[0],0.,weight)
        return H,b
    o.out.mkdir(exist_ok=True,parents=True)
    best=parent_pk;history=[];beststep=0;bestc=c.copy();bestrow=initial
    def save():
        np.savez(o.out/'field.npz',c=bestc,spans=S.spans,ks=S.ks,eps=S.m.eps,roots=S.m.bs,equator_multiplicity=S.equator_mult)
        d=dict(parent=L.sha(oldc),reference=L.sha(np.load(o.reference)['c']) if ref is not None else None,field=L.sha(bestc),best_step=beststep,
               initial=initial,selected=bestrow,free_amplitude=o.free_amplitude,history=history)
        (o.out/'actual.json').write_text(json.dumps(d,default=float))
    save()
    for it in range(o.steps):
        stage=(it//4)%4
        pnorm=(2,4,8,12)[stage]
        w=(0.,3.,30.,140.)[stage]
        rows=obs(c);H,b=assemble(gset[it%len(gset)],rows[it%len(gset)],w)
        ms=np.array([np.mean(np.linalg.norm(x[1],axis=1)**pnorm) for x in rows]);old=np.mean(ms)**(1/pnorm)
        proposals=[]
        for damp in (1e-9,1e-7,1e-5,.001,.025):
            try:dx=L.direction(B,H,b,damp)
            except np.linalg.LinAlgError:continue
            lines=[L.curve(g,x,dx) for g,x in zip(gset,rows)]
            for scale in (1.,.74,.51,.32,.19,.10,.045,.018,.007):
                vv=[true_residual(q,scale,ref is None,len(g.u)) for g,q in zip(gset,lines)]
                met=np.mean([np.mean(rr**pnorm) for rr,pk in vv])**(1/pnorm)
                pk=max(np.max(z) for rr,z in vv)
                if met<old*(1-1e-7) and pk<max(3*best,1.7*max(x[0]['peak'] for x in rows)):
                    proposals.append((met,pk,damp,scale,dx))
        active=None
        for val,mx,dm,alpha,dx in sorted(proposals,key=lambda a:a[0]):
            z=c+alpha*dx;nr=[v[0] for v in obs(z)]
            if abs(max(i['peak'] for i in nr)-mx)>3e-12:raise ArithmeticError('finite line identity failed')
            if max(i['K'] for i in nr)>2.696:continue
            hold=gset[1].compare(z)
            if hold['held_sample']<.191 or hold['D_sample']>3.698:continue
            active=(z,nr,val,mx,dm,alpha,hold);break
        if active is None:
            print('finite trust path has no step',it,pnorm,old,len(proposals),flush=True)
            if stage==3:break
            continue
        c,rr,val,mx,dm,alpha,hold=active
        r=dict(step=it+1,p=pnorm,norm=val,peak=mx,damp=dm,scale=alpha,K=max(z['K'] for z in rr),images=hold)
        history.append(r)
        if mx<best and all(z['peak']<old['peak'] for z,old in zip(rr,initial)):
            best=mx;bestrow=rr;bestc=c.copy();beststep=it+1
        save();print('physical trust path',r,'selected peak',best,flush=True)
    print('selected',L.sha(bestc),best,beststep,'last',L.sha(c),flush=True)


if __name__=='__main__':main()
