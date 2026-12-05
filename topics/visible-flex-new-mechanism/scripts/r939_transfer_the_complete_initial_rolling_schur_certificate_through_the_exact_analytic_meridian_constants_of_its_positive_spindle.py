"""Transport the completed Schur and diameter estimates to the exactly joined analytic cap."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_compare_the_exact_analytic_rolling_receiver_to_its_stored_meridian_constants_and_transport_all_six_support_traces as ec
import r939_classify_only_the_remaining_stationary_wide_center_sections_and_the_native_endpoint_by_exact_radial_products_and_certified_midangle_jets as src
import r939_transfer_the_directed_one_sided_curvature_to_the_continuously_resealed_initial_bridge_with_two_exact_spindle_axis_integrals as transfer

f=src.f;world=src.world;I=f.I;D=ec.Delta;yaw=src.yaw;ar=f.ar


def pair(v):return [D(x) for x in v]
def jets(width,w,low,up,z,cp,sp,zl,zr,stop):
    V=[cp/width[0][0],sp/width[1][0]];mag=f.length(V)
    normal=pair([v/mag for v in V]);frame=(normal,[-normal[1],normal[0]])
    items=[];ww=[pair(row) for row in width]
    for model,edge,sg in [(low,zl,1),(up,zr,-1)]:
        d0,d,dd=f.step((z-edge)*sg,stop);zz=edge+sg*d0;dd=sg*dd
        hv=[];morph=[]
        for axis in range(2):
            src_table=model if sg==1 else model.old
            raw=src_table.tight_axis(zz,axis)
            if sg==1:vals=[D(raw[...,i]) for i in range(6)]
            else:
                zero=I(np.zeros(zz.l.shape));one=I(np.ones(zz.l.shape))
                vals=model.bundle(zz,one if axis==0 else zero,zero if axis==0 else one,raw)
            h,p,k=vals[:3];hv.append(h)
            morph.append(world.ratio(ww[axis],[h,p*D(d),k*D(d.sq())+p*D(dd)]))
        NN=[D(cp)/hv[0],D(sp)/hv[1]];L=f.length(NN);ss=[v/L for v in NN]
        if sg==1:
            raw=model(zz,ss[0].b,ss[1].b)
            vals=[D(raw[...,i]) for i in range(6)]
        else:vals=model.bundle(zz,*ss)
        items.append(world.push(vals,frame,morph,ss,D(d),D(dd)))
    for i in range(3):
        vals=f.rounded(cp,sp,i)
        items.append(world.push(pair(vals),frame,ww,pair((cp,sp)),D(0.),D(0.)))
    hh=p=k=b=r=D(0.)
    for coeff,item in zip(w,items):
        v,d,dd=pair(coeff);h,hz,hzz,t,m,rho=item
        hh=hh+v*h;p=p+d*h+v*hz;k=k+dd*h+2*d*hz+v*hzz
        b=b+d*t+v*m;r=r+v*rho
    a=(1+p.sq()).sqrt();B=D(I(500)/299)
    # dF/dB >= a^3 >= 1 for nonnegative rho. The completed nominal
    # certificate therefore absorbs an absolute loss in this scalar inequality.
    val=B*(a.sq()*a+b.sq()/(1/a+B*r))-k
    return val,hh,r,[p,k,b]


def main(args,cfg):
    ctx.prec=256;tic=time.perf_counter();opt=cfg['analytic_cap']
    archive=yaw.outer.before.Archive(args.input/'enlarged_return');fam=archive.summary['families'][2]
    row=next(v for v in fam['frames'] if v['time']==0.)
    curve=archive.member(row['mirror_curve']);zl,zr=[float(curve['z'][k]) for k in (0,-1)]
    par=fam['parameters'];r0=float(par['r']);cap=yaw.receiver.Uniform(1.10,.69,par['H0'],.83,rolling=r0)
    stop=min(par['stop'],.50*(zr-cap.O),.15*(zr-zl));kn=np.r_[np.zeros(6),[.065,.16,.29,.44,.60,.75,.89],np.ones(6)]
    W=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(0.),np.stack([archive.member(a['file'])['weights'] for a in fam['anchors']]))
    if W.min()<0:raise ArithmeticError('A negative coefficient changes horizontal convexity')
    rad=f.Radial(curve,W,kn,stop);pin=cfg['two_forms']
    def load(name):return np.load(args.input/'two_forms'/pin[name]['name'])
    n=load('native');lo=src.bank(load('lower_inverse'),f.Table(n['z_edges'],n['lower'],n['upper']))
    n=np.load(args.input/'first_cover'/cfg['first_cover']['upper']['name'])
    oldup=src.bank(load('upper_inverse'),f.Table(n['z_edges'],n['lower'],n['upper']))
    up=ec.TrueCap(cap,oldup);n=opt['angles'];ang=f.Angular(n)
    nr=opt['radial'];ids,az=np.meshgrid(np.arange(nr),np.arange(n),indexing='ij')
    ids=ids.ravel();cp,sp=ang.trig(az.ravel());lower=json.loads((args.input/'resumed'/'summary.json').read_bytes())['initial_width_transfer']['endpoint_defect_component_bounds'][0]
    span=f.wrap(f.q(zr)-f.q(zl))
    right=[]
    for i in range(2):
        v=[ar.arbI(x) for x in transfer.axes.values(cap,zr,i)]
        old=ec.u.bits(v);new=up.bundle(I(zr),I(1.-i),I(float(i)),old)
        h,p,k=[x.b+x.d for x in new[:3]]
        c=I(curve['c'][:,-1,i]);original=[];ds=f.wrap(f.q(zr)-f.q(curve['z'][-2]))
        for j in range(3):
            original.append(c[-1]);c=(len(c.l)-1)*(c[1:]-c[:-1])/ds
        ho,po,ko=original;ratio=h/ho
        ln=I(ar.arbI(arb(float(ratio.l)).log()).l,ar.arbI(arb(float(ratio.h)).log()).h)
        right.append([ln,span*(p/h-po/ho),span.sq()*(k/h-(p/h).sq()-ko/ho+(po/ho).sq())])
    coeff=np.max(transfer.derivative_enclosures(lower,right,span),axis=0)
    doc=dict(status='running',raw_errors={k:ec.upper(x) for k,x in up.err.items()},
             analytic_endpoint_log_jets=coeff.tolist(),signed_rows=[])
    def save():
        doc['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    save();loss=0.;sizeerr=0.;minrho=np.inf;minh=np.inf
    for j in range(len(rad.bounds)-1):
        z,m,w=rad.box(j,ids,nr)
        for item in w:item[0]=I(np.maximum(0,item[0].l),item[0].h)
        val,h,r,rest=jets(m,w,lo,up,z,cp,sp,zl,zr,stop)
        cur=float(np.max(-val.d.l));dsize=ec.upper(ec.norm(h.d))
        rho=float((r.b+r.d).l.min());hmin=float((h.b+h.d).l.min())
        loss=max(loss,cur);sizeerr=max(sizeerr,dsize);minrho=min(minrho,rho);minh=min(minh,hmin)
        doc['signed_rows'].append([j,cur,dsize,rho,hmin,*[ec.upper(ec.norm(x.d)) for x in rest]])
        if j%5==0:save()
    mag,slope,curv=[arb(float(x)) for x in coeff];scale=mag.exp()
    # All-normal diameter bound of the nominal outer includes the rolling
    # offset and previous tiny positive dilation. Dropping that dilation
    # is conservative for the underlying center.
    R=arb('1.47335735050')-arb(float(r0))+arb(sizeerr)
    eta=scale-1+R*scale*slope
    L=2*scale*slope+R*scale*(curv+slope*slope)
    BB=((1+eta)*(arb(500)/299+arb(loss))+L)/(1-eta)**2
    available=1/BB-arb(float(r0));space=2*((scale*R+arb(float(r0))).max(arb('1.484061')))
    ok=bool(mag<arb('.0015') and eta<1 and available>arb('.297') and space/10<arb('.297')
            and minrho>0 and minh>0)
    doc.update(status='complete',passes=ok,maximum_schur_loss=loss,maximum_absolute_support_change=sizeerr,
        minimum_analytic_horizontal_support=minh,minimum_analytic_section_radius=minrho,
        eta=ec.upper(ar.arbI(eta)),L=ec.upper(ar.arbI(L)),analytic_center_lower=float(ar.arbI(-BB).l),
        local_outer_radius=float(ar.arbI(available).l),diameter_upper=ec.upper(ar.arbI(space)))
    save()

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','input','out'):cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
