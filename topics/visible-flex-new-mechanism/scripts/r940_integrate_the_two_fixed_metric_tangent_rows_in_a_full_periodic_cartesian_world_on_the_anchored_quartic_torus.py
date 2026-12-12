"""A true registered XYZ displacement after the terminally free quartic world and material map."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from density_mob import data
from harmonic_world import grid
import release_the_terminal_material_clock_on_the_actual_cubic_quartic as old
import integrate_the_periodic_torus_coframe_by_anchored_cartesian_cubics as field
from retained_terminally_free_torus_before_integrating_all_tangents import ID,ZIP

parent=old.parent
DEN=2**28
SH=(23,27)
OUT='actual_full_material_cartesian_spline_after_integrating_the_two_tangent_frames_of_the_quartic.json'
PAR='actual_registered_cartesian_world_at_all_knots_of_the_third_quartic_torus.npz'


def restore(p):
    rec=json.loads((p/old.OUT).read_text());previous=old.ID
    if not rec['finished'] or rec['source']!=previous:raise ValueError('another completed terminal-release bank')
    old.ID,old.ZIP=ID,ZIP
    earlier=old.restore(p);mk=earlier[0][-1];curves=old.CurvedCircles(mk.q)
    pick=next((k for k in reversed(rec['selected']) if k is not None),0)
    with np.load(p/old.PAR,allow_pickle=False) as z:
        if int(z['source'])!=previous or int(z['denominator'])!=old.DEN:raise ValueError('different terminal material coefficients')
        j,num=rec['choices'][pick];w=z['world'][max(j,0)];m=z['materials'][max(j,0)];kn=z['knots'].copy()
        ww=np.rint(num*w/16).astype(np.int64);mm=np.rint(num*m/16).astype(np.int64)
    return (*earlier,curves),ww,mm,kn,pick,rec['proof'][pick]


class Body:
    def __init__(self,s,b,full,ref,shape):
        args,w,m,kn,self.pick,self.ep=full
        self.p=old.Body(s,b,args,ref,shape);self.ref=self.p.base.refx
        self.mk=args[0][-1];self.curves=args[-1];self.t=s.t
        self.world=parent.mix(s.t,kn,w)/old.DEN;self.chart=parent.mix(s.t,kn,m)/old.DEN
    def physical(self,q):
        if np.any(self.chart):q,J=self.curves.warp(q,self.chart,self.t,self.mk.q)
        else:J=None
        y=self.p.physical(q)
        if np.any(self.world):y=old.volume.Trace(y).add(y,self.world)
        if J is not None:y=y.copy();y[:,1:3]=J@y[:,1:3]
        return y


def whiten(g):return np.linalg.inv(np.linalg.cholesky(g))

def price(T,w):
    z=w@T;e=np.linalg.eigvalsh(z@z.swapaxes(1,2))
    return np.array([1.-np.min(e[:,0]),np.max(e[:,1])-1.])

def geom(six,r):
    area,n,G,k,_=data(six)
    return r*np.r_[np.max(abs(k)),parent.op.extrema(six[:,0],n,k).max(0)]

def proof(ep,ctrl):
    # At t=1 the disjoint cardinal correction has value at most one local convex average of the controls.
    top=int(np.abs(ctrl[-1]).sum(axis=1).max());end=Fraction(2*top,DEN)
    return dict(D_upper=ep['D_upper'],D_lower=ep['D_lower'],signed=ep['signed'],
                image=float(np.nextafter(float(Fraction(ep['image'])-end),-np.inf)),
                endpoint_displacement=float(np.nextafter(float(end),np.inf)),
                initial_unchanged=True,terminal_cardinal_marks=True)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);full=restore(p)
    args,w,m,kn,pick,ep=full
    v=args[0][0];T,C,controls,fam,*_=v[0];mk=args[0][-1]
    nodes=kn;rq=grid(59,67,.341).reshape(-1,2);q=np.vstack((rq,mk.q));fine_shape=(53,59)
    qa=grid(35,41,.537).reshape(-1,2);qv=np.vstack((grid(61,71,.187).reshape(-1,2),grid(37,43,.619).reshape(-1,2),mk.q))
    ga=grid(53,63,.419).reshape(-1,2)
    theta=2*np.pi*(np.arange(13)+.237)/13;cir=np.stack((np.cos(theta),np.sin(theta)),axis=-1)
    qv=np.vstack((qv,*((u+mk.h*j*cir)%1. for u in mk.q for j in (.3,.65,.93))))
    labels=np.unique(mk.q%1.,axis=0)
    bp,bg,bs,bv=[field.Basis(Q,SH,labels) for Q in (q,qa,ga,qv)]
    bm=field.Basis(labels,SH,labels);ja=bm.at(1.)[0]
    if ja.nnz and np.max(abs(ja.data))>1e-12:raise ArithmeticError('terminal material anchors did not cancel')
    sphere=np.nextafter(ep['D_upper']/10.,np.inf);ref=None;control=[];stats=[];diagnostic=[]
    for j,(s,b) in enumerate(parent.old.frames(fam,controls,T,C,nodes,(39,47))):
        body=Body(s,b,full,ref,(39,47));Y=body.physical(q);six,fd=field.registered_six(body,qa)
        if not j:
            ref=body.ref;wts=[whiten(ref(q)),whiten(Y[:,1:3]@Y[:,1:3].swapaxes(1,2))]
        if j in (0,len(nodes)//2,len(nodes)-1):
            dense,fd2=field.registered_six(body,qa,2**-16)
            diagnostic.append([float(s.t),float(np.max(abs(dense-six))),fd,fd2])
        baseline=geom(six,sphere);B=bp.at(s.t);Gb=bg.at(s.t);cur=[];table=[]
        for target in (0,1):
            zero=np.zeros((int(np.prod(SH)),3))
            V,hist=field.fit(Y[:,1:3],wts[target],B,zero,2.e-5,3) if j else (zero,(0.,[]))
            if s.t==1.:
                size=2*np.max(abs(V).sum(axis=1))
                if size>.75*ep['image']:V*=2.**(-int(np.ceil(np.log2(size/(.75*ep['image'])))))
            v=np.rint(DEN*V).astype(np.int64);cur.append(v)
            best=None;record=[]
            for div in (1,2,4,8,16,32,64):
                ca=np.rint(v/div).astype(np.int64);ge=geom(six+field.evalsix(Gb,ca/DEN),sphere)
                score=price(Y[:,1:3]+np.stack([B[a]@(ca/DEN) for a in (1,2)],axis=1),wts[target])
                record.append([div,float(max(score)),float(max(ge))])
                if max(ge)<max(1.,max(baseline)+1.e-8) and (best is None or max(score)<best[0]):best=(max(score),ca)
            cur.append(best[1] if best is not None else np.zeros_like(v))
            table.append(dict(fit=hist,after_end_budget=record))
        control.append(cur);stats.append(dict(time=float(s.t),geometry=baseline.tolist(),proposals=table))
        if (j+1)%12==0:
            np.savez_compressed(o/PAR,source=ID,denominator=DEN,completed=j+1,control=np.asarray(control).swapaxes(0,1),nodes=nodes,shape=SH,anchors=labels)
            (o/OUT).write_text(json.dumps(dict(finished=False,source=ID,source_zip=ZIP,parent_choice=pick,completed_knots=j+1,proposals=stats,comparison_of_registered_jets=diagnostic)))
    control=np.asarray(control).swapaxes(0,1)
    if np.any(control[:,0]):raise ArithmeticError('initial target was moved')
    trials=[np.zeros_like(control[0])];keys=[[-1,0]]
    for i,v in enumerate(control):
        for div in (1,2,4,8,16,32,64):
            x=np.rint(v/div).astype(np.int64)
            if not any(np.array_equal(x,z) for z in trials):trials.append(x);keys.append([i,div])
    np.savez_compressed(o/PAR,source=ID,denominator=DEN,control=control,nodes=nodes,keys=keys,shape=SH,anchors=labels)
    ends=[proof(ep,v) for v in trials];valid=[i for i,v in enumerate(ends) if v['image']>0]
    S=dict(finished=False,source=ID,source_zip=ZIP,parent_choice=pick,endpoint=ends,keys=keys,proposals=stats,
           comparison_of_registered_jets=diagnostic)
    def save():(o/OUT).write_text(json.dumps(S))
    save()
    small=np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,(np.arange(71)+.623)/71])
    fine=np.unique(np.r_[small,(np.arange(139)+.879)/139,(np.arange(101)+.411)/101,(np.arange(67)+.319)/67])
    def evaluate(schedule,ids,Qgeo,Qmetric,Mb,Gb,st,check,laws=False):
        peaks=np.zeros((len(trials),2,2));feet=np.zeros((len(trials),3));law={i:[] for i in ids};tref=None
        for jj,(ss,bb) in enumerate(parent.old.frames(fam,controls,T,C,schedule,fine_shape)):
            b=Body(ss,bb,full,ref,fine_shape);Ym=b.physical(Qmetric);Yg,_=field.registered_six(b,Qgeo)
            if tref is None:
                if ss.t!=0:raise ValueError('missing initial coframe')
                tref=[whiten(ref(Qmetric)),whiten(Ym[:,1:3]@Ym[:,1:3].swapaxes(1,2))]
            G=Gb.at(ss.t);M=Mb.at(ss.t);cache={}
            for i in ids:
                cc=parent.mix(ss.t,nodes,trials[i])/DEN;key=cc.tobytes()
                if key not in cache:
                    new=Yg+field.evalsix(G,cc)
                    y=Ym[:,1:3]+np.stack([M[a]@cc for a in (1,2)],axis=1)
                    g=geom(new,sphere);v=np.stack([price(y,w) for w in tref])
                    if laws:ll=np.r_[parent.op.moments_and_loads(new,st,False)[0],np.log(data(new)[0].mean())].tolist()
                    else:ll=None
                    cache[key]=(g,v,ll)
                g,v,ll=cache[key];peaks[i]=np.maximum(peaks[i],v);feet[i]=np.maximum(feet[i],g)
                if laws:law[i].append(ll)
            if check and (jj+1)%60==0:S.update(priced=jj+1,total=len(schedule),peaks=peaks.tolist(),geometric=feet.tolist());save()
        return peaks,feet,law
    a,g,_=evaluate(small,valid,qa,q,bp,bg,(35,41),False)
    choices=[i for i in valid if i and g[i].max()<1.012]
    ranked=lambda a,ids,k:sorted(ids,key=lambda i:a[i,k].max())
    other=[i for i in valid if i]
    close=sorted(other,key=lambda i:g[i].max())[:1]
    best=list(dict.fromkeys([0,*ranked(a,choices,0)[:3],*ranked(a,choices,1)[:3],*close,*ranked(a,other,0)[:1],*ranked(a,other,1)[:1]]))
    S.update(coarse_grid=[len(small),len(q),len(qa)],coarse_peaks=a.tolist(),coarse_geometry=g.tolist(),finalists=best);save()
    a,g,_=evaluate(fine,best,ga,qv,bv,bs,(53,63),True)
    ok=[i for i in best if i and g[i].max()<1.]
    select=[next((i for i in ranked(a,ok,k) if a[i,k].max()<a[0,k].max()-1e-8),None) for k in (0,1)]
    closest=min((i for i in best if i),key=lambda i:g[i].max(),default=None)
    show=list(dict.fromkeys([0]+[i for i in [*select,closest] if i is not None]))
    _,_,laws=evaluate(np.unique(np.r_[nodes[::4],nodes[-1],(np.arange(41)+.37)/41]),show,qa,q,bp,bg,(35,41),False,True)
    S.update(finished=True,grid=[len(fine),len(qv),len(ga)],spectra=a.tolist(),geometry=g.tolist(),selection=select,closest_nonzero_geometry=closest,
             law_ranges={i:np.ptp(z,axis=0).tolist() for i,z in laws.items()});save()
    print('all-periodic actual Cartesian coframe integration',S['grid'],pick,select,[(i,keys[i],a[i].tolist(),g[i].tolist(),ends[i],S['law_ranges'][i]) for i in show],flush=True)

if __name__=='__main__':main()
