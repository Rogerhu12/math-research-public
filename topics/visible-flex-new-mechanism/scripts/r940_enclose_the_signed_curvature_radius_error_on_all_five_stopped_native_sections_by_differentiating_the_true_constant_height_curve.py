"""Enclose the signed curvature-radius forcing on every angular interval of the five actual stopped donors."""
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import sys,time,json
import numpy as np
from flint import arb,ctx
import r939_certify_the_signed_live_minus_frozen_spindle_support_error_at_all_five_actual_donor_station_heights_and_the_first_radial_seam as nodes
import r939_enclose_the_live_supports_of_the_original_negative_shoulder_in_physical_height_and_normal_angle_for_all_five_actual_donor_clocks as native
B,p,plane,I=native.B,native.p,native.plane,native.I


def dot(a,b):
    return a[:,0]*b[:,0]+a[:,1]*b[:,1]

def wedge(a,b):
    return a[:,0]*b[:,1]-a[:,1]*b[:,0]

def curvature_direction(c,ref,ds,du):
    def der(a,which):
        if which==0:return (a.l.shape[0]-1)*(a[1:]-a[:-1])/ds
        return (a.l.shape[1]-1)*(a[:,1:]-a[:,:-1])/du
    t,u=der(c,0),der(c,1)
    a,m,b=der(t,0),der(t,1),der(u,1)
    T,U,A,M,C,sss,ssu,suu,uuu=[B.hull(v) for v in (t,u,a,m,b,der(a,0),der(a,1),der(m,1),der(b,1))]
    g=-U[:,2]/T[:,2];g2=g.sq()
    L=U+g[:,None]*T
    base=C+(2*g)[:,None]*M+g2[:,None]*A
    gp=-base[:,2]/T[:,2];L2=base+gp[:,None]*T
    jet=uuu+(3*g)[:,None]*suu+(3*g2)[:,None]*ssu+(g*g2)[:,None]*sss+(3*gp)[:,None]*(M+g[:,None]*A)
    L3=jet-(jet[:,2]/T[:,2])[:,None]*T
    den=wedge(L,L2)
    if np.any(den.l<=0):raise ArithmeticError("The positively oriented fixed-height native curve lost its signed planar curvature")
    Lsq=L[:,0].sq()+L[:,1].sq();L3norm=Lsq*Lsq.sqrt()
    rho=L3norm/den
    derivative=3*L3norm*dot(L,L2)/den.sq()-L3norm*Lsq*wedge(L,L3)/(den.sq()*den)
    raw=B.cross(U,T)
    return raw,rho,derivative


def point_rho(w,height,theta,Lip):
    ang=[2*arb.pi()*p.aq(t) for t in theta]
    c=p.join([p.arf(t.cos()) for t in ang]);v=p.join([p.arf(t.sin()) for t in ang])
    s,u=nodes.pilot(w,height,np.arctan2(v.mid(),c.mid()))
    goal=p.bound(height)
    err=(nodes.at(w,s,s,u,1)[0][:,2]-goal).absup()
    delta=np.maximum(2e-12,2*err);l=p.DOWN(s-delta);h=p.UP(s+delta)
    lo=nodes.at(w,l,l,u,1)[0][:,2];hi=nodes.at(w,h,h,u,1)[0][:,2]
    if np.any(lo.h>goal.l) or np.any(hi.l<goal.h):raise ArithmeticError("The true one-coordinate height bracket failed")
    W=nodes.at(w,l,h,u,6);f,(mx,my),_,_=native.entries(W)
    n=(mx.sq()+my.sq()).sqrt()
    chord=((c-mx/n).sq()+(v-my/n).sq()).sqrt()
    if chord.h.max()>=.1:raise ArithmeticError("An angular node lies on a different circle branch")
    # For chords at most .1, the angle is at most pi/3 times the chord.
    uncertainty=(I(Lip)*chord*p.arf(arb.pi()/3)).h
    return f[-1]+I(-uncertainty,uncertainty),float(np.max(uncertainty))


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=128;op=cfg['native_clock']
    meta=json.loads((src/op['info']).read_text())
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    with np.load(src/op['data']) as r:
        tab=np.moveaxis(r['native_nodes'],3,2)
        w=SimpleNamespace(table=tab,grid=r['native_rad'],angle=r['native_grid'],count=tab.shape[1])
        curves=[doc['angular_0'][0]]
        for i in range(4):
            pref=f'released_arm_{i}_'
            g=[p.q(x) for x in r[pref+'poly_grid']];js=[[p.q(v) for v in q] for q in r[pref+'poly_nodes']]
            curves.append(dict(knots=g,jets=js+[js[0]]))
    stops=[p.q(meta['normalized_d'])]+[p.q(v[0]) for v in meta['released_options']['clocks']]
    Z=[p.q(meta['domain_lo'])+Q(3,2)*z for z in stops];zz=[p.bound(z) for z in Z]
    na=op['angle_bins'];a=[2*arb.pi()*i/na for i in range(na)]
    cs=p.join([p.arf(t.cos()) for t in a]);sn=p.join([p.arf(t.sin()) for t in a])
    Dlo=np.full((5,na),np.inf);Dhi=-Dlo.copy();Rlo=Dlo.copy();Rhi=Dhi.copy();visits=0
    for i in range(len(w.grid)-1):
        for s in range(0,w.count,op['batch']):
            j=np.arange(s,min(s+op['batch'],w.count));C,ref,ds,du=B.controls2(w,i,j);z0=(B.hull(C)+ref)[:,2]
            active=np.logical_or.reduce([(z0.l<=z.h)&(z.l<=z0.h) for z in zz])
            if not np.any(active):continue
            todo=[C[:,:,active]];rf=ref[active];dd=du[active]
            for _ in range(op['radial_bisections']):todo=[child for cell in todo for child in B.halfway(cell)]
            span=ds/(2**op['radial_bisections'])
            for cell in todo:
                z0=(B.hull(cell)+rf)[:,2]
                use=np.logical_or.reduce([(z0.l<=z.h)&(z.l<=z0.h) for z in zz])
                if not np.any(use):continue
                n,rho,derivative=curvature_direction(cell[:,:,use],rf[use],span,dd[use])
                ang=plane.midpoint_arc(n[:,0],n[:,1],cs,sn);height=z0[use]
                for k,goal in enumerate(zz):
                    hit=(height.l<=goal.h)&(goal.l<=height.h)
                    if not np.any(hit):continue
                    ids=ang[hit];visits+=ids.size
                    for low,high,field in ((Dlo,Dhi,derivative),(Rlo,Rhi,rho)):
                        np.minimum.at(low[k],ids,field.l[hit,None]);np.maximum.at(high[k],ids,field.h[hit,None])
    if not np.isfinite(Dlo).all() or min(Rlo.ravel())<=0:raise ArithmeticError("A true donor angular strip is missing")
    package={};info=[]
    with np.load(src/'five-directed-native-minus-frozen-angular-cells-and-first-radial-seam.npz') as original:
        package.update({k:original[k] for k in original.files})
    for k,(d,z) in enumerate(zip(curves,Z)):
        tab=p.Table.hermite(d);P=tab.knots[-1];scale=p.arf(p.aq(P)/(2*arb.pi()))
        nodes_rho,err=point_rho(w,z,[q/P for q in tab.knots[:-1]],max(abs(Dlo[k]).max(),abs(Dhi[k]).max()))
        pref=f'curve_{k}_';old=package[pref+'cell_curvature_error_abs']
        v=p.join([p.bound(Q(q[0]))+scale.sq()*p.bound(Q(q[2])) for q in d['jets'][:-1]])
        at=nodes_rho-v
        left=[];right=[]
        for j,(l,h) in enumerate(zip(tab.knots,tab.knots[1:])):
            v=tab.polys[j];width=h-l
            dd=p.coeff.cert.derivative(v,width);d2=p.coeff.cert.derivative(dd,width);d3=p.coeff.cert.derivative(d2,width)
            q3=p.coeff.cert.elevate(d3,4);q2=p.coeff.cert.elevate(d2,5)
            R=[p.bound(vv)+scale.sq()*p.bound(ww) for vv,ww in zip(v,q2)]
            D=[scale*p.bound(vv)+scale*scale.sq()*p.bound(ww) for vv,ww in zip(dd,q3)]
            low=Q(na)*l/P;high=Q(na)*h/P
            ids=np.arange(low.numerator//low.denominator-1,high.numerator//high.denominator+2)%na
            diff=I(Dlo[k,ids].min(),Dhi[k,ids].max())-I(min(t.l for t in D),max(t.h for t in D))
            ray=p.arf(2*arb.pi()*p.aq(width/P));step=I(0,ray.h)
            v0=at[j]+step*diff;v1=at[(j+1)%len(old)]-step*diff
            raw=I(Rlo[k,ids].min(),Rhi[k,ids].max())-I(min(t.l for t in R),max(t.h for t in R))
            left.append(max(v0.l,v1.l,raw.l,-old[j]));right.append(min(v0.h,v1.h,raw.h,old[j]))
        L=np.array(left);H=np.array(right)
        if np.any(L>H):raise ArithmeticError("Independent signed angular-radius enclosures disagree")
        force=np.maximum(abs(L),abs(H))
        package[pref+'signed_forcing_lo']=L;package[pref+'signed_forcing_hi']=H
        package[pref+'cell_curvature_error_abs']=force
        package[pref+'node_curvature_difference_lo']=at.l;package[pref+'node_curvature_difference_hi']=at.h
        ratio=force/np.maximum(old,1e-300)
        info.append(dict(donor=k,angular_nodes=len(old),nodal_angular_radius_uncertainty=err,
                    minimum=(float(L.min())),maximum=float(H.max()),old_maximum=float(old.max()),width_ratio_quantiles=np.quantile(ratio,[.1,.5,.9,1]).tolist()))
    np.savez_compressed(out/'five-signed-angular-curvature-forcings-and-true-station-node-errors.npz',**package)
    report=dict(seconds=time.perf_counter()-start,station_incidences=visits,angular_bins=na,stations=info)
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_NATIVE_CURVATURE_FORCING',json.dumps(report,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
