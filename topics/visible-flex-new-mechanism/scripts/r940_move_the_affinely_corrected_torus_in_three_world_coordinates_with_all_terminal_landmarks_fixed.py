"""Shape-correct the already returned affine torus inside a full periodic spatial field, fixing the witnessed material points."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
import true_full_affine_law_movie as aff
import directed_motions_after_the_returned_material_fourier_fields as ep
import anchored_full_torus_world_rows as op
from fit_one_common_balanced_law import center as law_center
from half_density_harmonic_torus_waves import Spectrum,axes
from spatial_flat_area_transport import FlatFeatures,Registration
from selected_affine_density_torus_before_local_world_fields import ID,ZIP

DEN=2**26
OUT='physical_periodic_cartesian_fields_on_the_affinely_transformed_density_torus.json'
PAR='retained_three_dimensional_control_vectors_for_the_anchored_world_movie.npz'


def read():
    path=Path('previous');rec=json.loads((path/aff.OUT).read_text());bound=json.loads((path/'bound_complete_physical_parent.json').read_text())
    if not rec['finished'] or rec['source']!=aff.ID or bound['run']!=ID or bound['sha256']!=ZIP:
        raise ArithmeticError('unbound affine torus')
    orig=aff.ID,aff.ZIP
    try:
        aff.ID,aff.ZIP=ID,ZIP
        # Each module also validates the source of its own archived output.
        base,W,e,et,ed,_,mobrec=aff.read()
    finally:aff.ID,aff.ZIP=orig
    with np.load(path/aff.PAR) as z:
        idx=int(z['selected']);kn=z['clock'].copy();den=int(z['denominator'])
        if idx!=rec['selected'] or int(z['source'])!=orig[0] or den!=aff.DEN:raise ArithmeticError('six true physical coefficients')
        if idx>=0:
            k,g=rec['choices'][idx];n=int(round(8*g));field=z['fields'][k].copy()*n
        else:field=np.zeros((len(kn),6),np.int64)
    endp=aff.End(e,et,ed);endpoint=endp.price(field[-1],8*den)
    if not endpoint['valid']:raise ArithmeticError('actual affine endpoint')
    def movie(t,q):
        A=aff.op.matrix(aff.mob.sw.mix.interpolate(kn,field,t)/(8*den))
        return base(t,q)@A.T
    labels=np.asarray(ep.ep.points((25,29)),float)[e.labels]
    return W,movie,labels,endpoint,kn,rec


def main():
    ctx.prec=180;W,movie,labels,end,kn,prior=read()
    fit=aff.mob.sw.fit;o=Path('world');o.mkdir(exist_ok=True)
    ts=W.raw[1];g=W.raw[2];ref=W.raw[4];qheld=W.raw[6];held=W.raw[7];geo=W.raw[8];spots=W.raw[9]
    D=arb(end['D']);r=np.nextafter(float((D/10).upper()),np.inf);mix=aff.mob.sw.mix.interpolate
    earlier_geo=fit.unique_rows(np.vstack((g['BG'].x[::3],spots[:,1:3],fit.points((29,33),.67),g['BG'].x,fit.points((41,45),.881))))
    earlier_time=np.unique(np.r_[kn,geo[::2],(ts[:-1]+ts[1:])[::4]/2]);old_focal=[]
    for t in earlier_time:
        F=movie(t,earlier_geo);T=F[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1,keepdims=True)
        L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));B=np.einsum('nid,nd->ni',F[:,[3,4,4,5]],n).reshape(-1,2,2)
        cur=r*np.max(abs(np.linalg.eigvalsh(L@B@L.swapaxes(1,2))),axis=1);i=int(np.argmax(cur))
        old_focal.append((float(cur[i]),float(t),*map(float,earlier_geo[i])))
    bad=sorted((p for p in old_focal if p[0]>.99980),reverse=True)
    current=prior['scores'][prior['selected'] if prior['selected']>=0 else 0][2]
    if abs(max(old_focal)[0]-current)>5e-7:raise ArithmeticError(('different inherited focal bank',max(old_focal)[0],current))
    chosen=bad[:12]+bad[::max(1,len(bad)//15)]+sorted(old_focal,reverse=True)[:2]
    clocks=np.unique(np.r_[kn,[p[1] for p in chosen],np.linspace(0,1,17),ts[[0,2,80,164,279,315,327,332]]])
    q=fit.unique_rows(np.vstack((qheld[::9],spots[:,1:3],fit.points((35,39),.311))))
    qg=fit.unique_rows(np.vstack((g['BG'].x[::3],spots[:,1:3],fit.points((29,33),.531),np.asarray([p[2:] for p in chosen]))))
    sh=(31,35);qh=fit.points(sh);l=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    refd=op.Distribution(aff.mob.af.fake(ref,qh,sh));nr=int(np.prod(op.SH));fields=np.zeros((3,len(clocks),nr,3),np.int64)
    refd.short_axes=axes(refd.p.H);refd.harmonic_waves=Spectrum(refd,refd.short_axes)
    refd.flat_features=FlatFeatures(refd.p.H);refd.feature_moments=refd.flat_features.moments(refd)
    # The first two banks retain the original initial shape; the last bank can move it with all endpoint marks fixed.
    def raw_b(q):return op.basis(q,labels),op.basis(q,[])
    def timed(pair,t):return pair[0] if t in (0.,1.) else pair[1]+(t**6+(1-t)**6)*(pair[0]-pair[1])
    bq,bg,bh=map(raw_b,(q,qg,qh))
    if np.any(op.basis(labels,labels)[:,0]!=0):raise ArithmeticError('unfixed true terminal mark')
    allowed=max(0.,min(float(arb(z).lower()) for z in end['signed'])/.300000001-1.)*float(D.lower())/2
    S=dict(finished=False,selected=-1,source=ID,prior_selection=prior['selected'],target=ref.sha,rows=[],grids=[len(q),len(qg),list(sh)],labels=labels.tolist(),inherited_focal_peaks=chosen)
    training=[op.Distribution(movie(t,qh)[:,1:3].reshape(*sh,2,3)) for t in clocks]
    shared,centerdoc=law_center(training,refd,192)
    S['balanced_law_center']=centerdoc;del training
    def save():
        fit.report(o,OUT,S);np.savez_compressed(o/PAR,fields=fields,clock=clocks,denominator=DEN,selected=S['selected'],source=ID,labels=labels,shape=op.SH)
    save()
    for j,t in enumerate(clocks):
        T=movie(t,q);F=movie(t,qg);H=movie(t,qh)[:,1:3].reshape(*sh,2,3)
        B,G,I=map(lambda u:timed(u,t),(bq,bg,bh));row=[float(t),[]];S['rows'].append(row)
        def radius(c,m):
            v=c if t==0 else fields[m,0]/DEN
            return np.nextafter(r+2*np.linalg.norm(v,axis=1).max()/10,np.inf)
        def evaluate(c,method,m):
            _,sv=op.tensor_rows(T+B@c,B,l,1)
            _,gs=op.geometry_rows(F+G@c,G,radius(c,m),g['fun'],0)
            v=H+(I[:,1:3]@c).reshape(*sh,2,3)
            _,hv,dv=op.laws(v,I,shared if method=='transport' else refd,method,False)
            return np.r_[sv,gs,max(abs(hv)),dv]
        if j in (1,len(clocks)//2,len(clocks)-1):
            sp=Spectrum(op.Distribution(H),refd.short_axes)
            _,jj,ss=sp.discrepancy(refd.harmonic_waves)
            direction=np.sin(np.arange(nr*3)*.273+.4).reshape(nr,3)/8
            v=(I[:,1:3]@direction).reshape(*sh,2,3)
            pred=float(np.sum(sp.gradient(jj,ss)*v)/np.prod(sh));fd=[]
            for h in (2.**-15,2.**-17,2.**-19,2.**-21):
                a=[]
                for step in (-h,h):
                    w=Spectrum(op.Distribution(H+step*v),refd.short_axes)
                    val,scale=w.values[jj];a.append(ss*abs(val)/scale)
                fd.append((a[1]-a[0])/(2*h))
                if len(fd)>1 and max(abs(pred-u) for u in fd[-2:])<1e-7:break
            if max(abs(pred-u) for u in fd[-2:])>=1e-7:raise ArithmeticError(('material half-density wave derivative',t,jj,pred,fd))
            S.setdefault('true_wave_derivative_checks',[]).append([float(t),jj,pred,fd])
            law=op.Distribution(H);dual=Registration(law,refd.feature_moments,refd.flat_features)
            load=dual.test(law,load=True);direct=float(np.sum(load*v)/np.prod(sh));checks=[]
            for h in (2.**-15,2.**-17,2.**-19,2.**-21):
                y=[dual.test(op.Distribution(H+a*v)) for a in (-h,h)];checks.append((y[1]-y[0])/(2*h))
                if len(checks)>1 and max(abs(direct-u) for u in checks[-2:])<1e-7:break
            if max(abs(direct-u) for u in checks[-2:])>=1e-7:raise ArithmeticError(('material spatial density derivative',t,direct,checks))
            S.setdefault('spatial_transport_test_checks',[]).append([float(t),direct,checks])
        for m,(method,hweight,dweight) in enumerate((('tail',.35,8.),('transport',.5,15.),('spatial',.5,45.))):
            c=np.zeros((nr,3));x=evaluate(c,method,m);hist=[];row[1].append([method,x.tolist(),hist])
            if t==0 and m!=2:continue
            score=lambda x:max(x[:2])+hweight*x[5]+dweight*x[6]
            for it in range(4):
                sr,_=op.tensor_rows(T+B@c,B,l,48)
                gr,_=op.geometry_rows(F+G@c,G,radius(c,m),g['fun'],45)
                hr,_,_=op.laws(H+(I[:,1:3]@c).reshape(*sh,2,3),I,shared if method=='transport' else refd,method)
                lhs=[];rhs=[]
                for z,b,s in (*sr,*gr,*hr):
                    a=np.zeros((len(z),3*nr+3));a[:,:3*nr]=z
                    if s is not None:a[:,3*nr+s]=-1
                    lhs.extend(a);rhs.extend(-b)
                rad=(.0025 if it==0 else .0018);bound=[(-rad,rad)]*(3*nr)
                if t==0:
                    cap=.92*allowed/np.sqrt(3)
                    bound=[(max(-rad,-cap-v),min(rad,cap-v)) for v in c.ravel()]
                bound += [(0,1)]*3
                result=linprog(np.r_[np.zeros(3*nr),1,hweight,dweight],A_ub=lhs,b_ub=rhs,bounds=bound,method='highs')
                if not result.success and max(x[2:5])>=1:
                    # A geometry restoration step can use a smaller positive defect before the final all-foot gate.
                    aa=np.c_[np.asarray(lhs),np.zeros(len(lhs))]
                    begin=sum(len(z[1]) for z in sr);end_g=begin+sum(len(z[1]) for z in gr)
                    aa[begin:end_g,-1]=-1.
                    result=linprog(np.r_[np.zeros(3*nr),1,hweight,dweight,500.],A_ub=aa,b_ub=rhs,bounds=bound+[(0,.02)],method='highs')
                if not result.success:break
                inc=result.x[:3*nr].reshape(nr,3);ok=False
                for step in (1.,.5,.25,.125,.0625):
                    v=np.rint(DEN*(c+step*inc))/DEN;y=evaluate(v,method,m)
                    repair=max(x[2:5])>=1 and max(y[2:5])<max(x[2:5])-1e-7
                    if repair or (max(y[2:5])<1 and score(y)<score(x)-1e-8):
                        hist.append([it,step,y.tolist()]);x=y;c=v;ok=True;break
                if not ok:break
            fields[m,j]=np.rint(DEN*c).astype(np.int64)
        save()
    qf=fit.unique_rows(np.vstack((q,qheld[::2],fit.points((45,49),.273))))
    gf=fit.unique_rows(np.vstack((qg,earlier_geo,fit.points((43,47),.887))))
    sph=(39,43);hq=fit.points(sph);refd=op.Distribution(aff.mob.af.fake(ref,hq,sph))
    refd.short_axes=axes(refd.p.H);refd.harmonic_waves=Spectrum(refd,refd.short_axes)
    refd.flat_features=FlatFeatures(refd.p.H);refd.feature_moments=refd.flat_features.moments(refd)
    l=np.linalg.inv(np.linalg.cholesky(ref.at(qf)));bq,bg,bh=map(raw_b,(qf,gf,hq))
    tt=np.unique(np.r_[clocks,ts,held[::3],(clocks[:-1]+clocks[1:])/2])
    gg=np.unique(np.r_[clocks,earlier_time,(ts[:-1]+ts[1:])[::3]/2]);hh=np.unique(np.r_[clocks,ts[::7],np.linspace(0,1,45)])
    tset,gset,hset=set(tt),set(gg),set(hh)
    choices=[(0,0.)]+[(m,a) for m in range(3) for a in (1.,.5,.25,.125,.0625)]
    proofs=[]
    for m,a in choices:
        # A nonnegative partition of unity times a mask in [0,1] gives the true sup norm bound.
        b0,b1=[(arb(max(sum(int(i)**2 for i in row) for row in fields[m,j])).sqrt()*arb(float(a))/DEN).upper() for j in (0,-1)]
        newD=(D+2*b0).upper();signed=[(arb(v)*D/newD).lower() for v in end['signed']]
        hh0=(arb(end['image'])-b0-b1).lower()
        proofs.append(dict(valid=bool(min(signed)>arb(3)/10 and hh0>0),image=str(hh0),signed=list(map(str,signed)),D=str(newD),
                           initial_displacement_upper=str(b0),terminal_displacement_upper=str(b1)))
    radii=[np.nextafter(float((arb(pr['D'])/10).upper()),np.inf) for pr in proofs]
    score=np.zeros((len(choices),12))
    for jj,t in enumerate(np.unique(np.r_[tt,gg,hh])):
        if t in tset:T=movie(t,qf)[:,1:3];B=timed(bq,t)[:,1:3]
        if t in gset:F=movie(t,gf);G=timed(bg,t)
        if t in hset:H=movie(t,hq)[:,1:3].reshape(*sph,2,3);I=timed(bh,t)
        c=[mix(clocks,field,t)/DEN for field in fields]
        for i,(m,a) in enumerate(choices):
            cf=a*c[m]
            if t in tset:
                U=l@(T+B@cf);v=np.linalg.eigvalsh(U@U.swapaxes(1,2));score[i,:2]=np.maximum(score[i,:2],[1-v[:,0].min(),v[:,1].max()-1])
            if t in gset:score[i,2:5]=np.maximum(score[i,2:5],op.geometry_rows(F+G@cf,G,radii[i],g['fun'],0)[1])
            if t in hset:
                z=op.Distribution(H+(I[:,1:3]@cf).reshape(*sph,2,3));p=op.peak(z,refd)[0];w=op.Transport(z,refd).value
                gap=max(abs(aff.op.coords(z.p.H)-aff.op.coords(refd.p.H)))
                waves=Spectrum(z,refd.short_axes);wv=waves.discrepancy(refd.harmonic_waves)[0]
                shift=Registration(z,refd.feature_moments,refd.flat_features)
                score[i,5:]=np.maximum(score[i,5:],[gap,p,w,op.Transport(z,shared).value,wv,shift.lower,shift.upper])
        if (jj+1)%35==0:S.update(priced=jj+1,scores=score.tolist());save()
    valid=[i for i in range(1,len(choices)) if proofs[i]['valid'] and max(score[i,2:5])<1 and max(score[i,:2])<max(score[0,:2])-1e-8]
    joint=[i for i in valid if np.all(score[i,[5,6,7,8,11]]<score[0,[5,6,7,8,11]]-1e-8)]
    sel=min(joint or valid,key=lambda i:max(score[i,:2])) if valid else -1
    S.update(finished=True,selected=sel,choices=choices,proofs=proofs,scores=score.tolist(),validation_grid=[len(tt),len(qf),len(gg),len(gf),len(hh)])
    save();print('whole periodic physical field with exactly fixed macro landmarks',S['validation_grid'],score[0].tolist(),sel,
                 ([choices[sel],score[sel].tolist(),proofs[sel]] if sel>=0 else None),flush=True)

if __name__=='__main__':main()
