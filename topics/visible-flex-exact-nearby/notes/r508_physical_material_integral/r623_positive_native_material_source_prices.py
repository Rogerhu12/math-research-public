"""Price the physical positive-wing coefficient part of the four material-action residuals."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import EXTRA,MASS,MODE,NORMS,RAYS,WEIGHTS,digest,only
from r623_corrected_two_turn_trial_matrix import NATIVE
from r623_physical_correction_and_passive_differences import ALLOW,CAND,scalar_jets,upper

LD=np.longdouble
UP=LD('1.0000008')
TINY=LD('1e-100')
CUT=([LD('4.67141821484553'),LD('4.67141821484573')],
     [LD('6.23092033107630'),LD('6.23092033107966')])
KAP=LD('2.511')
P=LD('1.54');A=LD('.72')
X=LD('8.217');C=LD('12.252');M=LD('1.476')
FBASE=LD('1.886e-9')


def positive_rates(nodes,l,r,e,side,jets,sm,total_area,original_groups,original_coeff):
    """Give pointwise and concentrated-Hessian bounds for the four true changes."""
    h=LD(nodes[e+1])-LD(nodes[e])
    if not h>0 or not l<r:raise ValueError('invalid material interval')
    wmax=LD('1.726');W0=(LD('.6443'),LD('1.1245'))[side]
    cmin=(LD('.5506'),LD('.4723'))[side];j=W0**LD('-1.5')
    K=KAP
    wmin=LD('.00972')
    if l>=original_groups[0] and r<=original_groups[-1]:
        use=(original_groups[:-1]<r)&(original_groups[1:]>l)
        data=original_coeff[use]
        if not len(data):raise ValueError('uncovered R539 material part')
        wmax=min(wmax,np.max(data[:,7])*UP)
        wmin=max(wmin,1/(np.max(data[:,8])*UP))
        K=min(KAP,np.max(data[:,15])*UP)
    # g' and g'' vanish off their compact original ramp. The north
    # homothety is constant after it and still changes the scalar frame.
    active=(l<LD('6.757') and r>LD('4.647'))
    deta=LD('8.449e-13')
    dg=LD('2.00001')*LD('1.2351')*deta
    du=(LD('24.2')*deta if active else 0)
    kprime=(LD('2502')*deta if active else 0)
    v,p,a,htt,hta,haa=jets
    dw=(2*v+dg*(P*P+A*A)+(1+dg)*(2*P*p+p*p+2*A*a+a*a))*UP+TINY
    dx_fixed=dg*(1+X)+(1+dg)*du/wmin*(P+p)
    dsmooth=(1+dg)*sm+dx_fixed; dpeak=(1+dg)*htt+dx_fixed
    # For the positive part of |Hss|-Hss_smooth, its pointwise maximum
    # is at most the measured complete envelope, and its L1 cost is paid
    # by the two independent collar integrals. Both are over the full cell.
    spike=(1+dg)*min(htt, np.sqrt(htt*total_area/h)*7)*UP+TINY
    dm=dg*M+(1+dg)*(hta+du/wmin*(A+a))
    dc=dg*(1+C)+(1+dg)*(haa+du/wmin*(P+p))
    dk=dg*K+(1+dg)*kprime
    dj=LD('1.5')*dw/W0**LD('2.5')
    dd=j*dc+C*dj;ds=j*dm+M*dj
    typed=j/cmin*((2*M+dm)*dm+dk*(LD('7.1')+dw)+K*dw+X*dc+FBASE)
    g_old=X*dj
    core=l>=LD('4.54') and r<=LD('6.86')
    pure=l>=LD('7.11') or r<=LD('4.29')
    angular=lambda dx:g_old+(typed if core else j*dx if pure else max(j*dx,typed))
    gmax=angular(dpeak);gpaid=min(gmax,angular(dsmooth)+(0 if core else j*spike))
    fixedF=FBASE+X*dc+(2*M+dm)*dm+K*dw+dk*(LD('7.1')+dw)
    geomv=2*wmax*wmax*(j*kprime+K*dj)
    fv=3*wmax*wmax*j/W0
    vpeak=geomv+fv*(fixedF+(C+dc)*dpeak)
    vpaid=min(vpeak,geomv+fv*(fixedF+(C+dc)*(dsmooth+spike)))
    return np.array([dd,ds,gpaid,vpaid,geomv],dtype=LD)*UP+TINY,upper([dw,dpeak,dsmooth,dm,dc,spike])


def cutoff_trace(ww,nodes,e):
    """Positive lower form for each trace at one physical outer endpoint."""
    # Use an independent half-meridian for each cut. On a prefix of length
    # l lower both coefficients, then use tanh(x)>=x/(1+x) for Neumann closure.
    order=np.arange(0,1216) if e==0 else np.arange(4118,3159,-1)
    lens=np.cumsum(np.diff(nodes).astype(LD)[order],dtype=LD)*(1-LD('2e-10'))
    freq=MODE*MODE
    tmin=np.minimum.accumulate(ww[order,0])
    value=ww[order,2,None]+freq[None]*ww[order,1,None]
    vmin=np.minimum.accumulate(value,axis=0)
    x=lens[:,None]*np.sqrt(vmin/tmin[:,None])
    bound=np.sqrt(tmin[:,None]*vmin)*x/(1+x)
    floor=np.max(bound,axis=0)*(1-LD('2e-10'))
    if np.any(floor<=0):raise ArithmeticError('nonpositive material trace floor')
    # Norm from weighted material space to physical H1/2 on the given circle.
    return np.sqrt(np.max(np.sqrt(1+freq)/floor))*UP+TINY


def cut_fields(path,side,measured):
    first,end=((0,2032),(2032,4119))[side]
    hashes={v['fieldInputs'][0] for k,v in measured['pieces'].items()
            if first<=int(k.split('-')[1])<end}
    if len(hashes)!=1:raise ArithmeticError('different material meridian value hashes')
    q=np.load(only(path,'values.npy',hashes.pop()),mmap_mode='r',allow_pickle=False)
    if q.shape[:2]!=(end-first+1,355) or q.shape[2]<4:
        raise ValueError('different modal field layout')
    row=np.asarray(q[-1 if side else 0,:,:4],dtype=LD)
    face=[];h=[]
    for col in (0,2):
        u=RAYS@row[:,col:col+2].T
        rad=LD('3e-15')*abs(RAYS)@abs(row[:,col:col+2]).T+TINY
        whole=np.sqrt(((abs(u)+rad)**2)@(MASS*np.sqrt(1+MODE**2)))*UP+TINY
        face.extend(whole);h.extend(upper(abs(u[:,0])+rad[:,0]))
    return np.array(face,dtype=LD),h


def run(base,notes,out):
    nref=json.loads(only(base/'native','native-reference-and-pressure-defects.json',NATIVE).read_text())
    with np.load(only(base/'native','native-reference-defect-squares.npz',nref['memberSHA'])) as f:
        nodes=f['nodes'];energy=f['fieldComponentSquared'].astype(LD)
        bank=f['nativeOperatorAllowancesSquared'].astype(LD)
    if energy.shape!=(4119,3,4) or bank.shape!=energy.shape:raise ValueError('incorrect native energy layout')
    if not np.all(np.isfinite(energy)) or np.min(energy)<0 or np.min(bank)<0:
        raise ArithmeticError('invalid nonnegative native fields')
    with np.load(only(base/'candidate','candidate-slot-comparison.npz',CAND)) as f:
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different measured field grid')
        ratio=f['ratio'].astype(LD);smooth=ratio.copy();smooth[:,3]=f['smoothHssRatio']
        area=(f['integratedCapHss'].astype(LD)+f['integratedCollarHss'].astype(LD))*UP+TINY
    rows=np.asarray(json.loads(only(base/'candidate','jet-allowance.json',ALLOW).read_text()),dtype=LD)
    model=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    if list(model['keys'])[-1]!='absK' or model['keys'][7:9]!=['wmax','invWmax']:
        raise ValueError('different positive material coefficient order')
    groups=np.array(model['groups'],dtype=LD);cd=np.array(model['upper'],dtype=LD)
    with np.load(only(base/'weights','installed-weights.npz',WEIGHTS)) as f:
        if not np.array_equal(nodes,f['nodes']):raise ValueError('different installed physical weights')
        principal=f['principal'].astype(LD)
    weights={}
    for rho in (4.79154174e-10,2.43e-10):
        # The additional negative-region R/4 is zero on the full positive
        # elements and the two cells touching the true root brackets.
        weights[rho]=(principal/(2*(1+1/LD('.90')))+rho)*(1-LD('2e-9'))
    results={};groups_out={};all_rows=np.zeros((4119,3,4),dtype=LD)
    zsum=np.zeros((2,2,4),dtype=LD)
    weak_rows=np.zeros_like(all_rows);weak_z=np.zeros_like(zsum)
    cutvals=[];qcut=[]
    for side,tag in enumerate(('south','north')):
        cuts,mean=cut_fields(base/('fields-'+tag),side,nref);cutvals.append(cuts)
        qcut.append(dict(side=tag,halfNorm=upper(cuts),absoluteMean=mean))
        report=np.zeros((len(weights),3,4),dtype=LD)
        region=np.zeros((4119,3,4),dtype=LD)
        for e,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
            l,r=LD(l),LD(r)
            if side==0:r=min(r,CUT[0][1])
            else:l=max(l,CUT[1][0])
            if not l<r:continue
            j=scalar_jets(nodes,e,rows,ratio);s=scalar_jets(nodes,e,rows,smooth)[3]
            d,_=positive_rates(nodes,l,r,e,side,j,s,area[e],groups,cd)
            v,t,a=np.sqrt(energy[e])
            c=np.stack((d[0]*t+d[1]*a,d[1]*t+d[2]*a,d[3]*v))
            # The stored derivative, angle and value bank rates here are
            # charged on the entire native element, including the root-cut cell.
            c=(c+np.sqrt(bank[e]))*UP+TINY
            geom=c.copy();geom[2]=(d[4]*v+np.sqrt(bank[e,2]))*UP+TINY
            weak_rows[e]+=geom*geom
            region[e]=c*c;h=LD(nodes[e+1])-LD(nodes[e]);p=LD('.061151')*h
            weak_z[side,0]+=(geom[0]+1062*p*geom[1]+p*geom[2])**2
            weak_z[side,1]+=(geom[0]+min(1,1062*p)*geom[1]+p*geom[2])**2
            zsum[side,0]+=(c[0]+1062*p*c[1]+p*c[2])**2
            zsum[side,1]+=(c[0]+min(1,1062*p)*c[1]+p*c[2])**2
        all_rows+=region
        for ir,(rho,ww) in enumerate(weights.items()):
            report[ir]=np.sum(region/ww[:,:,None],axis=0)
            trace=cutoff_trace(ww,nodes,side)
            cutdiff=(LD('.00015'),LD('.00012'))[side]
            cf=cutdiff*cuts*trace
            groups_out[f'{tag}:{rho}']=dict(bodySlots=upper(report[ir]/NORMS),
                traceNorm=float(trace),cutDualSquared=upper(cf**2/NORMS),
                withCutSquared=upper((np.sqrt(report[ir].sum(axis=0))+cf)**2/NORMS))
        ids=np.argsort(np.sum(region/weights[2.43e-10][:,:,None],axis=(1,2)))[-12:][::-1]
        qcut[-1].update(heavyOriginalElements=ids.tolist())
    for rho,ww in weights.items():
        body=np.sum(all_rows/ww[:,:,None],axis=(0,1))
        # Include the whole projected physical cutoff perturbation in the
        # low polynomial rows. Each outer cut uses a disjoint trace segment.
        cut2=sum((cutoff_trace(ww,nodes,i)*(LD('.00015'),LD('.00012'))[i]*cutvals[i])**2 for i in (0,1))
        pure=np.sum(weak_rows/ww[:,:,None],axis=(0,1))
        results[str(rho)]=dict(geometricWithCutSquared=upper((np.sqrt(pure)+np.sqrt(cut2))**2/NORMS),
                     geometricBodySquared=upper(pure/NORMS),bodySquared=upper(body/NORMS),cutSquared=upper(cut2/NORMS),
                     jointSquared=upper((np.sqrt(body)+np.sqrt(cut2))**2/NORMS))
    out.mkdir(exist_ok=True,parents=True)
    small=out/'positive-native-model-difference-squares.npz'
    np.savez_compressed(small,nodes=nodes,pairOrder=['normal +','normal -','transpose +','transpose -'],
                        squares=np.asarray(all_rows*UP+TINY,dtype=float),geometricSquares=np.asarray(weak_rows*UP+TINY,dtype=float))
    doc=dict(scope='Both positive portions of the original scalar material residual, actual minus represented 709 operator on X or Y. True nonidentity physical cut maps included; high-wave conormal forcing has a separate error.',
       geometricRadialDerivativeOnly=upper(weak_z[:,0].sum(axis=0)/NORMS),
       geometricFullZeroH1=upper(weak_z[:,1].sum(axis=0)/NORMS),
       retained=results,radialDerivativeOnly=upper(zsum[:,0].sum(axis=0)/NORMS),
       fullZeroH1=upper(zsum[:,1].sum(axis=0)/NORMS),bySide=groups_out,cuts=qcut,fullMemberSHA=digest(small))
    path=out/'positive-native-material-source-prices.json'
    path.write_text(json.dumps(doc,sort_keys=True,allow_nan=False)+'\n')
    print('R623_POSITIVE_MATERIAL_DIFFERENTIAL',digest(path),json.dumps(doc,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('base','notes','out'):p.add_argument(k,type=Path)
    run(**vars(p.parse_args()))
