"""Continue two already phase-cleared clocks by new complete surfaces whose physical meridian curvature is designed first."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_select_the_common_positive_heading_durations_and_pull_the_whole_wide_turning_surface_through_its_hard_material_coordinates as fit
import r938_design_the_wide_meridian_radius_from_the_two_mean_shape_fluxes_and_the_original_hard_metric_jets as ref
import r938_join_two_genuine_wide_ports_through_a_free_horizontal_latitude_with_one_common_spatial_two_jet as geom

phase=ref.phase
gate=phase.gate
motion=fit.motion
prior=fit.prior


def known_end_directions(source,cap,L):
    def angle(x):
        z=max(-arb(1),x.lower()).union(min(arb(1),x.upper()))
        return z.acos()
    def charg(t):return t-t.sin()
    S,H,theta,h,axis,unit=cap
    if axis!=0 or unit!=1:raise ValueError('Orientation of the new true cap changed')
    _,v,_=[x[0] for x in source.coefficients(np.array([1/512]))]
    C=gate.folds(v,4,0);N=gate.upper_rim(cap,1.,4)
    P0=source.coefficients(np.array([1/512]))[0][0];A=gate.folds(P0,4,0)
    s,c=gate.a(float(theta)).sin(),gate.a(float(theta)).cos();hg=gate.a(float(h))
    B=(arb(5)/gate.a(float(H))).upper()
    z=gate.a(float(theta))/hg
    right=[[-z.cos(),arb(0),z.sin()],[arb(0),-(1-(hg*s)**2).sqrt(),hg*s]]
    result=[];length=gate.a(float(L))
    for j in range(2):
        # At these exact fourfold original labels the trigonometric multipliers are integers.
        cs=[1,0,-1,0];ss=[0,1,0,-1]
        def ev(F):return [sum((a*cs[(i*j)%4]-b*ss[(i*j)%4] for i,(a,b) in enumerate(row)),arb(0)) for row in F]
        X=ev(A);T=gate.unit(ev(C));D=[y-x for y,x in zip(N[j][0],X)]
        end=angle(gate.dot(T,right[j]));best=None
        for i in range(193):
            th=2*arb.pi()*i/193
            w=[arb(0),arb(0),th.cos()];w[j]=th.sin()
            a=angle(gate.dot(T,w));b=angle(gate.dot(right[j],w))
            overlap=max(arb(0),((a+b-B*length)/2).upper())
            fee=(charg(a.lower())+charg(b.lower())-2*charg(overlap))/B
            excess=(gate.dot(w,D)+fee-length).lower()
            if best is None or excess>best[0]:best=(excess,i)
        result.append(dict(mark=j,maximum_lower_excess=str(best[0]),angular_direction=best[1],
                    angular_separation=str(end),finite_direction_exclusion=bool(best[0]>0 or end>B*length)))
    return result


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','input','out'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();out=args.out;out.mkdir(exist_ok=True);cfg=json.loads(args.config.read_bytes());o=cfg['turns']
    start=time.perf_counter_ns();doc=dict(status='restoring the selected two new polar caps',old_position_roots=0,old_metric_designs=0,caps=[])
    def read(slot,k):
        pin=cfg[slot][k];p=args.input/slot/pin['name'];raw=p.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Missing registered metric or physical source')
        if p.suffix=='.json':return json.loads(raw)
        with np.load(p,allow_pickle=False) as a:return {i:a[i] for i in a.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def artifact(n,**f):
        d=out/n;np.savez_compressed(d,**f);v=d.read_bytes()
        return dict(name=n,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    save()
    try:
        ctx.prec=132;n=read('native','samples');definition=read('native','definition');old=read('common','summary')
        src,_=ref.build.trace_table(n,1.,50,1/512);lp=motion.old.G.Port(src,1/512.)
        hard=n['jets'][:51,:,::16];F=np.moveaxis(hard,1,0).reshape(6,-1,3)
        LN,_,_,kleft,_=prior.diam.fit.W.geometry(F);belt=F[0,:hard.shape[2]].copy();belt[:,2]=0.
        u=np.linspace(0,2*np.pi,o['angles'],endpoint=False)
        for j,data in enumerate(old['caps']):
            pre=read('common','profile'+str(j))
            cap=pre['cap'].tolist();L=float(pre['length'])
            if not np.array_equal(pre['cap'],data['cap']) or data['selected'][0]!=L:raise ValueError('The admitted reference changed')
            S,H,theta,h,axis,_=cap;Qp=motion.old.G.Port(None,1.,cap)
            edge=ref.build.Edges(definition['controls'],Q(float(n['t'][50])),L,S,theta)
            refp=ref.build.Profiles(edge,pre['knots'],10.42)
            row=dict(cap=cap,length=L,true_hard_radial_tests=known_end_directions(src,cap,L),designs=[],held=[])
            doc['caps'].append(row);save()
            bank=fit.Bank(lp,Qp,u,L,o['proposal_order'])
            best=None
            for B in o['curvatures']:
                selected,rows=bank.select(B,o['desired_dwell'],o['starts'])
                record=dict(curvature=B,proposals=rows,selected=selected);row['designs'].append(record);save()
                if selected['margin']<o['minimum_dwell']:continue
                curve=motion.Meridians(lp,Qp,L,B,selected['controls'],o['check_order'])
                check_u=2*np.pi*(np.arange(o['check_angles'])+.317)/o['check_angles']
                verified=curve.data(check_u)[1]
                record['actual_checked']=verified;save()
                if verified['dwell']>0:
                    best=B,selected['controls'];break
            if best is None:continue
            B,p=best;row.update(selected_curvature=B,heading_parameters=p)
            ts,us=np.meshgrid(np.linspace(0,theta,31),2*np.pi*np.arange(100)/100,indexing='ij')
            X,N=prior.old.old.actual_disk(S,H,h,axis,ts,us)
            fixed=(np.vstack((F[0],belt,X.reshape(-1,3))),np.vstack((LN,LN[:len(belt)],N.reshape(-1,3))))
            K0=max(abs(kleft).max(),np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta)))
            for l,(nr,na,offset,order) in enumerate(o['held']):
                curve=motion.Meridians(lp,Qp,L,B,p,order)
                pu=2*np.pi*(np.arange(na)+offset)/na
                grid=(1-np.cos(np.linspace(0,np.pi,nr)))/2
                rec={};row['held'].append(rec)
                try:
                    slots,d,c,t=curve.data(pu);rec['roots']=d
                    # Include every moving transition midpoint on the two original mirror rays.
                    edges=curve.data(np.array([0.,np.pi/2]))[0]
                    extra=np.array([[*(a[0]+q.w[0]*.5)] for a,_,q in edges]).ravel()/L
                    grid=np.unique(np.r_[grid,extra[(extra>0)&(extra<1)]])
                    W=curve.tensor(L*grid,pu);me=geom.measurements(W)
                    rec.update(physical=prior.physical(W,grid,pu,fixed,K0),minimum_transverse=float(me[4].min()),
                        minimum_physical_chart=float(me[5].min()),physical_chain=geom.chains(W[0],H/5),
                        datum=artifact(f'actual-bounded-wide-turning-surface-{j}-{l}.npz',grid=grid,u=pu,world=W,cap=cap,
                                length=L,curvature=B,parameters=p,knots=pre['knots'],metric=pre['metric'],dwell=t))
                    save()
                    yu=(1-np.cos(np.linspace(0,np.pi,o['material_rows'])))/2
                    um=2*np.pi*(np.arange(o['material_angles'])+offset)/o['material_angles']
                    Y,chart=fit.material(curve,yu,um,lp)
                    E,C,G,_,_,_=geom.measurements(Y)
                    err=geom.spectral(E,C,G,refp.read(yu,pre['metric'])[1])
                    # Donor operators here use actual physical meridional units.
                    lower=geom.left_traces(src,1/512,um,1.);upper=geom.right_traces(cap,1.,um)
                    st=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
                    def seam(i,v):return abs(Y[:,i]-np.stack([v[k,m] for k,m in st])).max(axis=(1,2)).tolist()
                    rec.update(actual_material=chart,relative=float(err.max()),end_six=[seam(0,lower),seam(-1,upper)],
                          material_datum=artifact(f'actual-bounded-wide-turn-material-{j}-{l}.npz',y=yu,u=um,field=Y,
                                    cap=cap,length=L,parameters=p,curvature=B))
                except (ArithmeticError,ValueError,FloatingPointError) as error:
                    rec['issue']=repr(error);rec['trace']=traceback.format_exc()
                save()
        doc.update(status='complete',scope='The endpoint-direction comparison is a directed necessary test for an exact registered radial geodesic. A finite search over its supporting directions is reported separately from the new bounded-turn family. Positive durations, the full transverse curvature, the hard seams, material metric and ordered balls are observed on independent spatial layouts. A genuine continuous bound on positive durations over azimuth and a bound on all spatial pairs remain open.');save()
    except BaseException as error:
        doc.update(status='partial',error=repr(error),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
