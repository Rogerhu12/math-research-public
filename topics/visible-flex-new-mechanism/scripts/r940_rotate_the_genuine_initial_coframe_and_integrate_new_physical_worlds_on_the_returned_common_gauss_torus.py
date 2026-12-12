"""Change the retained common-Gauss torus by the periodic primitive of its rotated true initial coframe."""
from pathlib import Path
import json
import numpy as np
from flint import arb
import fit_signed_gauss_supports_on_actual_separated_material_regions_and_price_both_complete_torus_metrics as old
import rotation_and_periodic_primitive_of_the_genuine_initial_torus as co

base=old.base
pair=old.pair
DEN=co.DEN
OUT='integrated_true_initial_coframes_on_the_full_returned_bour_torus.json'
PAR='dyadic_cartesian_fourier_displacements_after_rotating_the_true_initial_metric_rows.npz'


def six(ph,q,h=2**-15):
    _,(X,T,n,dn)=ph.registered(q)
    ds=[]
    for direction in np.eye(2):
        plus=ph.registered((q+h*direction)%1.)[1][1];minus=ph.registered((q-h*direction)%1.)[1][1]
        ds.append((plus-minus)/(2*h))
    raw=np.stack((ds[0][:,0],.5*(ds[0][:,1]+ds[1][:,0]),ds[1][:,1]),axis=1)
    b=-T@dn.swapaxes(1,2);B=np.stack((b[:,0,0],(b[:,0,1]+b[:,1,0])/2,b[:,1,1]),axis=1)
    # The inherited true normal curvature is exact on the sample, even at a finite connection spacing.
    raw=raw+(B-np.sum(raw*n[:,None],axis=-1))[:,:,None]*n[:,None]
    return np.concatenate((X[:,None],T,raw),axis=1)



def main():
    old.earlier.ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    b=old.Body(p);m=b.movie;W=m.W;kn=b.knots;marks=np.unique(b.qmark%1.,axis=0)
    sh=(41,49);gr=co.Grid(sh);k=co.modes();idx=np.arange(len(W.q))
    phase=lambda t,shape:old.Phase(b,t,shape)
    first=phase(0.,(51,57))
    def own(q):
        A=first.registered(q)[1][1];return A@A.swapaxes(1,2)
    fixed=own(gr.q).reshape(*sh,2,2);radius=np.nextafter(float((arb(m.parent_witness['D'])/10).upper()),np.inf)
    control=[];sessions=[];ep=m.parent_witness
    for j,t in enumerate(kn):
        ph=phase(t,(43,49));T=ph.registered(gr.q)[1][1].reshape(*sh,2,3);A=co.normalized_target(fixed,T)
        moved,rec=co.rotate_fields(gr,A,3 if j else 0)
        bank=[gr.coeff(T,v,k,method) for v in (A,moved) for method in ('orthogonal','coordinate')]
        if not j:bank=[np.zeros_like(z) for z in bank]
        if t==1.:
            for z in bank:
                while not (arb(2*int(abs(z).sum()))/DEN < arb(ep['image'])*3/4):
                    z[:]=np.rint(z/2).astype(np.int64)
        control.append(bank)
        sessions.append(dict(time=float(t),rotation=rec,numerical_pointwise_G_error=float(np.max(abs(A@A.swapaxes(-1,-2)-fixed)))))
    control=np.asarray(control).swapaxes(0,1)
    keys=[[-1,0]]+[[i,d] for i in range(len(control)) for d in (1,2,4,8,16,32)]
    # Each trial uses the same integer field divided exactly by a positive power of two.
    epchecks=[]
    for i,d in keys:
        if i<0:epchecks.append(dict(D=ep['D'],signed=ep['signed'],unmarked=ep['image'],valid=True));continue
        size=arb(2*int(abs(control[i,-1]).sum()))/(DEN*d);im=(arb(ep['image'])-size).lower()
        epchecks.append(dict(D=ep['D'],signed=ep['signed'],unmarked=str(im),valid=bool(im>0)))
    np.savez_compressed(o/PAR,source=old.ID,denominator=DEN,controls=control,knots=kn,modes=k,terminal_marks=marks,keys=keys)
    S=dict(finished=False,source=old.ID,source_zip=old.ZIP,common_Gauss_candidate=b.pick,sessions=sessions,
           keys=keys,endpoint=epchecks)
    def save():(o/OUT).write_text(json.dumps(S))
    save()
    def price(times,ix,qgeo,ash,sel,do_law=False):
        A=co.Evaluation(W.q[ix],k,marks);B=co.Evaluation(qgeo,k,marks)
        wh=W.W[ix];wo=np.linalg.inv(np.linalg.cholesky(own(W.q[ix])))
        h=np.zeros((len(keys),4));g=np.zeros((len(keys),3));laws={i:[] for i in sel};diag=[]
        for s,t in enumerate(times):
            ph=phase(t,ash);T=ph.registered(W.q[ix])[1][1];Y=six(ph,qgeo)
            if s in (0,len(times)//2,len(times)-1):
                finer=six(ph,qgeo[::17],2**-16)
                diag.append([float(t),float(np.max(abs(finer-Y[::17])))])
            active=set(keys[i][0] for i in sel if i)
            trace={}
            for j in active:
                coeff=base.model.op.interpolate(t,kn,control[j])/DEN
                trace[j]=(A.jets(t,coeff,[1,2]),B.jets(t,coeff,[0,1,2,3,4,5]))
            for i in sel:
                j,d=keys[i]
                if j<0:z=T;y=Y
                else:dt,dy=trace[j];z=T+dt/d;y=Y+dy/d
                hh=np.r_[base.model.core.spectrum(wh@z),base.model.core.spectrum(wo@z)]
                raw=pair.surface(y);gg=pair.geometry(*raw,radius)
                h[i]=np.maximum(h[i],hh);g[i]=np.maximum(g[i],gg)
                if do_law:
                    ar=np.linalg.norm(np.cross(y[:,1],y[:,2]),axis=1).mean()
                    laws[i].append(np.r_[old.physical_laws(y[:,1:3],None,ash),np.log(ar)].tolist())
            if len(times)>530 and (s+1)%60==0:S.update(priced=s+1,total=len(times),spectra=h.tolist(),geometry=g.tolist());save()
        return h,g,laws,diag
    ts=W.M.ts
    ct=np.unique(np.r_[kn,(kn[1:]+kn[:-1])/2,ts[::7],(np.arange(47)+.359)/47])
    candidates=[i for i,z in enumerate(epchecks) if z['valid']]
    a,g,_,di=price(ct,idx[::4],base.model.fit.points((31,37)),(37,43),candidates)
    elig=[i for i in candidates if i and g[i].max()<1.015]
    rank=lambda a,ids,side:sorted(ids,key=lambda i:max(a[i,side*2:side*2+2]))
    nonzero=[i for i in candidates if i]
    fine=list(dict.fromkeys([0,*rank(a,elig,0)[:3],*rank(a,elig,1)[:3],*sorted(nonzero,key=lambda i:g[i].max())[:1],
                              *rank(a,nonzero,0)[:1],*rank(a,nonzero,1)[:1]]))
    S.update(coarse_time=len(ct),coarse_connection=di,coarse_spectra=a.tolist(),coarse_geometry=g.tolist(),fine=fine);save()
    ft=np.unique(np.r_[ts,kn,(ts[1:]+ts[:-1])[::2]/2,W.view['price_times'][::3],W.view['geometry_times'][::2],
                       (np.arange(109)+.739)/109])
    a,g,_,di=price(ft,idx,base.model.fit.points((57,65)),(51,57),fine)
    feasible=[i for i in fine if i and g[i].max()<1.]
    pick=[next((i for i in rank(a,feasible,k) if max(a[i,2*k:2*k+2])<max(a[0,2*k:2*k+2])-1.e-8),None) for k in (0,1)]
    close=min((i for i in fine if i),key=lambda i:g[i].max(),default=None)
    tested=list(dict.fromkeys([0]+[i for i in [*pick,close] if i is not None]))
    hl=np.unique(np.r_[kn,ts[::9],ts[315],ts[-1],(np.arange(37)+.499)/37])
    _,_,laws,_=price(hl,idx[::11],base.model.fit.points((39,45)),(39,45),tested,True)
    S.update(finished=True,grid=[len(ft),len(idx),57*65],selection=pick,closest_nonzero=close,spectra=a.tolist(),geometry=g.tolist(),
             connection_step_difference=di,harmonic_ranges={i:np.ptp(law,axis=0).tolist() for i,law in laws.items()})
    save();print('rotated true initial coframe integrated on the accepted common-Gauss physical torus',S['grid'],pick,
                 [(i,keys[i],a[i].tolist(),g[i].tolist(),S['harmonic_ranges'][i],epchecks[i]) for i in tested],flush=True)

if __name__=='__main__':main()
