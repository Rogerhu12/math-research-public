"""Remove the integrable angular error and correct the true spatial invariants at the retained 17-step shape."""
import argparse,json
from pathlib import Path
import numpy as np
from r937_restore_the_seventeen_actual_cartesian_updates import actual
from r937_global_compatible_projection_of_material_tangent_frames import Surface,Geometry,collocation
from r937_release_the_two_cartesian_sides_in_material_arclength import PositiveMeridian,EndCap,TerminalObserver,LEFT,HIGH
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap,Registered,dot,sampled,summary,normalized
from r937_spatial_columns_for_the_closed_form_and_curvature_of_latitudes import full_rows,fit
from r937_continue_real_contact_and_fold_with_time_eliminated import measure,strict
from r937_repair_the_actual_bvp_contact_and_curvature import costs,put


def stat(e,w):
    return dict(eta=float(abs(e).max()),rms=float(np.sqrt(w@(e*e).sum(axis=1)/(2*w.sum()))))


def physical_delta(S,q):
    return np.stack([b@q for b in S],axis=1)


def serial_sweep(z):
    return [{k:v for k,v in s.items() if k in ('D','tau','k','ball')} for s in z]


def azimuth_test(y,z,dZ,t,p,chart):
    """Compare both genuine perturbed physical metrics, the invariant rows, and the forward angular two-jet."""
    D,m,c,mu=z['D'],z['m'],z['c'],z['mu'];X,V,W=y[:,1],y[:,2],y[:,5]
    dX,dV,dW=dZ[:,1],dZ[:,2],dZ[:,5]
    G,v,q,u,e,mk=z['G'],z['v'],z['q'],z['u'],z['e'],z['mk']
    dF=dot(dX,V)+dot(X,dV);dG=2*dot(V,dV);dq=(dF-q*dG)/G
    du=dX-dq[:,None]*V-q[:,None]*dV;dmu=dot(e,du)
    dmk=(dot(du,W)+dot(u,dW)-mk*dG)/G
    f=chart.forward(t,p);rt=f[:,1];rp=f[:,2]-1.
    V0=(X-c[:,None]*V)/m[:,None];V1=V/D[:,None]
    Z0=(dX-c[:,None]*dV-(rt-c*rp)[:,None]*V)/m[:,None];Z1=(dV-rp[:,None]*V)/D[:,None]
    pred=np.stack((dmu/m,dmk*D/m,(dF-.5*q*dG)/(D*v),.5*dG/(D*v),
                   2*dot(Z0,V0),dot(Z0,V1)+dot(V0,Z1),2*dot(Z1,V1)),axis=1)
    def value(eps):
        yy=y+eps*dZ;ss=sampled(yy,t)
        pp=AngularMap(chart.clock,chart.n,eps*chart.q).forward(t,p)
        U=(yy[:,1]-(pp[:,1]+c)[:,None]/pp[:,2,None]*yy[:,2])/m[:,None]
        V=yy[:,2]/(D*pp[:,2])[:,None]
        return np.stack((ss['mu']/m,ss['mk']*D/m,ss['At'],ss['Ap'],dot(U,U),dot(U,V),dot(V,V)),axis=1)
    out=[]
    for h in (1.e-4,1.e-5):
        fd=(value(h)-value(-h))/(2*h)
        out.append((np.linalg.norm(fd-pred,axis=0)/np.maximum(1.,np.linalg.norm(pred,axis=0))).tolist())
    if not np.isfinite(out).all() or max(out[-1])>2.e-4:raise ArithmeticError('signed physical/registration linearization')
    return out


def batches(surface,t,p):
    return np.concatenate([surface.field(t[i:i+128],p[i:i+128]) for i in range(0,len(t),128)])


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','out'):
        ap.add_argument(k,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    state=dict(frozen_metric='original eight-angle R937',input_shape='46337777503',branches=[],complete=False,
        whole_same_metric_proved=False,whole_moving_self_rolling_proved=False,
        fixed_hold='both stationary marked disks, diameter at least 47/20',
        pure_registration_preserves_the_same_spatial_images_at_every_phase=True)
    try:
        cap=EndCap(24);live,rec=actual(a,cap);state['retained_updates']=rec
        gs=[TerminalObserver(8,37,False,cap),TerminalObserver(10,47,True,cap)]
        phase=np.linspace(0,np.pi,11)
        old,sweep=measure(live,gs,phase)
        r=max(np.sqrt(29097./4000000.),*(v['tau'] for v in sweep))
        state.update(before=costs(old),swept_before=serial_sweep(sweep))
        ref=np.unique(np.r_[gs[0].t,gs[1].t])
        clock=PositiveMeridian(LEFT,HIGH,16,ref);spatial=Surface(live,clock,22);chart=AngularMap(clock,22)
        domain=[];state['sampled_registration_obstructions']=[]
        for j,g in enumerate(gs):
            t,p,w=collocation(clock,g.t,48+11*j,.341 if j==0 else .689)
            y=batches(live,t,p);s=sampled(y,t);S=spatial.sparse_basis(t,p)
            U=chart.matrices(t,p);geom=Geometry(y,t,w)
            weights=geom.w/geom.w.sum()
            domain.append((t,p,weights,y,s,S,U,geom))
            state['sampled_registration_obstructions'].append(summary(s,t,p))
        put(a.out/'summary.json',state)
        for name in ('angular-only','spatial-and-angular'):
            joint=name=='spatial-and-angular'
            branch=dict(name=name,tests=[],chosen=None);state['branches'].append(branch)
            models=[full_rows(y,s,S,U,geom,np.sqrt(w/2),r,joint) for t,p,w,y,s,S,U,geom in domain]
            dq,da,info=fit(models,spatial.q.size if joint else 0,chart.q.shape)
            if not joint:dq=np.zeros_like(spatial.q)
            branch['lsqr']=info
            dy=[physical_delta(S,dq) for _,_,_,_,_,S,_,_ in domain]
            signed=[]
            for (t,p,w,y,s,S,U,g),d in zip(domain,dy,strict=True):
                ids=np.unique(np.linspace(0,len(t)-1,61,dtype=int))
                ss=sampled(y[ids],t[ids])
                signed.append(azimuth_test(y[ids],ss,d[ids],t[ids],p[ids],AngularMap(clock,22,da)))
            branch['two_signed_grids']=signed
            scored=[]
            for amp in (1.,.5,.25,.125,.0625,.03125):
                ch=AngularMap(clock,22,amp*da)
                tab=[]
                for (t,p,w,y,s,S,U,g),d in zip(domain,dy,strict=True):
                    yy=y+amp*d;ss=sampled(yy,t)
                    norm=normalized(yy,ss,ch.forward(t,p))
                    F=ch.forward(t,p)
                    z=stat(norm,w*F[:,2])
                    z.update(schur=float(abs(ss['radial_error']).max()),latitude_curvature=float(abs(ss['curvature_error']).max()))
                    tab.append(z)
                tr=dict(scale=amp,strict_angular_density_floor=ch.floor,dense=tab)
                branch['tests'].append(tr)
                reference=[g for *_,g in domain]
                if all(z['eta']<g.eta and z['rms']<g.rms for z,g in zip(tab,reference,strict=True)):
                    scored.append((max(z['eta'] for z in tab),amp,tr))
            put(a.out/'summary.json',state)
            # Re-evaluate physical material labels on both full original readers. Returning only the
            # old severity on unregistered labels could conceal a new sampled peak.
            checks=sorted(scored,key=lambda v:v[0])
            if not checks:
                checks=sorted([(max(x['eta'] for x in tr['dense']),tr['scale'],tr) for tr in branch['tests']],key=lambda z:z[0])[:1]
            best=None
            for _,amp,tr in checks[:3]:
                f=spatial.with_q(amp*dq) if joint else live
                new=Registered(f,AngularMap(clock,22,amp*da))
                ob,sw=measure(new,gs,phase);tr['complete_replay']=costs(ob);tr['swept']=serial_sweep(sw)
                dense_ok=any(tr is v[2] for v in scored)
                tr['all_required_sampled_gates']=bool(dense_ok and strict(ob,old,sw,sweep))
                if tr['all_required_sampled_gates'] and (best is None or max(x['eta'] for x in ob)<best[0]):
                    best=(max(x['eta'] for x in ob),amp)
                put(a.out/'summary.json',state)
            if best is not None:
                amp=best[1];branch['chosen']=float(amp)
                np.savez(a.out/(name+'-accepted.npz'),spatial_q=amp*dq,angular_q=amp*da,nodes=clock.nodes,
                         speed_hermite=clock.speed.c,knots=clock.columns.t,nangle=22)
            put(a.out/'summary.json',state)
        won=[(min(max(z['eta'] for z in tr['complete_replay']) for tr in b['tests'] if tr.get('all_required_sampled_gates')),
              b['name'],b['chosen']) for b in state['branches'] if b['chosen'] is not None]
        state.update(best_branch=min(won)[1:] if won else None,complete=True)
    except Exception as ex:
        state['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),best_branch=state.get('best_branch'),
              invariants=state.get('sampled_registration_obstructions'),before=state.get('before'),
              branches=[dict(name=b['name'],chosen=b['chosen'],trials=[
                 [tr['scale'],tr.get('complete_replay')] for tr in b['tests'] if 'complete_replay' in tr])
                 for b in state['branches']]),separators=(',',':')),flush=True)


if __name__=='__main__':main()
