"""Restore two measured fields, change the shape of their leaves and physically twist the ring registration. Both hard reference metrics stay fixed."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BPoly
import r938_fit_the_rotating_spatial_latitudes_to_their_registered_lengths_and_both_actual_principal_bends as fit
import r938_construct_two_new_registered_wide_surfaces_by_matching_the_spatial_latitudes_and_both_hard_metric_tests as before
s=fit.shape
rings=s.rings
prior=before.prior
gate=before.gate

def previous_chain(cap,L,points):
    r=gate.a(float(cap[1]))/5
    d=[gate.norm([gate.a(Q(float(v))-Q(float(u))) for u,v in zip(X,Y)]) for X,Y in zip(points,points[1:])]
    def bound(delta):
        t=[(v+2*gate.a(delta))/(2*r) for v in d]
        return None if any(not x<1 for x in t) else sum((2*r*x.asin() for x in t),arb(0)).upper()
    goal=(gate.a(float(L))*(1-gate.a(Q(1,1000000))).sqrt()).lower()
    lo,hi=Q(0),Q(1,12)
    if not bound(lo)<goal:raise ArithmeticError('The selected preceding chain did not cross the fixed tolerance')
    for _ in range(31):
        m=(lo+hi)/2;q=bound(m)
        if q is not None and q<goal:lo=m
        else:hi=m
    return dict(upper=str(bound(Q(0))),fixed_target_epsilon=str((1-(bound(Q(0))/gate.a(float(L)))**2).lower()),
                point_neighborhood=str(lo),gap=str((goal-bound(lo)).lower()))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['swirl'];out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='restoring the two new original-material bodies',old_spatial_directions=0,old_reference_designs=0,worlds=[])
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];v=f.read_bytes()
        if len(v)!=pin['bytes'] or hashlib.sha256(v).hexdigest()!=pin['sha256']:raise ValueError('Saved original-material geometry identity changed')
        if f.suffix=='.json':return json.loads(v)
        with np.load(f,allow_pickle=False) as a:return {k:a[k] for k in a.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def archive(name,**fields):
        p=out/name;np.savez_compressed(p,**fields);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    def axes(layout):
        nr,na,off=layout;return (1-np.cos(np.linspace(0,np.pi,nr)))/2,2*np.pi*(np.arange(na)+off)/na
    save()
    try:
        ctx.prec=132;old=read('latitude_return','summary');n=read('native','samples');source,_=before.ref.build.trace_table(n,1.,50,1/512)
        str0=cfg['latitudes'];raw=n['jets'][:51,:,::str0['hard_stride']];G=np.moveaxis(raw,1,0).reshape(6,-1,3)
        LN,_,_,lk,_=prior.diam.fit.W.geometry(G);belt=G[0,:raw.shape[2]].copy();belt[:,2]=0.;B0=str0['physical_B']
        for j,family in enumerate(old['caps']):
            f=read('latitude_return','field'+str(j));st=f['metric'];cap=f['cap'].tolist();L=float(f['length']);parent_co=f['controls']
            if cap!=family['cap'] or L!=family['length']:raise ValueError('Prior selected donor or length mismatch')
            parent=rings.Field(source,cap,L,str0['inner_knots'],str0['modes']);idx=np.unique(np.linspace(0,len(f['y'])-1,7).astype(int))
            ang=np.unique(np.linspace(0,len(f['u'])-1,11).astype(int));W,_=s.parent_data(parent,f['y'][idx],f['u'][ang],parent_co)
            check=abs(W-f['world'][:,idx][:,:,ang]).max(axis=(1,2,3))
            if check.max()>1e-9:raise ValueError('Restored Cartesian map no longer agrees at stored nodes')
            S,H,theta,h,axis,_=cap
            sub=dict(cap=cap,L=L,restored_six=check.tolist(),old_fixed_target=previous_chain(cap,L,family['final'][1]['chain']['points']),
                     starts=[],steps=[],final=[]);doc['worlds'].append(sub)
            y0,u0=family['final'][1]['actual']['at'];W,parts=s.parent_data(parent,np.array([y0]),np.array([u0]),parent_co)
            no=np.cross(W[2,0,0],W[1,0,0]);no/=np.linalg.norm(no);G0=np.dot(W[2,0,0],W[2,0,0])
            sub['old_peak_latitude_contributions']=[float(np.dot(no,v[0,0])/G0) for v in parts]
            sub['old_peak_material_coordinates']=[y0,u0];save()
            prof=before.ref.build.Profiles(before.ref.build.Edges(read('native','definition')['controls'],Q(float(n['t'][50])),L,S,theta),
                                            f['metric_knots'],10.42)
            P=BPoly(np.array([v@st[1] for v in prof.B]).T,prof.x)
            tt,uu=np.meshgrid(np.linspace(0,theta,34),np.arange(112)*2*np.pi/112,indexing='ij')
            xcap,ncap=prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            fixed=(np.vstack((G[0],belt,xcap.reshape(-1,3))),np.vstack((LN,LN[:len(belt)],ncap.reshape(-1,3))))
            hard=(fixed[0][::7],fixed[1][::7])
            def model(layout):
                y,u=axes(layout)
                return s.Swirl(parent,parent_co,y,u,o['knots'],o['filters'],o['shift_count'])
            models=[model(a) for a in o['work']]
            work=[fit.Fit(w,P(w.y),P(w.y,1)/L,hard,B0) for w in models];first=models[0]
            def assess(c):
                out0=[m.grade(m.values(c)) for m in work]
                return max(v[0] for v in out0),[dict(score=float(v[0]),components=v[1]) for v in out0]
            sol=[]
            for rid,(fil,mass,bulge,skew,twist) in enumerate(o['seeds']):
                c=np.zeros((first.nr,first.O));c[:,int(fil)]=mass;c[:,first.ns]=bulge/2;c[:,first.ns+1]=-bulge/2
                c[:,first.ns+2]=skew;c[:,-1]=twist*np.sin(np.pi*(.5+np.arange(first.nr))/first.nr)
                c=c.ravel();v,details=assess(c);sub['starts'].append(dict(recipe=rid,score=v,work=details))
                sol.append((v,rid,c));save()
            best,ind,c=min(sol,key=lambda v:v[0]);sub['start']=ind
            # Recheck the actual first shape differential on one nonzero physical twist.
            fd=c.copy();fd[first.O-1]+=.073;vals,J,_=work[0].values(fd,True)
            direction=np.random.default_rng(4102).standard_normal(len(c));direction/=np.linalg.norm(direction);eps=1.5e-7
            a,b=(work[0].values(fd+d*eps*direction) for d in (1,-1))
            sub['fd']={k:float(np.median(abs((a[k]-b[k])/(2*eps)-J[k]@direction)))
                        for k in ('m','a','p','radius','curv')};save()
            for i in range(o['steps']):
                ix=i%2;d,stats=work[ix].step(c,o['row_cap'])
                step=dict(i=i,layout=ix,LP=stats,amplitudes=[]);sub['steps'].append(step);trial=[]
                for amp in o['amplitudes']:
                    cc=c+amp*d;v,details=assess(cc);step['amplitudes'].append(dict(amplitude=amp,score=v,work=details));trial.append((v,amp))
                v,amp=min(trial)
                if v<best-1e-8:c=c+amp*d;best=v;step['accepted']=amp
                step['save']=archive(f'wide-spatial-latitude-twist-{j}-step-{i}.npz',controls=c,initial_controls=parent_co,cap=cap,length=L)
                save()
            cp=c.reshape(first.nr,first.O);sub.update(smoothing_mass=[float(cp[:,:first.ns].min()),float(cp[:,:first.ns].sum(axis=1).max())],
                                    physical_twist_coefficients=cp[:,-1].tolist())
            kh=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
            del work,models
            for i,hg in enumerate(o['held']):
                w=model(hg);W=w.field(c);y,u=w.y,w.u
                E,F,G1,k,tr,det=rings.geom.measurements(W);p=P(y);ar=s.phase_threshold(W,y,u,p,L)
                ends=[]
                for ix,ed in ((0,rings.geom.left_traces(source,1/512,u,1.)),(-1,rings.geom.right_traces(cap,1.,u))):
                    dst=np.stack([ed[a,b] for a,b in s.orders]);ends.append(abs(dst-W[:,ix]).max(axis=(1,2)).tolist())
                aa=w.basis[0]@cp[:,-1]
                # Pure twist preserves each section as a set up to an actual rotation; its mark speeds change.
                no_twist=c.copy().reshape(w.nr,w.O);no_twist[:,-1]=0.
                before_yaw=w.field(no_twist.ravel())
                rec=dict(actual=prior.physical(W,y,u,fixed,kh),raw_relative=float(rings.geom.spectral(E,F,G1,p).max()),
                      phase=ar,chain=rings.geom.chains(W[0],H/5),seam=ends,chart=float(det.min()),minimum_transverse=float(tr.min()),
                      physical_twist=[float(aa.min()),float(aa.max())],max_point_motion_from_twist=float(np.linalg.norm(W[0]-before_yaw[0],axis=-1).max()),
                      archive=archive(f'complete-wide-twisted-latitude-field-{j}-{i}.npz',u=u,y=y,field=W,controls=c,cap=cap,
                                 parent=parent_co,L=L,metric=st,metric_knots=prof.x));sub['final'].append(rec);save();del w,W
        doc.update(status='complete',scope='The preceding two spatial fields are excluded on their fixed reference metrics by the directed short chains. The convolution, spatial twists and positive-radius bulges are new physical maps in the original labels. The independent phase diagnostic uses full-circle positive trapezoidal arclength and two finite radial integrals. Its optimized eigenvalue tolerance is only a measured value on this fixed foliation. The raw and rephased metrics and actual rolling balls are separate.');save()
    except BaseException as error:
        doc.update(status='partial',error=repr(error),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
